import re,sys
src=open('/home/user/carlebach/stories.html',encoding='utf-8').read()
head=src[:src.index('</style>')]
head=re.sub(r'<title>.*?</title>','<title>Shlomo Chai · Books by and about Reb Shlomo Carlebach</title>',head)
head=re.sub(r'<meta name="description" content=".*?">','<meta name="description" content="Books by and about Rabbi Shlomo Carlebach: Torah, stories, songbooks, biographies and children\'s books, in English and Hebrew.">',head)
css=open('/home/user/carlebach/build/books/books.css',encoding='utf-8').read()
body=open('/home/user/carlebach/build/books/body.html',encoding='utf-8').read()
hdr=src[src.index('<body'):src.index('<div class="wrap layout">')]
hdr=hdr.replace('<a href="./">Songs</a><a class="on" href="stories.html">Stories</a>','<a href="./">Songs</a><a href="stories.html">Stories</a>')
hdr=hdr.replace('<a class="soon">Books<small>soon</small></a>','<a class="on" href="books.html">Books</a>')
hdr=re.sub(r'<div><h1>.*?</div>\n</div></section>','<div><h1>Books by and about Reb Shlomo</h1><div class="he" lang="he">ספרים של ועל רבי שלמה</div>\n<p class="lede"><b>His Torah, his stories, his songs</b>, and books about his life.<br><span class="lmore">Search by title or author, or filter by kind and language.</span></p></div>\n</div></section>',hdr,flags=re.S)
hdr=hdr.replace("we're still adding and sorting songs","we're still adding and sorting books")
tail=src[src.index('<button class="fb-btn"'):src.index('<script src="stories.js">')]
open('/home/user/carlebach/books.html','w',encoding='utf-8').write(head+css+'</style>\n</head>\n'+hdr+body+tail+open('/home/user/carlebach/build/books/script.html',encoding='utf-8').read()+'</body>\n</html>\n')
