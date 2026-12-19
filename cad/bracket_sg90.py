# SG90 / MG90S / FS90R cradle - same layout as N20_bracket (hangs under the PCB,
# shaft along +X through the front plate).  Board top Z=0, board bottom ZT.
import Part, FreeCAD as App
V=App.Vector
OUT='/home/abdelhak/Desktop/00_khedma/servo_bracket_design/cad/'
def box(x0,x1,y0,y1,z0,z1): return Part.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def cylx(r,x0,x1,y,z): return Part.makeCylinder(r,x1-x0,V(x0,y,z),V(1,0,0))
def cylz(r,z0,z1,x,y): return Part.makeCylinder(r,z1-z0,V(x,y,z0),V(0,0,1))

# ---- servo (measure yours; SG90 clones vary +-0.3) ----
BL,BW=22.8,12.2      # body length (Y) x width (Z)
TAB_PITCH=27.5       # servo tab hole spacing
TAB_DROP=16.5        # tab underside -> body bottom (body depth behind tabs)
SHAFT_OFF=5.9        # shaft centre -> body end
# ---- bracket ----
c=0.25               # clearance per side
ZT=-1.6              # board bottom (1.6 mm PCB)
XF=7.35              # front face of plate (same as N20 bracket)
TP=3.0               # front plate thickness
TW=2.0               # side wall / floor / top bar thickness
TE=3.0               # ear thickness
M3=3.3               # M3 clearance hole
M3_PITCH=36.0        # board hole spacing (Y)
EAR_W=9.0            # ear width in Y (hole centred)
PILOT=1.8            # pilot for the servo's own M2 self-tappers
BOSS_D,BOSS_L=5.5,4.0

XP=XF-TP
WY=BL/2+c                     # window half length
WZ1=ZT-TW; WZ0=WZ1-(BW+2*c)   # window top/bottom
ZB=WZ0-TW                     # bracket bottom
AXZ=(WZ0+WZ1)/2               # servo shaft height
XB=XF-TAB_DROP+2.5            # back end of walls (body bottom stays free for cable)
YO=M3_PITCH/2+EAR_W/2         # outer edge of ears/plate
WALL_Y=WY+TW

plate=box(XP,XF,-YO,YO,ZB,ZT)
plate=plate.cut(box(XP-1,XF+1,-WY,WY,WZ0,WZ1))
parts=[plate]
parts.append(box(XB,XP,-WALL_Y,WALL_Y,ZB,WZ0))                 # floor
for s in (1,-1):
    y0,y1=(WY,WALL_Y) if s>0 else (-WALL_Y,-WY)
    x0=XB if s>0 else XB+4.0                                  # -Y wall shorter: cable exit
    parts.append(box(x0,XP,y0,y1,ZB,ZT))                      # side wall
    ear=box(XB,XP,min(s*WALL_Y,s*YO),max(s*WALL_Y,s*YO),ZT-TE,ZT)
    parts.append(ear)
    parts.append(cylx(BOSS_D/2,XP-BOSS_L,XP,s*TAB_PITCH/2,AXZ))  # screw boss
b=parts[0]
for p in parts[1:]: b=b.fuse(p)
for s in (1,-1):
    b=b.cut(cylz(M3/2,ZB-1,1,(XB+XP)/2,s*M3_PITCH/2))           # M3 board holes
    b=b.cut(cylx(PILOT/2,XP-BOSS_L-1,XF+1,s*TAB_PITCH/2,AXZ))  # servo tab pilots
b=b.cut(box(XB-1,XF+1,-WY,WY,WZ0,WZ1))                       # keep servo path clear
b=b.removeSplitter()
print('BB',b.BoundBox); print('valid',b.isValid(),'solids',len(b.Solids),'vol %.0f'%b.Volume)
print('shaft axis Z=%.2f (%.2f below board bottom), shaft Y=%.2f (towards +Y end)'%(AXZ,ZT-AXZ,BL/2-SHAFT_OFF))
print('M3 holes at X=%.2f Y=+-%.1f'%((XB+XP)/2,M3_PITCH/2))
b.exportStep(OUT+'SG90_bracket.step')
import Mesh
m=Mesh.Mesh(b.tessellate(0.01)); m.write(OUT+'SG90_bracket.stl')
# KiCad wrl (same as N20 workflow, 1/2.54 scale)
v,f=b.tessellate(0.02); k=1/2.54
pts=",\n".join("%.5f %.5f %.5f"%(p.x*k,p.y*k,p.z*k) for p in v)
idx=",\n".join("%d,%d,%d,-1"%t for t in f)
open(OUT+'SG90_bracket.wrl','w').write("""#VRML V2.0 utf8
Shape {
 appearance Appearance { material Material { diffuseColor 0.12 0.12 0.13 specularColor 0.5 0.5 0.5 shininess 0.4 ambientIntensity 0.3 } }
 geometry IndexedFaceSet { solid FALSE creaseAngle 0.5
  coord Coordinate { point [
%s ] }
  coordIndex [
%s ] }
}
"""%(pts,idx))
# servo dummy for fit check
sv=box(XF-TAB_DROP,XF+4.5,-BL/2,BL/2,AXZ-BW/2,AXZ+BW/2)
tab=box(XF,XF+2.5,-32.2/2,32.2/2,AXZ-BW/2,AXZ+BW/2)
print('servo body vs bracket interference vol: %.4f'%sv.common(b).Volume)
print('tabs vs bracket interference vol: %.4f'%tab.common(b).Volume)
sv.fuse(tab).exportStep(OUT+'SG90_dummy.step')
