# Adding your own tiles

All tile variants are stored inside the `tiletypes.json` file. You can also store certain
settings in this file as well, such as the damage when the player touches it and whether
the block even has a hitbox to begin with.

Every tile type must have a `lettercode` so you can insert it into a level file. Once your tile
is added, you can use its lettercode just like any other tile.

# Basic example

Here's an example for a normal bright blue tile (we aren't using the B letter code since that's already taken):

```json
"brightblue": {
  "lettercode": "L",
  "color": "#3333ff"
}
```

Adding an 'L' into your level file will now insert a normal bright blue tile there. It will have standard collision and not damage the player.

If you want the tile to damage the player, try something like the following:

```json
"brightblue": {
  "lettercode": "L",
  "color": "#3333ff",
  "damage": 10
}
```

On the other hand, if you wanted the tile to simply be a background tile and not touch the player at all:

```json
"brightblue": {
  "lettercode": "L",
  "color": "#3333ff",
  "collide": false
}
```

# Image tiles

Tiles with images require you to use the `tileclass` setting:

```json
"brightblue": {
  "lettercode": "L",
  "tileclass": "ImageTile",
  "image": "images/myimagename.png",
  "damage": 10
}
```

# Other customization

If you want to customize your tile beyond these basic settings, such as having it flash colors, you need a custom tile class. These are stored in their own files in the `tiles` folder.

Here's an example tile that flashes red and green every half second:

```py
from Tile import Tile

class FlashingTile(Tile):
    def __init__(self, x, y, tiletype):
        super().__init__(x, y, tiletype)

        self.timer = 0

    def tick(self, dt):
        self.timer += dt

    def draw(self, game):
        color = "red"
        if self.timer % 1 > 0.5:
            color = "green"

        game.display.rect(color, self.get_hitbox())
```

Then you'll need to add it to the `tiles/TileRegistry.py` file, in the `TILE_REGISTRY` list. If you don't do this, you'll get an error telling you to.

DO NOT COPY AND PASTE THE FOLLOWING CODE, edit the file to insert these two things instead.

```py
# This goes at the top with the others
from tiles.FlashingTile import FlashingTile

...

TILE_REGISTRY = [..., FlashingTile]
```

Then, add a tiletype:

```json
"flashing": {
  "lettercode": "F",
  "tileclass": "FlashingTile"
}
```
