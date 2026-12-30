"""Diagnostic stills only: render.py's recipe with a softer shine. -- ROUTE NAME strength inner outer frame"""
import sys,bpy
M='C:/Source/smoke-signal/art/hush/pose-trial/moves'; sys.path.insert(0,M); sys.dont_write_bytecode=True
route,name,a,b,c,f=sys.argv[sys.argv.index('--')+1:]
import mask_shine; mask_shine.install(bpy.context.scene,float(a),float(b),float(c))
t=open(M+'/render.py',encoding='utf8').read(); k="validate_screen(OUT / 'work' / screen, Path(bpy.data.filepath))\n"; assert k in t
sys.argv=sys.argv[:sys.argv.index('--')+1]+[route,'none',f'work/attention/shine-{name}',f]
exec(compile(t.replace(k,''),M+'/render.py','exec'),{'__name__':'r','__file__':M+'/render.py'})
