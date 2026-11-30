import base64, json, sys, os
d=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(d,'src.html')).read()
b=lambda f:'data:image/png;base64,'+base64.b64encode(open(os.path.join(d,f),'rb').read()).decode()
m=json.load(open(os.path.join(d,'iconmap.json')))
s=s.replace('__ICONS__',b('icons16.png')).replace('__TILES__',b('tiles16.png')).replace('__ICONMAP__',json.dumps(m,separators=(',',':')))
open(os.path.join(d,'index.html'),'w').write(s)
print(len(s))
