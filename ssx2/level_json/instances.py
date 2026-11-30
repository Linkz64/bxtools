import os
import json
import bpy



def export_instances(bxt: Bxt, indent: int) -> None | tuple:
	print("Exporting Model Instances")

	instances_collection = bpy.data.collections.get("Instances")

	if instances_collection is None:
		self.report({'ERROR'}, "'Instances' collection not found")
		return {'CANCELLED'}

	json_export_path = os.path.abspath(bpy.path.abspath(io.exportFolderPath)) + '/Instances.json'

	#instance_objects = instances_collection.all_objects
	# instance_objects = []


	if not io.exportInstancesOverride:
		json_data = {
			"Instances": []
		}
	else:
		with open(json_export_path, 'r') as f:
			json_data = json.load(f)


	# skip_keys = [
	# 	"InstanceName",
	# 	"Location",
	# 	"Rotation",
	# 	"Scale"]

	to_export = [obj for obj in instances_collection.all_objects if obj.ssx2_EmptyMode == 'INSTANCE']
	to_export = sorted(to_export, key=lambda obj: (natural_key(obj.name), obj))
	# to_export = sorted(to_export, key=lambda obj: obj['index'])

	for i, obj in enumerate(to_export):
		# if obj.instance_type == 'COLLECTION':

		# json_entry = {}

		# for key in obj.keys():
		# 	if key in skip_keys:
		# 		continue
		# 	json_entry[key] = obj[key]

		prev_rotation_mode = obj.rotation_mode

		obj.rotation_mode = 'QUATERNION'
		q = obj.rotation_quaternion

		json_entry = {
			'InstanceName': obj.name,
			'Location': (obj.location * 100).to_tuple(),
			# 'Rotation': [q[1], q[2], q[3], q[0]],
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
			json_data["Instances"].append(json_entry)

		else:
			for j, inst in enumerate(json_data['Instances']):

				le_name = inst['InstanceName']

				if le_name == json_entry['InstanceName']:
					json_data["Instances"][j] = json_entry
					break
		
		obj.rotation_mode = prev_rotation_mode


	with open(json_export_path, 'w') as f:
		if do_json_indend:
			json.dump(json_data, f, indent=2)
		else:
			json.dump(json_data, f, separators=(',', ':'))