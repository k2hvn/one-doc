# Configuration file for the Sphinx documentation builder.
# https://www.sphinx-doc.org/en/master/usage/configuration.html

project = "one Platform"
copyright = "2026, k2hvn"
author = "k2hvn"

extensions = [
    "myst_parser",
    "sphinxcontrib.mermaid",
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

html_logo = "assets/logo-icon.svg"
html_favicon = "assets/logo-icon.svg"
html_static_path = ["_static"]
html_css_files = ["one-rtd.css"]

html_context = {
    "display_github": True,
    "github_user": "k2hvn",
    "github_repo": "one-doc",
    "github_version": "init",
    "conf_py_path": "/docs/",
}
