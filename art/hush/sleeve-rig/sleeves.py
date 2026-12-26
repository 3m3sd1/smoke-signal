"""Install the Hush 22 live sleeve deformation in a copy of a Blender scene.

Run in Blender 4.3 background with -- <input.blend> <new-output.blend>.
Only the tunic changes. The node tree contains all runtime logic.
"""
import sys
from pathlib import Path
import bpy
import numpy as np

ROOT = Path(__file__).resolve().parent
NAME = 'Sleeves | Live bend'
OLD = ('Sleeve ease','Round shoulder','Shoulder room','Continuous bend','Elbow contour')
M, FIRST = 38, 1259


def attributes(coat):
    """Store sewing coordinates, never evaluated poses, in the base mesh."""
    mesh = coat.data
    xyz = np.array([v.co[:] for v in mesh.vertices])
    assert xyz.shape == (FIRST+12*M,3)
    # Detect both seams, protecting against stale indexing on edited meshes.
    for start in (FIRST,FIRST+6*M):
        seam = set(range(start,start+M))
        pairs = [e.vertices[:] for e in mesh.edges if min(e.vertices)<FIRST and max(e.vertices) in seam]
        assert len(pairs)==M and set(map(max,pairs))==seam
    assert np.max(abs(xyz[FIRST:FIRST+6*M]*[-1,1,1]-xyz[FIRST+6*M:]))<.001
    right = np.argmin(np.linalg.norm(xyz-xyz[708]*[-1,1,1],axis=1))
    assert np.linalg.norm(xyz[right]-xyz[708]*[-1,1,1])<.001
    # The bottom of the armhole follows Torso only. Its two corners and
    # opposite side establish a local frame even under root and chest motion.
    y = xyz[715]-xyz[701]
    y[0] = 0
    y /= np.linalg.norm(y)
    frame = np.array([[1.,0,0],y,np.cross((1.,0,0),y)])
    anchor = (xyz[708]+xyz[right])*.5
    local = (xyz-anchor) @ frame.T
    local[:,0] = np.abs(local[:,0])
    shoulder = {coat.vertex_groups['Shoulder.'+s].index for s in 'LR'}
    region = np.array([int(i>=FIRST or any(g.group in shoulder and g.weight>0 for g in v.groups))
                       for i,v in enumerate(mesh.vertices)])
    sections = np.zeros_like(xyz)
    for side,start in enumerate((FIRST,FIRST+6*M)):
        end = xyz[start+5*M:start+6*M]
        assert np.linalg.norm(end[26]-end[7])>.4
        axis = end[26]-end[7]
        axis /= np.linalg.norm(axis)
        width = end[14]-end[0]
        width /= np.linalg.norm(width)
        radial = end-(end[7]+end[26])*.5
        # Assign the same material point on each ring to the same thread.
        # Taper towards the leather. Leave the two cuff loops untouched.
        for row,(t,s) in enumerate(((.185,1.12),(.39,1.05),(.61,1.02),(.82,1.0))):
            zone = slice(start+row*M,start+(row+1)*M)
            sections[zone,0] = t
            sections[zone,1] = radial@width*s
            sections[zone,2] = radial@axis*s
    def put(name, kind, data):
        a = mesh.attributes.get(name) or mesh.attributes.new(name,kind,'POINT')
        assert a.data_type == kind
        a.data.foreach_set('vector' if kind=='FLOAT_VECTOR' else 'value',
                           np.ascontiguousarray(data,dtype='f').ravel())
    put('Seam | Coordinates','FLOAT_VECTOR',local)
    put('Seam | Section','FLOAT_VECTOR',sections)
    put('Seam | Panel','FLOAT',region*np.sign(xyz[:,0]))
    return int(right)


class Graph:
    """Small expression builder. Place each section in its own labelled frame."""
    def __init__(self):
        self.tree=bpy.data.node_groups.new(NAME,'GeometryNodeTree')
        self.tree.interface.new_socket(name='Geometry',in_out='INPUT',socket_type='NodeSocketGeometry')
        self.tree.interface.new_socket(name='Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
        self.block('01   Fabric coordinates',0)
        self.geo=self.node('NodeGroupInput').outputs[0]
        self.pt=self.node('GeometryNodeInputPosition').outputs[0]

    def block(self,label,x):
        self.frame=self.tree.nodes.new('NodeFrame')
        self.frame.label=label
        self.frame.location=x,0
        self.place=0

    def node(self,kind):
        n=self.tree.nodes.new(kind)
        n.parent=self.frame
        col,row=divmod(self.place,5)
        n.location=(225*col,-325*row)
        self.place+=1
        return n

    def link(self,v,input):
        if isinstance(v,bpy.types.NodeSocket):
            self.tree.links.new(v,input)
        else:
            input.default_value=v

    def attr(self,name,kind='FLOAT_VECTOR'):
        n=self.node('GeometryNodeInputNamedAttribute')
        n.data_type=kind
        n.inputs['Name'].default_value=name
        return n.outputs[0]

    def split(self,v):
        n=self.node('ShaderNodeSeparateXYZ')
        self.link(v,n.inputs[0])
        return tuple(n.outputs)

    def point(self,i):
        n=self.node('GeometryNodeSampleIndex')
        n.data_type='FLOAT_VECTOR'
        n.domain='POINT'
        self.link(self.geo,n.inputs['Geometry'])
        self.link(self.pt,n.inputs['Value'])
        self.link(i,n.inputs['Index'])
        return n.outputs[0]

    def vec(self,op,a,b=None):
        n=self.node('ShaderNodeVectorMath')
        n.operation=op
        self.link(a,n.inputs[0])
        if b is not None:
            self.link(b,n.inputs['Scale' if op=='SCALE' else 1])
        return n.outputs[1 if op in ('DOT_PRODUCT','LENGTH') else 0]

    def math(self,op,*args):
        n=self.node('ShaderNodeMath')
        n.operation=op
        for v,s in zip(args,n.inputs): self.link(v,s)
        return n.outputs[0]

    def ramp(self,value,lo,hi):
        n=self.node('ShaderNodeMapRange')
        n.interpolation_type='SMOOTHSTEP'
        n.clamp=True
        for v,i in zip((value,lo,hi),range(3)): self.link(v,n.inputs[i])
        return n.outputs[0]

    def finish(self,selection,delta):
        n=self.node('GeometryNodeSetPosition')
        self.link(self.geo,n.inputs['Geometry'])
        self.link(selection,n.inputs['Selection'])
        self.link(delta,n.inputs['Offset'])
        self.link(n.outputs[0],self.node('NodeGroupOutput').inputs[0])


def solve(right, profile=None):
    g=Graph()
    add=lambda a,b:g.vec('ADD',a,b)
    sub=lambda a,b:g.vec('SUBTRACT',a,b)
    mul=lambda v,x:g.vec('SCALE',v,x)
    unit=lambda v:g.vec('NORMALIZE',v)
    cross=lambda a,b:g.vec('CROSS_PRODUCT',a,b)
    dot=lambda a,b:g.vec('DOT_PRODUCT',a,b)
    prod=lambda a,b:g.math('MULTIPLY',a,b)
    plus=lambda a,b:g.math('ADD',a,b)
    minus=lambda a,b:g.math('SUBTRACT',a,b)
    maximum=lambda a,b:g.math('MAXIMUM',a,b)
    def mix(a,b,f): return add(a,mul(sub(b,a),f))
    def transport(v,a,b):
        # Shortest rotation of a radial vector between two tangents.
        return sub(v,mul(add(a,b),g.math('DIVIDE',dot(v,b),maximum(.001,plus(1,dot(a,b))))))
    side=g.attr('Seam | Panel','FLOAT')
    t,y,z=g.split(g.attr('Seam | Section'))
    sx,sy,sz=g.split(g.attr('Seam | Coordinates'))
    seam=g.point(708)
    other=g.point(right)
    root=mix(seam,other,.5)
    xaxis=unit(sub(seam,other))
    X=mul(xaxis,side)
    Z=unit(cross(xaxis,sub(g.point(715),g.point(701))))
    Y=cross(Z,xaxis)
    def local(x,y,z): return add(root,add(mul(X,x),add(mul(Y,y),mul(Z,z))))
    g.block('02   Armhole and moving cuff',1150)
    chest=local(sx,sy,sz)
    A=local(.734,0,.291)
    index=plus(FIRST+5*M,prod(6*M,g.math('LESS_THAN',side,0)))
    bottom,top,front,back=[g.point(plus(index,k)) for k in (7,26,0,14)]
    B=mix(bottom,top,.5)
    up=unit(sub(top,bottom))
    Q=mul(unit(cross(sub(back,front),up)),side)
    D=sub(B,A)
    length=g.vec('LENGTH',D)
    g.block('03   Bend centre and tangent',2500)
    # Cubic leaving the chest outwards and arriving along the cuff axis.
    short=g.ramp(length,.95,.46)
    p=add(mul(X,maximum(.40,prod(length,.53))),mul(sub(D,mul(X,dot(D,X))),.21))
    q=mul(Q,prod(length,.48))
    # Keep a forward reach below the collar while the cuff rises.
    reach=g.ramp(dot(D,Y),-.24,-.62)
    relief=prod(prod(reach,g.ramp(dot(Z,sub(D,q)),-.28,.33)),maximum(.23,g.ramp(length,.70,1.14)))
    p=sub(p,mul(Z,prod(relief,.23)))
    q=add(q,mul(Z,prod(relief,.42)))
    middle=sub(sub(D,p),q)
    mid=unit(add(D,middle))
    a=minus(1,t)
    aa,tt,at=prod(a,a),prod(t,t),prod(a,t)
    slope=unit(add(add(mul(p,aa),mul(middle,prod(at,2))),mul(q,tt)))
    pole=unit(sub(mid,mul(X,dot(mid,X))))
    guide=unit(mix(mid,pole,g.ramp(dot(mid,X),.20,-.4)))
    arc=unit(add(add(mul(X,aa),mul(guide,prod(at,2))),mul(Q,tt)))
    tangent=unit(mix(slope,arc,.85))
    center=add(A,add(mul(D,prod(tt,minus(3,prod(t,2)))),mul(sub(mul(p,a),mul(q,t)),prod(3,at))))
    if profile:
        center,tangent,width=profile(g,side,t,A,B,X,Y,Z,D,length,center,tangent)
        y,z=prod(y,width),prod(z,width)
    g.block('04   Carry roll along the cloth',3900)
    out=transport(Z,X,mid)
    end=transport(up,Q,mid)
    cosine=dot(out,end)
    sine=dot(cross(out,end),mid)
    roll=prod(t,g.math('ARCTAN2',sine,cosine))
    radial=add(mul(out,g.math('COSINE',roll)),mul(cross(mid,out),g.math('SINE',roll)))
    vertical=transport(radial,mid,tangent)
    horizontal=mul(cross(vertical,tangent),side)
    ease=minus(1,prod(.36,short))
    shape=add(center,mul(add(mul(horizontal,y),mul(vertical,z)),ease))
    g.block('05   Ease into the bend, preserve the wrist',5500)
    active=maximum(g.ramp(length,.83,1.08),g.ramp(dot(X,D),.403,.273))
    active=maximum(active,g.ramp(length,.54,.46))
    active=maximum(active,g.ramp(cosine,.5,-.1))
    active=maximum(active,g.ramp(dot(X,Q),.15,-.30))
    # Near-straight reaches already track the fitted sleeve.
    alignment=dot(Q,unit(D))
    folded=maximum(g.ramp(alignment,.925,.72),g.ramp(length,.935,1.07))
    folded=maximum(folded,prod(g.ramp(length,.79,.59),g.ramp(alignment,.986,.91)))
    folded=maximum(folded,g.ramp(cosine,.32,-.12))
    folded=maximum(folded,g.ramp(dot(X,Q),-.10,-.3))
    active=prod(active,folded)
    free=g.math('GREATER_THAN',t,0.)
    bodice=g.math('LESS_THAN',g.node('GeometryNodeInputIndex').outputs[0],FIRST)
    offset=add(mul(sub(chest,g.pt),bodice),mul(sub(shape,g.pt),free))
    g.finish(g.math('ABSOLUTE',side),mul(offset,active))
    return g.tree


def apply(coat,profile=None):
    assert coat.modifiers[0].type=='ARMATURE' and 'Drape' in coat.modifiers
    for m in list(coat.modifiers):
        if m.name in OLD:
            m.show_render=m.show_viewport=False
        if m.name==NAME:
            coat.modifiers.remove(m)
    right=attributes(coat)
    mod=coat.modifiers.new(NAME,'NODES')
    mod.node_group=solve(right,profile)
    coat.modifiers.move(len(coat.modifiers)-1,1)
    coat.update_tag()
    bpy.context.view_layer.update()
    return mod


def build(src,dst,install=apply):
    assert bpy.app.background
    src,dst=Path(src).resolve(),Path(dst).resolve()
    assert src.exists() and src!=dst and dst.suffix=='.blend' and dst.parent in (ROOT,ROOT/'work')
    bpy.ops.wm.open_mainfile(filepath=str(src))
    coat=bpy.context.scene.objects['Tunic']
    mod=install(coat)
    assert len(coat.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices)>0
    print('Sleeves',len(mod.node_group.nodes),'nodes')
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(dst),compress=True)


if __name__=='__main__':
    build(*sys.argv[sys.argv.index('--')+1:])
