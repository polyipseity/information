"""Extract the vendored nltk archives where nltk can find them.

textstat counts syllables from cmudict and reaches ``nltk.download`` when the
corpus is not on nltk's path. A lint run must never download. The three
archives ship beside this module at their upstream names and are unpacked once
per process into a temporary directory.

The unpacked data takes 11.47 MiB, against 3.05 MiB packed. Extraction is still
needed: with only an archive on nltk's path,
``nltk.data.find("corpora/cmudict")`` raises ``LookupError`` even though the
corpus loads, and textstat probes exactly that unpacked name.

Only packages with clear redistribution terms are vendored. The licence
groups at
https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/DATASET-LICENSES.md
put `words` in the public domain and `averaged_perceptron_tagger_eng` under
MIT, while leaving cmudict unclassified. The cmudict README carries
Copyright (C) 1993-2008 Carnegie Mellon University and permits redistribution
with that notice retained. The `words` README names `en` as the English word
list from https://en.wikipedia.org/wiki/Words_(Unix) and `en-basic` as
C.K. Ogden's 850 Basic English words from 1932. The tagger archive has no
licence file. Both README files stay inside their archives. The Apache-2.0
text in `nltk_data/LICENSE.txt` is NLTK's own code licence, not a licence for
the data.
"""

import atexit
import shutil
import tempfile
import zipfile
from pathlib import Path

import nltk

"""Public symbols exported by this module."""
__all__ = ("CorpusMissing", "bundled_root", "ensure_data")

"""Directory holding the vendored archives, beside this module."""
_ROOT = Path(__file__).with_name("nltk_data")

"""Archive per package, each extracted into its own category directory."""
_ARCHIVES = (
    "corpora/cmudict.zip",
    "corpora/words.zip",
    "taggers/averaged_perceptron_tagger_eng.zip",
)

"""Extraction root, filled once per process."""
_STATE: dict[str, Path] = {}


class CorpusMissing(RuntimeError):
    """The vendored nltk archives are incomplete."""


def bundled_root() -> Path:
    """Return the directory that holds the vendored archives."""
    return _ROOT


def ensure_data() -> Path:
    """Extract the archives once, put them on nltk's path, and return the root."""
    if "root" in _STATE:
        return _STATE["root"]
    missing = [name for name in _ARCHIVES if not (_ROOT / name).is_file()]
    if missing:
        raise CorpusMissing(
            f"vendored nltk archives missing under {_ROOT}: {', '.join(missing)}; "
            "restore main_mods/nltk_data instead of letting nltk download them"
        )
    root = Path(tempfile.mkdtemp(prefix="academic-lint-nltk-"))
    for name in _ARCHIVES:
        category = root / Path(name).parent
        category.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(_ROOT / name) as archive:
            archive.extractall(category)
    atexit.register(shutil.rmtree, root, True)
    nltk.data.path.insert(0, str(root))
    _STATE["root"] = root
    return root
