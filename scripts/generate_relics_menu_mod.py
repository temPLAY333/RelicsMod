#!/usr/bin/env python3
"""Generate a skeleton mod folder for the in-game relics menu."""
from __future__ import annotations

import argparse
import json
import os
import shutil
from pathlib import Path


BASE_COPY_LIST = [
    {
        "src": "msg/common/menu.msgbnd.dcx",
        "dst": "msg/common/menu.msgbnd.dcx",
        "why": "Menu text bundle for new menu entries",
    },
    {
        "src": "msg/engus/menu.msgbnd.dcx",
        "dst": "msg/engus/menu.msgbnd.dcx",
        "why": "English menu text bundle (if present)",
    },
    {
        "src": "msg/engus/item.msgbnd.dcx",
        "dst": "msg/engus/item.msgbnd.dcx",
        "why": "Item texts for relics and effects",
    },
    {
        "src": "event/common_func.emevd.dcx",
        "dst": "event/common_func.emevd.dcx",
        "why": "Common event hooks (menu trigger)",
    },
    {
        "src": "script/talk/m60_00_00_00.talkesdbnd.dcx",
        "dst": "script/talk/m60_00_00_00.talkesdbnd.dcx",
        "why": "Talk menu hooks for NPC or trigger",
    },
    {
        "src": "script/talk/m10_00_00_00.talkesdbnd.dcx",
        "dst": "script/talk/m10_00_00_00.talkesdbnd.dcx",
        "why": "Hub talk menus (Collector SignBoard candidate)",
    },
    {
        "src": "script/talk/m00_00_00_00.talkesdbnd.dcx",
        "dst": "script/talk/m00_00_00_00.talkesdbnd.dcx",
        "why": "Shared talk menus (fallback for Collector SignBoard)",
    },
    {
        "src": "event/m10_00_00_00.emevd.dcx",
        "dst": "event/m10_00_00_00.emevd.dcx",
        "why": "Hub events (Collector SignBoard candidate)",
    },
]


def default_game_dir() -> Path | None:
    guess = Path(r"C:\Program Files (x86)\Steam\steamapps\common\ELDEN RING NIGHTREIGN\Game")
    return guess if guess.exists() else None


def write_file(path: Path, content: str, force: bool) -> bool:
    if path.exists() and not force:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True


def copy_base_files(game_dir: Path, mod_dir: Path, force: bool) -> list[str]:
    copied = []
    for item in BASE_COPY_LIST:
        src = game_dir / item["src"]
        dst = mod_dir / item["dst"]
        if not src.exists():
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists() and not force:
            continue
        shutil.copy2(src, dst)
        copied.append(item["dst"])
    return copied


def build_manifest() -> dict:
    return {
        "copy_from_game": BASE_COPY_LIST,
        "notes": [
            "Use --copy-base to copy base files from the game install.",
            "Edit the copies with Yabber / DSMapStudio / MsgEditor before packing.",
            "Place the mod folder in Mod Engine 3 and enable the profile.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Relics Menu mod skeleton")
    parser.add_argument("--mod-dir", type=Path, default=None, help="Output mod directory")
    parser.add_argument("--me3-config", type=Path, default=None, help=".me3 profile path")
    parser.add_argument("--game-dir", type=Path, default=None, help="Game 'Game' directory")
    parser.add_argument("--copy-base", action="store_true", help="Copy base files from the game")
    parser.add_argument("--force", action="store_true", help="Overwrite existing files")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[1]
    mod_dir = args.mod_dir or (repo_root / "mod")
    me3_config = args.me3_config or (repo_root / "RelicsMenu.me3")

    # Create mod folder and staging files
    write_file(mod_dir / "README.txt", MOD_README, args.force)
    write_file(mod_dir / "_manifest.json", json.dumps(build_manifest(), indent=2) + "\n", args.force)
    write_file(mod_dir / "_staging" / "README.txt", STAGING_README, args.force)
    write_file(mod_dir / "_staging" / "menu" / "relics_menu_layout.txt", MENU_LAYOUT_TEMPLATE, args.force)
    write_file(mod_dir / "_staging" / "msg" / "relics_menu_texts.txt", MENU_TEXTS_TEMPLATE, args.force)
    write_file(mod_dir / "_staging" / "event" / "relics_menu_events.txt", EVENT_TEMPLATE, args.force)
    write_file(mod_dir / "_staging" / "script" / "relics_menu_logic.lua", SCRIPT_TEMPLATE, args.force)
    write_file(mod_dir / "_staging" / "config" / "relics_fusion_rules.json", FUSION_RULES_TEMPLATE, args.force)

    # Create .me3 profile
    write_file(me3_config, ME3_PROFILE, args.force)

    # Optional: copy base files
    if args.copy_base:
        game_dir = args.game_dir or default_game_dir()
        if not game_dir:
            print("Game directory not found. Use --game-dir.")
            return 2
        copied = copy_base_files(game_dir, mod_dir, args.force)
        print(f"Copied {len(copied)} base files.")

    print(f"Mod skeleton ready at: {mod_dir}")
    print(f"ME3 profile: {me3_config}")
    return 0


ME3_PROFILE = """profileVersion = \"v1\"\n\n[[supports]]\ngame = \"nightrein\"\n\n[[packages]]\npath = 'mod'\n"""

MOD_README = """Relics Fusion Menu Mod (ERN)

This folder is generated by scripts/generate_relics_menu_mod.py.

- _staging contains editable templates (not loaded by the game).
- Copy base files from the game with --copy-base, then edit them with modding tools.
- Place this mod folder in Mod Engine 3 and enable the RelicsMenu profile.
"""

STAGING_README = """Staging area for new UI/menu assets.

Files here are templates only. After editing, export the compiled files into
msg/, event/, script/, and menu/ folders at the mod root.

config/ contains tuning values for fusion costs and limits.
"""

MENU_LAYOUT_TEMPLATE = """TODO: Define UI layout entries for the relics fusion menu.

Suggested targets:
- Add a menu entry to the Collector SignBoard market submenu.
- Point the menu entry to a new layout file.
- Bind button actions to the event hook that opens the relic fusion flow.
"""

MENU_TEXTS_TEMPLATE = """TODO: Add text entries for the relics fusion menu.

Example labels:
- Fusionar Runas
- Seleccionar Reliquias Fuente
- Seleccionar Reliquia Resultado
- Seleccionar Efectos
- Confirmar Pago (Murk)
- Costo Total
- Mismo Color y Tipo Requerido
- Recargo DeepOfNight
- Murk insuficiente
- Combinacion de efectos invalida
"""

EVENT_TEMPLATE = """TODO: Add event logic to open the relic fusion menu and apply changes.

Event flow (high level):
1) Open relic fusion menu from Collector SignBoard (hub, post-endgame unlock)
2) Select 1-3 source relics (same color and same type)
3) Build a pool of effects from selected relics
4) Choose target relic + effects (same color and type)
5) Lock curses to the chosen positive effects (no manual selection)
6) Compute Murk cost (base + per effect + deep multiplier)
7) Validate with RelicChecker rules (see documentation)
8) Apply changes, consume sources, and charge Murk
"""

SCRIPT_TEMPLATE = """-- TODO: Add logic hooks for relic fusion.
-- This file is a placeholder for the scripts that will be compiled into the game format.
"""

FUSION_RULES_TEMPLATE = """{
    "currency": "murk",
    "cost": {
        "base": 500,
        "per_source_effect": 500,
        "deep_multiplier": 3.0,
        "formula": "base + sum(source_effects) * per_source_effect",
        "deep_multiplier_applies_on": "deep_type"
    },
    "limits": {
        "min_sources": 1,
        "max_sources": 3,
        "max_effects": 3
    },
    "rules": {
        "same_color_only": true,
        "same_type_only": true,
        "consume_sources": true,
        "allow_curses": false,
        "curses_locked_to_source": true,
        "auto_sort_effects": true,
        "split_menus_by_type": false
    },
    "examples": [
        {
            "sources": 3,
            "effects": 3,
            "expected_cost": 5000
        }
    ]
}
"""


if __name__ == "__main__":
    raise SystemExit(main())
