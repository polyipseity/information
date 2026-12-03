# /// script
# requires-python = ">=3.13.0"
# ///
"""Draw the FINA 4103 definitional figures.

Each drawing is written as SVG beside this script. Commons was searched for
both; nothing usable came back:

- utp_listing_and_trading.svg: "unlisted trading privileges" returned no
  bitmap. "national market system securities information processor" and
  "Regulation NMS" returned only unrelated hits: a tape photograph
  (File:HARVEST-tape.jpg) and National Monument System entries for Washington,
  Michigan, Minnesota and Norfolk. None shows a stock traded beyond its listing
  exchange.
- symbol_one_share_order_book.svg: "bid ask spread midpoint diagram", "limit
  order book schematic ask bid" and "Roll model bid-ask bounce diagram" returned
  only depth charts. Those are File:Order book depth chart.gif and File:Order
  Book, depth of market.jpg. A crossing, File:Price of market balance.svg, and
  File:Bid ask.png also came back. None carries the a_t, b_t, S, m_t notation.
"""

from pathlib import Path

BLUE_FILL = "#d6e4f7"
BLUE_EDGE = "#1f4e9c"
RED_FILL = "#f6d6d6"
RED_EDGE = "#a11f1f"
TEXT = "#1a1a1a"
FONT = "DejaVu Sans, Helvetica, Arial, sans-serif"

BOX_W = 260
BOX_H = 90
DROPS = (
    # (x, label, subtitle, edge, fill)
    (40, "NYSE", "can trade AAPL", BLUE_EDGE, BLUE_FILL),
    (390, "NASDAQ", "can trade AAPL", RED_EDGE, RED_FILL),
    (740, "IEX", "can trade AAPL", RED_EDGE, RED_FILL),
)
BUS_Y = 150


def box(x: float, y: float, w: float, h: float, edge: str, fill: str) -> str:
    return (
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" '
        f'fill="{fill}" stroke="{edge}" stroke-width="3"/>\n'
    )


def label(x: float, y: float, text: str, size: int, weight: str = "normal") -> str:
    return (
        f'  <text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
        f'font-weight="{weight}" fill="{TEXT}" text-anchor="middle">{text}</text>\n'
    )


def arrow(x: float, y1: float, y2: float) -> str:
    head = 9
    return (
        f'  <line x1="{x}" y1="{y1}" x2="{x}" y2="{y2 - head}" '
        f'stroke="#555555" stroke-width="3" marker-end="url(#head)"/>\n'
    )


def build() -> str:
    """Build utp_listing_and_trading.svg."""
    out = [
        '<?xml version="1.0" encoding="UTF-8"?>\n',
        '<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="420" '
        'viewBox="0 0 1120 420" role="img" '
        'aria-label="A stock single-listed on the New York Stock Exchange trading '
        "on the New York Stock Exchange, on Nasdaq through unlisted trading "
        'privileges, and on the IEX through unlisted trading privileges">\n',
        "  <defs>\n",
        '    <marker id="head" markerWidth="10" markerHeight="8" refX="9" refY="4" '
        'orient="auto">\n',
        '      <path d="M0,0 L10,4 L0,8 z" fill="#555555"/>\n',
        "    </marker>\n",
        "  </defs>\n",
    ]

    out.append(box(40, 20, 300, 80, BLUE_EDGE, BLUE_FILL))
    out.append(label(190, 55, "AAPL", 24, "bold"))
    out.append(label(190, 82, "single-listed on NYSE", 17))

    # A bus feeding the three venues from the one stock.
    first = DROPS[0][0] + BOX_W / 2
    last = DROPS[-1][0] + BOX_W / 2
    out.append(
        f'  <line x1="190" y1="100" x2="190" y2="{BUS_Y}" '
        'stroke="#555555" stroke-width="3"/>\n'
    )
    out.append(
        f'  <line x1="{first}" y1="{BUS_Y}" x2="{last}" y2="{BUS_Y}" '
        'stroke="#555555" stroke-width="3"/>\n'
    )

    names = ("listed exchange", "UTP", "UTP")
    for (x, name, sub, edge, fill), note in zip(DROPS, names):
        centre = x + BOX_W / 2
        out.append(arrow(centre, BUS_Y, 250))
        out.append(
            f'  <text x="{centre + 14}" y="196" font-family="{FONT}" '
            f'font-size="18" fill="{TEXT}">{note}</text>\n'
        )
        out.append(box(x, 250, BOX_W, BOX_H, edge, fill))
        out.append(label(centre, 288, name, 22, "bold"))
        out.append(label(centre, 316, sub, 16))

    # The bracket naming the two groups the bus produces.
    out.append(
        '  <path d="M1090,20 L1090,340" stroke="#6a8f3a" stroke-width="3" fill="none" '
        'transform="translate(0,0)"/>\n'
    )
    out.append(
        '  <path d="M1074,20 q16,10 0,20 M1074,160 q16,10 0,20 M1074,320 q16,10 0,20" '
        'stroke="#6a8f3a" stroke-width="3" fill="none"/>\n'
    )
    out.append(
        f'  <text x="1102" y="180" font-family="{FONT}" font-size="18" fill="{TEXT}" '
        'text-anchor="middle" transform="rotate(90 1102 180)">'
        "listing exchange and trading exchanges</text>\n"
    )

    out.append("</svg>\n")
    return "".join(out)


def cell(x: float, y: float, w: float, h: float, edge: str, fill: str) -> str:
    return (
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" '
        f'fill="{fill}" stroke="{edge}" stroke-width="3"/>\n'
    )


def label_sub(x: float, y: float, base: str, sub: str, size: int) -> str:
    return (
        f'  <text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
        f'fill="{TEXT}" text-anchor="middle">{base}'
        f'<tspan dy="4" font-size="{size - 7}">{sub}</tspan></text>\n'
    )


def double_arrow(x: float, y1: float, y2: float) -> str:
    head = 9
    return (
        f'  <line x1="{x}" y1="{y1 + head}" x2="{x}" y2="{y2 - head}" '
        f'stroke="#555555" stroke-width="3" marker-start="url(#head-back)" '
        'marker-end="url(#head)"/>\n'
    )


def build_order_book() -> str:
    """Build symbol_one_share_order_book.svg."""
    out = [
        '<?xml version="1.0" encoding="UTF-8"?>\n',
        '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="430" '
        'viewBox="0 0 900 430" role="img" '
        'aria-label="A one-share order book: one share offered at the ask a, '
        "one share wanted at the bid b, the spread S between the two prices, and "
        'the midpoint m halfway between them">\n',
        "  <defs>\n",
        '    <marker id="head" markerWidth="10" markerHeight="8" refX="9" refY="4" '
        'orient="auto">\n',
        '      <path d="M0,0 L10,4 L0,8 z" fill="#555555"/>\n',
        "    </marker>\n",
        '    <marker id="head-back" markerWidth="10" markerHeight="8" refX="9" '
        'refY="4" orient="auto-start-reverse">\n',
        '      <path d="M0,0 L10,4 L0,8 z" fill="#555555"/>\n',
        "    </marker>\n",
        "  </defs>\n",
    ]

    # Column headers.
    out.append(label(170, 50, "Sell", 24, "bold"))
    out.append(label(450, 50, "price", 24, "bold"))
    out.append(label(730, 50, "Buy", 24, "bold"))
    out.append(
        '  <line x1="60" y1="64" x2="840" y2="64" stroke="#555555" stroke-width="3"/>\n'
    )

    # Ask row, above the bid.
    out.append(cell(60, 80, 220, 80, RED_EDGE, RED_FILL))
    out.append(label(170, 132, "1", 26))
    out.append(cell(340, 80, 220, 80, BLUE_EDGE, BLUE_FILL))
    out.append(label_sub(450, 132, "a", "t", 26))
    out.append(cell(620, 80, 220, 80, "#999999", "#f2f2f2"))

    # Bid row.
    out.append(cell(60, 265, 220, 80, "#999999", "#f2f2f2"))
    out.append(cell(340, 265, 220, 80, BLUE_EDGE, BLUE_FILL))
    out.append(label_sub(450, 317, "b", "t", 26))
    out.append(cell(620, 265, 220, 80, RED_EDGE, RED_FILL))
    out.append(label(730, 317, "1", 26))

    # Midpoint level on its own leader, clear of the price column.
    out.append(
        '  <line x1="100" y1="212" x2="332" y2="212" stroke="#555555" '
        'stroke-width="2" stroke-dasharray="8 6"/>\n'
    )
    out.append(label_sub(82, 219, "m", "t", 22))
    # The spread between the two price levels, inside the price column.
    out.append(double_arrow(450, 161, 264))
    out.append(label(486, 219, "S", 22))

    eq_left = (
        '  <text x="300" y="400" font-family="{0}" font-size="24" fill="{1}" '
        'text-anchor="middle">S = a'
        '<tspan dy="5" font-size="17">t</tspan><tspan dy="-5"> − b</tspan>'
        '<tspan dy="5" font-size="17">t</tspan></text>\n'
    ).format(FONT, TEXT)
    eq_right = (
        '  <text x="620" y="385" font-family="{0}" font-size="24" fill="{1}" '
        'text-anchor="middle">m'
        '<tspan dy="5" font-size="17">t</tspan><tspan dy="-5"> = (a</tspan>'
        '<tspan dy="5" font-size="17">t</tspan><tspan dy="-5"> + b</tspan>'
        '<tspan dy="5" font-size="17">t</tspan><tspan dy="-5">) / 2</tspan>'
        "</text>\n"
    ).format(FONT, TEXT)
    out.append(eq_left)
    out.append(eq_right)

    out.append("</svg>\n")
    return "".join(out)


def _normalise_text_output(svg: str) -> str:
    """Strip trailing spaces and tabs from every line, then end the file in one newline.

    The repository's hooks fix both at commit time, so a drawing that kept either
    would show up modified the moment it was committed.
    """
    lines = [line.rstrip(" \t\r") for line in svg.split("\n")]
    while lines and not lines[-1]:
        lines.pop()
    return "\n".join(lines) + "\n"


def main() -> None:
    drawings = (
        ("utp_listing_and_trading.svg", build()),
        ("symbol_one_share_order_book.svg", build_order_book()),
    )
    for name, svg in drawings:
        target = Path(__file__).with_name(name)
        target.write_text(_normalise_text_output(svg), encoding="utf-8")
        print(f"wrote {target}")


if __name__ == "__main__":
    main()
