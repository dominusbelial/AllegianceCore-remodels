"""Matched orthographic renders. Run inside Blender, with the output folder after --."""
import bpy, sys
from pathlib import Path
from mathutils import Vector, Matrix
sys.path.insert(0,str(Path('work').resolve()))
sys.dont_write_bytecode = True
from build import families, models
folder = Path(sys.argv[sys.argv.index('--')+1]).resolve()
folder.mkdir(exist_ok=True)
views = {'iso':(1,-1.2,0.77),'iso_rear':(-1,1.2,0.77),'top':(0,0,1),'right':(1,0,0)}
def light(s,pos,power,color):
    lamp = bpy.data.lights.new('Studio','SUN')
    lamp.energy=power
    lamp.angle=0.35
    lamp.color=color
    o=bpy.data.objects.new('Studio',lamp)
    s.collection.objects.link(o)
    o.rotation_euler=Vector(pos).to_track_quat('Z','Y').to_euler()

def render(name,source,frames):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    bpy.ops.import_scene.gltf(filepath=str(Path(source,f'{name}.glb').resolve()))
    pts=[]
    for o in list(s.objects):
        if 'lod' in o.name.lower(): o.hide_render=True
        elif o.type=='MESH':
            if source=='ref':
                # CW native winding. Reverse in the in-memory preview scene only.
                o.data.flip_normals()
                for f in o.data.polygons: f.use_smooth=False
                o.data.normals_split_custom_set([(0,0,0)]*len(o.data.loops))
                o.data.update()
            pts.extend(o.matrix_world@v.co for v in o.data.vertices)
    s.render.engine='CYCLES'
    s.cycles.samples=20
    s.cycles.max_bounces=2
    s.cycles.use_denoising=False
    s.render.film_transparent=True
    s.render.resolution_percentage=100
    s.render.resolution_x=1040
    s.render.resolution_y=760
    s.view_settings.view_transform='AgX'
    s.view_settings.look='AgX - Medium High Contrast'
    s.world=bpy.data.worlds.new('Softbox')
    s.world.color=(0.72,0.735,0.78)
    cam=bpy.data.cameras.new('Camera')
    cam.type='ORTHO'
    s.camera=bpy.data.objects.new('Camera',cam)
    s.collection.objects.link(s.camera)
    for view,axis in views.items():
        if view!='iso' and name not in families: continue
        if source=='ref' and view!='top': continue
        for o in list(s.objects):
            if o.type=='LIGHT': bpy.data.objects.remove(o,do_unlink=True)
        d=Vector(axis).normalized()
        up=Vector((0,0,1)) if view!='top' else Vector((0,-1,0))
        u=up.cross(d).normalized()
        v=d.cross(u)
        R=Matrix((u,v,d))
        light(s,d*1.1+v*0.97-u*0.61,3.1,(1,0.952,0.865))
        light(s,d+u*0.61-v*1.4,1.67,(0.67,0.805,1))
        light(s,-d*0.93+u*0.9+v,4.1,(0.8,0.885,1))
        if view not in frames:
            axes=list(zip(*(R@p for p in pts)))
            w,h,_=[max(a)-min(a) for a in axes]
            target=Vector([(min(a)+max(a))/2 for a in axes])
            frames[view]=(R.transposed()@target, max(w,h*1040/760)*1.097)
        center,cam.ortho_scale=frames[view]
        s.camera.location=center+35*d
        s.camera.rotation_euler=R.transposed().to_euler()
        s.render.filepath=str(folder/f'{source}_{name}_{view}.png')
        bpy.ops.render.render(write_still=True)

for name in sys.argv[sys.argv.index('--')+2:] or models:
    frames={}
    if name in ['mis01','mis05']: render(name,'ref',frames)
    render(name,'work',frames)

# Background Blender can stall on PulseAudio teardown in the sandbox.
# Each render above is synchronous and the PNG is already closed.
if bpy.app.background:
    import os
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(0)
