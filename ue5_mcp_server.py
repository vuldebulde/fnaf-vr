# /// script
# dependencies = ["mcp", "requests"]
# ///
"""UE5 Remote Control MCP Server - forbinder Claude til Unreal Engine 5"""

import json
import requests
from mcp.server.fastmcp import FastMCP

UE5_URL = "http://localhost:30010"

mcp = FastMCP("UE5")


def _call(endpoint: str, data: dict | None = None, method: str = "put") -> dict:
    url = f"{UE5_URL}{endpoint}"
    try:
        if method == "get":
            r = requests.get(url, timeout=15)
        else:
            r = requests.put(url, json=data, timeout=15)
        r.raise_for_status()
        return r.json() if r.text else {"ok": True}
    except requests.HTTPError as e:
        return {"error": f"HTTP {e.response.status_code}", "body": e.response.text}
    except Exception as e:
        return {"error": str(e)}


def _py(code: str) -> dict:
    """Kør Python kode inde i UE5 editoren."""
    return _call("/remote/object/call", {
        "objectPath": "/Script/PythonScriptPlugin.Default__PythonScriptLibrary",
        "functionName": "ExecutePythonCommand",
        "parameters": {"PythonCommand": code}
    })


@mcp.tool()
def ue5_run_python(code: str) -> str:
    """Kør vilkårlig Python kode inde i UE5 editoren via Python Script Plugin."""
    return json.dumps(_py(code), indent=2)


@mcp.tool()
def ue5_get_project_info() -> str:
    """Hent information om det åbne UE5 projekt (navn, sti, engine version)."""
    result = _py(
        "import unreal; "
        "print({'project': unreal.Paths.get_project_file_path(), "
        "'content': unreal.Paths.project_content_dir(), "
        "'engine': unreal.SystemLibrary.get_engine_version()})"
    )
    return json.dumps(result, indent=2)


@mcp.tool()
def ue5_get_actors() -> str:
    """List alle actors i det nuværende UE5 level med navn, klasse og position."""
    result = _py(
        "import unreal; "
        "actors = unreal.EditorLevelLibrary.get_all_level_actors(); "
        "print([{'name': a.get_actor_label(), 'class': a.get_class().get_name(), "
        "'location': str(a.get_actor_location())} for a in actors])"
    )
    return json.dumps(result, indent=2)


@mcp.tool()
def ue5_search_assets(query: str, asset_class: str = "") -> str:
    """Søg efter assets i UE5 projektet. asset_class kan f.eks. være 'StaticMesh' eller 'Blueprint'."""
    filter_data: dict = {}
    if asset_class:
        filter_data["ClassNames"] = [asset_class]
    result = _call("/remote/search/assets", {"Query": query, "Filter": filter_data})
    return json.dumps(result, indent=2)


@mcp.tool()
def ue5_spawn_static_mesh(
    asset_path: str,
    x: float,
    y: float,
    z: float,
    label: str = "",
    scale: float = 1.0,
) -> str:
    """Placer en StaticMesh actor i det nuværende level.
    asset_path eksempel: /Game/Props/SM_Snowman
    x, y, z er Unreal units (1 unit = 1 cm).
    """
    code = (
        f"import unreal; "
        f"loc = unreal.Vector({x}, {y}, {z}); "
        f"rot = unreal.Rotator(0,0,0); "
        f"sc = unreal.Vector({scale},{scale},{scale}); "
        f"mesh = unreal.load_asset('{asset_path}'); "
        f"actor = unreal.EditorLevelLibrary.spawn_actor_from_object(mesh, loc, rot) if mesh else None; "
        f"actor.set_actor_label('{label}') if actor and '{label}' else None; "
        f"actor.set_actor_scale3d(sc) if actor else None; "
        f"print(actor.get_actor_label() if actor else 'FEJL: asset ikke fundet')"
    )
    return json.dumps(_py(code), indent=2)


@mcp.tool()
def ue5_move_actor(actor_label: str, x: float, y: float, z: float) -> str:
    """Flyt en actor til en ny position. Brug actor_label som vist i World Outliner."""
    code = (
        f"import unreal; "
        f"actors = unreal.EditorLevelLibrary.get_all_level_actors(); "
        f"a = next((a for a in actors if a.get_actor_label()=='{actor_label}'), None); "
        f"a.set_actor_location(unreal.Vector({x},{y},{z}), False, True) if a else None; "
        f"print('Moved' if a else 'Ikke fundet: {actor_label}')"
    )
    return json.dumps(_py(code), indent=2)


@mcp.tool()
def ue5_import_fbx(file_path: str, destination: str = "/Game/Imports") -> str:
    """Importer en FBX fil ind i UE5 projektet.
    file_path: fuld Windows sti til FBX filen, f.eks. C:/Users/valde/Claude/vrmod/snowman.fbx
    destination: Content Browser sti, f.eks. /Game/Props
    """
    code = (
        f"import unreal; "
        f"task = unreal.AssetImportTask(); "
        f"task.filename = r'{file_path}'; "
        f"task.destination_path = '{destination}'; "
        f"task.automated = True; "
        f"task.save = True; "
        f"unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task]); "
        f"print('Import fuldfort: {file_path}')"
    )
    return json.dumps(_py(code), indent=2)


@mcp.tool()
def ue5_create_blueprint(
    name: str,
    parent_class: str = "Actor",
    save_path: str = "/Game/Blueprints",
) -> str:
    """Opret et nyt Blueprint asset i projektet.
    parent_class eksempel: 'Actor', 'Pawn', 'Character'
    """
    code = (
        f"import unreal; "
        f"factory = unreal.BlueprintFactory(); "
        f"factory.set_editor_property('ParentClass', unreal.load_class(None, '/Script/Engine.{parent_class}')); "
        f"asset_tools = unreal.AssetToolsHelpers.get_asset_tools(); "
        f"bp = asset_tools.create_asset('{name}', '{save_path}', unreal.Blueprint, factory); "
        f"print(bp.get_path_name() if bp else 'Fejl ved oprettelse')"
    )
    return json.dumps(_py(code), indent=2)


@mcp.tool()
def ue5_save_all() -> str:
    """Gem alle usaved assets og det nuværende level."""
    result = _py(
        "import unreal; "
        "unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True, True); "
        "print('Alt gemt')"
    )
    return json.dumps(result, indent=2)


if __name__ == "__main__":
    mcp.run(transport="stdio")
