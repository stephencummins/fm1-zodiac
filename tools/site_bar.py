#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Zodiac's bar, written once for every page of the site (its look is site/bar.css), as AISLING's and Lo-FM's are:
the mark and the name, the switch between the firmwares by CU_STE, then Zodiac's pages. It runs edge to edge above
the sheet; the strip heads the sheet and says where you are. tools/site.py puts both into every page."""

KIT = [("https://aisling.stephen8n.com/", "AISLING", "AISLING: Irish ambient for the FM-1 that plays itself"),
       ("https://lofm.stephen8n.com/", "LO-FM", "Lo-FM: a lofi record player for the FM-1"),
       (None, "ZODIAC", "Zodiac: twelve signs that play themselves"),
       ("https://drover.stephen8n.com/", "DROVER", "DROVER: a generative sequencer for VIBE FM")]
PAGES = [("install", "install/", "Install"), ("emu", "emu/", "in the browser"), ("controls", "controls/", "controls")]
SOURCE = "https://github.com/stephencummins/fm1-zodiac"
WIDTH = 1148                                # the sheet, as wide as AISLING's bench; the bar's own row is 32 wider


def bar(root, current, theme="theme", h1=False, more=""):
    """root: the way to the site's top ("" or "../"); current: a key of PAGES, or None on the front page;
    theme: the id of the theme button, or None for none; h1: the name is the page's; more: buttons of the page's own."""
    home = root or "./"
    name = '<span class="name">ZODIAC</span>'
    kit = "".join(f'<a href="{h or home}" title="{what}"' + ("" if h else ' aria-current="page"' if current is None else ' aria-current="true"') + f">{label}</a>"
                  for h, label, what in KIT)
    pages = "".join(f'<a{" class=\"shop\"" if key == "install" else ""} href="{root}{h}"' + (' aria-current="page"' if key == current else "") + f">{label}</a>"
                    for key, h, label in PAGES)
    pages += f'<a href="{SOURCE}">source</a>' + more
    if theme:
        pages += f'<button type="button" id="{theme}">theme</button>'
    return (f'<header class="sitebar"><div class="sitebar-in">\n'
            f'<a class="home" href="{home}"' + (' aria-current="page"' if current is None else "") + f'><img src="{root}mark.png" alt="">'
            + (f"<h1>{name}</h1>" if h1 else name) + '<span class="by">by CU_STE</span></a>\n'
            f'<nav class="kit" aria-label="Firmwares by CU_STE">{kit}</nav>\n'
            f'<nav class="pages" aria-label="Zodiac\'s pages">{pages}</nav>\n'
            f'</div></header>')


def strip(words):
    return f'<div class="sitestrip"><span>{words}</span><span>by CU_STE · <a href="https://www.stephen8n.com">www.stephen8n.com</a></span></div>'


def links(root):
    return f'<link rel="stylesheet" href="{root}fonts/fonts.css">\n<link rel="stylesheet" href="{root}bar.css">'
