"""Wikipedia HTML-to-Markdown conversion package.

The entry points live in submodules, which callers import directly:

- ``pipeline.run_pipeline``: resolves redirects and image metadata for an
  already-parsed page, then converts it.
- ``pipeline.wiki_html_to_plaintext``: preprocesses, converts, and
  postprocesses one HTML tree.
- ``cli.main``: the command-line driver.

The package itself exports no names.
"""

"""Public API of this module (empty)."""
__all__ = ()
