"""Bind strategy dependencies without modifying shared modules."""

from types import FunctionType


def bind(function, **dependencies):
    """Reuse sealed bytecode with a private namespace, never monkeypatch globals.

    ponytail: these functions have module dependencies rather than injection
    parameters. Keep this small bridge pinned/tested; a future unsealed engine
    can expose explicit parameters. No source edits, exec or global POLICY writes.
    """
    result = FunctionType(
        function.__code__,
        {**function.__globals__, **dependencies},
        function.__name__,
        function.__defaults__,
        function.__closure__,
    )
    result.__kwdefaults__ = function.__kwdefaults__
    return result
