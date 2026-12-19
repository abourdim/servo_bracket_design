import Mesh, json, glob, os
out={}
for f in sorted(glob.glob('/home/abdelhak/Desktop/00_khedma/servo_bracket_design/cad/web/*.stl')):
    m=Mesh.Mesh(f); v,fa=m.Topology
    out[os.path.basename(f)[:-4]]={'v':[round(c,2) for p in v for c in (p.x,p.y,p.z)],'f':[i for t in fa for i in t]}
open('/home/abdelhak/Desktop/00_khedma/servo_bracket_design/cad/web/parts.json','w').write(json.dumps(out,separators=(',',':')))
print({k:len(x['f'])//3 for k,x in out.items()})
