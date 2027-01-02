# bir modele istenen açılardan yakından bakar: denet.py ad "x,y,z>bx,by,bz" ...  (kamera > hedef, Blender ekseni)
import sys, os, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1])); CIK = os.environ.get('CIK', '.'); A=sys.argv[1:]; sys.argv=['x']
from gercek import *
def aim(o, at): o.rotation_euler = (V(at) - o.location).to_track_quat("-Z", "Y").to_euler()
ad=A[0]; temiz(); C=kur(ad); s=motor(620,520,24); s.render.use_persistent_data=True; w=bpy.data.worlds.new("w"); s.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.58,.68,.82,1); w.node_tree.nodes["Background"].inputs[1].default_value=.8
e=yerlestir(C); L=bpy.data.lights.new("s","SUN"); L.energy=3.2; L.color=(1,.92,.8); L.angle=.05; o=bpy.data.objects.new("s",L); o.rotation_euler=(.75,-.4,-.4); s.collection.objects.link(o); fl=bpy.data.objects.new("z",bpy.data.meshes.new("z")); fl.data.from_pydata([(-99,-99,-.002),(99,-99,-.002),(99,99,-.002),(-99,99,-.002)],[],[(0,1,2,3)]); fl.data.materials.append(special("duvarboya","#b0a89c")); s.collection.objects.link(fl)
k=bpy.data.cameras.new("c"); k.lens=42; k.clip_start=.01; k.clip_end=900; ca=bpy.data.objects.new("c",k); s.collection.objects.link(ca); s.camera=ca; im=[]
bpy.context.view_layer.update(); lo,hi=V((1e9,)*3),V((-1e9,)*3)
for q in C.objects:
    for c in q.bound_box: p=q.matrix_world@V(c); lo=V(map(min,lo,p)); hi=V(map(max,hi,p))
fl.location.z=lo.z if lo.z>-1.5 and (hi-lo).length<60 else -50; c=(lo+hi)/2; d=(hi-lo).length
if ad in DENIZ: s.collection.objects.link(deniz(ad))
print("DEN",ad,[round(x,2) for x in hi-lo])
for i,a in enumerate(A[1:]):
    if ">" in a: p,h=[tuple(map(float,q.split(","))) for q in a.split(">")]
    else: v=V(tuple(map(float,a.split(",")))).normalized(); p=c+v*d*1.25; h=c
    ca.location=p; aim(ca,h); s.render.filepath=f"{CIK}/{ad}_{i}.png"; bpy.ops.render.render(write_still=True)
0 and print("DEN",ad,[round(x,2) for x in hi-lo])
