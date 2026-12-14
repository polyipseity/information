"""LaTeX conversion for the convert_wiki pipeline.

Converts HTML fragments into LaTeX strings: the contents of a Wikipedia
texhtml span, an ``sfrac`` span, a radical notation, and the nested formatting
inside them.

``<math>`` ``alttext`` is not an input here.  It already holds LaTeX, and
``WikiHtmlConverter._handle_math`` reads it in ``converter``, preparing it
with ``_prepare_math_alttext``.  This module only writes ``alttext``, when it
replaces a texhtml or ``sfrac`` span with a ``<math>`` element
(``replace_texhtml_math_with_math``, ``replace_sfrac_with_math``).
"""

import re
from collections.abc import Iterable

from bs4 import (
    BeautifulSoup,
    CData,
    Comment,
    Doctype,
    NavigableString,
    PageElement,
    Tag,
)
from bs4.element import Script, Stylesheet

"""Accent glyphs Wikipedia stacks above a base in its legacy math markup."""
_ACCENT_COMMANDS: dict[str, str] = {
    "\u22c5": "\\dot",  # dot operator
    "\u02d9": "\\dot",  # dot above
    "\u00af": "\\bar",  # macron
    "\u203e": "\\bar",  # overline
    "\u02c6": "\\hat",  # modifier letter circumflex
    "\u02dc": "\\tilde",  # small tilde
    "\u02c7": "\\check",  # caron
    "\u00a8": "\\ddot",  # diaeresis
}
"""LaTeX commands for unicode math letters with no short ASCII spelling."""
_MATH_LETTER_COMMANDS: dict[str, str] = {
    "\u0127": "\\hbar",  # h with stroke
    "\u210f": "\\hbar",  # planck constant
}
"""Regex matching the ``line-height`` of a legacy stacked math block."""
_BLOCK_LINE_HEIGHT_REGEX = re.compile(r"line-height:\s*([0-9.]+)")
"""LaTeX kernel operator names that have a dedicated macro of the same name."""
_OPERATOR_NAMES: frozenset[str] = frozenset(
    {
        "arccos",
        "arcsin",
        "arctan",
        "arg",
        "bmod",
        "cos",
        "cosh",
        "cot",
        "coth",
        "csc",
        "deg",
        "det",
        "dim",
        "exp",
        "gcd",
        "hom",
        "inf",
        "ker",
        "lg",
        "lim",
        "liminf",
        "limsup",
        "ln",
        "log",
        "max",
        "min",
        "Pr",
        "sec",
        "sin",
        "sinh",
        "sup",
        "tan",
        "tanh",
    }
)
"""Operator names with no dedicated macro, set upright via ``\\operatorname``."""
_OPERATORNAME_NAMES: frozenset[str] = frozenset({"lcm", "rect", "sgn", "sinc"})
"""LaTeX rendering of every name in ``_OPERATOR_NAMES`` and ``_OPERATORNAME_NAMES``."""
_LATEX_OPERATORS: dict[str, str] = {
    **{name: "\\" + name for name in _OPERATOR_NAMES},
    **{name: "\\operatorname{" + name + "}" for name in _OPERATORNAME_NAMES},
}
"""Regex matching a whole operator name, longest first, outside words and commands."""
_OPERATOR_REGEX = re.compile(
    "(?<![A-Za-z\\\\])("
    + "|".join(sorted(_LATEX_OPERATORS, key=len, reverse=True))
    + ")(?![A-Za-z])"
)
"""Unicode Greek letters mapped to their LaTeX spellings."""
_LATEX_GREEK: dict[str, str] = {
    "\u0391": "A",
    "\u0392": "B",
    "\u0393": "{\\Gamma}",
    "\u0394": "{\\Delta}",
    "\u0395": "E",
    "\u0396": "Z",
    "\u0397": "H",
    "\u0398": "{\\Theta}",
    "\u0399": "I",
    "\u039a": "K",
    "\u039b": "{\\Lambda}",
    "\u039c": "M",
    "\u039d": "N",
    "\u039e": "{\\Xi}",
    "\u039f": "O",
    "\u03a0": "{\\Pi}",
    "\u03a1": "P",
    "\u03a3": "{\\Sigma}",
    "\u03a4": "T",
    "\u03a5": "{\\Upsilon}",
    "\u03a6": "{\\Phi}",
    "\u03a7": "X",
    "\u03a8": "{\\Psi}",
    "\u03a9": "{\\Omega}",
    "\u03b1": "{\\alpha}",
    "\u03b2": "{\\beta}",
    "\u03b3": "{\\gamma}",
    "\u03b4": "{\\delta}",
    "\u03b5": "{\\varepsilon}",
    "\u03b6": "{\\zeta}",
    "\u03b7": "{\\eta}",
    "\u03b8": "{\\theta}",
    "\u03b9": "{\\iota}",
    "\u03ba": "{\\kappa}",
    "\u03bb": "{\\lambda}",
    "\u03bc": "{\\mu}",
    "\u03bd": "{\\nu}",
    "\u03be": "{\\xi}",
    "\u03bf": "o",
    "\u03c0": "{\\pi}",
    "\u03c1": "{\\rho}",
    "\u03c2": "{\\varsigma}",
    "\u03c3": "{\\sigma}",
    "\u03c4": "{\\tau}",
    "\u03c5": "{\\upsilon}",
    "\u03c6": "{\\varphi}",
    "\u03c7": "{\\chi}",
    "\u03c8": "{\\psi}",
    "\u03c9": "{\\omega}",
}
"""LaTeX special-character escapes for plain text segments."""
_LATEX_SPECIAL = str.maketrans(
    {
        "\\": "\\textbackslash{}",
        "&": "\\&",
        "%": "\\%",
        "$": "\\$",
        "#": "\\#",
        "_": "\\_",
        "{": "\\{",
        "}": "\\}",
        "~": "\\textasciitilde{}",
    }
)


class LatexConverter:
    """Handles conversion of HTML math fragments to LaTeX.

    All methods are classmethods or staticmethods — no instance state
    needed.
    """

    @classmethod
    def texhtml_to_latex(cls, ele: PageElement) -> str:
        """Convert a texhtml HTML subtree to a LaTeX string."""
        if isinstance(ele, NavigableString):
            raw = str(ele)
            stripped = raw.strip()
            if not stripped:
                return ""
            text = cls._escape_latex_text(re.sub(r"\s+", " ", stripped))
            if raw[:1].isspace():
                text = f" {text}"
            if raw[-1:].isspace():
                text = f"{text} "
            return text
        if not isinstance(ele, Tag):
            return ""
        tag = ele.name
        classes = frozenset(ele.get_attribute_list("class"))
        style = str(ele.get("style", ""))
        # sr-only spans are invisible a11y separators.
        if "sr-only" in classes:
            return ""
        # Math fractions.
        if "sfrac" in classes:
            return cls.texhtml_to_latex_sfrac(ele)
        # Subscript/superscript.
        if tag == "sub":
            return f"_{{{cls.texhtml_to_latex_children(ele.children)}}}"
        if tag == "sup":
            return f"^{{{cls.texhtml_to_latex_children(ele.children)}}}"
        # Bold/italic.
        if tag in ("b", "strong"):
            return f"\\mathbf{{{cls.texhtml_to_latex_children(ele.children)}}}"
        if tag in ("i", "em"):
            return cls.texhtml_to_latex_children(ele.children)
        # Radical radicand (border-top span inside a nowrap).
        if cls._is_border_top_radicand_style(style):
            return cls.texhtml_to_latex_children(ele.children)
        # Fallback: recurse into children (nowrap, num, den, tion, etc.).
        return cls.texhtml_to_latex_children(ele.children)

    @staticmethod
    def _is_border_top_radicand_style(style: str) -> bool:
        """Whether *style* marks a radical vinculum (a real ``border-top``)."""
        return re.search(r"border-top\s*:\s*(?!none)", style) is not None

    @classmethod
    def texhtml_to_latex_children(cls, children: Iterable[PageElement]) -> str:
        """Process children in batch, detecting radical patterns across siblings."""
        result_parts: list[str] = []
        child_list = list(children)
        # Significant children: skip metadata/embedded-program nodes and
        # whitespace-only text nodes. A word joiner (U+2060) is stripped but the
        # rest of the node is kept (handled as a transformed node below).
        significant: list[tuple[int, PageElement]] = []
        for index, child in enumerate(child_list):
            if isinstance(child, (Comment, Doctype, CData, Script, Stylesheet)):
                continue
            if isinstance(child, NavigableString):
                stripped = str(child).replace("\u2060", "")
                if not stripped.strip():
                    continue
            significant.append((index, child))

        i = 0
        while i < len(significant):
            _, child = significant[i]
            # A word-joiner-bearing text node is significant but must be
            # converted with the joiner removed.
            if isinstance(child, NavigableString):
                stripped = str(child).replace("\u2060", "")
                if stripped != str(child):
                    result_parts.append(cls.texhtml_to_latex(NavigableString(stripped)))
                    i += 1
                    continue
            # Detect radical patterns: [sup?] √ [border-top span]
            if (
                isinstance(child, Tag)
                and child.name == "sup"
                and i + 2 < len(significant)
            ):
                _, next1 = significant[i + 1]
                _, next2 = significant[i + 2]
                if (
                    cls._is_sqrt_entity(next1)
                    and isinstance(next2, Tag)
                    and cls._is_border_top_radicand_style(str(next2.get("style", "")))
                ):
                    index = cls.texhtml_to_latex_children(child.children)
                    radicand = cls.texhtml_to_latex(next2)
                    result_parts.append(f"\\sqrt[{index}]{{{radicand}}}")
                    i += 3
                    continue
            if cls._is_sqrt_entity(child) and i + 1 < len(significant):
                _, next1 = significant[i + 1]
                if isinstance(next1, Tag) and cls._is_border_top_radicand_style(
                    str(next1.get("style", ""))
                ):
                    radicand = cls.texhtml_to_latex(next1)
                    result_parts.append(f"\\sqrt{{{radicand}}}")
                    i += 2
                    continue
            result_parts.append(cls.texhtml_to_latex(child))
            i += 1
        return "".join(result_parts)

    @classmethod
    def texhtml_to_latex_sfrac(cls, ele: Tag) -> str:
        """Convert a ``sfrac`` span to LaTeX.

        Two layouts exist. The class-based one puts ``span.num`` and
        ``span.den`` inside a ``tion`` wrapper; the style-based one has no
        classes and encodes the parts as stacked ``display: block`` children
        whose ``line-height`` says which part is which. A shrunk first block
        holding an accent glyph is an accent over its base, not a numerator,
        so it is read before the fraction reading. A layout neither reading
        covers is a defect and raises rather than emitting an empty fraction.
        """
        num_span = ele.find(("span",), class_="num")
        den_span = ele.find(("span",), class_="den")
        if isinstance(num_span, Tag) and isinstance(den_span, Tag):
            numerator = cls.texhtml_to_latex_children(num_span.children)
            denominator = cls.texhtml_to_latex_children(den_span.children)
            return f"\\frac{{{numerator}}}{{{denominator}}}"
        blocks = cls._stacked_blocks(ele)
        if len(blocks) == 2:
            top, bottom = blocks
            accent = cls._accent_command(top)
            if accent is not None:
                base = cls.texhtml_to_latex_children(bottom.children)
                return f"{accent}{{{base}}}"
            if [cls._line_height(block) for block in blocks] == ["0.3", "0.7"]:
                numerator = cls.texhtml_to_latex_children(top.children)
                denominator = cls.texhtml_to_latex_children(bottom.children)
                return f"\\frac{{{numerator}}}{{{denominator}}}"
        raise ValueError(f"unreadable sfrac layout: {ele.decode_contents()[:200]}")

    @staticmethod
    def _stacked_blocks(ele: Tag) -> list[Tag]:
        """Return the ``display: block`` children that stack a legacy fraction."""
        return [
            child
            for child in ele.find_all("span")
            if "display: block" in str(child.get("style", ""))
        ]

    @staticmethod
    def _line_height(ele: Tag) -> str | None:
        """Return the ``line-height`` of a stacked block, if it declares one."""
        match = _BLOCK_LINE_HEIGHT_REGEX.search(str(ele.get("style", "")))
        return match.group(1) if match else None

    @classmethod
    def _accent_command(cls, ele: Tag) -> str | None:
        """Return the accent command for a block holding only an accent glyph."""
        text = ele.get_text(strip=True)
        if len(text) == 1 and text in _ACCENT_COMMANDS:
            return _ACCENT_COMMANDS[text]
        return None

    @classmethod
    def replace_texhtml_math_with_math(cls, ele: Tag, soup: BeautifulSoup) -> None:
        """Replace legacy texhtml spans that plain text cannot carry.

        Wikipedia renders part of a formula as HTML instead of MathML: a radical
        drawn as a root sign above a bordered span, a fraction or an accent
        stacked out of styled blocks, and the script that belongs to them. As
        text the vinculum is lost, a fraction collapses to an empty one, and the
        script is left behind as a stray ``<sup>``, so these spans become
        ``<math>`` elements instead. A span holding plain italic letters needs
        no math and is left alone, since prose would otherwise turn into a run
        of single-letter formulas.

        *soup* must be the ``BeautifulSoup`` instance that owns *ele* (to create
        new tags).
        """
        for span in list(ele.find_all("span", class_="texhtml")):
            if not cls._needs_math(span):
                continue
            math_tag = soup.new_tag("math", alttext=cls.texhtml_to_latex(span))
            wrapper = soup.new_tag("span", attrs={"class": "mwe-math-mathml-inline"})
            wrapper.append(math_tag)
            span.replace_with(wrapper)

    @classmethod
    def _needs_math(cls, ele: Tag) -> bool:
        """Whether a texhtml span carries structure that text cannot show."""
        if ele.find(("span",), class_="sfrac") is not None:
            return True
        return any(
            cls._is_sqrt_entity(descendant)
            or "border-top" in str(descendant.get("style", ""))
            for descendant in ele.find_all("span")
        )

    @classmethod
    def replace_sfrac_with_math(cls, ele: Tag, soup: BeautifulSoup) -> None:
        """Replace sfrac elements with inline ``<math>`` elements.

        *soup* must be the ``BeautifulSoup`` instance that owns *ele* (to
        create new tags).
        """
        for sfrac in list(ele.find_all("span", class_="sfrac")):
            if not isinstance(sfrac, Tag):
                continue
            latex = cls.texhtml_to_latex_sfrac(sfrac)
            math_tag = soup.new_tag("math", alttext=latex)
            wrapper = soup.new_tag("span", attrs={"class": "mwe-math-mathml-inline"})
            wrapper.append(math_tag)
            sfrac.replace_with(wrapper)

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _escape_latex_text(text: str) -> str:
        r"""Escape LaTeX specials and Unicode Greek, mapping operator names.

        The text is split at operator names so each plain segment is escaped
        exactly once. This ordering matters because the operator replacement
        inserts backslashes: ``sin`` becomes ``\sin`` here, and that inserted
        backslash must not be re-escaped by the segment escaper.

        U+22C5 (``\u22c5``) has two roles decided by position: as a lone glyph in
        a stacked-block accent (see ``_ACCENT_COMMANDS`` / ``_accent_command``) it
        is rendered as ``\dot{...}``; in plain text here it is a multiplication
        dot rendered as ``\cdot{}``.
        """
        parts: list[str] = []
        start = 0
        for match in _OPERATOR_REGEX.finditer(text):
            parts.append(
                LatexConverter._escape_latex_text_segment(text[start : match.start()])
            )
            parts.append(_LATEX_OPERATORS[match.group(0)])
            start = match.end()
        parts.append(LatexConverter._escape_latex_text_segment(text[start:]))
        return "".join(parts)

    @staticmethod
    def _escape_latex_text_segment(text: str) -> str:
        """Escape LaTeX special characters and convert Unicode Greek in plain text."""
        text = text.translate(_LATEX_SPECIAL)
        for char, latex in _LATEX_GREEK.items():
            text = text.replace(char, latex)
        for char, latex in _MATH_LETTER_COMMANDS.items():
            text = text.replace(char, latex)
        text = text.replace("\u22c5", "\\cdot{}")
        return text

    @staticmethod
    def _is_sqrt_entity(ele: PageElement) -> bool:
        """Check if *ele* is a ``<span typeof="mw:Entity">`` containing √."""
        return (
            isinstance(ele, Tag)
            and ele.name == "span"
            and "mw:Entity" in str(ele.get("typeof", ""))
            and "\u221a" in ele.get_text()
        )


"""Public API of this module (empty)."""
__all__ = ()
