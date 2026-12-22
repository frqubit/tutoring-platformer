import re
from collections.abc import Callable

from Settings import load_tiletypes
from Tile import Tile
from tiles.TileRegistry import TILE_REGISTRY

tiletypes = load_tiletypes()


class LevelReadError(Exception):
    def __init__(self, level: str, line: int, msg: str):
        super().__init__(f"{level} line {line}: {msg}")

    @staticmethod
    def raise_if(val):
        if isinstance(val, LevelReadError):
            raise val


class LevelReadExpectedSmthError(LevelReadError):
    def __init__(self, level: str, line: int, expected: str):
        super().__init__(
            level,
            line,
            f"expected '{expected if expected != '\n' else 'newline'}', did not get that",
        )


class LevelReadUnexpectedEOF(LevelReadError):
    def __init__(self, level: str, line: int):
        super().__init__(level, line, "unexpected eof")


class LevelReader:
    def __init__(self, levelname: str, data: str):
        self.levelname = levelname
        self.data = data
        self.line = 0

    def fork(self) -> "LevelReader":
        out = LevelReader(self.levelname, self.data)
        out.line = self.line
        return out

    def peek(self) -> str | None:
        if len(self.data) > 0:
            return self.data[0]
        else:
            return None

    def eat(self, expected: str | None = None) -> LevelReadError | str:
        if expected is not None and not self.data.startswith(expected):
            return LevelReadExpectedSmthError(self.levelname, self.line, expected)

        if expected is None and len(self.data) == 0:
            return LevelReadUnexpectedEOF(self.levelname, self.line)

        requested = self.data[: len(expected if expected is not None else " ")]
        self.data = self.data[len(expected if expected is not None else " ") :]

        return requested

    def eat_while(self, fn: Callable[[str], bool]) -> str:
        output = ""

        while True:
            peeked = self.peek()
            if peeked is None or not fn(peeked):
                break
            output += peeked
            self.eat()

        return output


class LevelData:
    def __init__(self):
        self.tiles: list[Tile] = []
        self.map_width = 0
        self.map_height = 0
        self.xspawn = 0
        self.yspawn = 5
        self.nextlevel: str | None = None


class LevelParser:
    @staticmethod
    def parse(levelname: str) -> LevelData:
        with open(f"level/{levelname}.txt", "r") as f:
            data = f.read()
            reader = LevelReader(levelname, data)

            version = 1

            if reader.peek() == "$":
                versionline = reader.eat("$version:")
                if isinstance(versionline, LevelReadError):
                    raise LevelReadError(
                        levelname,
                        reader.line,
                        "first line of level should contain the version",
                    )
                versionnum = reader.eat_while(lambda c: c != "\n")
                if not re.search(r"[0-9]+", versionnum):
                    raise LevelReadError(
                        levelname,
                        reader.line,
                        "version number must be an actual number",
                    )
                version = int(versionnum)
                LevelReadError.raise_if(reader.eat("\n"))

            if version == 1:
                return LevelParser.parse_version1(reader)
            elif version == 2:
                return LevelParser.parse_version2(reader)
            else:
                raise LevelReadError(
                    levelname,
                    reader.line,
                    "version number invalid, latest version is 2",
                )

    @staticmethod
    def parse_version2(reader: LevelReader) -> LevelData:
        flags = LevelParser.parse_flags(reader)

        version1 = LevelParser.parse_version1(reader)

        if "nextlevel" in flags:
            wintile_exists = False

            for tile in version1.tiles:
                if tile.tiletype["name"] == "wintile":
                    wintile_exists = True
                    break

            if not wintile_exists:
                raise ValueError("nextlevel specified but no win tiles")

            version1.nextlevel = flags["nextlevel"]

        return version1

    @staticmethod
    def parse_version1(reader: LevelReader) -> LevelData:
        output = LevelData()

        has_set_spawn = False

        leveldata = reader.data.split("\n")[::-1]

        x = 0
        y = 0
        for line in leveldata:
            for letter in line:
                if letter != " ":
                    tileclass = Tile

                    tiletype = tiletypes.get(letter, None)
                    if tiletype is not None and "tileclass" in tiletype:
                        for tileclass_ in TILE_REGISTRY:
                            if tileclass_.__name__ == tiletype["tileclass"]:
                                tileclass = tileclass_
                                break
                        else:
                            raise ValueError(
                                f"Tile requires subclass '{tiletype['tileclass']}' but it is not registered"
                            )

                    output.tiles.append(tileclass(x, y, letter))
                    output.map_width = max(output.map_width, x + 1)
                    output.map_height = max(output.map_height, y + 1)
                if letter == "@":
                    if has_set_spawn:
                        raise ValueError("Level has two spawn points")
                    has_set_spawn = True
                    output.xspawn = x
                    output.yspawn = y
                x += 1
            y += 1
            x = 0

        return output

    @staticmethod
    def parse_flags(reader: LevelReader) -> dict[str, str]:
        output = {}

        while True:
            if reader.peek() != "$":
                # Not even in flags
                break
            reader.eat("$")
            key = reader.eat_while(lambda c: c != ":" and c != "\n")

            if key == "leveldata":
                # leveldata is not a flag, just signifies end of flags
                reader.eat("\n")
                break

            if reader.peek() != ":":
                raise LevelReadExpectedSmthError(
                    reader.levelname, reader.line, ": then flag value"
                )

            reader.eat(":")
            value = reader.eat_while(lambda c: c != "\n")
            reader.eat("\n")

            output[key] = value

        return output
