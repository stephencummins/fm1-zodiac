#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Zodiac's bar, written once for every page of the site (its look is site/bar.css), as AISLING's and Lo-FM's are:
the mark and the name, the switch between the firmwares by CU_STE, then Zodiac's pages. It runs edge to edge above
the sheet; the strip heads the sheet and says where you are. tools/site.py puts both into every page."""

KIT = [("https://lofm.stephen8n.com/", "LO-FM", "A lofi record player for the FM-1"),
       (None, "ZODIAC", "Twelve signs that play themselves, for the FM-1"),
       ("https://drover.stephen8n.com/", "DROVER", "A generative sequencer, for VIBE FM")]
# AISLING's own parts: they hang under its name in the switch, a menu, as on AISLING's own bar; FX-1, SESH and the gnomes
# stand beside it, and the other firmwares hang under OTHERS
PARTS = [("https://aisling.stephen8n.com/fm1/", "FM-1", "AISLING on the M-VAVE FM-1"),
         ("https://aisling.stephen8n.com/smk37/", "SMK-37", "AISLING on the M-VAVE SMK-37 Elite"),
         ("https://aisling.stephen8n.com/voxbox/", "VOXBOX", "A touch screen beside the FM-1, a kit")]
BESIDE = [("https://aisling.stephen8n.com/fx1/", "FX-1", "AISLING FX-1: an FM-1 as an effects box"),
          ("https://sesh.stephen8n.com/", "SESH", "SESH: FM-1s and an SMK-37 playing together as a session band"),
          ("https://gnomes.stephen8n.com/", "GNOMES", "The gnomes: small music tools in the browser")]


def switch(home, front):
    """The switch, for a page whose way to this site's front page is `home`; `front`: it is that page."""
    now = ' aria-current="page"' if front else ' aria-current="true"'
    menu = lambda word, cls, items: f'<details class="parts{cls}"><summary>{word}</summary><div class="menu">{items}</div></details>'
    return (menu("AISLING", "", "".join(f'<a href="{h}">{l}<small>{w}</small></a>' for h, l, w in PARTS))
            + "".join(f'<a href="{h}" title="{w}">{l}</a>' for h, l, w in BESIDE)
            + menu("OTHERS", " here", "".join(f'<a href="{h or home}"{"" if h else now}>{l}<small>{w}</small></a>' for h, l, w in KIT)))


# the menu is shut by a click elsewhere or by Escape, as AISLING's menus are
SHUT = ('<script>(function () { var g = [].slice.call(document.querySelectorAll(".sitebar .parts")); '
        'function shut(but) { g.forEach(function (d) { if (d !== but) d.open = false; }); } '
        'document.addEventListener("click", function (e) { shut(e.target.closest && e.target.closest(".sitebar .parts")); }); '
        'document.addEventListener("keydown", function (e) { if (e.key !== "Escape") return; g.forEach(function (d) { if (d.open) { d.open = false; d.querySelector("summary").focus(); } }); }); })();</script>')
PAGES = [("install", "install/", "Install"), ("emu", "emu/", "in the browser"), ("controls", "controls/", "controls")]
SOURCE = "https://github.com/stephencummins/fm1-zodiac"
WIDTH = 1148                                # the sheet, as wide as AISLING's bench; the bar's own row is 32 wider


def bar(root, current, theme="theme", h1=False, more=""):
    """root: the way to the site's top ("" or "../"); current: a key of PAGES, or None on the front page;
    theme: the id of the theme button, or None for none; h1: the name is the page's; more: buttons of the page's own."""
    home = root or "./"
    name = '<span class="name">ZODIAC</span>'
    kit = switch(home, current is None)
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
    return f'<div class="sitestrip"><span>{words}</span><span>by CU_STE · <a href="https://www.stephen8n.com">www.stephen8n.com</a><a class="gnome" href="https://gnomes.stephen8n.com/" title="The gnomes: small music tools in the browser" style="border:0;text-decoration:none"><svg width="15" height="19" viewBox="5 2 22 27" role="img" aria-label="The gnomes" style="margin:-4px 0 -4px 7px;vertical-align:-4px"><path d="M7.4 19.4A8.6 8.6 0 0 1 24.6 19.4A8.6 8.6 0 0 1 18.6 27.6L16 24.6L13.4 27.6A8.6 8.6 0 0 1 7.4 19.4z" fill="#fff" stroke="#a99f8e"/><path d="M5.4 18.6L14.5 4.2Q16 2.7 17.5 4.2L26.6 18.6z" fill="#ff5a1f"/><circle cx="16" cy="18.4" r="3.5" fill="#ff4b00"/></svg></a></span></div>'


def links(root):
    return f'<link rel="stylesheet" href="{root}fonts/fonts.css">\n<link rel="stylesheet" href="{root}bar.css">'
