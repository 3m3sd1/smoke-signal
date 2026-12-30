import bpy,sys
from pathlib import Path
s=bpy.context.scene; r=s.render; out,*F=sys.argv[sys.argv.index('--')+1:]
p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices()
for d in p.devices: d.use=d.type=='OPTIX'
r.engine='CYCLES'; s.cycles.device='GPU'; s.cycles.samples=24; s.cycles.use_denoising=False; r.use_freestyle=False; r.film_transparent=True
r.use_simplify=True; r.simplify_subdivision_render=0; r.resolution_x,r.resolution_y,r.resolution_percentage=784,896,100
r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.use_sequencer=False
for f in map(int,F):
    s.frame_set(f); r.filepath=str(Path(out).resolve())+f'-{f:03d}.png'; bpy.ops.render.render(write_still=True)
