import json

SCREEN_WIDTH = 720
SCREEN_HEIGHT = 360

TILE_SIZE = 32

PLAYER_GRAVITY = 20
PLAYER_JUMPFORCE = 52
PLAYER_MAXHEALTH = 100

CAMERA_NOMOVE_RANGEX = 25
CAMERA_NOMOVE_RANGEY = SCREEN_HEIGHT / 2 - TILE_SIZE * 4.7

COLORS = {"sky": "#A0AFF9", "error": "#FD1CD8"}

DEBUG_SHOWHITBOXES = False
DEBUG_SHOWGAMEDETAILS = True

tiletypes_output = None


def load_tiletypes():
    global tiletypes_output

    if tiletypes_output is not None:
        return tiletypes_output

    output = {
        "error": {
            "lettercode": "!!",  # technically impossible since it's two letters but that's the point
            "name": "error",
            "color": COLORS["error"],
            "collide": False,
        }
    }

    with open("tiletypes.json", "r") as f:
        data = json.load(f)
        for k, v in data.items():
            if "lettercode" not in v:
                raise ValueError(
                    f"tiletypes.json: tile type '{k}' is missing a lettercode!"
                )
            if v["lettercode"] in output:
                raise ValueError(
                    f"tiletypes.json: tile type '{k}' is trying to use letter code '{v['lettercode']}', but that letter code is already being used by '{output[v['lettercode']]['name']}'!"
                )
            if "color" not in v:
                if "tileclass" not in v:
                    print(
                        f"tiletypes.json warning: 'color' is not set for standard tiletype '{k}'. make sure to add a color to your tiletype!"
                    )
                v["color"] = COLORS["error"]
            output[v["lettercode"]] = {**v, "name": k}

    tiletypes_output = output
    return tiletypes_output
