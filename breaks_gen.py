import os

# --- НАСТРОЙКИ ---
shard_count = 2 
file_plase = f"ПРОПИШИ/ПУТЬ"   #тут должен быть путь к папке где находиться .vmdl стекла
material_plase = f"ПРОПИШИ/ПУТЬ/мат.vmat"   #тут должен быть путь к материалу .vmat

glass_name_vmdl = f"имя стекла.vmdl"
fragments_name_fbx = f"имя осколка.fbx"
fragment_name = f"имя осколка.vmdl"

# Определяем точный путь к папке, где запущен этот скрипт
current_script_dir = os.path.dirname(os.path.abspath(__file__))
output_dir = os.path.join(current_script_dir, "shards_output")
output_breaks = os.path.join(output_dir, "breaks")


print(f"---> Папка для осколков будет здесь: {output_dir}")

# Пытаемся создать папку и выводим ошибку, если что-то идет не так (например, нет прав)
try:
    os.makedirs(output_dir, exist_ok=True)
    print("---> основная апка успешно создана (или уже существует).")
except Exception as e:
    print(f"---> ОШИБКА создания папки: {e}")

try:
    os.makedirs(output_breaks, exist_ok=True)
    print("---> Папка для осколков создана (или уже существует).")
except Exception as e:
    print(f"---> ОШИБКА создания папки: {e}")
    


main_vmdl_code = ""

# ... далее идет цикл for i in range(1, shard_count + 1): как в прошлом сообщении ...

for i in range(1, shard_count + 1):
    # Формирует имена 
    mesh_name = f"СЮДА ВВЕДИ ИМЯ МЕША ОСКОЛКА БЕЗ НОМЕРА_{i}"
    vmdl_name = f"glass_peses{i}.vmdl"
    
    
    # Шаблон .vmdl файла осколка (двойные скобки {{ }} используются для форматирования в Python)
    shard_vmdl_content = f"""<!-- kv3 encoding:text:version{{e21c7f3c-8a33-41c5-9977-a76d3a32aa0d}} format:modeldoc30:version{{8c2d7a91-9c42-4bf0-883a-5a3b1762d4f1}} -->
{{
	rootNode = 
	{{
		_class = "RootNode"
		children = 
		[
			{{
				_class = "MaterialGroupList"
				children = 
				[
					{{
						_class = "DefaultMaterialGroup"
						remaps = 
						[
							{{
								from = "{fragment_name}"
								to = "{material_plase}"
							}},
						]
						use_global_default = true
						global_default_material = "{material_plase}"
					}},
				]
			}},
			{{
				_class = "RenderMeshList"
				children = 
				[
					{{
						_class = "RenderMeshFile"
						filename = "{file_plase}/{fragments_name_fbx}"
						import_translation = [ 0.0, 0.0, 0.0 ]
						import_rotation = [ 0.0, 0.0, 0.0 ]
						import_scale = 39.369999
						align_origin_x_type = "None"
						align_origin_y_type = "None"
						align_origin_z_type = "None"
						parent_bone = ""
						import_filter = 
						{{
							exclude_by_default = true
							exception_list = 
							[
								"{mesh_name}",
								
								
							]
						}}
					}},
				]
			}},
			{{
				_class = "PhysicsShapeList"
				children = 
				[
					{{
						_class = "PhysicsHullFile"
						name = "{mesh_name}"
						parent_bone = ""
						surface_prop = "glass"
						collision_tags = "solid"
						recenter_on_parent_bone = false
						offset_origin = [ 0.0, 0.0, 0.0 ]
						offset_angles = [ 0.0, 0.0, 0.0 ]
						align_origin_x_type = "None"
						align_origin_y_type = "None"
						align_origin_z_type = "None"
						filename = "{file_plase}/{fragments_name_fbx}"
						import_scale = 39.369999
						faceMergeAngle = 10.0
						maxHullVertices = 0
						import_mode = "SingleHull"
						optimization_algorithm = "QEM"
						import_filter = 
						{{
							exclude_by_default = true
							exception_list = 
							[
								"{mesh_name}",
								
							]
						}}
					}},
				]
			}},
			{{
				_class = "GameDataList"
				children = 
				[
					{{
						_class = "GenericGameData"
						game_class = "prop_data"
						game_keys = 
						{{
							bakelighting = true
							health = 3.0
							flammable = false
							explosive = false
							explosive_damage = -1.0
							explosive_radius = -1.0
							explosive_force = -1.0
							min_impact_damage_speed = -1.0
							impact_damage = -1.0
						}}
					}},
				]
			}},
            
		]
		model_archetype = ""
		primary_associated_entity = ""
		anim_graph_name = ""
		base_model_name = ""
	}}
}}"""
    
    # 1. Сохраняем индивидуальный файл .vmdl для осколка
    with open(os.path.join(output_breaks, vmdl_name), "w", encoding="utf-8") as f:
        f.write(shard_vmdl_content)

    # Формирует фрагменты кода для вставки в основной файл
    main_vmdl_code += f"""
{{
	_class = "BreakPieceExternal"
	placement_mode = "default"
	placement_bone = ""
	placement_attach = ""
	offset = [ 0.0, 0.0, 0.0 ]
	fadetime = 45.0
	random_spawn_chance = 1.0
	is_essential_piece = false
	clientonly = false
	collision_tags = "debris"
	model = "{file_plase}/breaks/{vmdl_name}"
}}"""
    
    # сохраняет тхт файл с куском кода в основном
    with open(os.path.join(output_dir, "main.txt"), "w", encoding="utf-8") as f:
        f.write(main_vmdl_code)


print(f"Успешно сгенерировано файлов: {shard_count} в папке '{output_breaks}'.")
