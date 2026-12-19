# Export KiCad 3D models: origin = midpoint of the two M3 holes, Z=0 board top, shaft toward +X
import Part, FreeCAD as App
V=App.Vector; D='/home/abdelhak/Desktop/00_khedma/servo_bracket_design/cad/'
LIB='/home/abdelhak/Desktop/00_khedma/servo_bracket_design/kicad/SERVO_kicad_lib/lib/SERVO.3dshapes/'
XF,AXZ,HX=7.35,-9.95,-1.15          # plate front, shaft height, M3 hole X (from bracket_sg90.py)
br=Part.read(D+'SG90_bracket.step'); br.translate(V(-HX,0,0))
sv=Part.read(D+'_lib_Servo_SG90.step')
m=App.Matrix(0,0,1,0, 1,0,0,0, 0,1,0,0, 0,0,0,1)   # local X->Y, Y->Z, Z(shaft)->X
pl=App.Placement(m); pl.Base=V(XF-HX,5.2,AXZ)
sv.Placement=pl.multiply(sv.Placement)
print('bracket BB',br.BoundBox); print('servo BB',sv.BoundBox)
print('interference servo/bracket: %.4f mm3'%sv.common(br).Volume)
br.exportStep(LIB+'Servo_SG90_Bracket_M3.step'); sv.exportStep(LIB+'Servo_SG90_in_Bracket_M3.step')
def wrl(parts,fn):
    k=1/2.54; out=['#VRML V2.0 utf8']
    for shp,col in parts:
        v,f=shp.tessellate(0.02)
        out.append("Shape {\n appearance Appearance { material Material { diffuseColor %s specularColor 0.4 0.4 0.4 shininess 0.4 ambientIntensity 0.3 } }\n geometry IndexedFaceSet { solid FALSE creaseAngle 0.5\n  coord Coordinate { point [\n%s ] }\n  coordIndex [\n%s ] }\n}"%(col,",\n".join("%.5f %.5f %.5f"%(p.x*k,p.y*k,p.z*k) for p in v),",\n".join("%d,%d,%d,-1"%t for t in f)))
    open(fn,'w').write("\n".join(out)+"\n")
wrl([(br,'0.12 0.12 0.13')],LIB+'Servo_SG90_Bracket_M3.wrl')
parts=[]
for so in sv.Solids:
    b=so.BoundBox
    col='0.92 0.92 0.92' if b.XMin>XF-HX+6.5 else ('0.45 0.25 0.12' if b.XLength<2 else '0.16 0.36 0.72')
    parts.append((so,col))
wrl(parts,LIB+'Servo_SG90_in_Bracket_M3.wrl')
for so in sv.Solids: print(' solid',so.BoundBox)
