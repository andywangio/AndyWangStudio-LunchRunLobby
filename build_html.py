from pathlib import Path
import base64, mimetypes, re
out=Path(__file__).resolve().parent
base=out/'dist'

html=(base/'index.html').read_text()
img=lambda m: 'src="data:'+mimetypes.guess_type(m[1])[0]+';base64,'+base64.b64encode((base/m[1]).read_bytes()).decode()+'"'
html=re.sub(r'src="([^"]+\.(?:png|gif|webp))"',img,html)
html=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+ (base/m[1]).read_text()+'</style>',html)
# All modules in this checkout use static imports and named exports.
# Wrap each module in its own lexical scope and preserve dependency order.
names={};units=[]
def module(p):
 if p in names:return names[p]
 text=p.read_text(); exports={}
 def take(m):
  pattern=m[1].strip()
  dep=module((p.parent/m[2]).resolve())
  props=pattern[5:] if pattern.startswith('* as ') else pattern
  return 'const '+props+'='+dep+';'
 text=re.sub(r'(?m)^import\s+(\* as \w+|\{[^}]*\})\s*from\s*[\'"]([^\'"]+)[\'"]\s*;',take,text)
 def decl(m):
  exports[m[2]]=m[2];return m[1]+' '+m[2]
 text=re.sub(r'\bexport\s+(class|function|const|let)\s+(\w+)',decl,text)
 def group(m):
  for entry in m[1].split(','):
   key=entry.strip()
   if not key:continue
   pair=re.split(r'\s+as\s+',key)
   exports[pair[-1]]=pair[0]
  return ''
 text=re.sub(r'\bexport\s*\{([^}]+)\};?',group,text)
 name='lunchModule'+str(len(names))
 names[p]=name
 units.append('const '+name+'=(()=>{\n'+text+'\nreturn {'+','.join(key+':'+val for key,val in exports.items())+'};\n})();')
 return name
module(base/'app.js')
js='"use strict";\n'+ '\n'.join(units)

html=html.replace('<script type="module" src="app.js"></script>','')
html=html.replace('</body>','<!-- '+(base/'vendor/THREE-LICENSE.txt').read_text().replace('--','—')+' -->\n<script>'+re.sub(r'</script',r'<\\/script',js,flags=re.I)+'</script>\n</body>')
# Reloading the portable file returns to its own garage.
html=html.replace('class="brand" href="./"','class="brand" href="#"')
def embed_css_url(match):
 path=base/match[1]
 mime=mimetypes.guess_type(path.name)[0]
 return 'url(data:'+mime+';base64,'+base64.b64encode(path.read_bytes()).decode()+')'
html=re.sub(r'url\(([\w./-]+\.(?:png|gif|jpg|webp))\)',embed_css_url,html)
(out/'Lunch-Run-v13.html').write_text(html,encoding='utf-8')

