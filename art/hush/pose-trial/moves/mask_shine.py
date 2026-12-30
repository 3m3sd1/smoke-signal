"""Soften the painted shine ("cheek highlight") on the mask. install(scene, strength, inner, outer) changes an open copy, never the master.

strength scales the light it adds (1 = as designed). inner and outer are where the fade starts and ends, 1 being the old rim (.89 and 1.06 as designed)."""
OLD = (.077, .096, .069)
SOFT = (.75, .5, 1.2)      # "A, softer edge", chosen by the user on 28 December 2026


def install(scene, strength, inner, outer):
    nodes = scene.objects['Face wrap'].material_slots['Hush / mask'].material.node_tree.nodes
    light, = [n for n in nodes if n.label == 'Warm light']
    fade, = [n for n in nodes if n.label == 'Feathered highlight']
    light.inputs['Color2'].default_value = (*(strength * c for c in OLD), 1)
    fade.inputs['From Min'].default_value, fade.inputs['From Max'].default_value = inner, outer
    fade.interpolation_type = 'SMOOTHSTEP'
