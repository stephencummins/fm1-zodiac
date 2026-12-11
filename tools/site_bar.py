#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Zodiac's bar, written once for every page of the site (its look is site/bar.css), as AISLING's and Lo-FM's are:
the mark and the name, the switch between the firmwares by CU_STE, then Zodiac's pages. It runs edge to edge above
the sheet; the strip heads the sheet and says where you are. tools/site.py puts both into every page."""

KIT = [("https://lofm.stephen8n.com/", "LO-FM", "Lo-FM: a lofi record player for the FM-1"),
       (None, "ZODIAC", "Zodiac: twelve signs that play themselves"),
       ("https://drover.stephen8n.com/", "DROVER", "DROVER: a generative sequencer for VIBE FM")]
# AISLING's own parts: they hang under its name in the switch, a menu, as on AISLING's own bar
PARTS = [("https://aisling.stephen8n.com/fm1/", "FM-1", "AISLING on the M-VAVE FM-1: the instrument, to install"),
         ("https://aisling.stephen8n.com/fx1/", "FX-1", "AISLING FX-1: an FM-1 as a USB effects box for a computer's sound"),
         ("https://aisling.stephen8n.com/smk37/", "SMK-37", "AISLING on the M-VAVE SMK-37 Elite: 37 keys, pads and faders"),
         ("https://aisling.stephen8n.com/voxbox/", "VOXBOX", "VOXBOX: a touch screen beside the FM-1, a kit you put together"),
         ("https://sesh.stephen8n.com/", "SESH", "SESH: FM-1s and an SMK-37 that play together as a session band, in a pub in the browser")]
MENU = ('<details class="parts"><summary>AISLING</summary><div class="menu">'
        + "".join(f'<a href="{h}">{l}<small>{w}</small></a>' for h, l, w in PARTS) + '</div></details>')
# the menu is shut by a click elsewhere or by Escape, as AISLING's menus are
SHUT = ('<script>(function () { var g = document.querySelector(".sitebar .parts"); if (!g) return; '
        'document.addEventListener("click", function (e) { if (!g.contains(e.target)) g.open = false; }); '
        'document.addEventListener("keydown", function (e) { if (e.key === "Escape" && g.open) { g.open = false; g.querySelector("summary").focus(); } }); })();</script>')
PAGES = [("install", "install/", "Install"), ("emu", "emu/", "in the browser"), ("controls", "controls/", "controls")]
SOURCE = "https://github.com/stephencummins/fm1-zodiac"
WIDTH = 1148                                # the sheet, as wide as AISLING's bench; the bar's own row is 32 wider


def bar(root, current, theme="theme", h1=False, more=""):
    """root: the way to the site's top ("" or "../"); current: a key of PAGES, or None on the front page;
    theme: the id of the theme button, or None for none; h1: the name is the page's; more: buttons of the page's own."""
    home = root or "./"
    name = '<span class="name">ZODIAC</span>'
    kit = MENU + "".join(f'<a href="{h or home}" title="{what}"' + ("" if h else ' aria-current="page"' if current is None else ' aria-current="true"') + f">{label}</a>"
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
            f'</div></header>\n{SHUT}')


def strip(words):
    return f'<div class="sitestrip"><span>{words}</span><span>by CU_STE · <a href="https://www.stephen8n.com">www.stephen8n.com</a></span></div>'


def links(root):
    return f'<link rel="stylesheet" href="{root}fonts/fonts.css">\n<link rel="stylesheet" href="{root}bar.css">'
