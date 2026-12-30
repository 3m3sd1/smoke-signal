import bpy
s=bpy.context.scene
for n in('Face wrap','Pine hood'):
    o=s.objects[n]; print('OB',n,[m.name for m in o.material_slots if m.material],[m.name for m in o.modifiers])
for o in s.objects:
    if any(w in o.name.lower() for w in('shine','highlight','glint','sheen','cheek','gleam')): print('OB*',o.name,o.type,o.hide_render)
for m in {x.material for x in s.objects['Face wrap'].material_slots if x.material}:
    print('MAT',m.name,m.users)
    def dump(t,p=''):
        for n in t.nodes:
            v=[(i.name,[round(x,3) for x in i.default_value] if hasattr(i.default_value,'__len__') and not isinstance(i.default_value,str) else i.default_value) for i in n.inputs if not i.is_linked and hasattr(i,'default_value')]
            print(p,'N',n.name,'|',n.label,'|',getattr(n,'operation','') or getattr(n,'blend_type',''),str(v)[:230], [(round(e.position,3),[round(c,3) for c in e.color]) for e in n.color_ramp.elements] if n.type=='VALTORGB' else '')
            if n.type=='GROUP' and n.node_tree: dump(n.node_tree,p+'   ')
        for l in t.links: print(p,'L',l.from_node.name,'.',l.from_socket.name,'->',l.to_node.name,'.',l.to_socket.name)
    dump(m.node_tree)
