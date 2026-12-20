bl_info = {
    "name": "3D AI STUDIO",
    "author": "Yusuf KALDIR",
    "maintainer": "Yusuf KALDIR",
    "version": (1, 34, 0),
    "blender": (5, 3, 0),
    "location": "View3D > Sidebar > 3D AI",
    "description": "1.34.0 Update / Güncelleme: AI mesh modeling, UV editing and five additional modifier types / AI mesh modelleme, UV düzenleme ve beş yeni modifier türü",
    "category": "3D View",
}

ADDON_VERSION = ".".join(str(value) for value in bl_info["version"])
LAST_UPDATE = "20.12.2026 16:36"

import bpy
import math
import json
import os
import tempfile
import urllib.request
from datetime import datetime
import sys
import site


# ==================================================
# GEMINI SDK ENVIRONMENT
# ==================================================

def ensure_gemini_sdk_path():
    """Make the current Windows user-site packages visible to Blender Python."""
    try:
        user_site = site.getusersitepackages()
        if isinstance(user_site, str) and os.path.isdir(user_site):
            if user_site not in sys.path:
                sys.path.insert(0, user_site)
            return True
    except (AttributeError, OSError, TypeError):
        pass
    return False


# Add the user's Python packages to Blender's import path when available.
GEMINI_USER_SITE_AVAILABLE = ensure_gemini_sdk_path()


# ==================================================
# 1. AI OBJECT MANAGER
# ==================================================

def get_ai_object(name):
    obj = bpy.data.objects.get(name)
    if obj is None or not obj.get("ai_generated", False):
        return None
    return obj



def get_mesh_object(name):
    """Return any named Mesh object, not only AI-generated objects."""
    obj = bpy.data.objects.get(name)
    if obj is None or obj.type != 'MESH':
        return None
    return obj


def get_selected_mesh_object(context):
    obj = context.active_object
    if obj is None or obj.type != 'MESH':
        return None
    return obj


# ==================================================
# 2. COLLECTION MANAGER
# ==================================================

def get_ai_collection():
    collection = bpy.data.collections.get("AI_MODELS")
    if collection is None:
        collection = bpy.data.collections.new("AI_MODELS")
        bpy.context.scene.collection.children.link(collection)
    return collection


def move_to_ai_collection(obj):
    collection = get_ai_collection()
    for old_collection in list(obj.users_collection):
        old_collection.objects.unlink(obj)
    collection.objects.link(obj)


# ==================================================
# 3. METADATA ENGINE
# ==================================================

def add_ai_metadata(obj, object_type, prompt):
    obj["ai_generated"] = True
    obj["ai_name"] = obj.name
    obj["ai_type"] = object_type
    obj["ai_prompt"] = prompt
    obj["ai_engine"] = "3D AI STUDIO"
    obj["ai_version"] = ADDON_VERSION
    obj["ai_author"] = "Yusuf KALDIR"
    obj["ai_created"] = datetime.now().isoformat()


# ==================================================
# 4. AUTOMATIC OBJECT NAMING
# ==================================================

def generate_object_name(object_type):
    """Create the next available name, e.g. AI_CUBE_001."""
    base = "AI_" + object_type.upper()
    number = 1

    while True:
        name = f"{base}_{number:03d}"
        if bpy.data.objects.get(name) is None:
            return name
        number += 1


# ==================================================
# 5. PRIMITIVE MODELING ENGINE
# ==================================================

def create_ai_primitive(object_type, name=None):
    object_type = object_type.upper()

    supported_types = {
        "CUBE", "SPHERE", "CYLINDER", "CONE", "TORUS", "TRIANGLE", "MONKEY"
    }
    if object_type not in supported_types:
        return None

    if name is None:
        name = generate_object_name(object_type)

    if bpy.data.objects.get(name) is not None:
        return None

    # Sahnedeki kullanici ayarlarini oku.
    settings = bpy.context.scene.ai_studio_settings
    location = (
        settings.location_x,
        settings.location_y,
        settings.location_z
    )
    default_size = settings.default_object_size

    if object_type == "CUBE":
        bpy.ops.mesh.primitive_cube_add(
            size=default_size,
            location=location
        )

    elif object_type == "SPHERE":
        bpy.ops.mesh.primitive_uv_sphere_add(
            segments=settings.sphere_segments,
            ring_count=settings.sphere_ring_count,
            radius=settings.sphere_radius,
            location=location
        )

    elif object_type == "CYLINDER":
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=settings.cylinder_vertices,
            radius=settings.cylinder_radius,
            depth=settings.cylinder_depth,
            location=location
        )

    elif object_type == "CONE":
        bpy.ops.mesh.primitive_cone_add(
            vertices=settings.cone_vertices,
            radius1=settings.cone_radius1,
            radius2=settings.cone_radius2,
            depth=settings.cone_depth,
            location=location
        )

    elif object_type == "TORUS":
        bpy.ops.mesh.primitive_torus_add(
            major_segments=settings.torus_major_segments,
            minor_segments=settings.torus_minor_segments,
            major_radius=settings.torus_major_radius,
            minor_radius=settings.torus_minor_radius,
            location=location
        )

    elif object_type == "TRIANGLE":
        half_size = default_size / 2.0
        mesh = bpy.data.meshes.new(name + "_MESH")
        mesh.from_pydata(
            [
                (-half_size, -half_size, 0.0),
                (half_size, -half_size, 0.0),
                (0.0, half_size, 0.0)
            ],
            [],
            [(0, 1, 2)]
        )
        mesh.update()
        obj = bpy.data.objects.new(name, mesh)
        bpy.context.collection.objects.link(obj)
        obj.location = location

    elif object_type == "MONKEY":
        bpy.ops.mesh.primitive_monkey_add(location=location)

    if object_type != "TRIANGLE":
        obj = bpy.context.object
        obj.name = name
        obj.data.name = name + "_MESH"
        if object_type == "MONKEY":
            factor = default_size / 2.0
            for vertex in obj.data.vertices:
                vertex.co *= factor
            obj.data.update()
            obj.scale = (1.0, 1.0, 1.0)

    move_to_ai_collection(obj)

    add_ai_metadata(
        obj,
        object_type,
        object_type + " created by AI Command Engine"
    )
    if object_type == "TRIANGLE":
        obj["ai_triangle_size"] = default_size
    elif object_type == "MONKEY":
        obj["ai_monkey_size"] = default_size
    elif object_type == "SPHERE":
        obj["ai_sphere_segments"] = settings.sphere_segments
        obj["ai_sphere_ring_count"] = settings.sphere_ring_count
        obj["ai_sphere_radius"] = settings.sphere_radius
    elif object_type == "CYLINDER":
        obj["ai_cylinder_vertices"] = settings.cylinder_vertices
        obj["ai_cylinder_radius"] = settings.cylinder_radius
        obj["ai_cylinder_depth"] = settings.cylinder_depth
    elif object_type == "CONE":
        obj["ai_cone_vertices"] = settings.cone_vertices
        obj["ai_cone_radius1"] = settings.cone_radius1
        obj["ai_cone_radius2"] = settings.cone_radius2
        obj["ai_cone_depth"] = settings.cone_depth
    elif object_type == "TORUS":
        obj["ai_torus_major_segments"] = settings.torus_major_segments
        obj["ai_torus_minor_segments"] = settings.torus_minor_segments
        obj["ai_torus_major_radius"] = settings.torus_major_radius
        obj["ai_torus_minor_radius"] = settings.torus_minor_radius

    return obj


# ==================================================
# 6. COMMAND HISTORY
# ==================================================

def add_command_history(settings, command, result):
    entry = (
        "[" + datetime.now().strftime("%H:%M:%S") + "] "
        + command + " -> " + result
    )
    entries = [
        item for item in settings.history.split("\n")
        if item.strip()
    ]
    entries.append(entry)
    settings.history = "\n".join(entries[-20:])


# ==================================================
# 7. HELP GUIDE
# ==================================================

def draw_ai_help(layout):
    box = layout.box()
    box.label(text="COMMAND GUIDE")

    commands = [
        ("listele", "AI nesnelerini listeler"),
        ("seç NESNE_ADI", "Herhangi bir Mesh nesnesini seçer"),
        ("boyutlandır NESNE_ADI X Y Z", "Herhangi bir Mesh nesnesinin boyutlarını değiştirir"),
        ("taşı NESNE_ADI X Y Z", "Herhangi bir Mesh nesnesini taşır"),
        ("küp oluştur", "Otomatik isimli küp oluşturur"),
        ("küre oluştur", "Otomatik isimli UV küre oluşturur"),
        ("silindir oluştur", "Otomatik isimli silindir oluşturur"),
        ("koni oluştur", "Otomatik isimli koni oluşturur"),
        ("torus oluştur", "Otomatik isimli torus oluşturur"),
        ("üçgen oluştur", "Otomatik isimli üçgen oluşturur"),
        ("maymun oluştur", "Otomatik isimli Suzanne oluşturur"),
        ("yardım", "Yardım bilgisini gösterir"),
        ("Not: Düzenleme komutları AI nesneleri dahil tüm Mesh nesnelerinde çalışır.", "")
    ]

    for command, description in commands:
        row = box.row(align=True)
        split = row.split(factor=0.48)
        split.label(text=command)
        split.label(text=": " + description)


# ==================================================
# 8. COMMAND ENGINE
# ==================================================

def execute_command(command_text):
    if not isinstance(command_text, str):
        return "Hata: Komut metin olmalidir."

    command_text = command_text.strip()
    if not command_text:
        return "Hata: Komut girilmedi."

    parts = command_text.split()
    command = parts[0].casefold()

    if command in ("yardim", "yardım", "help"):
        return "Yardim rehberi panelde bulunuyor."

    elif command in ("list", "listele"):
        objects = [
            obj.name
            for obj in bpy.data.objects
            if obj.get("ai_generated", False)
        ]
        if not objects:
            return "AI nesnesi bulunamadi."
        return "AI Nesneleri: " + ", ".join(objects)

    elif command in ("select", "sec", "seç"):
        if len(parts) != 2:
            return "Hata: seç NESNE_ADI"

        obj = get_mesh_object(parts[1])
        if obj is None:
            return "Hata: Bu isimde bir Mesh nesnesi bulunamadi."

        bpy.ops.object.select_all(action="DESELECT")
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        return obj.name + " secildi."

    elif command in ("resize", "boyutlandir", "boyutlandır"):
        if len(parts) != 5:
            return "Hata: boyutlandır NESNE_ADI X Y Z"

        obj = get_mesh_object(parts[1])
        if obj is None:
            return "Hata: Bu isimde bir Mesh nesnesi bulunamadi."

        try:
            x, y, z = map(float, parts[2:5])
        except ValueError:
            return "Hata: Boyutlar sayi olmalidir."

        if not all(math.isfinite(v) for v in (x, y, z)):
            return "Hata: Gecersiz sayisal deger."
        if min(x, y, z) <= 0:
            return "Hata: Boyutlar sifirdan buyuk olmalidir."

        obj.dimensions = (x, y, z)
        return obj.name + " boyutlandirildi."

    elif command in ("move", "tasi", "taşı"):
        if len(parts) != 5:
            return "Hata: taşı NESNE_ADI X Y Z"

        obj = get_mesh_object(parts[1])
        if obj is None:
            return "Hata: Bu isimde bir Mesh nesnesi bulunamadi."

        try:
            x, y, z = map(float, parts[2:5])
        except ValueError:
            return "Hata: Konum degerleri sayi olmalidir."

        if not all(math.isfinite(v) for v in (x, y, z)):
            return "Hata: Gecersiz konum degeri."

        obj.location = (x, y, z)
        return obj.name + " tasindi."

    elif command in (
        "küp", "kure", "küre", "silindir", "koni", "torus", "üçgen", "ucgen",
        "maymun", "monkey", "suzanne",
        "cube", "sphere", "cylinder", "cone", "triangle"
    ):
        if len(parts) != 2:
            return "Hata: Nesne oluşturma komutu yalnızca 'NESNE oluştur' biçimindedir."

        action = parts[1].casefold()
        if action not in ("olustur", "oluştur", "create"):
            return "Hata: Olusturma komutu hatali."

        type_map = {
            "küp": "CUBE",
            "cube": "CUBE",
            "küre": "SPHERE",
            "kure": "SPHERE",
            "sphere": "SPHERE",
            "silindir": "CYLINDER",
            "cylinder": "CYLINDER",
            "koni": "CONE",
            "cone": "CONE",
            "torus": "TORUS",
            "üçgen": "TRIANGLE",
            "ucgen": "TRIANGLE",
            "triangle": "TRIANGLE",
            "maymun": "MONKEY",
            "monkey": "MONKEY",
            "suzanne": "MONKEY"
        }

        object_type = type_map[command]
        name = generate_object_name(object_type)
        obj = create_ai_primitive(object_type, name)

        if obj is None:
            return "Hata: Nesne olusturulamadi."

        return obj.name + " basariyla olusturuldu."

    return "Hata: Bilinmeyen komut."


# ==================================================
# LIVE SELECTED-OBJECT UPDATE
# ==================================================

# Guards prevent editor synchronization from writing values back to the object.
_SYNCING_SELECTION = False
_REBUILDING_GEOMETRY = False
_LAST_ACTIVE_OBJECT_POINTER = None


def _set_editor_values_from_object(obj, settings):
    """Copy the active Mesh object's transforms into the editor safely."""
    global _SYNCING_SELECTION
    if obj is None or obj.type != 'MESH':
        return

    _SYNCING_SELECTION = True
    try:
        for axis, value in zip("xyz", obj.dimensions):
            setattr(settings, "edit_dimension_" + axis, value)
        for axis, value in zip("xyz", obj.location):
            setattr(settings, "edit_location_" + axis, value)
        for axis, value in zip("xyz", obj.rotation_euler):
            setattr(settings, "edit_rotation_" + axis, value)

        # AI STUDIO objects can be identified automatically. For ordinary
        # Blender meshes, the user can choose a geometry type explicitly.
        ai_type = str(obj.get("ai_type", "")).upper()
        if ai_type == "CUBE":
            settings.edit_geometry_type = 'CUBE'
            settings.edit_cube_size = float(obj.get('ai_cube_size', max(float(v) for v in obj.dimensions)))
        elif ai_type == "SPHERE":
            settings.edit_geometry_type = 'SPHERE'
            if "ai_sphere_segments" in obj:
                settings.edit_sphere_segments = int(obj["ai_sphere_segments"])
            if "ai_sphere_ring_count" in obj:
                settings.edit_sphere_ring_count = int(obj["ai_sphere_ring_count"])
            if "ai_sphere_radius" in obj:
                settings.edit_sphere_radius = float(obj["ai_sphere_radius"])
        elif ai_type == "CYLINDER":
            settings.edit_geometry_type = 'CYLINDER'
            if "ai_cylinder_vertices" in obj:
                settings.edit_cylinder_vertices = int(obj["ai_cylinder_vertices"])
            if "ai_cylinder_radius" in obj:
                settings.edit_cylinder_radius = float(obj["ai_cylinder_radius"])
            if "ai_cylinder_depth" in obj:
                settings.edit_cylinder_depth = float(obj["ai_cylinder_depth"])
        elif ai_type == "CONE":
            settings.edit_geometry_type = 'CONE'
            for key, prop, cast in (("ai_cone_vertices", "edit_cone_vertices", int), ("ai_cone_radius1", "edit_cone_radius1", float), ("ai_cone_radius2", "edit_cone_radius2", float), ("ai_cone_depth", "edit_cone_depth", float)):
                if key in obj:
                    setattr(settings, prop, cast(obj[key]))
        elif ai_type == "TORUS":
            settings.edit_geometry_type = 'TORUS'
            for key, prop, cast in (("ai_torus_major_segments", "edit_torus_major_segments", int), ("ai_torus_minor_segments", "edit_torus_minor_segments", int), ("ai_torus_major_radius", "edit_torus_major_radius", float), ("ai_torus_minor_radius", "edit_torus_minor_radius", float)):
                if key in obj:
                    setattr(settings, prop, cast(obj[key]))
        elif ai_type == "TRIANGLE":
            settings.edit_geometry_type = 'TRIANGLE'
            settings.edit_triangle_size = float(obj.get("ai_triangle_size", max(float(v) for v in obj.dimensions)))
        elif ai_type == "MONKEY":
            settings.edit_geometry_type = 'MONKEY'
            settings.edit_monkey_size = float(obj.get("ai_monkey_size", max(float(v) for v in obj.dimensions)))
        else:
            settings.edit_geometry_type = 'KEEP'
    finally:
        _SYNCING_SELECTION = False


def _active_mesh_selection_watcher(scene, depsgraph):
    """Keep the editor synchronized when the active Mesh selection changes."""
    global _LAST_ACTIVE_OBJECT_POINTER
    try:
        obj = bpy.context.view_layer.objects.active
        pointer = obj.as_pointer() if obj is not None else None
        if pointer == _LAST_ACTIVE_OBJECT_POINTER:
            return
        _LAST_ACTIVE_OBJECT_POINTER = pointer
        if obj is not None and obj.type == 'MESH':
            settings = scene.ai_studio_settings
            _set_editor_values_from_object(obj, settings)
    except (AttributeError, ReferenceError, RuntimeError):
        return


def _build_live_mesh(geometry_type, settings):
    """Build supported primitive geometry as a mesh datablock."""
    import bmesh

    bm = bmesh.new()
    try:
        if geometry_type == 'CUBE':
            bmesh.ops.create_cube(bm, size=settings.edit_cube_size)
        elif geometry_type == 'SPHERE':
            bmesh.ops.create_uvsphere(
                bm,
                u_segments=settings.edit_sphere_segments,
                v_segments=settings.edit_sphere_ring_count,
                radius=settings.edit_sphere_radius
            )
        elif geometry_type == 'CYLINDER':
            bmesh.ops.create_cone(
                bm, cap_ends=True, segments=settings.edit_cylinder_vertices,
                radius1=settings.edit_cylinder_radius, radius2=settings.edit_cylinder_radius,
                depth=settings.edit_cylinder_depth
            )
        elif geometry_type == 'CONE':
            bmesh.ops.create_cone(
                bm, cap_ends=True, segments=settings.edit_cone_vertices,
                radius1=settings.edit_cone_radius1, radius2=settings.edit_cone_radius2,
                depth=settings.edit_cone_depth
            )
        elif geometry_type == 'TORUS':
            # Build a torus directly to avoid context-dependent operators.
            major_segments = settings.edit_torus_major_segments
            minor_segments = settings.edit_torus_minor_segments
            major_radius = settings.edit_torus_major_radius
            minor_radius = settings.edit_torus_minor_radius
            verts = []
            faces = []
            for i in range(major_segments):
                u = 2.0 * math.pi * i / major_segments
                cu, su = math.cos(u), math.sin(u)
                for j in range(minor_segments):
                    v = 2.0 * math.pi * j / minor_segments
                    cv, sv = math.cos(v), math.sin(v)
                    ring = major_radius + minor_radius * cv
                    verts.append((ring * cu, ring * su, minor_radius * sv))
            for i in range(major_segments):
                for j in range(minor_segments):
                    a = i * minor_segments + j
                    b = ((i + 1) % major_segments) * minor_segments + j
                    c = ((i + 1) % major_segments) * minor_segments + ((j + 1) % minor_segments)
                    d = i * minor_segments + ((j + 1) % minor_segments)
                    faces.append((a, b, c, d))
            mesh = bpy.data.meshes.new("AI_LIVE_GEOMETRY")
            mesh.from_pydata(verts, [], faces)
            mesh.update()
            bm.from_mesh(mesh)
            bpy.data.meshes.remove(mesh)
        elif geometry_type == 'TRIANGLE':
            half_size = settings.edit_triangle_size / 2.0
            verts = [(-half_size, -half_size, 0.0), (half_size, -half_size, 0.0), (0.0, half_size, 0.0)]
            bm_verts = [bm.verts.new(co) for co in verts]
            bm.faces.new(bm_verts)
        elif geometry_type == 'MONKEY':
            # Suzanne is generated by Blender's built-in primitive operator.
            # Restore the previous selection/active object after extracting its mesh.
            previous_active = bpy.context.view_layer.objects.active
            previous_selected = list(bpy.context.selected_objects)
            bpy.ops.mesh.primitive_monkey_add(location=(0.0, 0.0, 0.0))
            temp_obj = bpy.context.object
            monkey_mesh = temp_obj.data.copy()
            bpy.data.objects.remove(temp_obj, do_unlink=True)
            factor = settings.edit_monkey_size / 2.0
            for vertex in monkey_mesh.vertices:
                vertex.co *= factor
            monkey_mesh.update()
            for selected in bpy.context.selected_objects:
                selected.select_set(False)
            for selected in previous_selected:
                if selected.name in bpy.context.view_layer.objects:
                    selected.select_set(True)
            if previous_active and previous_active.name in bpy.context.view_layer.objects:
                bpy.context.view_layer.objects.active = previous_active
            bm.from_mesh(monkey_mesh)
            bpy.data.meshes.remove(monkey_mesh)
        else:
            return None

        mesh = bpy.data.meshes.new("AI_LIVE_GEOMETRY")
        bm.normal_update()
        bm.to_mesh(mesh)
        mesh.update()
        return mesh
    finally:
        bm.free()


def _rebuild_active_geometry(context, geometry_type):
    """Replace only active Mesh geometry; preserve object identity/transforms/materials."""
    global _REBUILDING_GEOMETRY, _SYNCING_SELECTION
    if _REBUILDING_GEOMETRY or context is None:
        return

    obj = get_selected_mesh_object(context)
    if obj is None or obj.mode != 'OBJECT':
        return

    settings = context.scene.ai_studio_settings
    if geometry_type not in {'CUBE', 'SPHERE', 'CYLINDER', 'CONE', 'TORUS', 'TRIANGLE', 'MONKEY'}:
        return

    _REBUILDING_GEOMETRY = True
    try:
        new_mesh = _build_live_mesh(geometry_type, settings)
        if new_mesh is None:
            return

        old_mesh = obj.data
        old_name = obj.name
        new_mesh.name = old_name + "_MESH"

        # Carry over material slots where possible.
        for slot in obj.material_slots:
            new_mesh.materials.append(slot.material)

        obj.data = new_mesh
        if old_mesh.users == 0:
            bpy.data.meshes.remove(old_mesh)

        if obj.get("ai_generated", False):
            obj["ai_type"] = geometry_type
            obj["ai_version"] = ADDON_VERSION
            obj["ai_author"] = "Yusuf KALDIR"

        if obj.get("ai_generated", False):
            if geometry_type == 'CUBE':
                obj["ai_cube_size"] = settings.edit_cube_size
            elif geometry_type == 'SPHERE':
                obj["ai_sphere_segments"] = settings.edit_sphere_segments
                obj["ai_sphere_ring_count"] = settings.edit_sphere_ring_count
                obj["ai_sphere_radius"] = settings.edit_sphere_radius
            elif geometry_type == 'CYLINDER':
                obj["ai_cylinder_vertices"] = settings.edit_cylinder_vertices
                obj["ai_cylinder_radius"] = settings.edit_cylinder_radius
                obj["ai_cylinder_depth"] = settings.edit_cylinder_depth
            elif geometry_type == 'CONE':
                obj["ai_cone_vertices"] = settings.edit_cone_vertices
                obj["ai_cone_radius1"] = settings.edit_cone_radius1
                obj["ai_cone_radius2"] = settings.edit_cone_radius2
                obj["ai_cone_depth"] = settings.edit_cone_depth
            elif geometry_type == 'TORUS':
                obj["ai_torus_major_segments"] = settings.edit_torus_major_segments
                obj["ai_torus_minor_segments"] = settings.edit_torus_minor_segments
                obj["ai_torus_major_radius"] = settings.edit_torus_major_radius
                obj["ai_torus_minor_radius"] = settings.edit_torus_minor_radius
            elif geometry_type == 'TRIANGLE':
                obj["ai_triangle_size"] = settings.edit_triangle_size
            elif geometry_type == 'MONKEY':
                obj["ai_monkey_size"] = settings.edit_monkey_size

        _set_editor_values_from_object(obj, settings)
        # Keep the chosen live geometry mode for ordinary (non-AI) Mesh objects too.
        _SYNCING_SELECTION = True
        try:
            settings.edit_geometry_type = geometry_type
        finally:
            _SYNCING_SELECTION = False
        settings.result = old_name + " geometry updated live (" + geometry_type + ")."
    except (ReferenceError, RuntimeError, TypeError, ValueError) as error:
        settings.result = "Geometry update error: " + str(error)
    finally:
        _REBUILDING_GEOMETRY = False


def update_selected_object_from_editor(self, context):
    """Apply transform fields immediately to the currently active Mesh."""
    if _SYNCING_SELECTION or _REBUILDING_GEOMETRY or context is None:
        return

    obj = get_selected_mesh_object(context)
    if obj is None or obj.mode != 'OBJECT':
        return

    settings = context.scene.ai_studio_settings
    dimensions = (
        settings.edit_dimension_x,
        settings.edit_dimension_y,
        settings.edit_dimension_z
    )
    location = (
        settings.edit_location_x,
        settings.edit_location_y,
        settings.edit_location_z
    )
    rotation = (
        settings.edit_rotation_x,
        settings.edit_rotation_y,
        settings.edit_rotation_z
    )

    if not all(math.isfinite(v) and v > 0.0 for v in dimensions):
        return
    if not all(math.isfinite(v) for v in location + rotation):
        return

    try:
        obj.dimensions = dimensions
        obj.location = location
        obj.rotation_euler = rotation
    except (ReferenceError, RuntimeError, TypeError):
        return


def update_selected_geometry_type(self, context):
    if _SYNCING_SELECTION or _REBUILDING_GEOMETRY or context is None:
        return
    geometry_type = context.scene.ai_studio_settings.edit_geometry_type
    if geometry_type in {'CUBE', 'SPHERE', 'CYLINDER', 'CONE', 'TORUS', 'TRIANGLE', 'MONKEY'}:
        _rebuild_active_geometry(context, geometry_type)


def update_cube_geometry_setting(self, context):
    if _SYNCING_SELECTION or _REBUILDING_GEOMETRY or context is None:
        return
    if context.scene.ai_studio_settings.edit_geometry_type == 'CUBE':
        _rebuild_active_geometry(context, 'CUBE')


def update_sphere_geometry_setting(self, context):
    if _SYNCING_SELECTION or _REBUILDING_GEOMETRY or context is None:
        return
    if context.scene.ai_studio_settings.edit_geometry_type == 'SPHERE':
        _rebuild_active_geometry(context, 'SPHERE')


def update_cylinder_geometry_setting(self, context):
    if _SYNCING_SELECTION or _REBUILDING_GEOMETRY or context is None:
        return
    if context.scene.ai_studio_settings.edit_geometry_type == 'CYLINDER':
        _rebuild_active_geometry(context, 'CYLINDER')


def update_cone_geometry_setting(self, context):
    if _SYNCING_SELECTION or _REBUILDING_GEOMETRY or context is None:
        return
    if context.scene.ai_studio_settings.edit_geometry_type == 'CONE':
        _rebuild_active_geometry(context, 'CONE')


def update_torus_geometry_setting(self, context):
    if _SYNCING_SELECTION or _REBUILDING_GEOMETRY or context is None:
        return
    if context.scene.ai_studio_settings.edit_geometry_type == 'TORUS':
        _rebuild_active_geometry(context, 'TORUS')


def update_triangle_geometry_setting(self, context):
    if _SYNCING_SELECTION or _REBUILDING_GEOMETRY or context is None:
        return
    if context.scene.ai_studio_settings.edit_geometry_type == 'TRIANGLE':
        _rebuild_active_geometry(context, 'TRIANGLE')


def update_monkey_geometry_setting(self, context):
    if _SYNCING_SELECTION or _REBUILDING_GEOMETRY or context is None:
        return
    if context.scene.ai_studio_settings.edit_geometry_type == 'MONKEY':
        _rebuild_active_geometry(context, 'MONKEY')


def sync_active_mesh_for_panel(context, settings):
    global _LAST_ACTIVE_OBJECT_POINTER
    active_obj = context.view_layer.objects.active
    pointer = active_obj.as_pointer() if active_obj is not None else None
    if pointer != _LAST_ACTIVE_OBJECT_POINTER:
        _LAST_ACTIVE_OBJECT_POINTER = pointer
        if active_obj is not None and active_obj.type == 'MESH':
            _set_editor_values_from_object(active_obj, settings)


# ==================================================
# 9. SCENE PROPERTIES
# ==================================================

class AIStudioProperties(bpy.types.PropertyGroup):
    command: bpy.props.StringProperty(
        name="AI Command",
        default=""
    )

    result: bpy.props.StringProperty(
        name="Result",
        default="AI Command Engine Ready"
    )

    interpretation: bpy.props.StringProperty(
        name="Gemini Interpretation",
        default="",
        description="Structured JSON interpretation returned by Gemini; execute it with the dedicated safe execution button"
    )

    history: bpy.props.StringProperty(
        name="Command History",
        default=""
    )

    show_help: bpy.props.BoolProperty(
        name="Show Help Guide",
        default=False
    )

    # Collapsible editor sections. They start closed to keep the panel compact.
    show_modeling_engine: bpy.props.BoolProperty(
        name="Modeling Engine",
        description="Expand or collapse the primitive modeling tools",
        default=False
    )
    show_model_settings: bpy.props.BoolProperty(
        name="Model Settings",
        description="Expand or collapse the settings used when creating new objects",
        default=False
    )
    show_general_settings: bpy.props.BoolProperty(name="General", default=True)
    show_sphere_settings: bpy.props.BoolProperty(name="Sphere Settings", default=False)
    show_cylinder_settings: bpy.props.BoolProperty(name="Cylinder Settings", default=False)
    show_cone_settings: bpy.props.BoolProperty(name="Cone Settings", default=False)
    show_torus_settings: bpy.props.BoolProperty(name="Torus Settings", default=False)
    show_command_history: bpy.props.BoolProperty(name="Command History", default=False)
    show_selected_mesh_editor: bpy.props.BoolProperty(
        name="Selected Mesh Editor",
        description="Expand or collapse the live editor for the active Mesh object",
        default=False
    )
    # General modeling settings
    default_object_size: bpy.props.FloatProperty(
        name="Default Object Size",
        description="Cube, triangle and monkey default size",
        default=2.0, min=0.1, max=1000.0
    )
    location_x: bpy.props.FloatProperty(name="Location X", default=0.0)
    location_y: bpy.props.FloatProperty(name="Location Y", default=0.0)
    location_z: bpy.props.FloatProperty(name="Location Z", default=0.0)

    # UV Sphere settings
    sphere_segments: bpy.props.IntProperty(
        name="Segments", default=32, min=3, max=512
    )
    sphere_ring_count: bpy.props.IntProperty(
        name="Ring Count", default=16, min=3, max=512
    )
    sphere_radius: bpy.props.FloatProperty(
        name="Radius", default=1.0, min=0.01, max=1000.0
    )

    # Selected object editor values
    edit_dimension_x: bpy.props.FloatProperty(name="Dimension X", default=2.0, min=0.001, max=100000.0, update=update_selected_object_from_editor)
    edit_dimension_y: bpy.props.FloatProperty(name="Dimension Y", default=2.0, min=0.001, max=100000.0, update=update_selected_object_from_editor)
    edit_dimension_z: bpy.props.FloatProperty(name="Dimension Z", default=2.0, min=0.001, max=100000.0, update=update_selected_object_from_editor)
    edit_location_x: bpy.props.FloatProperty(name="Location X", default=0.0, update=update_selected_object_from_editor)
    edit_location_y: bpy.props.FloatProperty(name="Location Y", default=0.0, update=update_selected_object_from_editor)
    edit_location_z: bpy.props.FloatProperty(name="Location Z", default=0.0, update=update_selected_object_from_editor)
    edit_rotation_x: bpy.props.FloatProperty(name="Rotation X", default=0.0, subtype='ANGLE', update=update_selected_object_from_editor)
    edit_rotation_y: bpy.props.FloatProperty(name="Rotation Y", default=0.0, subtype='ANGLE', update=update_selected_object_from_editor)
    edit_rotation_z: bpy.props.FloatProperty(name="Rotation Z", default=0.0, subtype='ANGLE', update=update_selected_object_from_editor)

    edit_geometry_type: bpy.props.EnumProperty(
        name="Geometry Type",
        description="Choose whether to preserve the current mesh or rebuild it as a supported primitive",
        items=[
            ('KEEP', "Keep Existing", "Do not replace the current mesh geometry"),
            ('CUBE', "Cube", "Rebuild the selected Mesh as a cube"),
            ('SPHERE', "UV Sphere", "Use live Sphere settings on the selected Mesh"),
            ('CYLINDER', "Cylinder", "Use live Cylinder settings on the selected Mesh"),
            ('CONE', "Cone", "Use live Cone settings on the selected Mesh"),
            ('TORUS', "Torus", "Use live Torus settings on the selected Mesh"),
            ('TRIANGLE', "Triangle", "Use live Triangle settings on the selected Mesh"),
            ('MONKEY', "Monkey (Suzanne)", "Use live Monkey settings on the selected Mesh")
        ],
        default='KEEP',
        update=update_selected_geometry_type
    )

    # Selected Mesh Editor geometry values are deliberately independent from
    # the creation settings above. Editing these never changes future defaults.
    edit_cube_size: bpy.props.FloatProperty(name="Cube Size", default=2.0, min=0.1, max=1000.0, update=update_cube_geometry_setting)
    edit_sphere_segments: bpy.props.IntProperty(name="Segments", default=32, min=3, max=512, update=update_sphere_geometry_setting)
    edit_sphere_ring_count: bpy.props.IntProperty(name="Ring Count", default=16, min=3, max=512, update=update_sphere_geometry_setting)
    edit_sphere_radius: bpy.props.FloatProperty(name="Radius", default=1.0, min=0.01, max=1000.0, update=update_sphere_geometry_setting)
    edit_cylinder_vertices: bpy.props.IntProperty(name="Vertices", default=32, min=3, max=512, update=update_cylinder_geometry_setting)
    edit_cylinder_radius: bpy.props.FloatProperty(name="Radius", default=1.0, min=0.01, max=1000.0, update=update_cylinder_geometry_setting)
    edit_cylinder_depth: bpy.props.FloatProperty(name="Depth", default=2.0, min=0.01, max=1000.0, update=update_cylinder_geometry_setting)
    edit_cone_vertices: bpy.props.IntProperty(name="Vertices", default=32, min=3, max=512, update=update_cone_geometry_setting)
    edit_cone_radius1: bpy.props.FloatProperty(name="Base Radius", default=1.0, min=0.0, max=1000.0, update=update_cone_geometry_setting)
    edit_cone_radius2: bpy.props.FloatProperty(name="Top Radius", default=0.0, min=0.0, max=1000.0, update=update_cone_geometry_setting)
    edit_cone_depth: bpy.props.FloatProperty(name="Depth", default=2.0, min=0.01, max=1000.0, update=update_cone_geometry_setting)
    edit_torus_major_segments: bpy.props.IntProperty(name="Major Segments", default=48, min=3, max=512, update=update_torus_geometry_setting)
    edit_torus_minor_segments: bpy.props.IntProperty(name="Minor Segments", default=12, min=3, max=512, update=update_torus_geometry_setting)
    edit_torus_major_radius: bpy.props.FloatProperty(name="Major Radius", default=1.0, min=0.01, max=1000.0, update=update_torus_geometry_setting)
    edit_torus_minor_radius: bpy.props.FloatProperty(name="Minor Radius", default=0.25, min=0.001, max=1000.0, update=update_torus_geometry_setting)
    edit_triangle_size: bpy.props.FloatProperty(name="Triangle Size", default=2.0, min=0.1, max=1000.0, update=update_triangle_geometry_setting)
    edit_monkey_size: bpy.props.FloatProperty(name="Monkey Size", default=2.0, min=0.1, max=1000.0, update=update_monkey_geometry_setting)

    # Creation-only geometry settings continue below and do not update an
    # already selected object.
    # Cylinder settings used only when creating a new cylinder.
    cylinder_vertices: bpy.props.IntProperty(
        name="Vertices", default=32, min=3, max=512
    )
    cylinder_radius: bpy.props.FloatProperty(
        name="Radius", default=1.0, min=0.01, max=1000.0
    )
    cylinder_depth: bpy.props.FloatProperty(
        name="Depth", default=2.0, min=0.01, max=1000.0
    )

    # Cone settings used only when creating a new cone.
    cone_vertices: bpy.props.IntProperty(name="Vertices", default=32, min=3, max=512)
    cone_radius1: bpy.props.FloatProperty(name="Base Radius", default=1.0, min=0.0, max=1000.0)
    cone_radius2: bpy.props.FloatProperty(name="Top Radius", default=0.0, min=0.0, max=1000.0)
    cone_depth: bpy.props.FloatProperty(name="Depth", default=2.0, min=0.01, max=1000.0)

    # Torus settings used only when creating a new torus.
    torus_major_segments: bpy.props.IntProperty(name="Major Segments", default=48, min=3, max=512)
    torus_minor_segments: bpy.props.IntProperty(name="Minor Segments", default=12, min=3, max=512)
    torus_major_radius: bpy.props.FloatProperty(name="Major Radius", default=1.0, min=0.01, max=1000.0)
    torus_minor_radius: bpy.props.FloatProperty(name="Minor Radius", default=0.25, min=0.001, max=1000.0)


# ==================================================
# 10. EXECUTE COMMAND
# ==================================================

class AIStudioExecute(bpy.types.Operator):
    bl_idname = "ai_studio.execute"
    bl_label = "Execute Command"

    def execute(self, context):
        settings = context.scene.ai_studio_settings
        command = settings.command.strip()

        try:
            result = execute_command(command)
        except Exception as error:
            result = "Hata: " + str(error)

        settings.result = result

        if command:
            add_command_history(settings, command, result)

        return {'FINISHED'}


# ==================================================
# 11. CLEAR HISTORY
# ==================================================

class AIStudioClearHistory(bpy.types.Operator):
    bl_idname = "ai_studio.clear_history"
    bl_label = "Clear History"

    def execute(self, context):
        context.scene.ai_studio_settings.history = ""
        return {'FINISHED'}


# ==================================================
# 12. CREATE PRIMITIVE BUTTON
# ==================================================

class AIStudioCreatePrimitive(bpy.types.Operator):
    bl_idname = "ai_studio.create_primitive"
    bl_label = "Create AI Object"

    object_type: bpy.props.EnumProperty(
        items=[
            ('CUBE', "Cube", "Create Cube"),
            ('SPHERE', "Sphere", "Create UV Sphere"),
            ('CYLINDER', "Cylinder", "Create Cylinder"),
            ('CONE', "Cone", "Create Cone"),
            ('TORUS', "Torus", "Create Torus"),
            ('TRIANGLE', "Triangle", "Create Triangle"),
            ('MONKEY', "Monkey", "Create Suzanne")
        ]
    )

    def execute(self, context):
        name = generate_object_name(self.object_type)
        obj = create_ai_primitive(self.object_type, name)

        if obj is None:
            self.report({'ERROR'}, "Object could not be created.")
            return {'CANCELLED'}

        self.report({'INFO'}, obj.name + " created")
        return {'FINISHED'}


# ==================================================
# 13. SELECTED MESH EDITOR
# ==================================================

class AIStudioRebuildSelectedPrimitive(bpy.types.Operator):
    bl_idname = "ai_studio.rebuild_selected_primitive"
    bl_label = "Rebuild Selected Geometry"
    bl_description = "Replace selected Mesh geometry with a UV Sphere or Cylinder using current primitive settings"

    primitive_type: bpy.props.EnumProperty(
        name="Primitive Type",
        items=[('SPHERE', "UV Sphere", "Replace geometry with a UV Sphere"),
               ('CYLINDER', "Cylinder", "Replace geometry with a Cylinder")]
    )

    def execute(self, context):
        obj = get_selected_mesh_object(context)
        if obj is None:
            self.report({'ERROR'}, "Select a Mesh object first.")
            return {'CANCELLED'}

        settings = context.scene.ai_studio_settings
        old_mesh = obj.data
        old_materials = [slot.material for slot in obj.material_slots]
        old_name = obj.name

        try:
            if self.primitive_type == 'SPHERE':
                bpy.ops.mesh.primitive_uv_sphere_add(
                    segments=settings.sphere_segments,
                    ring_count=settings.sphere_ring_count,
                    radius=settings.sphere_radius,
                    location=(0.0, 0.0, 0.0)
                )
            else:
                bpy.ops.mesh.primitive_cylinder_add(
                    vertices=settings.cylinder_vertices,
                    radius=settings.cylinder_radius,
                    depth=settings.cylinder_depth,
                    location=(0.0, 0.0, 0.0)
                )

            temporary = context.object
            new_mesh = temporary.data.copy()
            new_mesh.name = old_name + "_MESH"
            bpy.data.objects.remove(temporary, do_unlink=True)

            obj.data = new_mesh
            for material in old_materials:
                obj.data.materials.append(material)
            if old_mesh.users == 0:
                bpy.data.meshes.remove(old_mesh)

            context.view_layer.objects.active = obj
            obj.select_set(True)
            settings.result = old_name + " geometry rebuilt. Object transforms preserved."
            return {'FINISHED'}

        except Exception as error:
            self.report({'ERROR'}, "Geometry rebuild failed: " + str(error))
            return {'CANCELLED'}


# ==================================================
# 14. GEMINI API CONNECTION TEST
# ==================================================

GEMINI_DEFAULT_MODEL = "gemini-3.5-flash-lite"
GEMINI_AVAILABLE_MODELS = [(GEMINI_DEFAULT_MODEL, GEMINI_DEFAULT_MODEL, "Default Gemini model")]


def gemini_model_items(self, context):
    """Return the model list populated by the Refresh Gemini Models operator."""
    return GEMINI_AVAILABLE_MODELS


class AIStudioRefreshGeminiModels(bpy.types.Operator):
    bl_idname = "ai_studio.refresh_gemini_models"
    bl_label = "Refresh Gemini Models"
    bl_description = "Retrieve Gemini models available to this API key"

    def execute(self, context):
        global GEMINI_AVAILABLE_MODELS
        api_key = os.environ.get("GEMINI_API_KEY", "").strip()
        if not api_key:
            self.report({'ERROR'}, "GEMINI_API_KEY environment variable was not found. Set it in Windows and restart Blender.")
            return {'CANCELLED'}

        if not ensure_gemini_sdk_path():
            self.report({'ERROR'}, "Python user-site package folder is unavailable.")
            return {'CANCELLED'}

        try:
            from google import genai
            client = genai.Client(api_key=api_key)
            discovered = []
            for model in client.models.list():
                raw_name = getattr(model, "name", "") or ""
                model_name = raw_name.removeprefix("models/")
                if not model_name.startswith("gemini-"):
                    continue

                actions = getattr(model, "supported_actions", None)
                if actions is None:
                    actions = getattr(model, "supported_generation_methods", None)
                if actions and not any("generateContent" in str(action) for action in actions):
                    continue

                if model_name not in discovered:
                    discovered.append(model_name)

            discovered.sort()
            if GEMINI_DEFAULT_MODEL in discovered:
                discovered.remove(GEMINI_DEFAULT_MODEL)
                discovered.insert(0, GEMINI_DEFAULT_MODEL)
            if not discovered:
                self.report({'WARNING'}, "No Gemini models supporting text generation were returned by the API.")
                return {'CANCELLED'}

            GEMINI_AVAILABLE_MODELS = [
                (name, name, "Available through the configured Gemini API key")
                for name in discovered
            ]
            self.report({'INFO'}, "Gemini models refreshed: " + str(len(discovered)))
            print("3D AI STUDIO: Gemini models refreshed: " + ", ".join(discovered))
            return {'FINISHED'}

        except Exception as error:
            message = str(error).replace(api_key, "[REDACTED]")
            self.report({'ERROR'}, "Gemini model listing failed: " + message[:220])
            return {'CANCELLED'}


class AIStudioTestGeminiConnection(bpy.types.Operator):
    bl_idname = "ai_studio.test_gemini_connection"
    bl_label = "Test Gemini API Connection"
    bl_description = "Send a safe test prompt to Google Gemini and verify the API connection"

    def execute(self, context):
        api_key = os.environ.get("GEMINI_API_KEY", "").strip()
        if not api_key:
            self.report(
                {'ERROR'},
                "GEMINI_API_KEY environment variable was not found. Set it in Windows and restart Blender."
            )
            return {'CANCELLED'}

        if not ensure_gemini_sdk_path():
            self.report({'ERROR'}, "Python user-site package folder is unavailable.")
            return {'CANCELLED'}

        try:
            from google import genai
        except Exception as error:
            self.report({'ERROR'}, "Gemini SDK could not be imported: " + str(error))
            return {'CANCELLED'}

        try:
            client = genai.Client(api_key=api_key)
            response = client.models.generate_content(
                model=context.preferences.addons[__package__ or __name__].preferences.gemini_model,
                contents="Yanıt olarak yalnızca GEMINI API CONNECTION SUCCESS yaz."
            )
            response_text = getattr(response, "text", None)
            if not response_text or not response_text.strip():
                self.report({'ERROR'}, "Gemini responded, but the response was empty.")
                return {'CANCELLED'}

            selected_model = context.preferences.addons[__package__ or __name__].preferences.gemini_model
            self.report({'INFO'}, "Gemini API connection successful | Model: " + selected_model)
            print("3D AI STUDIO: GEMINI API CONNECTION SUCCESS | Model: " + selected_model)
            return {'FINISHED'}

        except Exception as error:
            # Never include or print the API key in error messages.
            message = str(error).replace(api_key, "[REDACTED]")
            self.report({'ERROR'}, "Gemini API connection failed: " + message[:220])
            return {'CANCELLED'}


class AIStudioInterpretCommand(bpy.types.Operator):
    bl_idname = "ai_studio.interpret_command"
    bl_label = "Interpret with Gemini"
    bl_description = "Interpret the Turkish natural-language command with Gemini without executing it"

    def execute(self, context):
        settings = context.scene.ai_studio_settings
        command = settings.command.strip()
        if not command:
            self.report({'ERROR'}, "Önce bir doğal dil komutu girin.")
            return {'CANCELLED'}

        api_key = os.environ.get("GEMINI_API_KEY", "").strip()
        if not api_key:
            self.report({'ERROR'}, "GEMINI_API_KEY bulunamadı. Windows ortam değişkenini kontrol edin.")
            return {'CANCELLED'}

        if not ensure_gemini_sdk_path():
            self.report({'ERROR'}, "Python user-site package folder is unavailable.")
            return {'CANCELLED'}

        try:
            from google import genai
        except Exception as error:
            self.report({'ERROR'}, "Gemini SDK could not be imported: " + str(error))
            return {'CANCELLED'}

        active = context.view_layer.objects.active
        active_name = active.name if active is not None else None
        active_type = active.type if active is not None else None

        prompt = """
Sen Blender 5.3 için 3D AI STUDIO adlı bir eklentinin doğal dil komut yorumlama katmanısın.
Kullanıcının Türkçe komutunu YALNIZCA yapılandırılmış JSON verisine dönüştür.
Bu aşamada hiçbir Blender işlemi yapma ve komutu çalıştırma.

Desteklenen action değerleri:
- create: yeni nesne oluşturma
- select: nesne seçme
- move: nesneyi belirli konuma taşıma
- resize: nesnenin boyutlarını X Y Z olarak ayarlama
- rename: nesnenin adını değiştirme
- delete: hedef nesneyi silme
- duplicate: hedef nesneyi kopyalama
- duplicate_move: hedef nesneyi kopyalayıp belirtilen konum farkıyla taşıma
- rotate: hedef nesneyi derece cinsinden döndürme
- hide: hedef nesneyi görünümde gizleme
- unhide: hedef nesneyi görünür yapma
- focus: görünümü hedef nesneye odaklama
- info: hedef nesnenin türünü ve temel bilgilerini gösterme
- count: sahnedeki nesne sayılarını raporlama
- list: sahnedeki nesne adlarını listeleme
- join: birden fazla Mesh nesnesini birleştirme
- separate: Mesh nesnesini gevşek parçalara veya seçili geometriye göre ayırma
- shade_smooth: yumuşak gölgelendirme
- apply_transform: seçilen dönüşümleri uygulama
- reset_transform: dönüşümleri sıfırlama
- set_origin: origin noktasını ayarlama
- mirror: X/Y/Z ekseninde aynalama
- set_dimensions: nesne boyutlarını ayarlama
- move_to_collection: nesneyi aktif koleksiyona taşıma
- create_collection: yeni koleksiyon oluşturma
- set_parent: nesneye üst nesne (parent) atama
- clear_parent: nesnenin parent bağlantısını kaldırma
- add_modifier: nesneye modifier ekleme
- apply_modifier: modifier uygulama
- remove_modifier: modifier kaldırma
- set_modifier_property: modifier ayarını değiştirme
- set_viewport_visibility: görünümde görünürlüğü ayarlama
- set_render_visibility: render görünürlüğünü ayarlama
- rename_collection: koleksiyon adını değiştirme
- delete_collection: boş koleksiyonu silme
- create_material: yeni malzeme oluşturma
- assign_material: malzemeyi hedef nesneye atama
- remove_material_slot: hedef nesneden malzeme yuvası kaldırma
- rename_material: malzeme adını değiştirme
- set_base_color: Principled BSDF ana rengini ayarlama
- set_metallic: metalik değerini ayarlama
- set_roughness: pürüzlülük değerini ayarlama
- set_emission_color: emisyon rengini ayarlama
- set_emission_strength: emisyon gücünü ayarlama
- list_materials: sahnedeki malzemeleri listeleme
- duplicate_material: malzemeyi çoğaltma
- delete_material: malzemeyi silme
- copy_material_to_selected_objects: hedef nesnenin malzemesini seçili Mesh nesnelerine kopyalama
- set_subsurface_weight: yüzey altı saçılma ağırlığını ayarlama
- set_subsurface_radius: yüzey altı saçılma yarıçapını ayarlama
- set_transmission_weight: ışık geçirgenliğini ayarlama
- set_coat_weight: üst kaplama ağırlığını ayarlama
- set_coat_roughness: üst kaplama pürüzlülüğünü ayarlama
- set_ior: kırılma indisini ayarlama
- set_viewport_display_color: viewport malzeme rengini ayarlama
Mesh modelleme komutlarında cuts, segments, amount, thickness ve depth parametrelerini ilgili işleme göre kullan. knife_cut ve bisect_mesh için plane_co ve plane_no üçer sayısal değer içermelidir. UV işlemlerinde uv_margin kullanılır. Seam ve Sharp işlemleri seçili kenarlara uygulanır; Edge Crease, Vertex Crease ve Bevel Weight için weight 0-1 aralığında olmalıdır. Modifier türleri arasında EDGE_SPLIT, WELD, WEIGHTED_NORMAL, CORRECTIVE_SMOOTH ve LAPLACIANSMOOTH desteklenir.
ÖNEMLİ MESH KOMUTU KURALLARI: Kullanıcı desteklenen bir modelleme işlemi istiyorsa action alanına kesinlikle unknown yazma; uygun desteklenen action değerini seç. Örneğin 'uzat', 'dışarı çıkar', 'extrude' = extrude_mesh; 'içe doğru yüzey oluştur' = inset_faces; 'kenarları yuvarla' = bevel_geometry; 'böl/alt bölümlere ayır' = subdivide_mesh. Mesh komutlarında kullanıcıdan Vertex/Edge/Face seçmesini isteme. selection_mode alanında işlem için gereken türü belirle: VERT, EDGE, FACE veya ALL. selection_region alanında hedef bölgeyi belirt: TOP, BOTTOM, LEFT, RIGHT, FRONT, BACK, BOUNDARY veya ALL. 'üst yüzey' ifadesi FACE ve TOP olmalıdır. 'seçili' ifadesi varsa mevcut seçimi korumak için selection_region SELECTED kullan. Tüm nesneye uygulanan işlemlerde ALL kullan. Kullanıcı Object Mode'da olsa bile uygulama Edit Mode'a otomatik geçecektir. Yeni mesh action'ları: extrude_mesh, inset_faces, bevel_geometry, subdivide_mesh, loop_cut, knife_cut, bisect_mesh, merge_by_distance, merge_at_center, dissolve_vertices, dissolve_edges, dissolve_faces, fill_holes, grid_fill, bridge_edge_loops, poke_faces, triangulate_faces, recalculate_normals, flip_normals ve smooth_vertices ilgili Edit Mode modelleme işlemlerini uygular. UV action'ları smart_uv_project, cube_projection, cylinder_projection, sphere_projection, unwrap_uv, pack_uv_islands, average_islands_scale ve minimize_uv_stretch işlemleridir. Veri action'ları mark_seams, clear_seams, mark_sharp_edges, clear_sharp_edges, set_edge_crease, set_vertex_crease ve set_bevel_weight işlemleridir. Seçim gerektiren işlemlerde kullanıcı tarafından seçilmiş geometriyi kullan.\nMalzeme işlemlerinde material_name alanını kullan. Yeni malzeme oluşturma için material_name yeni ad, duplicate_material için material_name kaynak ve new_name kopya adı, rename_material için material_name mevcut ad ve new_name yeni ad olmalıdır. assign_material için material_name belirtilmelidir. Malzeme rengi ve viewport rengi material_color alanında [R,G,B,A] biçiminde 0-1 aralığında dört sayı olmalıdır. metallic, roughness, emission_strength, subsurface_weight, transmission_weight, coat_weight, coat_roughness ve ior alanları sayısal olmalıdır. remove_material_slot için material_slot_index belirtilirse sıfır tabanlı yuvayı kaldırır, null ise son yuvayı kaldırır. set_* malzeme ayarlarında material_name belirtilmezse hedef nesnenin aktif malzemesi kullanılır. delete_material yalnızca belirtilen malzemeyi datablock'tan kaldırır. copy_material_to_selected_objects hedef nesnenin ilk malzemesini seçili Mesh nesnelerine ekler.
set_parent için parent_object alanına üst nesnenin tam adını yaz. clear_parent için hedef nesne yeterlidir.
add_modifier için modifier_type alanını desteklenen türlerden seç: BEVEL, SUBSURF, SOLIDIFY, ARRAY, MIRROR, BOOLEAN, DECIMATE, REMESH, WIREFRAME.
apply_modifier ve remove_modifier için modifier_name belirtilebilir; belirtilmezse son modifier kullanılır.
set_modifier_property için modifier_name, modifier_property ve modifier_value alanlarını doldur.
set_viewport_visibility ve set_render_visibility için visible true veya false olmalıdır.
rename_collection için collection_name mevcut adı, new_name yeni adı belirtir. delete_collection yalnızca boş koleksiyonu siler.
- unknown: desteklenmeyen veya belirsiz komut

create için object_type şu değerlerden biri olmalı: CUBE, SPHERE, CYLINDER, CONE, TORUS, TRIANGLE, MONKEY.
Nesne gerektiren action'larda target_object mümkünse nesne adı olmalı. Kullanıcı 'seçili nesne' diyorsa target_object değerini null bırak ve target='ACTIVE_OBJECT' kullan.
location, dimensions, rotation ve offset alanlarında sayısal değerler sayı olmalı; belirtilmeyen değerler null olmalı.
rotate için rotation değerleri derece cinsindendir. duplicate_move için offset kopyanın mevcut konumuna eklenecek farktır. join için target_objects listesine birleştirilecek en az iki Mesh nesnesinin tam adını yaz. separate için kullanıcı seçili geometriyi ayırmak istiyorsa separate_mode değerini SELECTED, bağlantısız parçaları ayırmak istiyorsa LOOSE olarak ayarla. mirror için axis alanını X, Y veya Z yap. set_origin için origin_type alanını uygun değerle doldur. create_collection için collection_name kullan.

Çıktı TAM OLARAK şu JSON alanlarını içermeli:
{
  "action": "create|select|move|resize|rename|delete|duplicate|duplicate_move|rotate|hide|unhide|focus|info|count|list|join|separate|shade_smooth|apply_transform|reset_transform|set_origin|mirror|set_dimensions|move_to_collection|create_collection|set_parent|clear_parent|add_modifier|apply_modifier|remove_modifier|set_modifier_property|set_viewport_visibility|set_render_visibility|rename_collection|delete_collection|create_material|assign_material|remove_material_slot|rename_material|set_base_color|set_metallic|set_roughness|set_emission_color|set_emission_strength|list_materials|duplicate_material|delete_material|copy_material_to_selected_objects|set_subsurface_weight|set_subsurface_radius|set_transmission_weight|set_coat_weight|set_coat_roughness|set_ior|set_viewport_display_color|extrude_mesh|inset_faces|bevel_geometry|subdivide_mesh|loop_cut|knife_cut|bisect_mesh|merge_by_distance|merge_at_center|dissolve_vertices|dissolve_edges|dissolve_faces|fill_holes|grid_fill|bridge_edge_loops|poke_faces|triangulate_faces|recalculate_normals|flip_normals|smooth_vertices|smart_uv_project|cube_projection|cylinder_projection|sphere_projection|unwrap_uv|pack_uv_islands|average_islands_scale|minimize_uv_stretch|mark_seams|clear_seams|mark_sharp_edges|clear_sharp_edges|set_edge_crease|set_vertex_crease|set_bevel_weight|unknown",
  "target": "ACTIVE_OBJECT|NAMED_OBJECT|NONE",
  "target_object": "... veya null",
  "object_type": "CUBE|SPHERE|CYLINDER|CONE|TORUS|TRIANGLE|MONKEY veya null",
  "location": {"x": number_or_null, "y": number_or_null, "z": number_or_null},
  "dimensions": {"x": number_or_null, "y": number_or_null, "z": number_or_null},
  "rotation": {"x": number_or_null, "y": number_or_null, "z": number_or_null},
  "offset": {"x": number_or_null, "y": number_or_null, "z": number_or_null},
  "target_objects": ["NesneA", "NesneB"],
  "axis": "X|Y|Z",
  "separate_mode": "LOOSE|SELECTED",
  "origin_type": "ORIGIN_GEOMETRY|ORIGIN_CURSOR|ORIGIN_CENTER_OF_MASS|ORIGIN_CENTER_OF_VOLUME",
  "collection_name": "Koleksiyon adı veya null",
  "parent_object": "Parent nesne adı veya null",
  "modifier_type": "BEVEL|SUBSURF|SOLIDIFY|ARRAY|MIRROR|BOOLEAN|DECIMATE|REMESH|WIREFRAME|EDGE_SPLIT|WELD|WEIGHTED_NORMAL|CORRECTIVE_SMOOTH|LAPLACIANSMOOTH veya null",
  "modifier_name": "Modifier adı veya null",
  "modifier_property": "Modifier ayar özelliği veya null",
  "modifier_value": "Sayı, metin veya boolean değer veya null",
  "selection_mode": "VERT|EDGE|FACE|ALL", "selection_region": "TOP|BOTTOM|LEFT|RIGHT|FRONT|BACK|BOUNDARY|ALL|SELECTED",\n  "cuts": 1, "segments": 1, "amount": 0.1, "thickness": 0.1, "depth": 0.0,
  "plane_co": [0.0, 0.0, 0.0], "plane_no": [0.0, 0.0, 1.0], "fill": false,
  "clear_inner": false, "clear_outer": false, "use_verts": false, "uv_margin": 0.02, "weight": 0.0,
  "material_name": "Malzeme adı veya null",
  "material_color": [0.8, 0.8, 0.8, 1.0],
  "metallic": 0.0,
  "roughness": 0.5,
  "emission_strength": 0.0,
  "subsurface_weight": 0.0,
  "subsurface_radius": [1.0, 0.2, 0.1],
  "transmission_weight": 0.0,
  "coat_weight": 0.0,
  "coat_roughness": 0.03,
  "ior": 1.45,
  "material_slot_index": null,
  "visible": true,
  "apply_location": true,
  "apply_rotation": true,
  "apply_scale": true,
  "new_name": "... veya null",
  "confidence": number,
  "explanation_tr": "kısa Türkçe açıklama"
}
JSON dışında hiçbir metin yazma.

Mevcut aktif nesne bilgisi:
active_object_name = %s
active_object_type = %s

Kullanıcı komutu:
%s
""" % (json.dumps(active_name, ensure_ascii=False), json.dumps(active_type), command)

        try:
            preferences = context.preferences.addons[__package__ or __name__].preferences
            selected_model = preferences.gemini_model
            client = genai.Client(api_key=api_key)
            response = client.models.generate_content(
                model=selected_model,
                contents=prompt
            )
            response_text = getattr(response, "text", "") or ""
            cleaned = response_text.strip()
            if cleaned.startswith("```"):
                lines = cleaned.splitlines()
                if lines and lines[0].startswith("```"):
                    lines = lines[1:]
                if lines and lines[-1].strip() == "```":
                    lines = lines[:-1]
                cleaned = "\n".join(lines).strip()

            data = json.loads(cleaned)
            required = {
                "action", "target", "target_object", "object_type",
                "location", "dimensions", "new_name", "confidence", "explanation_tr"
            }
            if not required.issubset(data.keys()):
                raise ValueError("Gemini JSON alanları eksik.")

            allowed_actions = {"create", "select", "move", "resize", "rename", "delete", "duplicate", "duplicate_move", "rotate", "hide", "unhide", "focus", "info", "count", "list", "join", "separate", "shade_smooth", "apply_transform", "reset_transform", "set_origin", "mirror", "set_dimensions", "move_to_collection", "create_collection", "set_parent", "clear_parent", "add_modifier", "apply_modifier", "remove_modifier", "set_modifier_property", "set_viewport_visibility", "set_render_visibility", "rename_collection", "delete_collection", "create_material", "assign_material", "remove_material_slot", "rename_material", "set_base_color", "set_metallic", "set_roughness", "set_emission_color", "set_emission_strength", "list_materials", "duplicate_material", "delete_material", "copy_material_to_selected_objects", "set_subsurface_weight", "set_subsurface_radius", "set_transmission_weight", "set_coat_weight", "set_coat_roughness", "set_ior", "set_viewport_display_color", "extrude_mesh", "inset_faces", "bevel_geometry", "subdivide_mesh", "loop_cut", "knife_cut", "bisect_mesh", "merge_by_distance", "merge_at_center", "dissolve_vertices", "dissolve_edges", "dissolve_faces", "fill_holes", "grid_fill", "bridge_edge_loops", "poke_faces", "triangulate_faces", "recalculate_normals", "flip_normals", "smooth_vertices", "smart_uv_project", "cube_projection", "cylinder_projection", "sphere_projection", "unwrap_uv", "pack_uv_islands", "average_islands_scale", "minimize_uv_stretch", "mark_seams", "clear_seams", "mark_sharp_edges", "clear_sharp_edges", "set_edge_crease", "set_vertex_crease", "set_bevel_weight", "unknown"}
            if data["action"] not in allowed_actions:
                raise ValueError("Geçersiz action değeri: " + str(data["action"]))
            # Gemini bazen desteklenen mesh fiillerini unknown olarak döndürebilir.
            # Kullanıcı komutundaki açık anahtar sözcüklerle güvenli eşleme yap.
            if data["action"] == "unknown":
                command_lower = command.casefold()
                fallback_map = (
                    (("extrude_mesh", ("extrude", "uzat", "dışarı çıkar", "disari cikar")), "extrude_mesh"),
                    (("inset_faces", ("inset", "içe al", "ice al", "içeri doğru yüzey")), "inset_faces"),
                    (("bevel_geometry", ("bevel", "pah", "yuvarla", "köşeleri yumuşat")), "bevel_geometry"),
                    (("subdivide_mesh", ("subdivide", "böl", "bol", "alt bölümlere")), "subdivide_mesh"),
                    (("loop_cut", ("loop cut", "döngü kes", "dongu kes")), "loop_cut"),
                    (("bisect_mesh", ("bisect", "kesit al", "düzlemle kes", "duzlemle kes")), "bisect_mesh"),
                    (("merge_by_distance", ("merge by distance", "mesafeye göre birleştir", "mesafeye gore birlestir")), "merge_by_distance"),
                    (("recalculate_normals", ("normalleri yeniden hesapla", "recalculate normals")), "recalculate_normals"),
                    (("flip_normals", ("normalleri ters çevir", "normalleri ters cevir", "flip normals")), "flip_normals"),
                )
                for _needles, _mapped_action in fallback_map:
                    if any(needle in command_lower for needle in _needles[1]):
                        data["action"] = _mapped_action
                        break
            if not isinstance(data["confidence"], (int, float)):
                raise ValueError("confidence sayısal olmalı.")
            if not isinstance(data["explanation_tr"], str):
                raise ValueError("explanation_tr metin olmalı.")

            settings.interpretation = json.dumps(data, ensure_ascii=False, indent=2)
            settings.result = "Gemini komutu yorumladı; henüz Blender'da çalıştırılmadı."
            self.report({'INFO'}, "Gemini command interpretation successful | Model: " + selected_model)
            print("3D AI STUDIO: Gemini interpretation successful")
            return {'FINISHED'}

        except json.JSONDecodeError as error:
            settings.interpretation = "Gemini JSON parse error: " + str(error) + "\n\nRaw response:\n" + response_text[:3000]
            self.report({'ERROR'}, "Gemini geçerli JSON döndürmedi.")
            return {'CANCELLED'}
        except Exception as error:
            message = str(error).replace(api_key, "[REDACTED]")
            settings.interpretation = "Interpretation error: " + message[:1000]
            self.report({'ERROR'}, "Gemini command interpretation failed: " + message[:220])
            return {'CANCELLED'}


# ==================================================
# 14. EXECUTE GEMINI INTERPRETATION SAFELY
# ==================================================

class AIStudioExecuteInterpretation(bpy.types.Operator):
    bl_idname = "ai_studio.execute_interpretation"
    bl_label = "Execute AI Interpretation"
    bl_description = "Execute the validated Gemini interpretation using the supported Blender operations"

    def execute(self, context):
        settings = context.scene.ai_studio_settings
        raw = settings.interpretation.strip()
        if not raw:
            self.report({'ERROR'}, "Önce Gemini ile bir komut yorumlayın.")
            return {'CANCELLED'}

        try:
            data = json.loads(raw)
        except Exception as error:
            settings.result = "Hata: Yorumlama verisi geçerli JSON değil: " + str(error)
            self.report({'ERROR'}, settings.result[:220])
            return {'CANCELLED'}

        if not isinstance(data, dict):
            settings.result = "Hata: Yorumlama verisi JSON nesnesi olmalı."
            self.report({'ERROR'}, settings.result)
            return {'CANCELLED'}

        action = str(data.get("action", "unknown")).lower()
        allowed_types = {"CUBE", "SPHERE", "CYLINDER", "CONE", "TORUS", "TRIANGLE", "MONKEY"}

        def get_vector(key):
            value = data.get(key)
            if not isinstance(value, dict):
                raise ValueError(key + " alanı geçersiz.")
            result = {}
            for axis in "xyz":
                component = value.get(axis)
                if component is None:
                    result[axis] = None
                elif isinstance(component, (int, float)) and math.isfinite(float(component)):
                    result[axis] = float(component)
                else:
                    raise ValueError(key + "." + axis + " sayısal veya null olmalı.")
            return result

        def resolve_target(allow_hidden_fallback=False):
            target = str(data.get("target", "NONE")).upper()
            target_name = data.get("target_object")
            if target == "ACTIVE_OBJECT":
                obj = context.view_layer.objects.active
                # Gizlenmiş nesne aktif nesne olmaktan çıkmışsa,
                # yalnızca tek bir gizli Mesh varsa güvenli biçimde onu hedefle.
                if obj is None and allow_hidden_fallback:
                    hidden_meshes = [
                        item for item in context.scene.objects
                        if item.type == 'MESH' and item.hide_get()
                    ]
                    if len(hidden_meshes) == 1:
                        obj = hidden_meshes[0]
                    elif len(hidden_meshes) > 1:
                        raise ValueError(
                            "Birden fazla gizli Mesh nesnesi var. Lütfen gösterilecek nesnenin adını belirtin."
                        )
            elif target == "NAMED_OBJECT":
                if not isinstance(target_name, str) or not target_name.strip():
                    raise ValueError("Hedef nesne adı belirtilmemiş.")
                obj = bpy.data.objects.get(target_name.strip())
            elif target == "NONE" and allow_hidden_fallback:
                obj = None
            else:
                raise ValueError("Bu işlem için hedef nesne ACTIVE_OBJECT veya NAMED_OBJECT olmalı.")
            if obj is None and allow_hidden_fallback:
                hidden_meshes = [
                    item for item in context.scene.objects
                    if item.type == 'MESH' and item.hide_get()
                ]
                if len(hidden_meshes) == 1:
                    obj = hidden_meshes[0]
                elif len(hidden_meshes) > 1:
                    raise ValueError(
                        "Birden fazla gizli Mesh nesnesi var. Lütfen gösterilecek nesnenin adını belirtin."
                    )
            if obj is None:
                raise ValueError("Hedef nesne bulunamadı.")
            if obj.type != 'MESH':
                raise ValueError("Bu sürümde hedef nesne Mesh olmalı.")
            return obj

        try:
            if action == "create":
                object_type = str(data.get("object_type") or "").upper()
                if object_type not in allowed_types:
                    raise ValueError("Desteklenmeyen nesne türü: " + object_type)
                location = get_vector("location")
                dimensions = get_vector("dimensions")
                supplied_dimensions = [dimensions[a] for a in "xyz" if dimensions[a] is not None]
                if any(value <= 0 for value in supplied_dimensions):
                    raise ValueError("Nesne boyutları sıfırdan büyük olmalı.")
                name = generate_object_name(object_type)
                obj = create_ai_primitive(object_type, name)
                if obj is None:
                    raise RuntimeError("Blender nesneyi oluşturamadı.")
                if any(location[a] is not None for a in "xyz"):
                    current = tuple(float(v) for v in obj.location)
                    obj.location = tuple(location[a] if location[a] is not None else current[i] for i, a in enumerate("xyz"))
                if any(dimensions[a] is not None for a in "xyz"):
                    current = tuple(float(v) for v in obj.dimensions)
                    new_dimensions = tuple(dimensions[a] if dimensions[a] is not None else current[i] for i, a in enumerate("xyz"))
                    if min(new_dimensions) <= 0:
                        raise ValueError("Nesne boyutları sıfırdan büyük olmalı.")
                    obj.dimensions = new_dimensions
                bpy.ops.object.select_all(action='DESELECT')
                obj.select_set(True)
                context.view_layer.objects.active = obj
                result = obj.name + " Blender sahnesinde oluşturuldu."

            elif action == "select":
                obj = resolve_target()
                bpy.ops.object.select_all(action='DESELECT')
                obj.select_set(True)
                context.view_layer.objects.active = obj
                result = obj.name + " seçildi."

            elif action == "move":
                obj = resolve_target()
                location = get_vector("location")
                if all(location[a] is None for a in "xyz"):
                    raise ValueError("Taşıma için en az bir konum değeri gerekli.")
                current = tuple(float(v) for v in obj.location)
                obj.location = tuple(location[a] if location[a] is not None else current[i] for i, a in enumerate("xyz"))
                result = obj.name + " yeni konumuna taşındı."

            elif action == "resize":
                obj = resolve_target()
                dimensions = get_vector("dimensions")
                if all(dimensions[a] is None for a in "xyz"):
                    raise ValueError("Boyutlandırma için en az bir boyut değeri gerekli.")
                current = tuple(float(v) for v in obj.dimensions)
                new_dimensions = tuple(dimensions[a] if dimensions[a] is not None else current[i] for i, a in enumerate("xyz"))
                if min(new_dimensions) <= 0:
                    raise ValueError("Nesne boyutları sıfırdan büyük olmalı.")
                obj.dimensions = new_dimensions
                result = obj.name + " boyutlandırıldı."

            elif action == "rename":
                obj = resolve_target()
                new_name = data.get("new_name")
                if not isinstance(new_name, str) or not new_name.strip():
                    raise ValueError("Yeni nesne adı belirtilmemiş.")
                obj.name = new_name.strip()[:63]
                result = "Nesnenin adı " + obj.name + " olarak değiştirildi."

            elif action == "delete":
                obj = resolve_target()
                object_name = obj.name
                bpy.data.objects.remove(obj, do_unlink=True)
                result = object_name + " silindi."

            elif action in {"duplicate", "duplicate_move"}:
                obj = resolve_target()
                offset = None
                if action == "duplicate_move":
                    offset = get_vector("offset")
                    if all(offset[axis] is None for axis in "xyz"):
                        raise ValueError("Kopyayı taşımak için offset alanında en az bir eksen değeri gerekli.")
                new_obj = obj.copy()
                if obj.data is not None:
                    new_obj.data = obj.data.copy()
                linked_collections = list(obj.users_collection)
                for collection in linked_collections:
                    collection.objects.link(new_obj)
                if not linked_collections:
                    context.scene.collection.objects.link(new_obj)
                new_obj.name = obj.name + "_Copy"
                if action == "duplicate_move":
                    new_obj.location = tuple(
                        float(obj.location[i]) + (offset[axis] if offset[axis] is not None else 0.0)
                        for i, axis in enumerate("xyz")
                    )
                bpy.ops.object.select_all(action='DESELECT')
                new_obj.select_set(True)
                context.view_layer.objects.active = new_obj
                result = obj.name + " kopyalandı: " + new_obj.name
                if action == "duplicate_move":
                    result += " (belirtilen konum farkı uygulandı)."

            elif action == "rotate":
                obj = resolve_target()
                rotation = get_vector("rotation")
                if all(rotation[axis] is None for axis in "xyz"):
                    raise ValueError("Döndürme için en az bir eksen açısı gerekli.")
                obj.rotation_mode = 'XYZ'
                obj.rotation_euler = tuple(
                    float(obj.rotation_euler[i]) + math.radians(rotation[axis] if rotation[axis] is not None else 0.0)
                    for i, axis in enumerate("xyz")
                )
                result = obj.name + " döndürüldü."

            elif action == "hide":
                obj = resolve_target()
                obj.hide_set(True)
                result = obj.name + " görünümde gizlendi."

            elif action == "unhide":
                obj = resolve_target(allow_hidden_fallback=True)
                obj.hide_set(False)
                result = obj.name + " görünür hâle getirildi."

            elif action == "focus":
                obj = resolve_target()
                bpy.ops.object.select_all(action='DESELECT')
                obj.select_set(True)
                context.view_layer.objects.active = obj
                focused = False
                if context.screen is not None:
                    for area in context.screen.areas:
                        if area.type == 'VIEW_3D':
                            region = next((item for item in area.regions if item.type == 'WINDOW'), None)
                            if region is not None:
                                with context.temp_override(area=area, region=region):
                                    bpy.ops.view3d.view_selected(use_all_regions=False)
                                focused = True
                                break
                if not focused:
                    raise RuntimeError("3D View alanı bulunamadı; nesne seçildi ancak görünüm odaklanamadı.")
                result = obj.name + " seçildi ve görünüm nesneye odaklandı."

            elif action == "info":
                obj = resolve_target()
                loc = tuple(round(float(value), 4) for value in obj.location)
                dims = tuple(round(float(value), 4) for value in obj.dimensions)
                rot = tuple(round(math.degrees(float(value)), 2) for value in obj.rotation_euler)
                result = (
                    "Nesne: " + obj.name +
                    " | Tür: " + obj.type +
                    " | Konum: " + str(loc) +
                    " | Boyut: " + str(dims) +
                    " | Dönüş (derece): " + str(rot)
                )

            elif action == "count":
                scene_objects = list(context.scene.objects)
                mesh_count = sum(1 for item in scene_objects if item.type == 'MESH')
                camera_count = sum(1 for item in scene_objects if item.type == 'CAMERA')
                light_count = sum(1 for item in scene_objects if item.type == 'LIGHT')
                result = (
                    "Sahne nesne sayısı: " + str(len(scene_objects)) +
                    " | Mesh: " + str(mesh_count) +
                    " | Kamera: " + str(camera_count) +
                    " | Işık: " + str(light_count)
                )

            elif action == "list":
                names = sorted(item.name for item in context.scene.objects)
                result = "Sahnedeki nesneler (" + str(len(names)) + "): " + (", ".join(names) if names else "Yok")

            elif action == "join":
                names = data.get("target_objects")
                if not isinstance(names, list) or len(names) < 2:
                    raise ValueError("Birleştirme için en az iki nesne adı gerekli.")
                objects = []
                for name in names:
                    item = bpy.data.objects.get(str(name))
                    if item is None or item.type != "MESH" or item.name not in context.scene.objects:
                        raise ValueError("Mesh nesnesi bulunamadı: " + str(name))
                    objects.append(item)
                if len({item.as_pointer() for item in objects}) != len(objects):
                    raise ValueError("Aynı nesne birden fazla kez listelenemez.")
                bpy.ops.object.select_all(action="DESELECT")
                for item in objects: item.select_set(True)
                context.view_layer.objects.active = objects[0]
                bpy.ops.object.join()
                result = objects[0].name + " nesnesinde " + str(len(objects)) + " Mesh birleştirildi."

            elif action == "separate":
                obj = resolve_target()
                mode = str(data.get("separate_mode") or "LOOSE").upper()
                if mode not in {"LOOSE", "SELECTED"}: raise ValueError("Separate modu LOOSE veya SELECTED olmalı.")
                bpy.ops.object.select_all(action="DESELECT")
                obj.select_set(True)
                context.view_layer.objects.active = obj
                bpy.ops.object.mode_set(mode="EDIT")
                try: bpy.ops.mesh.separate(type=mode)
                finally:
                    if obj.mode != "OBJECT": bpy.ops.object.mode_set(mode="OBJECT")
                result = obj.name + (" seçili geometriye göre ayrıldı." if mode == "SELECTED" else " bağlantısız parçalara göre ayrıldı.")

            elif action == "shade_smooth":
                obj = resolve_target()
                for polygon in obj.data.polygons: polygon.use_smooth = True
                result = obj.name + " yüzeylerine Shade Smooth uygulandı."

            elif action == "apply_transform":
                obj = resolve_target()
                flags = (bool(data.get("apply_location", True)), bool(data.get("apply_rotation", True)), bool(data.get("apply_scale", True)))
                if not any(flags): raise ValueError("En az bir dönüşüm türü seçilmelidir.")
                bpy.ops.object.select_all(action="DESELECT")
                obj.select_set(True)
                context.view_layer.objects.active = obj
                bpy.ops.object.transform_apply(location=flags[0], rotation=flags[1], scale=flags[2])
                result = obj.name + " için seçilen dönüşümler uygulandı."

            elif action == "reset_transform":
                obj = resolve_target()
                obj.location = (0.0, 0.0, 0.0)
                obj.rotation_mode = "XYZ"
                obj.rotation_euler = (0.0, 0.0, 0.0)
                obj.scale = (1.0, 1.0, 1.0)
                result = obj.name + " dönüşümleri sıfırlandı."

            elif action == "set_origin":
                obj = resolve_target()
                origin_type = str(data.get("origin_type") or "ORIGIN_GEOMETRY").upper()
                allowed = {"ORIGIN_GEOMETRY", "ORIGIN_CURSOR", "ORIGIN_CENTER_OF_MASS", "ORIGIN_CENTER_OF_VOLUME"}
                if origin_type not in allowed: raise ValueError("Geçersiz origin_type.")
                bpy.ops.object.select_all(action="DESELECT")
                obj.select_set(True)
                context.view_layer.objects.active = obj
                bpy.ops.object.origin_set(type=origin_type, center="MEDIAN")
                result = obj.name + " origin noktası ayarlandı: " + origin_type

            elif action == "mirror":
                obj = resolve_target()
                axis = str(data.get("axis") or "").upper()
                if axis not in {"X", "Y", "Z"}: raise ValueError("Aynalama ekseni X, Y veya Z olmalı.")
                values = list(obj.scale)
                values["XYZ".index(axis)] *= -1.0
                obj.scale = tuple(values)
                result = obj.name + " " + axis + " ekseninde aynalandı."

            elif action == "set_dimensions":
                obj = resolve_target()
                dimensions = get_vector("dimensions")
                if all(dimensions[a] is None for a in "xyz"): raise ValueError("En az bir boyut değeri gerekli.")
                current = tuple(float(v) for v in obj.dimensions)
                values = tuple(dimensions[a] if dimensions[a] is not None else current[i] for i, a in enumerate("xyz"))
                if min(values) <= 0: raise ValueError("Boyutlar sıfırdan büyük olmalı.")
                obj.dimensions = values
                result = obj.name + " boyutları ayarlandı."

            elif action == "move_to_collection":
                obj = resolve_target()
                collection = context.view_layer.active_layer_collection.collection
                if collection in obj.users_collection:
                    result = obj.name + " zaten aktif koleksiyonda: " + collection.name
                else:
                    for old_collection in list(obj.users_collection): old_collection.objects.unlink(obj)
                    collection.objects.link(obj)
                    result = obj.name + " aktif koleksiyona taşındı: " + collection.name

            elif action == "create_collection":
                collection_name = data.get("collection_name")
                if not isinstance(collection_name, str) or not collection_name.strip(): raise ValueError("Koleksiyon adı belirtilmelidir.")
                clean_name = collection_name.strip()[:63]
                if bpy.data.collections.get(clean_name) is not None: raise ValueError("Bu isimde koleksiyon zaten var: " + clean_name)
                collection = bpy.data.collections.new(clean_name)
                context.scene.collection.children.link(collection)
                result = "Yeni koleksiyon oluşturuldu: " + collection.name

            elif action == "set_parent":
                obj = resolve_target()
                parent_name = data.get("parent_object")
                if not isinstance(parent_name, str) or not parent_name.strip():
                    raise ValueError("Parent nesne adı belirtilmelidir.")
                parent_obj = bpy.data.objects.get(parent_name.strip())
                if parent_obj is None or parent_obj == obj:
                    raise ValueError("Geçerli ve farklı bir parent nesne bulunamadı.")
                ancestor = parent_obj
                while ancestor is not None:
                    if ancestor == obj:
                        raise ValueError("Döngüsel parent ilişkisi oluşturulamaz.")
                    ancestor = ancestor.parent
                world_matrix = obj.matrix_world.copy()
                obj.parent = parent_obj
                obj.matrix_world = world_matrix
                result = obj.name + " nesnesinin parent nesnesi " + parent_obj.name + " olarak ayarlandı."

            elif action == "clear_parent":
                obj = resolve_target()
                if obj.parent is None:
                    result = obj.name + " nesnesinin parent bağlantısı zaten yok."
                else:
                    old_parent = obj.parent.name
                    world_matrix = obj.matrix_world.copy()
                    obj.parent = None
                    obj.matrix_world = world_matrix
                    result = obj.name + " nesnesinin " + old_parent + " parent bağlantısı kaldırıldı."

            elif action == "add_modifier":
                obj = resolve_target()
                modifier_type = str(data.get("modifier_type") or "").upper()
                allowed_modifiers = {"BEVEL", "SUBSURF", "SOLIDIFY", "ARRAY", "MIRROR", "BOOLEAN", "DECIMATE", "REMESH", "WIREFRAME", "EDGE_SPLIT", "WELD", "WEIGHTED_NORMAL", "CORRECTIVE_SMOOTH", "LAPLACIANSMOOTH"}
                if modifier_type not in allowed_modifiers:
                    raise ValueError("Desteklenmeyen modifier türü.")
                modifier = obj.modifiers.new(name=modifier_type.title(), type=modifier_type)
                result = obj.name + " nesnesine " + modifier.name + " modifier eklendi."

            elif action in {"apply_modifier", "remove_modifier", "set_modifier_property"}:
                obj = resolve_target()
                modifier_name = data.get("modifier_name")
                if isinstance(modifier_name, str) and modifier_name.strip():
                    modifier = obj.modifiers.get(modifier_name.strip())
                else:
                    modifier = obj.modifiers[-1] if len(obj.modifiers) else None
                if modifier is None:
                    raise ValueError("Belirtilen nesnede uygun modifier bulunamadı.")
                if action == "apply_modifier":
                    bpy.ops.object.select_all(action="DESELECT")
                    obj.select_set(True)
                    context.view_layer.objects.active = obj
                    bpy.ops.object.modifier_apply(modifier=modifier.name)
                    result = obj.name + " nesnesindeki " + modifier.name + " modifier uygulandı."
                elif action == "remove_modifier":
                    removed_name = modifier.name
                    obj.modifiers.remove(modifier)
                    result = obj.name + " nesnesinden " + removed_name + " modifier kaldırıldı."
                else:
                    property_name = str(data.get("modifier_property") or "")
                    allowed_properties = {
                        "width", "segments", "profile", "limit_method",
                        "levels", "render_levels", "thickness", "offset",
                        "count", "ratio", "octree_depth", "thresh",
                        "use_smooth_shade", "show_viewport", "show_render"
                    }
                    if property_name not in allowed_properties or not hasattr(modifier, property_name):
                        raise ValueError("Bu modifier özelliği desteklenmiyor.")
                    value = data.get("modifier_value")
                    if isinstance(value, bool):
                        converted = value
                    elif isinstance(value, (int, float)) and math.isfinite(float(value)):
                        current_value = getattr(modifier, property_name)
                        converted = int(value) if isinstance(current_value, int) else float(value)
                    elif isinstance(value, str):
                        converted = value
                    else:
                        raise ValueError("Modifier değeri sayı, metin veya boolean olmalı.")
                    setattr(modifier, property_name, converted)
                    result = obj.name + " nesnesindeki " + modifier.name + "." + property_name + " değeri güncellendi."

            elif action == "set_viewport_visibility":
                obj = resolve_target(allow_hidden_fallback=True)
                visible = data.get("visible")
                if not isinstance(visible, bool):
                    raise ValueError("visible alanı true veya false olmalı.")
                obj.hide_set(not visible)
                result = obj.name + (" görünümde görünür yapıldı." if visible else " görünümde gizlendi.")

            elif action == "set_render_visibility":
                obj = resolve_target(allow_hidden_fallback=True)
                visible = data.get("visible")
                if not isinstance(visible, bool):
                    raise ValueError("visible alanı true veya false olmalı.")
                obj.hide_render = not visible
                result = obj.name + (" render için görünür yapıldı." if visible else " render dışında bırakıldı.")

            elif action == "rename_collection":
                collection_name = data.get("collection_name")
                new_name = data.get("new_name")
                if not isinstance(collection_name, str) or not collection_name.strip():
                    raise ValueError("Mevcut koleksiyon adı belirtilmelidir.")
                if not isinstance(new_name, str) or not new_name.strip():
                    raise ValueError("Yeni koleksiyon adı belirtilmelidir.")
                collection = bpy.data.collections.get(collection_name.strip())
                if collection is None:
                    raise ValueError("Koleksiyon bulunamadı: " + collection_name)
                collection.name = new_name.strip()[:63]
                result = "Koleksiyon adı " + collection.name + " olarak değiştirildi."

            elif action == "delete_collection":
                collection_name = data.get("collection_name")
                if not isinstance(collection_name, str) or not collection_name.strip():
                    raise ValueError("Silinecek koleksiyon adı belirtilmelidir.")
                collection = bpy.data.collections.get(collection_name.strip())
                if collection is None:
                    raise ValueError("Koleksiyon bulunamadı: " + collection_name)
                if len(collection.objects) or len(collection.children):
                    raise ValueError("Koleksiyon boş değil. Nesne veya alt koleksiyon içeren koleksiyonlar silinmez.")
                bpy.data.collections.remove(collection)
                result = collection_name.strip() + " koleksiyonu silindi."

            elif action == "create_material":
                material_name = data.get("material_name")
                if not isinstance(material_name, str) or not material_name.strip():
                    raise ValueError("Yeni malzeme adı belirtilmelidir.")
                clean_name = material_name.strip()[:63]
                if bpy.data.materials.get(clean_name) is not None:
                    raise ValueError("Bu isimde malzeme zaten var: " + clean_name)
                material = bpy.data.materials.new(name=clean_name)
                material.use_nodes = True
                result = "Malzeme oluşturuldu: " + material.name

            elif action == "assign_material":
                obj = resolve_target()
                material_name = data.get("material_name")
                material = bpy.data.materials.get(material_name.strip()) if isinstance(material_name, str) and material_name.strip() else None
                if material is None:
                    raise ValueError("Atanacak malzeme bulunamadı.")
                if len(obj.data.materials):
                    obj.data.materials[0] = material
                else:
                    obj.data.materials.append(material)
                result = material.name + " malzemesi " + obj.name + " nesnesine atandı."

            elif action == "remove_material_slot":
                obj = resolve_target()
                if not len(obj.material_slots):
                    raise ValueError("Hedef nesnede kaldırılacak malzeme yuvası yok.")
                slot_index = data.get("material_slot_index")
                if slot_index is None:
                    slot_index = len(obj.material_slots) - 1
                if isinstance(slot_index, bool) or not isinstance(slot_index, int) or slot_index < 0 or slot_index >= len(obj.material_slots):
                    raise ValueError("material_slot_index geçerli, sıfır tabanlı bir yuva indeksi olmalıdır.")
                obj.data.materials.pop(index=slot_index)
                result = obj.name + " nesnesinden " + str(slot_index) + " numaralı malzeme yuvası kaldırıldı."

            elif action == "rename_material":
                material_name = data.get("material_name")
                new_name = data.get("new_name")
                material = bpy.data.materials.get(material_name.strip()) if isinstance(material_name, str) and material_name.strip() else None
                if material is None:
                    raise ValueError("Yeniden adlandırılacak malzeme bulunamadı.")
                if not isinstance(new_name, str) or not new_name.strip():
                    raise ValueError("Yeni malzeme adı belirtilmelidir.")
                material.name = new_name.strip()[:63]
                result = "Malzeme adı " + material.name + " olarak değiştirildi."

            elif action in {"set_base_color", "set_metallic", "set_roughness", "set_emission_color", "set_emission_strength", "set_subsurface_weight", "set_subsurface_radius", "set_transmission_weight", "set_coat_weight", "set_coat_roughness", "set_ior"}:
                material_name = data.get("material_name")
                if isinstance(material_name, str) and material_name.strip():
                    material = bpy.data.materials.get(material_name.strip())
                else:
                    obj = resolve_target()
                    material = obj.active_material
                if material is None:
                    raise ValueError("Düzenlenecek malzeme bulunamadı. material_name belirtin veya hedef nesneye malzeme atayın.")
                material.use_nodes = True
                nodes = material.node_tree.nodes
                principled = next((node for node in nodes if node.type == 'BSDF_PRINCIPLED'), None)
                if principled is None:
                    raise ValueError("Malzemede Principled BSDF düğümü bulunamadı.")
                socket_map = {
                    "set_base_color": ("Base Color", "material_color", "color"),
                    "set_metallic": ("Metallic", "metallic", "scalar"),
                    "set_roughness": ("Roughness", "roughness", "scalar"),
                    "set_emission_color": ("Emission Color", "material_color", "color"),
                    "set_emission_strength": ("Emission Strength", "emission_strength", "scalar"),
                    "set_subsurface_weight": ("Subsurface Weight", "subsurface_weight", "scalar"),
                    "set_subsurface_radius": ("Subsurface Radius", "subsurface_radius", "vector"),
                    "set_transmission_weight": ("Transmission Weight", "transmission_weight", "scalar"),
                    "set_coat_weight": ("Coat Weight", "coat_weight", "scalar"),
                    "set_coat_roughness": ("Coat Roughness", "coat_roughness", "scalar"),
                    "set_ior": ("IOR", "ior", "scalar")
                }
                socket_name, field_name, value_type = socket_map[action]
                socket = principled.inputs.get(socket_name)
                if socket is None:
                    raise ValueError("Bu Blender sürümünde desteklenen socket bulunamadı: " + socket_name)
                value = data.get(field_name)
                if value_type == "color":
                    if not isinstance(value, (list, tuple)) or len(value) != 4 or not all(isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v)) and 0.0 <= float(v) <= 1.0 for v in value):
                        raise ValueError(field_name + " [R,G,B,A] biçiminde 0-1 aralığında dört sayı olmalıdır.")
                    socket.default_value = tuple(float(v) for v in value)
                elif value_type == "vector":
                    if not isinstance(value, (list, tuple)) or len(value) != 3 or not all(isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v)) and float(v) >= 0.0 for v in value):
                        raise ValueError(field_name + " sıfır veya pozitif üç sayıdan oluşmalıdır.")
                    socket.default_value = tuple(float(v) for v in value)
                else:
                    if not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(float(value)):
                        raise ValueError(field_name + " sayısal ve sonlu bir değer olmalıdır.")
                    numeric = float(value)
                    if field_name == "ior":
                        if numeric <= 0.0: raise ValueError("IOR sıfırdan büyük olmalıdır.")
                    elif field_name == "emission_strength":
                        if numeric < 0.0: raise ValueError("Emission Strength negatif olamaz.")
                    elif not 0.0 <= numeric <= 1.0:
                        raise ValueError(field_name + " 0 ile 1 arasında olmalıdır.")
                    socket.default_value = numeric
                result = material.name + " malzemesinin " + socket_name + " değeri güncellendi."

            elif action == "set_viewport_display_color":
                material_name = data.get("material_name")
                material = bpy.data.materials.get(material_name.strip()) if isinstance(material_name, str) and material_name.strip() else None
                if material is None:
                    obj = resolve_target()
                    material = obj.active_material
                if material is None:
                    raise ValueError("Viewport rengi için malzeme bulunamadı.")
                color = data.get("material_color")
                if not isinstance(color, (list, tuple)) or len(color) != 4 or not all(isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v)) and 0.0 <= float(v) <= 1.0 for v in color):
                    raise ValueError("material_color [R,G,B,A] biçiminde 0-1 aralığında dört sayı olmalıdır.")
                material.diffuse_color = tuple(float(v) for v in color)
                result = material.name + " malzemesinin viewport rengi değiştirildi."

            elif action == "list_materials":
                names = sorted(material.name for material in bpy.data.materials)
                result = "Sahne malzemeleri: " + (", ".join(names) if names else "Malzeme bulunmuyor.")

            elif action == "duplicate_material":
                source_name = data.get("material_name")
                new_name = data.get("new_name")
                source = bpy.data.materials.get(source_name.strip()) if isinstance(source_name, str) and source_name.strip() else None
                if source is None:
                    raise ValueError("Çoğaltılacak kaynak malzeme bulunamadı.")
                if not isinstance(new_name, str) or not new_name.strip():
                    raise ValueError("Kopya için yeni malzeme adı belirtilmelidir.")
                if bpy.data.materials.get(new_name.strip()) is not None:
                    raise ValueError("Bu isimde malzeme zaten var.")
                duplicate = source.copy()
                duplicate.name = new_name.strip()[:63]
                result = source.name + " malzemesi " + duplicate.name + " adıyla çoğaltıldı."

            elif action == "delete_material":
                material_name = data.get("material_name")
                material = bpy.data.materials.get(material_name.strip()) if isinstance(material_name, str) and material_name.strip() else None
                if material is None:
                    raise ValueError("Silinecek malzeme bulunamadı.")
                deleted_name = material.name
                bpy.data.materials.remove(material, do_unlink=True)
                result = deleted_name + " malzemesi silindi ve bağlı yuvalardan kaldırıldı."

            elif action == "copy_material_to_selected_objects":
                obj = resolve_target()
                source_material = obj.active_material
                if source_material is None:
                    raise ValueError("Hedef nesnenin aktif malzemesi yok.")
                selected_meshes = [item for item in context.selected_objects if item.type == 'MESH']
                if not selected_meshes:
                    raise ValueError("Kopyalama için seçili Mesh nesnesi bulunamadı.")
                copied = 0
                for selected_obj in selected_meshes:
                    if selected_obj == obj:
                        continue
                    if source_material.name not in [slot.material.name for slot in selected_obj.material_slots if slot.material]:
                        selected_obj.data.materials.append(source_material)
                    copied += 1
                result = source_material.name + " malzemesi " + str(copied) + " seçili Mesh nesnesine kopyalandı."


            elif action in {"extrude_mesh", "inset_faces", "bevel_geometry", "subdivide_mesh", "loop_cut", "knife_cut", "bisect_mesh", "merge_by_distance", "merge_at_center", "dissolve_vertices", "dissolve_edges", "dissolve_faces", "fill_holes", "grid_fill", "bridge_edge_loops", "poke_faces", "triangulate_faces", "recalculate_normals", "flip_normals", "smooth_vertices", "smart_uv_project", "cube_projection", "cylinder_projection", "sphere_projection", "unwrap_uv", "pack_uv_islands", "average_islands_scale", "minimize_uv_stretch", "mark_seams", "clear_seams", "mark_sharp_edges", "clear_sharp_edges", "set_edge_crease", "set_vertex_crease", "set_bevel_weight"}:
                obj = resolve_target()
                if obj.mode != 'OBJECT':
                    bpy.ops.object.mode_set(mode='OBJECT')
                bpy.ops.object.select_all(action='DESELECT')
                obj.select_set(True)
                context.view_layer.objects.active = obj
                bpy.ops.object.mode_set(mode='EDIT')
                import bmesh
                bm = bmesh.from_edit_mesh(obj.data)
                # AI otomatik geometri türünü ve hedef bölgeyi belirler.
                # Önce önceki seçimleri temizle; yalnızca açıkça SELECTED istendiyse koru.
                selection_mode = str(data.get("selection_mode", "")).upper()
                selection_region = str(data.get("selection_region", "ALL")).upper()
                face_actions = {"extrude_mesh", "inset_faces", "poke_faces", "dissolve_faces", "grid_fill", "triangulate_faces"}
                edge_actions = {"loop_cut", "bridge_edge_loops", "mark_seams", "clear_seams", "mark_sharp_edges", "clear_sharp_edges", "set_edge_crease", "set_bevel_weight"}
                vertex_actions = {"smooth_vertices", "set_vertex_crease"}
                if not selection_mode:
                    selection_mode = "FACE" if action in face_actions else ("EDGE" if action in edge_actions else ("VERT" if action in vertex_actions else "ALL"))
                if selection_mode not in {"VERT", "EDGE", "FACE", "ALL"}:
                    raise ValueError("AI selection_mode değeri geçersiz.")
                if selection_region not in {"TOP", "BOTTOM", "LEFT", "RIGHT", "FRONT", "BACK", "BOUNDARY", "ALL", "SELECTED"}:
                    selection_region = "ALL"
                if selection_region != "SELECTED":
                    for vert in bm.verts:
                        vert.select_set(False)
                    for edge in bm.edges:
                        edge.select_set(False)
                    for face in bm.faces:
                        face.select_set(False)
                    if selection_region == "ALL":
                        if selection_mode == "VERT":
                            for vert in bm.verts: vert.select_set(True)
                        elif selection_mode == "EDGE":
                            for edge in bm.edges: edge.select_set(True)
                        elif selection_mode == "FACE":
                            for face in bm.faces: face.select_set(True)
                        else:
                            for face in bm.faces: face.select_set(True)
                    elif selection_mode == "FACE":
                        candidates = list(bm.faces)
                        if candidates:
                            if selection_region == "BOUNDARY":
                                chosen = [face for face in candidates if any(edge.is_boundary for edge in face.edges)]
                            else:
                                axis_index = 2 if selection_region in {"TOP", "BOTTOM"} else (0 if selection_region in {"LEFT", "RIGHT"} else 1)
                                sign = 1.0 if selection_region in {"TOP", "RIGHT", "BACK"} else -1.0
                                extreme = max(sign * face.calc_center_median()[axis_index] for face in candidates)
                                chosen = [face for face in candidates if abs(sign * face.calc_center_median()[axis_index] - extreme) < 1e-5 and sign * face.normal[axis_index] > 0.5]
                            for face in chosen:
                                face.select_set(True)
                    elif selection_mode == "EDGE":
                        candidates = list(bm.edges)
                        if selection_region == "BOUNDARY":
                            chosen = [edge for edge in candidates if edge.is_boundary]
                        elif candidates:
                            axis_index = 2 if selection_region in {"TOP", "BOTTOM"} else (0 if selection_region in {"LEFT", "RIGHT"} else 1)
                            sign = 1.0 if selection_region in {"TOP", "RIGHT", "BACK"} else -1.0
                            extreme = max(sign * edge.calc_center_median()[axis_index] for edge in candidates)
                            chosen = [edge for edge in candidates if abs(sign * edge.calc_center_median()[axis_index] - extreme) < 1e-5]
                        else:
                            chosen = []
                        for edge in chosen:
                            edge.select_set(True)
                    elif selection_mode == "VERT":
                        candidates = list(bm.verts)
                        if selection_region == "BOUNDARY":
                            chosen = [vert for vert in candidates if any(edge.is_boundary for edge in vert.link_edges)]
                        elif candidates:
                            axis_index = 2 if selection_region in {"TOP", "BOTTOM"} else (0 if selection_region in {"LEFT", "RIGHT"} else 1)
                            sign = 1.0 if selection_region in {"TOP", "RIGHT", "BACK"} else -1.0
                            extreme = max(sign * vert.co[axis_index] for vert in candidates)
                            chosen = [vert for vert in candidates if abs(sign * vert.co[axis_index] - extreme) < 1e-5]
                        else:
                            chosen = []
                        for vert in chosen:
                            vert.select_set(True)
                # LOOP CUT için özel otomatik kenar belirleme:
                # Yatay kesim döngüsü oluşturmak için Z yönüne en yakın,
                # iki quad yüze bağlı manifold kenarı referans al.
                if action == "loop_cut":
                    for vert in bm.verts:
                        vert.select_set(False)
                    for edge in bm.edges:
                        edge.select_set(False)
                    for face in bm.faces:
                        face.select_set(False)
                    bm.verts.ensure_lookup_table()
                    bm.edges.ensure_lookup_table()
                    bm.faces.ensure_lookup_table()
                    bm.edges.index_update()
                    loop_candidates = []
                    for edge in bm.edges:
                        if len(edge.link_faces) != 2:
                            continue
                        if not all(len(face.verts) == 4 for face in edge.link_faces):
                            continue
                        direction = edge.verts[1].co - edge.verts[0].co
                        edge_length = direction.length
                        if edge_length <= 1e-8:
                            continue
                        vertical_alignment = abs(direction.normalized().z)
                        if vertical_alignment >= 0.70:
                            loop_candidates.append((vertical_alignment, edge_length, edge))
                    if not loop_candidates:
                        raise ValueError("Yatay Loop Cut için iki quad yüze bağlı, Z yönünde uzanan uygun kenar otomatik bulunamadı. İşlem güvenlik için durduruldu.")
                    loop_candidates.sort(key=lambda item: (-item[0], item[1], item[2].index))
                    loop_candidates[0][2].select_set(True)
                    selection_mode = "EDGE"
                    selection_region = "SELECTED"
                if selection_mode == "VERT":
                    bpy.ops.mesh.select_mode(type='VERT')
                elif selection_mode == "EDGE":
                    bpy.ops.mesh.select_mode(type='EDGE')
                elif selection_mode == "FACE":
                    bpy.ops.mesh.select_mode(type='FACE')
                else:
                    bpy.ops.mesh.select_mode(type='FACE')
                bmesh.update_edit_mesh(obj.data)
                bm = bmesh.from_edit_mesh(obj.data)
                selected_count = sum(1 for seq in (bm.verts, bm.edges, bm.faces) for element in seq if element.select)
                if selected_count == 0 and action not in {"recalculate_normals", "flip_normals", "subdivide_mesh", "merge_by_distance", "triangulate_faces"}:
                    raise ValueError("AI hedef geometriyi otomatik seçemedi; işlem güvenlik için durduruldu.")
                cuts = data.get("cuts", 1)
                segments = data.get("segments", 1)
                amount = data.get("amount", 0.1)
                thickness = data.get("thickness", amount)
                for key, value, minimum, maximum in (("cuts", cuts, 1, 100), ("segments", segments, 1, 64)):
                    if not isinstance(value, int) or value < minimum or value > maximum:
                        raise ValueError(key + " geçerli tam sayı aralığında olmalıdır.")
                for key, value in (("amount", amount), ("thickness", thickness)):
                    if not isinstance(value, (int, float)) or not math.isfinite(float(value)) or value < 0:
                        raise ValueError(key + " sıfır veya pozitif sayı olmalıdır.")
                plane_co = data.get("plane_co", [0.0, 0.0, 0.0])
                plane_no = data.get("plane_no", [0.0, 0.0, 1.0])
                if not isinstance(plane_co, (list, tuple)) or len(plane_co) != 3 or not all(isinstance(v, (int, float)) and math.isfinite(float(v)) for v in plane_co):
                    raise ValueError("plane_co üç sayısal koordinat içermelidir.")
                if not isinstance(plane_no, (list, tuple)) or len(plane_no) != 3 or not all(isinstance(v, (int, float)) and math.isfinite(float(v)) for v in plane_no):
                    raise ValueError("plane_no üç sayısal değer içermelidir.")
                plane_co = tuple(float(v) for v in plane_co)
                plane_no = tuple(float(v) for v in plane_no)
                if sum(v*v for v in plane_no) < 1e-12:
                    raise ValueError("plane_no sıfır vektör olamaz.")
                if action == "extrude_mesh":
                    bpy.ops.mesh.extrude_region_move(TRANSFORM_OT_translate={"value": (0.0, 0.0, float(amount))})
                elif action == "inset_faces":
                    bpy.ops.mesh.inset(thickness=float(thickness), depth=float(data.get("depth", 0.0)))
                elif action == "bevel_geometry":
                    bpy.ops.mesh.bevel(offset=float(amount), segments=segments, affect='EDGES')
                elif action == "subdivide_mesh":
                    bpy.ops.mesh.subdivide(number_cuts=cuts)
                elif action == "loop_cut":
                    bm = bmesh.from_edit_mesh(obj.data)
                    edge = next((e for e in bm.edges if e.select), None)
                    if edge is None:
                        edge = next(iter(bm.edges), None)
                    if edge is None:
                        raise ValueError("Loop Cut için kenar bulunamadı.")
                    bpy.ops.mesh.loopcut_slide(MESH_OT_loopcut={"number_cuts": cuts, "edge_index": edge.index, "object_index": 0}, TRANSFORM_OT_edge_slide={"value": 0.0})
                elif action in {"knife_cut", "bisect_mesh"}:
                    bpy.ops.mesh.bisect(plane_co=plane_co, plane_no=plane_no, use_fill=bool(data.get("fill", False)), clear_inner=bool(data.get("clear_inner", False)), clear_outer=bool(data.get("clear_outer", False)))
                elif action == "merge_by_distance":
                    bpy.ops.mesh.remove_doubles(threshold=float(amount))
                elif action == "merge_at_center":
                    bpy.ops.mesh.merge(type='CENTER')
                elif action == "dissolve_vertices":
                    bpy.ops.mesh.dissolve_verts()
                elif action == "dissolve_edges":
                    bpy.ops.mesh.dissolve_edges(use_verts=bool(data.get("use_verts", False)))
                elif action == "dissolve_faces":
                    bpy.ops.mesh.dissolve_faces()
                elif action == "fill_holes":
                    bpy.ops.mesh.select_all(action='DESELECT')
                    bm = bmesh.from_edit_mesh(obj.data)
                    for edge in bm.edges:
                        if edge.is_boundary:
                            edge.select_set(True)
                    bmesh.update_edit_mesh(obj.data)
                    bpy.ops.mesh.fill_holes(sides=0)
                elif action == "grid_fill":
                    bpy.ops.mesh.fill_grid(span=cuts, offset=0)
                elif action == "bridge_edge_loops":
                    bpy.ops.mesh.bridge_edge_loops()
                elif action == "poke_faces":
                    bpy.ops.mesh.poke(offset=float(amount), use_relative_offset=True)
                elif action == "triangulate_faces":
                    bpy.ops.mesh.quads_convert_to_tris(quad_method='BEAUTY', ngon_method='BEAUTY')
                elif action == "recalculate_normals":
                    bpy.ops.mesh.normals_make_consistent(inside=False)
                elif action == "flip_normals":
                    bpy.ops.mesh.flip_normals()
                elif action == "smooth_vertices":
                    bpy.ops.mesh.vertices_smooth(factor=min(1.0, float(amount)), repeat=cuts)
                elif action == "smart_uv_project":
                    bpy.ops.uv.smart_project(island_margin=float(data.get("uv_margin", 0.02)))
                elif action == "cube_projection":
                    bpy.ops.uv.cube_project()
                elif action == "cylinder_projection":
                    bpy.ops.uv.cylinder_project()
                elif action == "sphere_projection":
                    bpy.ops.uv.sphere_project()
                elif action == "unwrap_uv":
                    bpy.ops.uv.unwrap(method='ANGLE_BASED', margin=float(data.get("uv_margin", 0.001)))
                elif action == "pack_uv_islands":
                    bpy.ops.uv.pack_islands(margin=float(data.get("uv_margin", 0.001)))
                elif action == "average_islands_scale":
                    bpy.ops.uv.average_islands_scale()
                elif action == "minimize_uv_stretch":
                    bpy.ops.uv.minimize_stretch(iterations=20)
                elif action in {"mark_seams", "clear_seams", "mark_sharp_edges", "clear_sharp_edges", "set_edge_crease", "set_vertex_crease", "set_bevel_weight"}:
                    bm = bmesh.from_edit_mesh(obj.data)
                    weight = data.get("weight", 0.0)
                    if not isinstance(weight, (int, float)) or not math.isfinite(float(weight)) or not 0.0 <= float(weight) <= 1.0:
                        raise ValueError("weight 0 ile 1 arasında olmalıdır.")
                    if action in {"mark_seams", "clear_seams", "mark_sharp_edges", "clear_sharp_edges", "set_edge_crease", "set_bevel_weight"}:
                        selected = [e for e in bm.edges if e.select]
                        if not selected:
                            raise ValueError("İşlem için en az bir kenar seçmelisiniz.")
                        if action in {"mark_seams", "clear_seams"}:
                            for edge in selected:
                                edge.seam = (action == "mark_seams")
                        elif action in {"mark_sharp_edges", "clear_sharp_edges"}:
                            for edge in selected:
                                edge.smooth = (action == "clear_sharp_edges")
                        else:
                            layer_name = "crease_edge" if action == "set_edge_crease" else "bevel_weight_edge"
                            layer = bm.edges.layers.float.get(layer_name)
                            if layer is None:
                                layer = bm.edges.layers.float.new(layer_name)
                            for edge in selected:
                                edge[layer] = float(weight)
                    else:
                        selected = [v for v in bm.verts if v.select]
                        if not selected:
                            raise ValueError("Vertex Crease için en az bir vertex seçmelisiniz.")
                        layer = bm.verts.layers.float.get("crease_vert")
                        if layer is None:
                            layer = bm.verts.layers.float.new("crease_vert")
                        for vert in selected:
                            vert[layer] = float(weight)
                    bmesh.update_edit_mesh(obj.data)
                bpy.ops.object.mode_set(mode='OBJECT')
                result = obj.name + " nesnesinde " + action.replace("_", " ") + " işlemi uygulandı."

            else:
                raise ValueError("Desteklenmeyen veya belirsiz AI komutu: " + action)

            settings.result = result
            add_command_history(settings, settings.command, result)
            self.report({'INFO'}, result)
            return {'FINISHED'}

        except Exception as error:
            try:
                active_obj = context.view_layer.objects.active
                if active_obj is not None and active_obj.mode == 'EDIT':
                    bpy.ops.object.mode_set(mode='OBJECT')
            except Exception:
                pass
            settings.result = "Hata: " + str(error)
            self.report({'ERROR'}, settings.result[:220])
            return {'CANCELLED'}


# ==================================================
# 15. ADD-ON PREFERENCES: GITHUB UPDATER
# ==================================================

GITHUB_REPOSITORY = "5requin8/Blender_AI"
UPDATE_MANIFEST_URL = "https://raw.githubusercontent.com/5requin8/Blender_AI/main/latest.json"


def fetch_update_manifest():
    request = urllib.request.Request(
        UPDATE_MANIFEST_URL,
        headers={"User-Agent": "3D-AI-STUDIO-Blender-Addon"}
    )
    with urllib.request.urlopen(request, timeout=12) as response:
        payload = response.read().decode("utf-8")
    manifest = json.loads(payload)
    if not isinstance(manifest, dict) or "version" not in manifest or "download_url" not in manifest:
        raise ValueError("Güncelleme bilgisi geçersiz / Invalid update manifest")
    return manifest


def version_tuple(value):
    if isinstance(value, str):
        parts = value.strip().split(".")
    elif isinstance(value, (list, tuple)):
        parts = value
    else:
        raise ValueError("Sürüm biçimi geçersiz / Invalid version format")
    return tuple(int(part) for part in parts)


class AIStudioCheckForUpdates(bpy.types.Operator):
    bl_idname = "ai_studio.check_for_updates"
    bl_label = "Check for Updates"
    bl_description = "Check GitHub for a newer 3D AI STUDIO version"

    def execute(self, context):
        try:
            manifest = fetch_update_manifest()
            latest = version_tuple(manifest["version"])
            current = tuple(bl_info["version"])
            if latest > current:
                message = "Yeni sürüm bulundu: " + ".".join(map(str, latest))
                self.report({'INFO'}, message)
                print("3D AI STUDIO: " + message)
            else:
                self.report({'INFO'}, "Eklenti güncel / Add-on is up to date")
            return {'FINISHED'}
        except Exception as error:
            self.report({'ERROR'}, "Güncelleme kontrolü başarısız: " + str(error))
            return {'CANCELLED'}


class AIStudioInstallUpdate(bpy.types.Operator):
    bl_idname = "ai_studio.install_update"
    bl_label = "Download and Install Update"
    bl_description = "Download the latest add-on file from the public GitHub repository"

    def execute(self, context):
        temp_path = None
        try:
            manifest = fetch_update_manifest()
            latest = version_tuple(manifest["version"])
            current = tuple(bl_info["version"])
            if latest <= current:
                self.report({'INFO'}, "Yeni güncelleme yok / No newer update available")
                return {'CANCELLED'}

            download_url = manifest["download_url"]
            if not download_url.startswith("https://raw.githubusercontent.com/5requin8/Blender_AI/"):
                raise ValueError("Güvenilmeyen indirme adresi / Untrusted download URL")

            request = urllib.request.Request(
                download_url,
                headers={"User-Agent": "3D-AI-STUDIO-Blender-Addon"}
            )
            with urllib.request.urlopen(request, timeout=30) as response:
                source = response.read().decode("utf-8")

            compile(source, download_url, "exec")
            addon_path = os.path.abspath(__file__)
            addon_dir = os.path.dirname(addon_path)
            with tempfile.NamedTemporaryFile(
                mode="w", encoding="utf-8", suffix=".py", prefix=".ai_studio_update_",
                dir=addon_dir, delete=False
            ) as temp_file:
                temp_file.write(source)
                temp_path = temp_file.name

            os.replace(temp_path, addon_path)
            temp_path = None
            self.report({'INFO'}, "Güncelleme indirildi. Değişikliklerin uygulanması için Blender'ı yeniden başlatın.")
            print("3D AI STUDIO update installed. Restart Blender to load the new version.")
            return {'FINISHED'}
        except Exception as error:
            if temp_path and os.path.exists(temp_path):
                try:
                    os.remove(temp_path)
                except OSError:
                    pass
            self.report({'ERROR'}, "Güncelleme yüklenemedi / Update failed: " + str(error))
            return {'CANCELLED'}


class AIStudioAddonPreferences(bpy.types.AddonPreferences):
    bl_idname = __package__ or __name__

    gemini_model: bpy.props.EnumProperty(
        name="Gemini Model",
        description="Select a Gemini model available to your API key",
        items=gemini_model_items,
    )

    def draw(self, context):
        layout = self.layout
        layout.label(text="3D AI STUDIO | Gemini API", icon='WORLD')
        layout.prop(self, "gemini_model", text="Model")
        row = layout.row(align=True)
        row.operator("ai_studio.refresh_gemini_models", text="Refresh Models", icon='FILE_REFRESH')
        row.operator("ai_studio.test_gemini_connection", text="Test Connection", icon='URL')
        layout.separator()
        layout.label(text="3D AI STUDIO | GitHub Update Manager", icon='URL')
        layout.label(text="Repository: github.com/" + GITHUB_REPOSITORY)
        layout.operator("ai_studio.check_for_updates", icon='FILE_REFRESH')
        layout.operator("ai_studio.install_update", icon='IMPORT')
        layout.label(text="Güncellemeden sonra Blender'ı yeniden başlatın.")
        layout.label(text="Restart Blender after installing an update.")


# ==================================================
# 14. MAIN PANEL
# ==================================================

class AIStudioPanel(bpy.types.Panel):
    bl_label = "3D AI STUDIO"
    bl_idname = "VIEW3D_PT_ai_studio"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "3D AI"

    def draw(self, context):
        layout = self.layout
        settings = context.scene.ai_studio_settings
        sync_active_mesh_for_panel(context, settings)

        # MODELING ENGINE - collapsible section, closed by default.
        modeling_header = layout.box()
        modeling_header.prop(
            settings,
            "show_modeling_engine",
            text="MODELING ENGINE",
            icon='TRIA_DOWN' if settings.show_modeling_engine else 'TRIA_RIGHT',
            emboss=False
        )
        if settings.show_modeling_engine:
            box = modeling_header.column(align=True)
            row = box.row(align=True)
            op = row.operator("ai_studio.create_primitive", text="Cube")
            op.object_type = 'CUBE'
            op = row.operator("ai_studio.create_primitive", text="Sphere")
            op.object_type = 'SPHERE'
            op = row.operator("ai_studio.create_primitive", text="Cylinder")
            op.object_type = 'CYLINDER'

            row = box.row(align=True)
            op = row.operator("ai_studio.create_primitive", text="Cone")
            op.object_type = 'CONE'
            op = row.operator("ai_studio.create_primitive", text="Torus")
            op.object_type = 'TORUS'
            op = row.operator("ai_studio.create_primitive", text="Triangle")
            op.object_type = 'TRIANGLE'
            op = row.operator("ai_studio.create_primitive", text="Monkey")
            op.object_type = 'MONKEY'

        # MODEL SETTINGS - collapsible section
        settings_header = layout.box()
        settings_header.prop(
            settings,
            "show_model_settings",
            text="MODEL SETTINGS",
            icon='TRIA_DOWN' if settings.show_model_settings else 'TRIA_RIGHT',
            emboss=False
        )
        if settings.show_model_settings:
            settings_box = settings_header.column(align=True)

            settings_box.prop(settings, "show_general_settings", text="General", icon='TRIA_DOWN' if settings.show_general_settings else 'TRIA_RIGHT', emboss=False)
            if settings.show_general_settings:
                sub = settings_box.box().column(align=True)
                sub.prop(settings, "default_object_size")
                sub.label(text="Default Location")
                row = sub.row(align=True)
                row.prop(settings, "location_x")
                row.prop(settings, "location_y")
                row.prop(settings, "location_z")

            settings_box.prop(settings, "show_sphere_settings", text="Sphere Settings", icon='TRIA_DOWN' if settings.show_sphere_settings else 'TRIA_RIGHT', emboss=False)
            if settings.show_sphere_settings:
                sub = settings_box.box().column(align=True)
                sub.prop(settings, "sphere_segments")
                sub.prop(settings, "sphere_ring_count")
                sub.prop(settings, "sphere_radius")

            settings_box.prop(settings, "show_cylinder_settings", text="Cylinder Settings", icon='TRIA_DOWN' if settings.show_cylinder_settings else 'TRIA_RIGHT', emboss=False)
            if settings.show_cylinder_settings:
                sub = settings_box.box().column(align=True)
                sub.prop(settings, "cylinder_vertices")
                sub.prop(settings, "cylinder_radius")
                sub.prop(settings, "cylinder_depth")

            settings_box.prop(settings, "show_cone_settings", text="Cone Settings", icon='TRIA_DOWN' if settings.show_cone_settings else 'TRIA_RIGHT', emboss=False)
            if settings.show_cone_settings:
                sub = settings_box.box().column(align=True)
                sub.prop(settings, "cone_vertices")
                sub.prop(settings, "cone_radius1")
                sub.prop(settings, "cone_radius2")
                sub.prop(settings, "cone_depth")

            settings_box.prop(settings, "show_torus_settings", text="Torus Settings", icon='TRIA_DOWN' if settings.show_torus_settings else 'TRIA_RIGHT', emboss=False)
            if settings.show_torus_settings:
                sub = settings_box.box().column(align=True)
                sub.prop(settings, "torus_major_segments")
                sub.prop(settings, "torus_minor_segments")
                sub.prop(settings, "torus_major_radius")
                sub.prop(settings, "torus_minor_radius")

        # SELECTED MESH EDITOR - collapsible section
        edit_header = layout.box()
        edit_header.prop(
            settings,
            "show_selected_mesh_editor",
            text="SELECTED MESH EDITOR",
            icon='TRIA_DOWN' if settings.show_selected_mesh_editor else 'TRIA_RIGHT',
            emboss=False
        )
        if settings.show_selected_mesh_editor:
            edit_box = edit_header.column(align=True)
            active = context.active_object
            if active and active.type == 'MESH':
                edit_box.label(text="Active: " + active.name, icon='MESH_DATA')
            else:
                edit_box.label(text="Select any Mesh object in the scene.", icon='INFO')

            edit_box.label(text="Selection is detected automatically.", icon='INFO')
            edit_box.label(text="Transform and supported geometry values update live.", icon='INFO')
            edit_box.prop(settings, "edit_geometry_type", text="Geometry Type")
            edit_box.separator()
            edit_box.label(text="Dimensions")
            row = edit_box.row(align=True)
            row.prop(settings, "edit_dimension_x", text="X")
            row.prop(settings, "edit_dimension_y", text="Y")
            row.prop(settings, "edit_dimension_z", text="Z")
            edit_box.label(text="Location")
            row = edit_box.row(align=True)
            row.prop(settings, "edit_location_x", text="X")
            row.prop(settings, "edit_location_y", text="Y")
            row.prop(settings, "edit_location_z", text="Z")
            edit_box.label(text="Rotation")
            row = edit_box.row(align=True)
            row.prop(settings, "edit_rotation_x", text="X")
            row.prop(settings, "edit_rotation_y", text="Y")
            row.prop(settings, "edit_rotation_z", text="Z")

            edit_box.separator()
            edit_box.label(text="SELECTED OBJECT GEOMETRY", icon='MOD_BUILD')
            edit_box.label(text="Only this selected object is affected; creation defaults stay unchanged.")
            geometry_type = settings.edit_geometry_type
            if geometry_type == 'CUBE':
                edit_box.prop(settings, "edit_cube_size")
            elif geometry_type == 'SPHERE':
                edit_box.prop(settings, "edit_sphere_segments")
                edit_box.prop(settings, "edit_sphere_ring_count")
                edit_box.prop(settings, "edit_sphere_radius")
            elif geometry_type == 'CYLINDER':
                edit_box.prop(settings, "edit_cylinder_vertices")
                edit_box.prop(settings, "edit_cylinder_radius")
                edit_box.prop(settings, "edit_cylinder_depth")
            elif geometry_type == 'CONE':
                edit_box.prop(settings, "edit_cone_vertices")
                edit_box.prop(settings, "edit_cone_radius1")
                edit_box.prop(settings, "edit_cone_radius2")
                edit_box.prop(settings, "edit_cone_depth")
            elif geometry_type == 'TORUS':
                edit_box.prop(settings, "edit_torus_major_segments")
                edit_box.prop(settings, "edit_torus_minor_segments")
                edit_box.prop(settings, "edit_torus_major_radius")
                edit_box.prop(settings, "edit_torus_minor_radius")
            elif geometry_type == 'TRIANGLE':
                edit_box.prop(settings, "edit_triangle_size")
            elif geometry_type == 'MONKEY':
                edit_box.prop(settings, "edit_monkey_size")
            else:
                edit_box.label(text="Choose a Geometry Type to replace the selected mesh.")

        box = layout.box()
        box.label(text="COMMAND INPUT", icon='CONSOLE')
        command_row = box.row()
        command_row.scale_y = 3.0
        command_row.prop(settings, "command", text="")
        row = box.row(align=True)
        row.operator(
            "ai_studio.interpret_command",
            text="Interpret with Gemini",
            icon='WORLD'
        )
        execute_interpretation_row = row.row(align=True)
        execute_interpretation_row.enabled = bool(settings.interpretation)
        execute_interpretation_row.operator(
            "ai_studio.execute_interpretation",
            text="Execute AI Interpretation",
            icon='PLAY'
        )
        row.operator(
            "ai_studio.execute",
            text="Execute Command",
            icon='PLAY'
        )

        history_box = layout.box()
        history_box.prop(
            settings,
            "show_command_history",
            text="COMMAND HISTORY",
            icon='TRIA_DOWN' if settings.show_command_history else 'TRIA_RIGHT',
            emboss=False
        )
        if settings.show_command_history:
            if settings.history:
                for item in settings.history.split("\n")[-20:]:
                    history_box.label(text=item)
            else:
                history_box.label(text="No command history.")
            history_box.operator(
                "ai_studio.clear_history",
                text="Clear History",
                icon='TRASH'
            )

        box = layout.box()
        box.prop(
            settings,
            "show_help",
            text="Show Help Guide",
            icon='QUESTION'
        )
        if settings.show_help:
            draw_ai_help(box)

        credits = layout.box()
        credits.label(text="DEVELOPER INFORMATION", icon='INFO')
        credits.label(text="Developer: Yusuf KALDIR")

        layout.separator()
        layout.label(text=f"3D AI STUDIO | Version {ADDON_VERSION} | Last Update: {LAST_UPDATE}")


# ==================================================
# 14. REGISTER
# ==================================================

classes = (
    AIStudioAddonPreferences,
    AIStudioRefreshGeminiModels,
    AIStudioTestGeminiConnection,
    AIStudioInterpretCommand,
    AIStudioExecuteInterpretation,
    AIStudioCheckForUpdates,
    AIStudioInstallUpdate,
    AIStudioProperties,
    AIStudioExecute,
    AIStudioClearHistory,
    AIStudioCreatePrimitive,
    AIStudioRebuildSelectedPrimitive,
    AIStudioPanel
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)

    bpy.types.Scene.ai_studio_settings = bpy.props.PointerProperty(
        type=AIStudioProperties
    )
    if _active_mesh_selection_watcher not in bpy.app.handlers.depsgraph_update_post:
        bpy.app.handlers.depsgraph_update_post.append(_active_mesh_selection_watcher)
    global _LAST_ACTIVE_OBJECT_POINTER
    _LAST_ACTIVE_OBJECT_POINTER = None
    print("3D AI STUDIO VERSION " + ADDON_VERSION + " READY!")


# ==================================================
# 15. UNREGISTER
# ==================================================

def unregister():
    if _active_mesh_selection_watcher in bpy.app.handlers.depsgraph_update_post:
        bpy.app.handlers.depsgraph_update_post.remove(_active_mesh_selection_watcher)

    if hasattr(bpy.types.Scene, "ai_studio_settings"):
        del bpy.types.Scene.ai_studio_settings

    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()