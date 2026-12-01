"""Rebuild index.html from src/src.html (run from repo root).
Needs: npm i tailwindcss@3.4.16 alpinejs@3.14.1
  npx tailwindcss -c src/tailwind.config.js -i src/in.css -o src/out.css --minify
  python3 src/build.py
"""
s=open('src/src.html',encoding='utf-8').read()
css=open('src/out.css',encoding='utf-8').read()
al=open('node_modules/alpinejs/dist/cdn.min.js',encoding='utf-8').read().replace('</script','<\\/script')
s=s.replace('/*__CSS__*/',css,1).replace('<script>/*__ALPINE__*/</script>','<script>'+al+'</script>',1)
open('index.html','w',encoding='utf-8').write(s)
