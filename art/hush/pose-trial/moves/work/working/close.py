import bpy,sys
exec(open('work/working/still.py').read().split('for f in map')[0])
a=sys.argv[sys.argv.index('--')+1:]; r.resolution_percentage=180; r.use_border=True; r.use_crop_to_border=True
r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=map(float,a[1:5])
for f in map(int,a[5:]):
    s.frame_set(f); r.filepath=str(Path(a[0]).resolve())+f'-{f:03d}.png'; bpy.ops.render.render(write_still=True)
