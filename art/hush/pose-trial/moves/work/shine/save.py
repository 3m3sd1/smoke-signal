import sys,bpy
M='C:/Source/smoke-signal/art/hush/pose-trial/moves'; sys.path.insert(0,M); sys.dont_write_bytecode=True
import mask_shine; mask_shine.install(bpy.context.scene,*mask_shine.SOFT)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=f'{M}/work/shine/{sys.argv[-1]}.blend',compress=True); print('SAVED',sys.argv[-1])
