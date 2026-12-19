import Part, Mesh, FreeCAD as App, math
V=App.Vector; D='/home/abdelhak/Desktop/00_khedma/servo_bracket_design/cad/'; O=D+'web/'
XF,AXZ,HX=7.35,-9.95,-1.15
br=Part.read(D+'SG90_bracket.step'); br.translate(V(-HX,0,0))
sv=Part.read(D+'_lib_Servo_SG90.step')
m=App.Matrix(0,0,1,0, 1,0,0,0, 0,1,0,0, 0,0,0,1); pl=App.Placement(m); pl.Base=V(XF-HX,5.2,AXZ)
sv.Placement=pl.multiply(sv.Placement)
body=[];horn=[];wire=[]
for so in sv.Solids:
    b=so.BoundBox
    (horn if b.XMin>XF-HX+6.5 else wire if b.XLength<2 else body).append(so)
def save(shapes,name,tol=0.03):
    s=Part.makeCompound(shapes) if isinstance(shapes,list) else shapes
    Mesh.Mesh(s.tessellate(tol)).write(O+name+'.stl'); print(name, s.BoundBox)
save(br,'bracket'); save(body,'servo'); save(horn,'horn'); save(wire,'wires')
# M2 self-tappers (servo's own), axis -X, head on tab front
TABF=XF-HX+2.5
for i,s in enumerate((1,-1)):
    y=s*13.75
    sc=Part.makeCylinder(1.8,1.4,V(TABF,y,AXZ),V(1,0,0)).fuse(Part.makeCylinder(1.0,9,V(TABF-9,y,AXZ),V(1,0,0)))
    save(sc,'m2_%d'%i)
# M3 x 8 from the top, nut under the ear
for i,s in enumerate((1,-1)):
    y=s*18
    sc=Part.makeCylinder(2.75,2.0,V(0,y,0)).fuse(Part.makeCylinder(1.5,8,V(0,y,-8)))
    save(sc,'m3_%d'%i)
    hexw=Part.makePolygon([V(0+3.175*math.cos(math.radians(a)),y+3.175*math.sin(math.radians(a)),-4.6-2.4) for a in range(0,361,60)])
    nut=Part.Face(hexw).extrude(V(0,0,2.4)).cut(Part.makeCylinder(1.5,3,V(0,y,-7.5)))
    save(nut,'nut_%d'%i)
board=Part.makeBox(36.8,60,1.6,V(-22,-30,-1.6))
for s in (1,-1): board=board.cut(Part.makeCylinder(1.6,3,V(0,s*18,-2)))
save(board,'board')
