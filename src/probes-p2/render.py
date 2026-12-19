"""Run with Blender in background mode from the batch root."""
import bpy, math, sys
from mathutils import Vector, Matrix
from pathlib import Path

def camera_basis(direction):
    z = Vector(direction).normalized()
    up = Vector((0,-1,0)) if z.z == 1 else Vector((0,0,1))
    x = up.cross(z).normalized()
    y = z.cross(x)
    return Matrix((x,y,z)).transposed()

# Camera-relative lighting keeps front and rear exposure comparable.
def sun(scene, name, direction, energy, tint, angle):
    lamp = bpy.data.lights.new(name, 'SUN')
    lamp.energy = energy
    lamp.angle = math.radians(angle)
    lamp.color = tint
    obj = bpy.data.objects.new(name, lamp)
    scene.collection.objects.link(obj)
    obj.rotation_euler = Vector(direction).to_track_quat('Z','Y').to_euler()

def render(model):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(Path('work',model+'.glb').resolve()))
    scene = bpy.context.scene
    pts = [obj.matrix_world @ v.co for obj in scene.objects if obj.type=='MESH' for v in obj.data.vertices]
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 8
    scene.cycles.max_bounces = 2
    scene.cycles.use_denoising = True
    scene.render.resolution_x = scene.render.resolution_y = 920
    scene.render.resolution_percentage = 100
    scene.render.film_transparent = True
    scene.view_settings.view_transform = 'AgX'
    scene.view_settings.look = 'AgX - Medium High Contrast'
    scene.world = bpy.data.worlds.new('Studio')
    scene.world.color = (.86,.92,1.0)
    data = bpy.data.cameras.new('Inspection')
    data.type = 'ORTHO'
    camera = bpy.data.objects.new('Inspection',data)
    scene.collection.objects.link(camera)
    scene.camera = camera
    for name, direction in [('iso',(1,-1.25,.75)),('iso_rear',(-1,1.25,.75)),('top',(0,0,1)),('right',(1,0,0))]:
        mat = camera_basis(direction)
        local = [mat.transposed() @ v for v in pts]
        lo,hi = [Vector([func(v[i] for v in local) for i in range(3)]) for func in (min,max)]
        data.ortho_scale = max((hi-lo)[:2])*1.07
        camera.location = mat @ ((hi+lo)*.5+Vector((0,0,50)))
        camera.rotation_euler = mat.to_euler()
        for obj in list(scene.objects):
            if obj.type=='LIGHT': bpy.data.objects.remove(obj,do_unlink=True)
        sun(scene,'Key',mat @ Vector((-.7,1,.79)),2.75,(1,.938,.85),22)
        sun(scene,'Fill',mat @ Vector((1,.28,.45)),1.24,(.74,.85,1),42)
        sun(scene,'Bounce',mat @ Vector((.22,-1,.32)),1.32,(.84,.915,1),47)
        sun(scene,'Rim',mat @ Vector((.42,.7,-1)),3,(.80,.91,1),16)
        scene.render.filepath = str(Path('work','renders',model+'_'+name+'.png').resolve())
        bpy.ops.render.render(write_still=True)
for model in sys.argv[sys.argv.index('--')+1:]:
    render(model)
