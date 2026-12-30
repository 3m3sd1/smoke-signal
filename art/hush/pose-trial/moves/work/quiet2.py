import sys,bpy
sys.path.insert(0,'C:/Source/smoke-signal/art/hush/pose-trial/moves'); sys.dont_write_bytecode=True
import collar_clearance; collar_clearance.install(bpy.context.scene)
bpy.ops.wm.save_as_mainfile(filepath='C:/Source/smoke-signal/art/hush/pose-trial/moves/work/quiet-loop/Quiet-round-2.blend',compress=True)
