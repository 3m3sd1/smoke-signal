import bpy
m=bpy.data.materials['Writing \u2022 Roll']
def show(t,d=0):
    for n in t.nodes:
        v=[(i.name,[round(x,3) for x in i.default_value] if hasattr(i.default_value,'__len__') and not isinstance(i.default_value,str) else round(i.default_value,3) if isinstance(i.default_value,float) else i.default_value) for i in n.inputs if hasattr(i,'default_value') and not i.is_linked][:7]
        extra=[(round(e.position,3),[round(c,2) for c in e.color]) for e in n.color_ramp.elements] if n.type=='VALTORGB' else getattr(n,'operation','')
        print('MAT',' '*d,ascii(n.name),n.type,extra,ascii(getattr(n,'label','')),str(v)[:230].encode('ascii','replace').decode())
        if n.type=='GROUP' and d<2: show(n.node_tree,d+3)
    for l in t.links: print('LINK',' '*d,ascii(l.from_node.name),l.from_socket.name,'->',ascii(l.to_node.name),l.to_socket.name)
show(m.node_tree); print('MAT users',[ascii(o.name) for o in bpy.data.objects if m.name in [x.name for x in getattr(o.data,'materials',[]) if x]],m.use_backface_culling)
