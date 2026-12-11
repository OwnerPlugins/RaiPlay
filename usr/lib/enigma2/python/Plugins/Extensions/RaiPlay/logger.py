# -*- coding: utf-8 -*-
"""
RaiPlay log filter.

Modules do `from .logger import print` : normal messages reach the
Enigma2 log (telnet / debug log) only when
Menu > RaiPlay settings > "Debug log" is ON.
Errors and warnings are always written.
"""
from __future__ import print_function

try:
    import builtins
except ImportError:          # python 2
    import __builtin__ as builtins

_print = builtins.print
_ALWAYS = ("error", "exception", "traceback", "warning", "failed")


def debug_enabled():
    try:
        from Components.config import config
        return bool(config.plugins.raiplay.debug.value)
    except Exception:
        return False


def print(*args, **kwargs):  # noqa: A001 - shadows builtin on purpose
    if debug_enabled():
        _print(*args, **kwargs)
        return
    text = " ".join(str(a) for a in args[:2]).lower()
    if any(k in text for k in _ALWAYS):
        _print(*args, **kwargs)
