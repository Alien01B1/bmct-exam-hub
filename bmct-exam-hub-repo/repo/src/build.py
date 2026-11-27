import json, os
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
t = open('template.html', encoding='utf-8').read()
d = open('data.json', encoding='utf-8').read()
g = open('diagrams.js', encoding='utf-8').read()
t = t.replace('/*DATA*/', d.replace('</', '<\\/')).replace('/*DIAGRAMS*/', g)
open('../index.html', 'w', encoding='utf-8').write(t)
print(len(t)//1024, 'KB → index.html')
