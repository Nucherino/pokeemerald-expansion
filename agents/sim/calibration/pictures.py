"""The pictures: heatmaps (bosses down, types across), the bosses in story order as a difficulty curve, and what a
what-if switch changes (bosses down, advice and level step across).

A picture is a list of shapes drawn twice from the same numbers: as SVG text and, with Pillow, as PNG at two pixels
a unit. It draws what it is given; which cell goes where is report.py's business.
"""
from dataclasses import dataclass
from html import escape
from io import BytesIO
from pathlib import Path

WHITE, INK, GREY, LINE, EMPTY = "#ffffff", "#191919", "#666666", "#dcdcdc", "#efefef"
# One blue ramp: white from 90% of wins up, darker the fewer.
RAMP = ((0, "#08285a"), (20, "#0e3d7e"), (35, "#1757ac"), (50, "#2370cd"), (60, "#519ced"), (70, "#84b9f3"), (80, "#b6d5f8"),
        (90, "#ffffff"))
# Series of the curve (checked for colour-blind separation; the real players are the ink, a diamond).
SERIES = {"real": (INK, "diamond"), "as_played": ("#257de0", "circle"), "full": ("#00b894", "circle"),
          "partial": ("#6a4ce2", "circle"), "none": ("#f47230", "circle")}


# A change in points: red fewer wins, blue more, a neutral grey in the middle. TOO_FEW is darker than any of those.
CHANGE = ((-40, "#8c1d24"), (-20, "#d0454c"), (-10, "#eea59d"), (0, "#f0efec"), (10, "#a7c6ee"), (20, "#4a87d3"), (40, "#144a93"))
TOO_FEW = "#bdbcb8"


def shade(value: float, ramp: tuple = RAMP) -> str:
    low = ramp[0]
    for high in ramp:
        if value <= high[0]:
            share = 0 if high[0] == low[0] else (value - low[0]) / (high[0] - low[0])
            a, b = (tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in (low[1], high[1]))
            return "#" + "".join(f"{round(x + (y - x) * share):02x}" for x, y in zip(a, b))
        low = high
    return ramp[-1][1]


def luminance(colour: str) -> float:
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in (int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5))]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def ink_on(colour: str) -> str:
    """Dark or white text, whichever contrasts more with the cell."""
    back = luminance(colour)
    return WHITE if 1.05 / (back + 0.05) > (back + 0.05) / (luminance(INK) + 0.05) else INK


class Picture:
    colours = 96  # of the PNG's palette, which keeps it small; 0: no palette (a colour few cells have is not lost)

    def __init__(self, width: int, height: int):
        self.width, self.height, self.shapes = width, height, []

    def rect(self, x, y, w, h, fill, outline=None):
        self.shapes.append(("rect", x, y, w, h, fill, outline))

    def line(self, x1, y1, x2, y2, colour, width=1):
        self.shapes.append(("line", x1, y1, x2, y2, colour, width))

    def polygon(self, points, fill):
        self.shapes.append(("polygon", tuple(points), fill))

    def dot(self, x, y, radius, fill):
        self.shapes.append(("dot", x, y, radius, fill))

    def text(self, x, y, words, size=11, colour=INK, anchor="middle"):
        """y is the middle of the line; anchor start, middle or end."""
        self.shapes.append(("text", x, y, str(words), size, colour, anchor))

    def svg(self) -> str:
        out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}" width="{self.width}" height="{self.height}" '
               f'font-family="system-ui, -apple-system, Segoe UI, sans-serif">', f'<rect width="100%" height="100%" fill="{WHITE}"/>']
        for kind, *v in self.shapes:
            if kind == "rect":
                x, y, w, h, fill, outline = v
                out.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}"' + (f' stroke="{outline}"' if outline else "") + "/>")
            elif kind == "line":
                x1, y1, x2, y2, colour, width = v
                out.append(f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{colour}" stroke-width="{width:g}"/>')
            elif kind == "polygon":
                out.append(f'<polygon points="{" ".join(f"{x:g},{y:g}" for x, y in v[0])}" fill="{v[1]}"/>')
            elif kind == "dot":
                x, y, radius, fill = v
                out.append(f'<circle cx="{x:g}" cy="{y:g}" r="{radius:g}" fill="{fill}"/>')
            else:
                x, y, words, size, colour, anchor = v
                out.append(f'<text x="{x:g}" y="{y + size * 0.36:g}" font-size="{size:g}" fill="{colour}" text-anchor="{anchor}">{escape(words)}</text>')
        return "\n".join(out + ["</svg>"]) + "\n"

    def png(self) -> bytes:
        from PIL import Image, ImageDraw, ImageFont  # only the PNGs need it

        big, fonts = 4, {}  # drawn large and halved: smooth dots and lines
        image = Image.new("RGB", (self.width * big, self.height * big), WHITE)
        draw = ImageDraw.Draw(image)
        for kind, *v in self.shapes:
            if kind == "rect":
                x, y, w, h, fill, outline = v
                draw.rectangle([x * big, y * big, (x + w) * big - 1, (y + h) * big - 1], fill=fill, outline=outline, width=big)
            elif kind == "line":
                x1, y1, x2, y2, colour, width = v
                draw.line([x1 * big, y1 * big, x2 * big, y2 * big], fill=colour, width=round(width * big))
            elif kind == "polygon":
                draw.polygon([(x * big, y * big) for x, y in v[0]], fill=v[1])
            elif kind == "dot":
                x, y, radius, fill = v
                draw.ellipse([(x - radius) * big, (y - radius) * big, (x + radius) * big, (y + radius) * big], fill=fill)
            else:
                x, y, words, size, colour, anchor = v
                font = fonts.setdefault(size, ImageFont.load_default(size=size * big))  # the font Pillow carries: the same everywhere
                draw.text((x * big, y * big), words, fill=colour, font=font, anchor={"start": "l", "middle": "m", "end": "r"}[anchor] + "m")
        out = BytesIO()
        image = image.resize((self.width * 2, self.height * 2), Image.BOX)
        if self.colours:
            image = image.quantize(self.colours, dither=Image.Dither.NONE)
        image.save(out, "PNG", optimize=True)
        return out.getvalue()

    def save(self, stem: Path):
        stem.with_suffix(".svg").write_text(self.svg())
        stem.with_suffix(".png").write_bytes(self.png())


@dataclass
class Square:
    """One cell of a heatmap. value None: nothing to show, `word` says why in a letter or two."""
    value: float | None = None
    marked: bool = False  # few fights; in a picture of changes: the change can be told
    word: str = "-"


LEFT, CELL_W, CELL_H, GAP = 106, 30, 22, 2


def heatmap(title: str, subtitle: str, rows: list, columns: list, squares: dict, footnote: str) -> Picture:
    """squares[row, column] for the labels given. The last column is set apart (all types)."""
    step_x, step_y, apart = CELL_W + GAP, CELL_H + GAP, 4
    width = LEFT + step_x * len(columns) + apart + 8
    top = 92
    picture = Picture(width, top + step_y * len(rows) + 28)
    picture.text(8, 16, title, 15, INK, "start")
    picture.text(8, 34, subtitle, 11, GREY, "start")
    # The key, one line: the ramp, what marks mean.
    x, y = 8, 55
    picture.text(x, y, "won:", 11, GREY, "start")
    x += 28
    for value in (0, 20, 35, 50, 60, 70, 80, 90):
        fill = shade(value)
        picture.rect(x, y - 8, 26, 16, fill, LINE if value >= 90 else None)
        picture.text(x + 13, y, f"{value}+" if value == 90 else value, 9, ink_on(fill))
        x += 27
    x += 12
    picture.rect(x, y - 8, 16, 16, shade(70))
    picture.dot(x + 12.5, y - 4.5, 2, ink_on(shade(70)))
    picture.text(x + 21, y, footnote, 11, GREY, "start")
    x += 21 + len(footnote) * 5.6 + 12
    picture.rect(x, y - 8, 16, 16, EMPTY)
    picture.text(x + 8, y, "-", 11, GREY)
    picture.text(x + 21, y, "not measured", 11, GREY, "start")

    def at(column: int) -> float:
        return LEFT + step_x * column + (apart if column == len(columns) - 1 else 0)

    for j, column in enumerate(columns):
        picture.text(at(j) + CELL_W / 2, top - 10, column, 9.5, INK)
    for i, row in enumerate(rows):
        y = top + step_y * i
        picture.text(LEFT - 6, y + CELL_H / 2, row, 10.5, INK, "end")
        for j, column in enumerate(columns):
            square, x = squares.get((row, column), Square()), at(j)
            if square.value is None:
                picture.rect(x, y, CELL_W, CELL_H, EMPTY)
                picture.text(x + CELL_W / 2, y + CELL_H / 2, square.word, 10, GREY)
                continue
            fill = shade(square.value)
            picture.rect(x, y, CELL_W, CELL_H, fill, LINE if square.value >= 85 else None)
            picture.text(x + CELL_W / 2, y + CELL_H / 2 + 0.5, round(square.value), 11.5, ink_on(fill))
            if square.marked:
                picture.dot(x + CELL_W - 3.5, y + 3.5, 1.5, ink_on(fill))
    picture.text(8, picture.height - 12, "Rows run in story order, top to bottom.", 10, GREY, "start")
    return picture


CHANGE_W, ADVICE_GAP = 34, 5


def changes(title: str, subtitle: str, rows: list, advice: list, levels: list, blocks: list, few: int) -> Picture:
    """What a switch changes. blocks: [(heading, {(row, column): Square})], one under another, a column being
    (advice's index, level's index); a Square's value is the change in points, `marked` that it can be told."""
    step_x, step_y = CHANGE_W + GAP, CELL_H + GAP
    wide = step_x * len(levels)
    width = max(LEFT + (wide + ADVICE_GAP) * len(advice) + 8, 470)
    head, between = 40, 14
    top = 116
    picture = Picture(width, top + len(blocks) * (head + step_y * len(rows) + between) + 8)
    picture.colours = 0  # reds or blues that only a few cells have would be merged into grey
    picture.text(8, 16, title, 15, INK, "start")
    picture.text(8, 34, subtitle, 11, GREY, "start")
    # The key: the ramp on one line, what the marks mean on the next.
    x, y = 8, 56
    picture.text(x, y, "fewer wins", 10.5, GREY, "start")
    x += 58
    for value, fill in CHANGE:
        picture.rect(x, y - 8, 32, 16, fill, LINE)
        picture.text(x + 16, y, f"{value:+d}" if value else "0", 9, ink_on(fill))
        x += 33
    picture.text(x + 6, y, "more wins", 10.5, GREY, "start")
    y = 80
    picture.rect(8, y - 8, 16, 16, CHANGE[3][1], INK)
    picture.text(29, y, "outlined: the change can be told (95%)", 10.5, GREY, "start")
    picture.rect(232, y - 8, 26, 16, TOO_FEW)
    picture.text(245, y, "few", 9, INK)
    picture.text(263, y, f"under {few} fights a side", 10.5, GREY, "start")
    y = 100
    picture.rect(8, y - 8, 26, 16, TOO_FEW)
    picture.text(21, y, "part", 9, INK)
    picture.text(39, y, "a type is missing", 10.5, GREY, "start")
    picture.rect(150, y - 8, 16, 16, WHITE, LINE)
    picture.text(158, y, "-", 11, GREY)
    picture.text(171, y, "not fought on both sides", 10.5, GREY, "start")
    picture.rect(320, y - 8, 26, 16, WHITE, LINE)
    picture.text(333, y, "n/a", 9, GREY)
    picture.text(351, y, "no such cell", 10.5, GREY, "start")

    def at(a: int, b: int) -> float:
        return LEFT + (wide + ADVICE_GAP) * a + step_x * b

    y = top
    for heading, squares in blocks:
        picture.text(8, y + 12, heading, 12.5, INK, "start")
        for a, name in enumerate(advice):
            picture.text(at(a, 0) + (wide - GAP) / 2, y + 16, name, 10.5, INK)
            for b, level in enumerate(levels):
                picture.text(at(a, b) + CHANGE_W / 2, y + 31, level, 9, GREY)
        y += head
        for row in rows:
            picture.text(LEFT - 6, y + CELL_H / 2, row, 10.5, INK, "end")
            for a in range(len(advice)):
                for b in range(len(levels)):
                    square, x = squares.get((row, (a, b)), Square()), at(a, b)
                    if square.value is None:
                        grey = square.word in ("few", "part")
                        picture.rect(x, y, CHANGE_W, CELL_H, TOO_FEW if grey else WHITE, None if grey else LINE)
                        picture.text(x + CHANGE_W / 2, y + CELL_H / 2, square.word, 9.5, INK if grey else GREY)
                        continue
                    fill = shade(square.value, CHANGE)
                    picture.rect(x, y, CHANGE_W, CELL_H, fill, INK if square.marked else None)
                    number = round(square.value)
                    picture.text(x + CHANGE_W / 2, y + CELL_H / 2 + 0.5, f"{number:+d}" if number else "0", 11, ink_on(fill))
            y += step_y
        y += between
    return picture


def curve(title: str, subtitle: str, rows: list, series: list) -> Picture:
    """series: [(name, label, {row: (rate, low, high)})], names of SERIES. Bosses down, the win rate across."""
    row_h, left, plot, top = 34, 108, 250, 66 + 16 * ((len(series) + 1) // 2)
    picture = Picture(left + plot + 20, top + row_h * len(rows) + 30)
    picture.text(8, 16, title, 14, INK, "start")
    picture.text(8, 34, subtitle, 10.5, GREY, "start")
    for n, (name, words, _) in enumerate(series):
        x, y = 8 + 180 * (n % 2), 54 + 16 * (n // 2)
        marker(picture, name, x + 6, y)
        picture.text(x + 16, y, words, 10.5, INK, "start")

    def across(value: float) -> float:
        return left + plot * value / 100

    for value in range(0, 101, 25):
        picture.line(across(value), top, across(value), top + row_h * len(rows), LINE)
        picture.text(across(value), top - 9, f"{value}%", 9.5, GREY)
        picture.text(across(value), top + row_h * len(rows) + 10, f"{value}%", 9.5, GREY)
    for i, row in enumerate(rows):
        picture.text(left - 8, top + row_h * (i + 0.5), row, 10.5, INK, "end")
        picture.line(8, top + row_h * (i + 1), left + plot, top + row_h * (i + 1), "#f4f4f4")

    def down(i: int, n: int) -> float:  # each series has its own height in the row, so that none hides another
        return top + row_h * i + row_h / 2 + (n - (len(series) - 1) / 2) * 6.5

    for n, (name, _, values) in enumerate(series):
        colour = SERIES[name][0]
        for i, row in enumerate(rows):
            if row not in values:
                continue
            value, low, high = values[row]
            if low is not None:
                picture.line(across(low), down(i, n), across(high), down(i, n), colour, 1.2)
            if i + 1 < len(rows) and rows[i + 1] in values:  # joined only to the boss right after
                picture.line(across(value), down(i, n), across(values[rows[i + 1]][0]), down(i + 1, n), colour, 0.8)
        for i, row in enumerate(rows):
            if row in values:
                marker(picture, name, across(values[row][0]), down(i, n))
    picture.text(8, picture.height - 10, "Line through a mark: the 95% interval.", 10, GREY, "start")
    return picture


def marker(picture: Picture, name: str, x: float, y: float):
    colour, kind = SERIES[name]
    if kind == "diamond":
        picture.polygon([(x, y - 4.5), (x + 4.5, y), (x, y + 4.5), (x - 4.5, y)], colour)
    else:
        picture.dot(x, y, 3.5, colour)
