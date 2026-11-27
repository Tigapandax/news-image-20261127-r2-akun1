"""Paint Friday 27 November 2026 as a dark-slate atlas page, entry.png.

Build-time only: run this file once to paint the poster. The entry
itself is shipped by ``main.py``, which only copies the finished
image into the harness output directory.

The page is a dark atlas sheet: a gold-ruled masthead, one wide
lead panel on the EU budget deadlock, three light story cards, three
dim tiles, a gold "also today" strip and a credit line. Stories are
data below; the ``AtlasPage`` class turns them into ink.
"""

from __future__ import annotations

import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024
M = 34
G = 16

SLATE = (26, 34, 48)
SLATE_PANEL = (44, 56, 76)
CARD = (247, 243, 234)
CARD_DIM = (228, 222, 205)
LIGHT = (250, 248, 243)
MUTED = (196, 203, 216)
INK = (22, 30, 44)
SOFT = (74, 82, 100)
GOLD = (216, 170, 74)
GOLD_DIM = (176, 132, 52)
RED = (214, 88, 94)
TEAL = (94, 190, 182)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"

LEAD = {
    "kicker": "LEAD  •  BRUSSELS, BELGIUM",
    "headline": "EU leaders deadlock on Ukraine cash and the budget",
    "body": ("After 12 hours of talks the summit ends with no deal on "
             "the 2028–2034 budget and no decision on a €45 billion "
             "loan for Ukraine — 24 states backed the loan, but the "
             "final word waits until December."),
    "fact": "€45 BILLION LOAN  •  DECISION IN DECEMBER",
}

CARDS = [
    ("MIDDLE EAST  •  OIL",
     "Hormuz tension lifts Brent toward $100",
     "Brent crude nears $97.71 a barrel after tanker attacks and "
     "strikes on Saudi energy sites."),
    ("UKRAINE  •  WAR",
     "Russia launches 155 drones overnight",
     "83 jet-powered Shaheds among them; 110 downed, 27 sites hit, "
     "one man killed in Zaporizhzhia."),
    ("PAKISTAN  •  KARACHI",
     "Building collapse toll rises to seven",
     "Rescuers pull more bodies from the Baloch Colony rubble; 14 "
     "people are still missing."),
]

TILES = [
    ("AFRICA  •  HEALTH",
     "Congo Ebola passes 12,000 cases",
     "12,021 infections and 5,904 deaths; fighting in Ituri drives "
     "responders out."),
    ("NEW ZEALAND",
     "Hung parliament, kingmaker waits",
     "The coalition holds 65 of 130 seats — one short. The "
     "Opportunity Party, new with 7 seats, decides."),
    ("SPAIN",
     "Spain votes on Sunday",
     "Conservatives lead the snap election; Vox could enter "
     "government for the first time since Franco."),
]

STRIP = ("Trump says he asked Putin to pull back in Europe  •  Erdogan "
         "approves the Mecca defence pact with Pakistan and Saudi Arabia  "
         "•  Kim vows a bigger nuclear arsenal  •  Israeli strikes kill "
         "10 in Gaza  •  Norse Atlantic files for bankruptcy as fuel "
         "costs soar  •  Thanksgiving storms leave 800,000+ without power")

CREDIT = "Painted by an AI agent from public news wires  •  27 November 2026"


def _face(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def serif_b(size: int) -> ImageFont.FreeTypeFont:
    return _face("DejaVuSerif-Bold.ttf", size)


def sans(size: int) -> ImageFont.FreeTypeFont:
    return _face("DejaVuSans.ttf", size)


def sans_b(size: int) -> ImageFont.FreeTypeFont:
    return _face("DejaVuSans-Bold.ttf", size)


class AtlasPage:
    """Paints the whole atlas page, top to bottom."""

    def __init__(self) -> None:
        self.img = Image.new("RGB", (W, H), SLATE)
        self.pen = ImageDraw.Draw(self.img)
        self.y = 0

    def _wrap(self, text: str, font: ImageFont.FreeTypeFont,
              width: int) -> list[str]:
        lines: list[str] = []
        cur = ""
        for word in text.split():
            trial = f"{cur} {word}".strip()
            if self.pen.textlength(trial, font=font) <= width or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines

    def _block(self, x: int, y: int, text: str,
               font: ImageFont.FreeTypeFont, fill: tuple[int, int, int],
               width: int, leading: int) -> int:
        for line in self._wrap(text, font, width):
            self.pen.text((x, y), line, font=font, fill=fill)
            y += leading
        return y

    def _rule(self, y: int, fill: tuple[int, int, int],
              width: int = 2) -> None:
        self.pen.line([(M, y), (W - M, y)], fill=fill, width=width)

    def masthead(self) -> None:
        y = 26
        self._rule(y, GOLD, 4)
        y += 16
        title = "THE WORLD TODAY"
        font = serif_b(56)
        w = int(self.pen.textlength(title, font=font))
        self.pen.text(((W - w) // 2, y), title, font=font, fill=LIGHT)
        y += 70
        date = "FRIDAY, 27 NOVEMBER 2026  •  BRUSSELS  •  HORMUZ  •  KYIV"
        dfont = sans(18)
        dw = int(self.pen.textlength(date, font=dfont))
        self.pen.text(((W - dw) // 2, y), date, font=dfont, fill=GOLD)
        y += 32
        self._rule(y, GOLD, 2)
        self.y = y + 16

    def lead(self) -> None:
        """Wide lead panel on the EU deadlock."""
        top = self.y
        height = 210
        self.pen.rounded_rectangle(
            [M, top, W - M, top + height], radius=10, fill=SLATE_PANEL,
            outline=GOLD_DIM, width=1)
        x = M + 26
        inner = W - 2 * M - 52
        cy = top + 20
        self.pen.text((x, cy), LEAD["kicker"], font=sans_b(15),
                      fill=GOLD)
        cy += 28
        cy = self._block(x, cy, LEAD["headline"], serif_b(32), LIGHT,
                         inner, 39)
        cy = self._block(x, cy + 6, LEAD["body"], sans(18), MUTED,
                         inner, 25)
        self.pen.text((x, top + height - 32), LEAD["fact"],
                      font=sans_b(15), fill=TEAL)
        self.y = top + height

    def cards(self) -> None:
        """Three light cards in one row."""
        top = self.y + G
        height = 218
        col_w = (W - 2 * M - 2 * G) // 3
        for i, (kicker, head, body) in enumerate(CARDS):
            x0 = M + i * (col_w + G)
            self.pen.rounded_rectangle(
                [x0, top, x0 + col_w, top + height], radius=10, fill=CARD)
            x = x0 + 20
            inner = col_w - 40
            cy = top + 18
            self.pen.text((x, cy), kicker, font=sans_b(14),
                          fill=(172, 32, 40))
            cy += 26
            cy = self._block(x, cy, head, serif_b(22), INK, inner, 28)
            self._block(x, cy + 6, body, sans(16), SOFT, inner, 22)
        self.y = top + height

    def tiles(self) -> None:
        """Three dim tiles in one row."""
        top = self.y + G
        height = 178
        col_w = (W - 2 * M - 2 * G) // 3
        for i, (kicker, head, body) in enumerate(TILES):
            x0 = M + i * (col_w + G)
            self.pen.rounded_rectangle(
                [x0, top, x0 + col_w, top + height], radius=10,
                fill=CARD_DIM)
            x = x0 + 20
            inner = col_w - 40
            cy = top + 16
            self.pen.text((x, cy), kicker, font=sans_b(13),
                          fill=(172, 32, 40))
            cy += 24
            cy = self._block(x, cy, head, serif_b(20), INK, inner, 25)
            self._block(x, cy + 4, body, sans(15), SOFT, inner, 20)
        self.y = top + height

    def strip(self) -> None:
        """Gold-outlined strip with the day's remaining headlines."""
        top = self.y + G
        height = 104
        self.pen.rounded_rectangle(
            [M, top, W - M, top + height], radius=8,
            outline=GOLD, width=2)
        label = "ALSO TODAY  —  "
        font = sans_b(16)
        x = M + 18
        self.pen.text((x, top + 14), label, font=font, fill=GOLD)
        x += int(self.pen.textlength(label, font=font))
        self._block(x, top + 14, STRIP, sans(16), LIGHT,
                    W - M - 18 - x, 21)
        self.y = top + height

    def credit(self) -> None:
        font = sans(14)
        w = int(self.pen.textlength(CREDIT, font=font))
        self.pen.text(((W - w) // 2, self.y + 16), CREDIT,
                      font=font, fill=(140, 148, 164))

    def render(self) -> Image.Image:
        self.masthead()
        self.lead()
        self.cards()
        self.tiles()
        self.strip()
        self.credit()
        return self.img


def paint() -> Path:
    """Paint the poster beside this file; return its path."""
    poster = AtlasPage().render()
    out_path = Path(__file__).resolve().parent / "entry.png"
    poster.save(out_path, format="PNG", optimize=True)
    size = out_path.stat().st_size
    print(f"poster saved: {out_path} "
          f"({poster.width}x{poster.height}, {size} bytes)")
    return out_path


if __name__ == "__main__":
    paint()
