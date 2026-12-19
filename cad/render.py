import Part, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np
D='/home/abdelhak/Desktop/00_khedma/servo_bracket_design/cad/'
br=Part.read(D+'SG90_bracket.step'); sv=Part.read(D+'SG90_dummy.step')
fig=plt.figure(figsize=(16,6))
for i,(el,az,show) in enumerate([(22,35,True),(22,35,False),(30,-140,False)]):
    ax=fig.add_subplot(1,3,i+1,projection='3d')
    for shp,col,al in ([(br,'#3a7bd5',1.0)]+([(sv,'#e05a2a',0.35)] if show else [])):
        v,f=shp.tessellate(0.05); v=np.array([[p.x,p.y,p.z] for p in v])
        tri=v[np.array(f)]; n=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
        L=np.array([0.5,0.3,0.8]); L/=np.linalg.norm(L); k=0.45+0.55*np.abs(n@L)
        import matplotlib.colors as mc; base=np.array(mc.to_rgb(col))
        fc=np.c_[np.clip(base*k[:,None],0,1),np.full(len(k),al)]
        pc=Poly3DCollection(tri,facecolors=fc,edgecolor='none'); ax.add_collection3d(pc)
    ax.set_xlim(-12,14);ax.set_ylim(-24,24);ax.set_zlim(-20,2); ax.set_box_aspect((26,48,22))
    ax.view_init(el,az); ax.set_xlabel('X (shaft)');ax.set_ylabel('Y');ax.set_zlabel('Z (board bottom -1.6)')
    ax.set_title(['front, with SG90 dummy','front, bracket only','back (cable side short wall)'][i])
plt.tight_layout(); plt.savefig(D+'SG90_bracket_preview.png',dpi=110)
print('ok')
