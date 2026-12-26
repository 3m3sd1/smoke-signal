"""Hush 22 live sleeves v2. Read both animated arm chains in tunic space."""
import bpy
from pathlib import Path
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
import sleeves

BONES=('Shoulder','Elbow','Hand')
NAME='Sleeves | Joint bend'


def skeleton(g,side):
    # Transform standard pose-bone heads from world into this garment's
    # frame. No constraint, proxy mesh or action is added to the armature.
    g.block('03b   Joint pivots in garment space',7000)
    info=g.node('GeometryNodeObjectInfo')
    g.link(g.node('GeometryNodeSelfObject').outputs[0],info.inputs['Object'])
    inv=g.node('FunctionNodeInvertMatrix')
    g.link(info.outputs['Transform'],inv.inputs[0])
    inputs=g.node('NodeGroupInput')
    for bone in BONES:
        choose=g.node('GeometryNodeSwitch')
        choose.input_type='VECTOR'
        g.link(g.math('GREATER_THAN',side,0),choose.inputs['Switch'])
        for suffix,slot in [('L','True'),('R','False')]:
            title=bone+'.'+suffix
            g.tree.interface.new_socket(name=title,in_out='INPUT',socket_type='NodeSocketVector')
            g.link(inputs.outputs[title],choose.inputs[slot])
        p=g.node('FunctionNodeTransformPoint')
        g.link(choose.outputs[0],p.inputs['Vector'])
        g.link(inv.outputs[0],p.inputs['Transform'])
        yield p.outputs[0]


def profile(g,side,t,A,B,X,Y,Z,D,length,center,tangent):
    add=lambda a,b:g.vec('ADD',a,b)
    sub=lambda a,b:g.vec('SUBTRACT',a,b)
    mul=lambda v,x:g.vec('SCALE',v,x)
    unit=lambda v:g.vec('NORMALIZE',v)
    dot=lambda a,b:g.vec('DOT_PRODUCT',a,b)
    prod=lambda a,b:g.math('MULTIPLY',a,b)
    def mix(a,b,f): return add(a,mul(sub(b,a),f))
    shoulder,elbow,wrist=skeleton(g,side)
    upper=unit(sub(elbow,shoulder))
    lower=unit(sub(wrist,elbow))
    g.block('03c   Shoulder seam, elbow padding and forearm',8050)
    minimum=lambda a,b:g.math('MINIMUM',a,b)
    maximum=lambda a,b:g.math('MAXIMUM',a,b)
    bend=g.ramp(dot(upper,lower),.86,.08)
    stretch=g.ramp(length,.68,1.48)
    # Pad the elbow backwards along the forearm as the shoulder stretches
    # away from the fixed socket. The downstream span follows the real arm.
    axis=unit(sub(B,elbow))
    padding=g.math('ADD',.085,prod(.265,prod(bend,stretch)))
    corner=sub(elbow,mul(axis,padding))
    collar=prod(g.ramp(dot(sub(corner,A),Z),.0,.34),g.ramp(dot(Y,D),-.5,-1.))
    corner=sub(corner,mul(Z,prod(collar,.11)))
    opening=add(A,add(mul(X,g.math('ADD',.163,prod(.066,stretch))),
                      mul(sub(D,mul(X,dot(D,X))),.171)))
    toward=unit(sub(corner,opening))
    room=g.ramp(dot(toward,upper),.77,.14)
    # Follow the bone through the accessible upper span. Where the animated
    # shoulder is above the armhole, accommodate the gap at the attachment.
    approach=unit(mix(upper,toward,g.math('ADD',.27,prod(.6,room))))
    span=minimum(.49,prod(.50,g.vec('LENGTH',sub(corner,opening))))
    lead=sub(corner,mul(approach,span))
    lead=add(lead,mul(X,prod(.15,stretch)))
    # A displaced root can sit above the cloth. Keep the inside of the
    # shoulder away from the chest without moving the elbow.
    shoulderRun=mix(opening,corner,.46)
    shoulderRun=add(shoulderRun,mul(X,g.math('ADD',.112,prod(stretch,.074))))
    lead=mix(lead,shoulderRun,g.math('ADD',.16,prod(.84,room)))
    lead=sub(lead,mul(Z,prod(collar,.13)))
    forearm=mix(elbow,B,.20)
    incoming=unit(sub(corner,lead))
    outbound=unit(sub(forearm,corner))
    turn=unit(add(incoming,outbound))
    def row(first,second,third,fourth):
        a=mix(first,second,g.ramp(t,.2,.38))
        b=mix(third,fourth,g.ramp(t,.64,.80))
        return mix(a,b,g.ramp(t,.42,.60))
    # Shoulder shaping is secondary. Limit its reach at the anatomical
    # bend to at most one sleeve radius and keep a forearm reference on
    # the next loop. In accessible flexion the two anchors are locked.
    base=add(opening,mul(X,prod(.10,stretch)))
    fit=g.ramp(dot(toward,upper),.04,.72)
    lock=prod(prod(fit,bend),g.ramp(length,.50,.84))
    def limit(origin,target,radius):
        d=sub(target,origin)
        w=minimum(1,g.math('DIVIDE',radius,maximum(.0001,g.vec('LENGTH',d))))
        return add(origin,mul(d,w))
    soft=g.math('SUBTRACT',1,lock)
    opening=limit(base,center,g.math('ADD',.025,prod(.22,soft)))
    corner1=limit(corner,center,prod(.245,soft))
    forearm1=limit(forearm,center,prod(.19,soft))
    lead1=limit(lead,center,g.math('ADD',.16,prod(.40,soft)))
    high=prod(g.ramp(dot(D,Y),-.56,-1.),maximum(0,g.math('ADD',dot(sub(lead1,A),Z),.075)))
    lead1=sub(lead1,mul(Z,minimum(high,.18)))
    proposed=row(opening,lead1,corner1,forearm1)
    rootward=unit(sub(lead,A))
    start=unit(mix(X,rootward,.46))
    direction=row(unit(mix(tangent,start,prod(.83,lock))),unit(mix(tangent,rootward,prod(.86,lock))),
                  unit(mix(tangent,turn,lock)),unit(mix(tangent,lower,lock)))
    width=g.math('SUBTRACT',1,prod(.085,lock))
    return proposed,direction,width


def apply(coat):
    assert NAME not in coat.modifiers
    mod=sleeves.apply(coat,profile=profile)
    rig=coat.modifiers[0].object
    mod.name=NAME
    mod.node_group.name=NAME
    for socket in mod.node_group.interface.items_tree:
        if socket.name not in rig.pose.bones: continue
        key='["'+socket.identifier+'"]'
        for axis,label in enumerate('XYZ'):
            driver=mod.driver_add(key,axis).driver
            driver.type='AVERAGE'
            v=driver.variables.new()
            v.type='TRANSFORMS'
            target=v.targets[0]
            target.id=rig
            target.bone_target=socket.name
            target.transform_type='LOC_'+label
            target.transform_space='WORLD_SPACE'
    coat.update_tag()
    bpy.context.view_layer.update()
    return mod


if __name__=='__main__':
    sleeves.build(*sys.argv[sys.argv.index('--')+1:],install=apply)
