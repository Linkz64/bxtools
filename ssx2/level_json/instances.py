import os
import json
import bpy

from bxtools.general.bx_utils import (Bxt, natural_key)

def export_instances(bxt: Bxt, indent: int) -> None | tuple:
	to_export = []
	new_json = {"Instances": []}

	io = bpy.context.scene.ssx2_WorldImportExportProps

	instances_collection = bpy.data.collections.get("Instances")

	if instances_collection is None:
		bxt.error("'Instances' collection not found")
		return None

	json_export_path = os.path.abspath(bpy.path.abspath(io.exportFolderPath)) + '/Instances.json'

	if io.exportInstancesOverride:
		with open(json_export_path, 'r') as f:
			new_json = json.load(f)

	to_export = [obj for obj in instances_collection.all_objects if obj.ssx2_EmptyMode == 'INSTANCE']
	to_export = sorted(to_export, key=lambda obj: (natural_key(obj.name), obj))

	for i, obj in enumerate(to_export):
		prev_rotation_mode = obj.rotation_mode

		obj.rotation_mode = 'QUATERNION'
		q = obj.rotation_quaternion

		json_entry = {
			'InstanceName': obj.name,
			'Location': (obj.location * 100).to_tuple(), # WorldScale
			'Rotation': [q[1], q[2], q[3], q[0]],
			'Scale': obj.scale.to_tuple(),
			'LightVector1': obj['LightVector1'].to_list(),
			'LightVector2': obj['LightVector2'].to_list(),
			'LightVector3': obj['LightVector3'].to_list(),
			'AmbentLightVector': obj['AmbentLightVector'].to_list(),
			'LightColour1': obj['LightColour1'].to_list(),
			'LightColour2': obj['LightColour2'].to_list(),
			'LightColour3': obj['LightColour3'].to_list(),
			'AmbentLightColour': obj['AmbentLightColour'].to_list(),
			'ModelID': obj['ModelID'],
			'PrevInstance': obj['PrevInstance'],
			'NextInstance': obj['NextInstance'],
			'UnknownInt26': obj['UnknownInt26'],
			'UnknownInt27': obj['UnknownInt27'],
			'UnknownInt28': obj['UnknownInt28'],
			'ModelID2': obj['ModelID2'],
			'UnknownInt30': obj['UnknownInt30'],
			'UnknownInt31': obj['UnknownInt31'],
			'UnknownInt32': obj['UnknownInt32'],
			'LTGState': obj['LTGState'],
			'Hash': obj['Hash'],
			'IncludeSound': obj['IncludeSound'],
			'Sounds': obj['Sounds'].to_dict() if obj['Sounds'] is not None else None,
			'U0': obj['U0'],
			'PlayerBounceAmmount': obj['PlayerBounceAmmount'],
			'U2': obj['U2'],
			# 'U22': obj['U22'],
			'Visable': obj['Visable'],
			'PlayerCollision': obj['PlayerCollision'],
			'PlayerBounce': obj['PlayerBounce'],
			'Unknown241': obj['Unknown241'],
			'UVScroll': obj['UVScroll'],
			'U4': obj['U4'],
			'CollsionMode': obj['CollsionMode'],
			'CollsionModelPaths': obj['CollsionModelPaths'] if type(obj['CollsionModelPaths']) is list else [],
			'EffectSlotIndex': obj['EffectSlotIndex'],
			'PhysicsIndex': obj['PhysicsIndex'],
			'U8': obj['U8'],
			'Index': i,
		}

		if not io.exportInstancesOverride:
			new_json["Instances"].append(json_entry)

		else:
			for j, inst in enumerate(new_json['Instances']):

				name = inst['InstanceName']

				if name == json_entry['InstanceName']:
					new_json["Instances"][j] = json_entry
					break
		
		obj.rotation_mode = prev_rotation_mode


	with open(json_export_path, 'w') as f:
		json.dump(new_json, f, separators=(',', ':'), indent=indent)

	return ()