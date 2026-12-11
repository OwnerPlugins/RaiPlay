# -*- coding: utf-8 -*-
"""
RaiPlay - Hybrid skin engine
============================

One set of skin templates, designed on a 1920x1080 grid
(res/skins/hybrid/*.xml), scaled at runtime to the real desktop size:

    1280x720   HD    -> x 0.667
    1920x1080  FHD   -> x 1.0
    2560x1440  WQHD  -> x 1.333
    3840x2160  UHD   -> x 2.0

Numbers in position / size / font / itemHeight / borderWidth /
cornerRadius / shadowOffset / scrollbarWidth / ... are scaled.
Graphics come from res/pics/hybrid/<hd|fhd|wqhd>/ (drawn natively for
each resolution, so nothing is blurry); "{PICS}" and "{PLUGIN}" in a
template are replaced with those folders.

If a template is missing, the legacy per-resolution folder is used.
"""
from __future__ import absolute_import
from .logger import print  # noqa: A004 - log only if debug is on

import codecs
from os.path import exists, join
from re import compile as re_compile

BASE_WIDTH = 1920.0

# attributes made of one or more integers to be scaled
_NUM_ATTRS = (
    "position", "size", "itemHeight", "borderWidth", "cornerRadius",
    "shadowOffset", "scrollbarWidth", "scrollbarSliderBorderWidth",
    "itemWidth", "textOffset", "offset", "barWidth", "separatorHeight",
)
_ATTR_RE = re_compile(r'\b(%s)="([^"]*)"' % "|".join(_NUM_ATTRS))
_FONT_RE = re_compile(r'\b(font|valueFont|itemFont)="([A-Za-z_]+);\s*(\d+)"')
_INT_RE = re_compile(r"-?\d+")


class HybridSkin(object):

    def __init__(self, plugin_path, width, height=None):
        self.plugin_path = plugin_path
        self.width = int(width) if width else 1280
        self.height = int(height) if height else int(self.width * 9 / 16)
        self.scale = self.width / BASE_WIDTH

        if self.width <= 1280:
            self.res = "hd"
        elif self.width <= 1920:
            self.res = "fhd"
        else:
            self.res = "wqhd"     # also used, scaled up, on UHD

        self.pics_dir = join(plugin_path, "res/pics/hybrid", self.res)
        self.template_dir = join(plugin_path, "res/skins/hybrid")

        # legacy fallback folder (kept for third-party skin packs)
        legacy = {"hd": "hd", "fhd": "fhd", "wqhd": "uhd"}[self.res]
        self.skin_dir = join(plugin_path, "res/skins", legacy)
        if not exists(join(self.template_dir, "settings.xml")):
            self.template_dir = None
        print("[RaiPlay][HybridSkin] %dx%d scale=%.3f pics=%s" % (
            self.width, self.height, self.scale, self.res))

    # ------------------------------------------------------------------
    def px(self, value):
        """Scale a 1920-grid value to the current desktop."""
        return int(round(value * self.scale))

    def pic(self, name):
        return join(self.pics_dir, name)

    # ------------------------------------------------------------------
    def _scale_numbers(self, text):
        def repl(m):
            word = m.group(0)
            return str(self.px(int(word)))
        return _INT_RE.sub(repl, text)

    def scale_xml(self, xml):
        if self.scale != 1.0:
            xml = _ATTR_RE.sub(
                lambda m: '%s="%s"' %
                (m.group(1), self._scale_numbers(
                    m.group(2))), xml)
            xml = _FONT_RE.sub(
                lambda m: '%s="%s;%d"' % (m.group(1), m.group(2),
                                          max(12, self.px(int(m.group(3))))),
                xml)
        return xml

    def load(self, name):
        """Return the skin XML (string) for screen template `name`."""
        if self.template_dir:
            path = join(self.template_dir, name)
            if exists(path):
                with codecs.open(path, "r", encoding="utf-8") as f:
                    xml = f.read()
                xml = xml.replace("{PICS}", self.pics_dir)
                xml = xml.replace("{PLUGIN}", self.plugin_path.rstrip("/"))
                return self.scale_xml(xml)
        # legacy fallback
        for folder in (self.skin_dir, join(self.plugin_path, "res/skins/hd")):
            path = join(folder, name)
            if exists(path):
                with codecs.open(path, "r", encoding="utf-8") as f:
                    return f.read()
        raise IOError("RaiPlay skin not found: %s" % name)
