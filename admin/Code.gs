/**
 * Shlomo Chai admin: saves edits from the website into this Google Sheet.
 *
 * Setup (one time):
 * 1. In the sheet: Extensions > Apps Script. Paste this whole file. Save.
 * 2. Put your Google sign-in Client ID below (CLIENT_ID).
 * 3. Deploy > New deployment > Web app. Execute as: Me. Who has access: Anyone.
 *    Copy the Web app URL into the site's admin-config.js.
 *
 * Only the Google account that owns this script (the one that deployed it)
 * can save. Nobody's email is written in the site's code.
 */
const CLIENT_ID = '418550189756-t1l9l00hcnli7r530rpdg5plnoffs6fa.apps.googleusercontent.com';
const TABS = ['Songs', 'Stories'];        // row-by-row edits
const REPLACE_TABS = { Siddur: ['Tag', 'Section', 'Song #'] }; // whole-tab saves (row order = order)
const SESSION_DAYS = 30;

function doPost(e) {
  let out;
  try {
    const req = JSON.parse(e.postData.contents);
    out = handle(req);
  } catch (err) {
    out = { ok: false, error: String(err && err.message || err) };
  }
  return ContentService.createTextOutput(JSON.stringify(out)).setMimeType(ContentService.MimeType.JSON);
}

function doGet() {
  return ContentService.createTextOutput(JSON.stringify({ ok: true, app: 'Shlomo Chai admin' })).setMimeType(ContentService.MimeType.JSON);
}

function handle(req) {
  if (req.action === 'login') return login(req.credential);
  if (req.action === 'love') return withLock(function () { return love(req.ids || [req.id], req.d); });
  checkSession(req.session);
  if (req.action === 'replaceAll') return withLock(function () { return replaceAll(req.tab, req.rows || []); });
  if (TABS.indexOf(req.tab) < 0) throw new Error('Unknown tab');
  const sh = SpreadsheetApp.getActive().getSheetByName(req.tab);
  if (req.action === 'get') return getRow(sh, req.id, req.fields || []);
  if (req.action === 'save' || req.action === 'add') {
    const lock = LockService.getScriptLock();
    lock.waitLock(20000);
    try { return req.action === 'add' ? addRow(sh, req.values || {}) : saveRow(sh, req.id, req.values || {}); }
    finally { lock.releaseLock(); }
  }
  throw new Error('Unknown action');
}

function withLock(fn) {
  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try { return fn(); } finally { lock.releaseLock(); }
}

/* Replace every row under the header of a whole-tab list (e.g. Siddur). rows = [[Tag, Section, Song #], ...] */
function replaceAll(tab, rows) {
  const H = REPLACE_TABS[tab];
  if (!H) throw new Error('Unknown tab');
  const ss = SpreadsheetApp.getActive();
  const sh = ss.getSheetByName(tab) || ss.insertSheet(tab);
  sh.getRange(1, 1, 1, H.length).setValues([H]);
  if (sh.getLastRow() > 1) sh.getRange(2, 1, sh.getLastRow() - 1, Math.max(sh.getLastColumn(), H.length)).clearContent();
  const clean = rows.map(function (r) { return H.map(function (_, i) { return String(r[i] == null ? '' : r[i]); }); });
  if (clean.length) sh.getRange(2, 1, clean.length, H.length).setValues(clean);
  return { ok: true, count: clean.length };
}

/* ---------- sign-in ---------- */
function owner() { return String(Session.getEffectiveUser().getEmail()).toLowerCase(); }

function secret() {
  const p = PropertiesService.getScriptProperties();
  let s = p.getProperty('SESSION_SECRET');
  if (!s) { s = Utilities.getUuid() + Utilities.getUuid(); p.setProperty('SESSION_SECRET', s); }
  return s;
}

function sign(text) {
  return Utilities.base64EncodeWebSafe(Utilities.computeHmacSha256Signature(text, secret()));
}

function login(credential) {
  if (!credential) throw new Error('No sign-in');
  const r = UrlFetchApp.fetch('https://oauth2.googleapis.com/tokeninfo?id_token=' + encodeURIComponent(credential), { muteHttpExceptions: true });
  if (r.getResponseCode() !== 200) throw new Error('Google sign-in could not be checked');
  const t = JSON.parse(r.getContentText());
  if (t.aud !== CLIENT_ID) throw new Error('Wrong sign-in app');
  if (String(t.email_verified) !== 'true') throw new Error('Email not verified');
  if (String(t.email).toLowerCase() !== owner()) return { ok: false, error: 'Not allowed', notAllowed: true };
  const exp = Date.now() + SESSION_DAYS * 864e5;
  const body = 'v1.' + exp;
  return { ok: true, session: body + '.' + sign(body), exp: exp, name: t.given_name || t.name || '' };
}

function checkSession(s) {
  const m = String(s || '').match(/^(v1\.(\d+))\.([\w-]+=*)$/);
  if (!m || sign(m[1]) !== m[3]) throw new Error('SIGNED_OUT');
  if (+m[2] < Date.now()) throw new Error('SIGNED_OUT');
}

/* ---------- sheet ---------- */
function headers(sh) {
  return sh.getRange(1, 1, 1, sh.getLastColumn()).getValues()[0].map(function (h) { return String(h).trim(); });
}

function findRow(sh, id) {
  const ids = sh.getRange(2, 1, Math.max(sh.getLastRow() - 1, 1), 1).getDisplayValues();
  for (let i = 0; i < ids.length; i++) if (String(ids[i][0]).trim() === String(id)) return i + 2;
  throw new Error('Row #' + id + ' not found');
}

/* Options for tag/select fields: the Lists tab column with the same header, else the values already used in this tab. */
function options(sh, H, field) {
  const lists = SpreadsheetApp.getActive().getSheetByName('Lists');
  if (lists) {
    const LH = headers(lists), c = LH.indexOf(field);
    if (c >= 0 && lists.getLastRow() > 1)
      return lists.getRange(2, c + 1, lists.getLastRow() - 1, 1).getDisplayValues().map(function (r) { return String(r[0]).trim(); }).filter(String);
  }
  const c = H.indexOf(field);
  if (c < 0 || sh.getLastRow() < 2) return [];
  const seen = {};
  sh.getRange(2, c + 1, sh.getLastRow() - 1, 1).getDisplayValues().forEach(function (r) {
    String(r[0]).split(',').forEach(function (x) { x = x.trim(); if (x) seen[x] = 1; });
  });
  return Object.keys(seen).sort();
}

function getRow(sh, id, fields) {
  const H = headers(sh);
  const row = id ? sh.getRange(findRow(sh, id), 1, 1, H.length).getDisplayValues()[0] : H.map(function () { return ''; });
  const opts = {};
  fields.forEach(function (f) { opts[f] = options(sh, H, f); });
  return { ok: true, headers: H, row: row, options: opts };
}

/* New tag/option values go into the Lists tab column with the same header (if there is one). */
function addToLists(field, value) {
  const lists = SpreadsheetApp.getActive().getSheetByName('Lists');
  if (!lists) return;
  const LH = headers(lists), c = LH.indexOf(field);
  if (c < 0) return;
  const n = Math.max(lists.getLastRow() - 1, 1);
  const col = lists.getRange(2, c + 1, n, 1).getDisplayValues().map(function (r) { return String(r[0]).trim(); });
  value.split(',').map(function (x) { return x.trim(); }).filter(String).forEach(function (v) {
    if (col.indexOf(v) >= 0) return;
    let r = col.indexOf('');
    if (r < 0) { r = col.length; }
    lists.getRange(r + 2, c + 1).setValue(v);
    col[r] = v;
  });
}

function writeValues(sh, r, H, values) {
  Object.keys(values).forEach(function (h) {
    const c = H.indexOf(h);
    if (c < 0 || h === '#') return;
    const v = String(values[h] == null ? '' : values[h]);
    addToLists(h, v); /* first, so dropdowns that read the Lists tab accept the new value */
    sh.getRange(r, c + 1).setValue(v);
  });
}

function saveRow(sh, id, values) {
  const H = headers(sh), r = findRow(sh, id);
  writeValues(sh, r, H, values);
  return { ok: true, headers: H, row: sh.getRange(r, 1, 1, H.length).getDisplayValues()[0] };
}

function addRow(sh, values) {
  const H = headers(sh);
  const ids = sh.getRange(2, 1, Math.max(sh.getLastRow() - 1, 1), 1).getDisplayValues().map(function (x) { return parseInt(x[0], 10) || 0; });
  const id = Math.max.apply(null, ids.concat([0])) + 1;
  const r = sh.getLastRow() + 1;
  sh.getRange(r, 1).setValue(id);
  writeValues(sh, r, H, values);
  return { ok: true, headers: H, row: sh.getRange(r, 1, 1, H.length).getDisplayValues()[0] };
}

/* ---------- love counts (public, no sign-in) ----------
   Loves tab: Song # | Count. The site reads it as CSV; this adds or removes one love per song. */
function love(ids, d) {
  d = d === -1 ? -1 : 1;
  ids = (ids || []).map(String).filter(function (x) { return /^\d{1,5}$/.test(x); }).slice(0, 500);
  if (!ids.length) throw new Error('No song');
  const ss = SpreadsheetApp.getActive();
  const songs = ss.getSheetByName('Songs');
  const known = {};
  songs.getRange(2, 1, Math.max(songs.getLastRow() - 1, 1), 1).getDisplayValues().forEach(function (r) { known[String(r[0]).trim()] = 1; });
  const sh = ss.getSheetByName('Loves') || ss.insertSheet('Loves');
  sh.getRange(1, 1, 1, 2).setValues([['Song #', 'Count']]);
  const n = Math.max(sh.getLastRow() - 1, 0);
  const rows = n ? sh.getRange(2, 1, n, 2).getValues() : [];
  const at = {};
  rows.forEach(function (r, i) { at[String(r[0]).trim()] = i; });
  const out = {};
  ids.forEach(function (id) {
    if (!known[id]) return;
    if (at[id] === undefined) { if (d < 0) return; at[id] = rows.length; rows.push([id, 0]); }
    const r = rows[at[id]];
    r[1] = Math.max(0, (parseInt(r[1], 10) || 0) + d);
    out[id] = r[1];
  });
  if (rows.length) sh.getRange(2, 1, rows.length, 2).setValues(rows);
  return { ok: true, counts: out };
}
