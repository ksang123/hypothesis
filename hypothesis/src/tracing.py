import itertools
import sys
from contextlib import contextmanager
from types import CodeType, FrameType
from typing import Any, List, Optional


def myLog(s: str, pre = "-----------------") -> None:
    with open("hypothesis_trace.log", "a") as f:
        print(f"{pre}{s}", file=f)


class DrawResult:
    def __init__(self, strategy, code: Optional[CodeType] = None, parent=None):
        self.strategy = strategy
        # code of the composite definition this draw runs, None for other strategies
        self.code = code
        self.parent = parent
        self.result = None
        self.innerBody: Optional[List[DrawResult]] = None
        self.frame: Optional[FrameType] = None
        # line numbers executed in this composite's own frame, in order
        self.lines: List[int] = []
        # (lineno, end_lineno, col, end_col) of the draw(...) call in the parent composite
        self.position = None

    def __repr__(self):
        return f"DrawResult(strat={self.strategy}, result={self.result}, position={self.position}, innerBody={self.innerBody})"


recordStarts = False
draw_stack: List[DrawResult] = []


def open_recording():
    global recordStarts
    recordStarts = True


def close_recording():
    global recordStarts
    recordStarts = False


def clear():
    draw_stack.clear()


@contextmanager
def record_root(definition):
    """Record a top-level composite call: its lines and every draw made under it."""
    root = DrawResult(None, definition.__code__)
    draw_stack[:] = [root]
    try:
        yield root
    finally:
        draw_stack.clear()


def trace_calls(frame: FrameType, event: str, arg: Any):
    if event != "call" or not draw_stack:
        return None
    node = draw_stack[-1]
    if node.frame is not None or frame.f_code is not node.code:
        return None
    node.frame = frame

    def trace_lines(frame: FrameType, event: str, arg: Any):
        if event == "line":
            node.lines.append(frame.f_lineno)
        return trace_lines

    return trace_lines


def _call_position(parent: DrawResult):
    f = sys._getframe(2)
    while f is not None and f is not parent.frame:
        f = f.f_back
    if f is None:
        return None
    return next(itertools.islice(f.f_code.co_positions(), f.f_lasti // 2, None))


def instrument_hypothesis():
    # local imports: tracing is imported while hypothesis itself is still importing
    from hypothesis.internal.conjecture.data import ConjectureData
    from hypothesis.strategies._internal.core import CompositeStrategy
    from hypothesis.strategies._internal.lazy import unwrap_strategies

    original_draw = ConjectureData.draw
    if getattr(original_draw, "_instrumented", False):
        return

    def instrumented_draw(self, strategy, observe_as=None):
        if not (recordStarts and draw_stack):
            return original_draw(self, strategy, observe_as=observe_as)

        parent = draw_stack[-1]
        unwrapped = unwrap_strategies(strategy)
        code = (
            unwrapped.definition.__code__
            if isinstance(unwrapped, CompositeStrategy)
            else None
        )
        node = DrawResult(strategy, code, parent)
        if parent.frame is not None:
            node.position = _call_position(parent)
        if parent.innerBody is None:
            parent.innerBody = []
        parent.innerBody.append(node)
        draw_stack.append(node)
        try:
            node.result = original_draw(self, strategy, observe_as=observe_as)
            return node.result
        except BaseException:
            parent.innerBody.remove(node)
            raise
        finally:
            assert draw_stack[-1] is node
            draw_stack.pop()

    instrumented_draw._instrumented = True
    ConjectureData.draw = instrumented_draw
