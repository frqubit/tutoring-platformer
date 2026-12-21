import json

SCREEN_WIDTH = 720
SCREEN_HEIGHT = 360

TILE_SIZE = 32

PLAYER_GRAVITY = 20
PLAYER_JUMPFORCE = 52

CAMERA_NOMOVE_RANGEX = 25
CAMERA_NOMOVE_RANGEY = SCREEN_HEIGHT / 2 - TILE_SIZE * 4.7

COLORS = {"sky": "#A0AFF9", "error": "#FD1CD8"}


def load_tiletypes():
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
            if "color" not in v:
                raise ValueError(f"tiletypes.json: tile type '{k}' is missing a color!")
            output[v["lettercode"]] = {**v, "name": k}

    return output
