# Web parts for the U-strap animation: board cut at the U's max edge, nuts under the 2.5 mm ears.
# Merges u_parts.json (from bracket_sg90_U.py) into sg90_assembly_page/parts.json and parts.js.
import Part, FreeCAD as App, math, json
V=App.Vector; R='/home/abdelhak/Desktop/00_khedma/servo_bracket_design/'
W=json.load(open(R+'cad/u_parts.json'))
def addw(name,shape):
    v,f=shape.tessellate(0.03); W[name]={'v':[round(c,2) for p in v for c in (p.x,p.y,p.z)],'f':[i for t in f for i in t]}
b=Part.makeBox(36.6,60,1.6,V(-26,-30,-1.6))
for s in (1,-1): b=b.cut(Part.makeCylinder(1.6,3,V(0,s*18,-2)))
addw('u_board',b)
for i,s in enumerate((1,-1)):
    y=s*18; zb=-1.6-2.5-2.4
    hexw=Part.makePolygon([V(3.175*math.cos(math.radians(a)),y+3.175*math.sin(math.radians(a)),zb) for a in range(0,361,60)])
    addw('u_nut_%d'%i,Part.Face(hexw).extrude(V(0,0,2.4)).cut(Part.makeCylinder(1.5,3,V(0,y,zb-0.5))))
P=R+'sg90_assembly_page/'
d=json.load(open(P+'parts.json')); d.update(W)
s=json.dumps(d,separators=(',',':'))
open(P+'parts.json','w').write(s)
open(P+'parts.js','w').write('// Same data as parts.json, as a script, so the pages also work when opened straight from disk (file://)\nwindow.PARTS = '+s+';\n')
print('keys',sorted(d))
