# SG90 / MG90S / FS90R U-strap - like the N20 metal U bracket: a printed band wraps under
# the servo body and clamps it against the board bottom with 2x M3 (36 mm, same as the cradle).
# Frame = KiCad footprint frame: origin midway between the M3 holes, Z=0 board top, shaft toward +X.
import Part, Mesh, FreeCAD as App
V=App.Vector
D='/home/abdelhak/Desktop/00_khedma/servo_bracket_design/cad/'
LIB='/home/abdelhak/Desktop/00_khedma/servo_bracket_design/kicad/SERVO_kicad_lib/lib/SERVO.3dshapes/'
def box(x0,x1,y0,y1,z0,z1): return Part.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))

# ---- servo (measure yours) ----
BL,BW=22.8,12.2       # body length (Y) x width (Z, clamped), largest case (MG90S)
BW_MIN=11.8           # narrowest body to grip (SG90)
# ---- strap ----
ZT=-1.6               # board bottom
SW=8.0                # strap width (X)
T=2.5                 # strap thickness
CY=0.2                # side clearance per side (Y)
PRE=0.4               # clamp on the narrowest body: inner height = BW_MIN - PRE; must exceed the
                      # print tolerance (JLC3DP MJF +-0.3). The ears stay slightly off the board.
M3,M3_PITCH,EAR_OUT=3.3,36.0,22.0
XTAB_GAP=0.3          # gap between strap front face and the servo tabs

IY=BL/2+CY            # inner half width
INNER=BW_MIN-PRE
IZ=ZT-INNER           # inner bottom
x0,x1=-SW/2,SW/2
parts=[box(x0,x1,-IY-T,IY+T,IZ-T,IZ)]                       # bottom
for s in (1,-1):
    a,b=sorted((s*IY,s*(IY+T)))
    parts.append(box(x0,x1,a,b,IZ-T,ZT))                     # legs
    a,b=sorted((s*IY,s*EAR_OUT))
    parts.append(box(x0,x1,a,b,ZT-T,ZT))                     # ears
u=parts[0]
for p in parts[1:]: u=u.fuse(p)
u=u.cut(box(x0-1,x1+1,-IY,IY,IZ,ZT+1))                       # keep the servo channel open
for s in (1,-1): u=u.cut(Part.makeCylinder(M3/2,10,V(0,s*M3_PITCH/2,ZT-5)))
u=u.removeSplitter()
print('U BB',u.BoundBox,'valid',u.isValid(),'vol %.0f mm3'%u.Volume)

for body in (BW_MIN,BW):
    for tol in (-0.3,0,0.3):
        gap=body-(INNER+tol); stack=-ZT+gap+T+2.4
        print('FIT body %.1f tol %+.1f: ear gap %.2f mm %s, M3 stack %.2f mm'%(body,tol,gap,'grips' if gap>0 else 'LOOSE',stack))

# servo from the library model (origin shaft / tab underside, body along X, shaft +Z)
sv=Part.read(D+'_lib_Servo_SG90.step')
XTAB=x1+XTAB_GAP; ZC=ZT-BW/2
m=App.Matrix(0,0,1,0, 1,0,0,0, 0,1,0,0, 0,0,0,1); pl=App.Placement(m); pl.Base=V(XTAB,5.2,ZC)
sv.Placement=pl.multiply(sv.Placement)
print('servo BB',sv.BoundBox)
fitted=u.copy(); fitted.translate(V(0,0,sv.BoundBox.ZMin-IZ))   # strap pulled up against the servo
print('servo/strap interference %.3f mm3 as fitted'%sv.common(fitted).Volume)
print('shaft axis Z=%.2f (%.2f below board bottom), Y=5.2; tabs at X=%.2f'%(ZC,ZT-ZC,XTAB))
horn_x=max(s.BoundBox.XMax for s in sv.Solids)
print('horn front X=%.2f ; horn/body starts X=%.2f'%(horn_x, min(s.BoundBox.XMin for s in sv.Solids if s.BoundBox.XMin>XTAB+5)))

u.exportStep(D+'SG90_Ubracket.step'); Mesh.Mesh(u.tessellate(0.01)).write(D+'SG90_Ubracket.stl')
fitted.exportStep(LIB+'Servo_SG90_UBracket_M3.step'); sv.exportStep(LIB+'Servo_SG90_in_UBracket_M3.step')
def wrl(items,fn):
    k=1/2.54; out=['#VRML V2.0 utf8']
    for shp,col in items:
        v,f=shp.tessellate(0.02)
        out.append("Shape {\n appearance Appearance { material Material { diffuseColor %s specularColor 0.4 0.4 0.4 shininess 0.4 ambientIntensity 0.3 } }\n geometry IndexedFaceSet { solid FALSE creaseAngle 0.5\n  coord Coordinate { point [\n%s ] }\n  coordIndex [\n%s ] }\n}"%(col,",\n".join("%.5f %.5f %.5f"%(p.x*k,p.y*k,p.z*k) for p in v),",\n".join("%d,%d,%d,-1"%t for t in f)))
    open(fn,'w').write("\n".join(out)+"\n")
wrl([(fitted,'0.12 0.12 0.13')],LIB+'Servo_SG90_UBracket_M3.wrl')
wrl([(u,'0.12 0.12 0.13')],D+'SG90_Ubracket.wrl')
wrl([(so,'0.92 0.92 0.92' if so.BoundBox.XMin>XTAB+6 else ('0.45 0.25 0.12' if so.BoundBox.XLength<2 else '0.16 0.36 0.72')) for so in sv.Solids],LIB+'Servo_SG90_in_UBracket_M3.wrl')
# web parts (same names as the cradle viewer, prefixed u_)
import json,os
W={}
def addw(name,shape):
    v,f=shape.tessellate(0.03); W[name]={'v':[round(c,2) for p in v for c in (p.x,p.y,p.z)],'f':[i for t in f for i in t]}
addw('u_bracket',u)
addw('u_servo',Part.makeCompound([s for s in sv.Solids if not(s.BoundBox.XMin>XTAB+6) and s.BoundBox.XLength>=2]))
addw('u_horn',Part.makeCompound([s for s in sv.Solids if s.BoundBox.XMin>XTAB+6]))
addw('u_wires',Part.makeCompound([s for s in sv.Solids if s.BoundBox.XLength<2]))
json.dump(W,open(D+'u_parts.json','w'),separators=(',',':'))
print('u_parts',{k:len(x['f'])//3 for k,x in W.items()})
