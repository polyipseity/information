#!/usr/bin/env python
# /// script
# dependencies = [
#   "matplotlib>=3.11.0",
#   "numpy>=2.0.0",
#   "pandas>=3.0.0",
# ]
# requires-python = ">=3.13.0"
# ///

"""Draw a histogram of the midterm examination marks in each data file.

Reads ``midterm examination data.csv`` and ``midterm examination data (1).csv``
from the current directory, and skips either one that is absent. For each file
it writes an SVG histogram and a CSV of summary statistics, in that directory.
"""

from os import path

import matplotlib
import numpy as np
import pandas as pd

# Pin the element-id salt: without it matplotlib derives ids from a fresh uuid4
# per process, so redrawing unchanged data would still diff. The date and the
# library version stamp are stripped from the file afterwards.
matplotlib.rcParams["svg.hashsalt"] = "information.academia-ingest"


def _normalise_text_output(text: str) -> str:
    """Strip trailing spaces and tabs from every line, then end the text in one newline.

    The repository's hooks fix both at commit time, so a drawing that kept either
    would show up modified the moment it was committed.
    """
    lines = [line.rstrip(" \t\r") for line in text.split("\n")]
    while lines and not lines[-1]:
        lines.pop()
    return "\n".join(lines) + "\n"


def _normalise_text_output_file(file_path: str) -> None:
    """Write ``file_path`` back through :func:`_normalise_text_output`."""
    with open(file_path, "rb") as handle:
        text = handle.read().decode("utf-8")
    with open(file_path, "wb") as handle:
        handle.write(_normalise_text_output(text).encode("utf-8"))


def _drop_svg_metadata(file_path: str) -> None:
    """Remove the RDF block that stamps the library version into the file.

    Upgrading matplotlib would otherwise rewrite every drawing.
    """
    with open(file_path, "rb") as handle:
        data = handle.read()
    start = data.find(b"<metadata>")
    end = data.find(b"</metadata>")
    if start < 0 or end < 0:
        return
    end += len(b"</metadata>")
    if data[end : end + 1] == b"\n":
        end += 1
    while start > 0 and data[start - 1 : start] in (b" ", b"\t"):
        start -= 1
    with open(file_path, "wb") as handle:
        handle.write(data[:start] + data[end:])


_MAPPING = {
    "midterm examination data.csv": (
        "midterm examination analysis.csv",
        "midterm examination analysis.svg",
    ),
    "midterm examination data (1).csv": (
        "midterm examination analysis (1).csv",
        "midterm examination analysis (1).svg",
    ),
}


def main() -> None:
    for input_path, (data_output_path, plot_output_path) in _MAPPING.items():
        if not path.exists(input_path):
            continue

        data = pd.read_csv(input_path, header=0)
        # Five-mark bins across 0 to 100, ticked every ten marks.
        data_plot = data.plot.hist(bins=np.linspace(0, 100, 21))
        data_plot.set_xticks(np.linspace(0, 100, 11))

        data.describe().to_csv(data_output_path)
        data_plot.figure.savefig(plot_output_path, metadata={"Date": None})
        _drop_svg_metadata(plot_output_path)
        _normalise_text_output_file(plot_output_path)


def __main__():
    main()


if __name__ == "__main__":
    __main__()
