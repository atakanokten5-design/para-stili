"""Blender post pass: makes rendered frames livelier (bloom on lights and sparkles, soft fog glow, light colour lift,
tiny lens fringe, vignette). Runs headless with the bpy module (pip install bpy).
usage: python3 canli.py <in_dir> <out_dir> [first-last]   frames named f0000.jpg"""
import sys, os, glob, bpy
src, dst = sys.argv[1], sys.argv[2]; os.makedirs(dst, exist_ok=True)
files = sorted(glob.glob(os.path.join(src, "f*.jpg")))
if len(sys.argv) > 3:
    a, b = map(int, sys.argv[3].split("-")); files = [f for f in files if a <= int(os.path.basename(f)[1:5]) <= b]
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, 100
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 95
sc.view_settings.view_transform = "Standard"
if not sc.camera:
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
t = bpy.data.node_groups.new("canli", "CompositorNodeTree"); sc.compositing_node_group = t
t.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
N, L = t.nodes, t.links
img = N.new("CompositorNodeImage")
def glare(kind, thr, strength, size=None):
    g = N.new("CompositorNodeGlare"); g.inputs["Type"].default_value = kind
    g.inputs["Threshold"].default_value = thr; g.inputs["Strength"].default_value = strength
    if size is not None: g.inputs["Size"].default_value = size
    return g
bloom = glare("Bloom", 0.62, 1.1, 0.75)
fog = glare("Fog Glow", 0.8, 0.45, 0.5)
hs = N.new("CompositorNodeHueSat"); hs.inputs["Saturation"].default_value = 1.22; hs.inputs["Value"].default_value = 1.03
lens = N.new("CompositorNodeLensdist"); lens.inputs["Dispersion"].default_value = 0.02; lens.inputs["Distortion"].default_value = 0.0
out = N.new("NodeGroupOutput")
L.new(img.outputs["Image"], bloom.inputs["Image"]); L.new(bloom.outputs["Image"], fog.inputs["Image"])
L.new(fog.outputs["Image"], hs.inputs["Image"]); L.new(hs.outputs["Image"], lens.inputs["Image"]); L.new(lens.outputs["Image"], out.inputs[0])
for f in files:
    im = bpy.data.images.load(f, check_existing=False); img.image = im
    sc.render.filepath = os.path.join(dst, os.path.basename(f))
    bpy.ops.render.render(write_still=True)
    bpy.data.images.remove(im)
print("done", len(files))
