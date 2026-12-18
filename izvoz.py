import bpy
from pathlib import Path
bpy.ops.object.select_all(action='DESELECT')
for obj in bpy.context.scene.objects:
    if obj.type == 'MESH':
        obj.select_set(True)
path = str(Path(bpy.data.filepath).parent / 'Sebilj.glb')
bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', use_selection=True)
print(path)
