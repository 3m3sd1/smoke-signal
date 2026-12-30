import sys,bpy
sys.path.insert(0,'C:/Source/smoke-signal/art/hush/pose-trial/moves'); sys.dont_write_bytecode=True
import collar_clearance; collar_clearance.install(bpy.context.scene)
t=bpy.context.scene.objects['Tunic']; print('TUNIC order',[m.name for m in t.modifiers])
exec(open('C:/Source/smoke-signal/art/hush/pose-trial/moves/work/collar_depth.py',encoding='utf8').read())
