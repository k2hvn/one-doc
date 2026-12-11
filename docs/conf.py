# Configuration file for the Sphinx documentation builder.
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os

project = "one Platform"
copyright = "2026, k2hvn"
author = "k2hvn"

extensions = [
    "myst_parser",
    "sphinxcontrib.mermaid",
    "sphinx_copybutton",
]

myst_enable_extensions = [
    "colon_fence",
    "deflist",
]
myst_heading_anchors = 3

source_suffix = {
    ".md": "markdown",
}
master_doc = "index"
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

pygments_style = "default"
html_theme = "sphinx_rtd_theme"
html_theme_options = {
    "logo_only": False,
    "prev_next_buttons_location": "bottom",
    "style_external_links": False,
    "collapse_navigation": False,
    "sticky_navigation": True,
    "navigation_depth": 4,
    "includehidden": True,
    "titles_only": False,
}

html_static_path = ["_static"]
html_css_files = ["one-rtd.css"]

html_context = {
    "display_github": True,
    "github_user": "k2hvn",
    "github_repo": "one-doc",
    "github_version": os.environ.get(
        "READTHEDOCS_GIT_IDENTIFIER",
        os.environ.get("GITHUB_REF_NAME", "init"),
    ),
    "conf_py_path": "/docs/",
}
