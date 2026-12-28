from types import FrameType
import linecache
from typing import Set, List, Any, Tuple
from copy import deepcopy


def myLog(s: str, pre = "-----------------") -> None:
    with open("hypothesis_trace.log", "a") as f:
        print(f"{pre}{s}", file=f)


class DrawResult:
    def __init__(self, st, r = None, c = False, b = None, p = None):
        self.result = r
        # self.composite = c
        self.innerBody: List[DrawResult] = b
        self.parent = p
        self.strategy = st

    def __repr__(self):
        return f"DrawResult(strat={self.strategy}, result={self.result}, innerBody={"\n\t" if self.innerBody else ""}{self.innerBody})"


captured_values: List[DrawResult] = []

recordStarts = False
def open_recording():
    global recordStarts
    recordStarts = True
def close_recording():
    global recordStarts
    recordStarts = False
def add_strat(s):
    if recordStarts:
        strats.append(s)
        # myLog(f"Strats is {strats}", "")

# def clear():
#     global captured_values, lines
#     clearStrats()
#     captured_values = []
#     lines = []
#
# def getDraws():
#     return captured_values
def clearStrats():
    global strats
    strats = []
    last = None
strats = []

last = None
#     {
#     'draw_result': None,
#     'nested_results': {}  # Function name -> return value
# }
lines: List[Tuple[str, str, List[int]]] = []
def getLines() -> List[Tuple[str, str, List[int]]]:
    return list(filter(lambda x: x[2], lines))

call = None
def trace_calls(frame: FrameType, event: str, arg: Any):
    global captured_values, last, call
    # Still print line information if inside_do_draw
    func_name = frame.f_code.co_name
    if call:
        # myLog(f"Stuff")
        if event == 'call' and func_name == "draw":
            myLog(f"Calling {func_name} with args {arg}")

        if event == 'return':
            if func_name == call:
                myLog(f"Yayyy: {func_name} with result {arg}")
                call = None
        return trace_calls
    myLog(f"Event {event} in {func_name} with arg {arg}")
    if event == 'line':
        global lines
        if not lines or (str(lines[-1][0]) == str(frame.f_code.co_filename) and str(lines[-1][1]) == func_name):
            x = lines.pop() if lines else (str(frame.f_code.co_filename), func_name, [])
            lines.append((x[0], x[1], x[2] + [frame.f_lineno]))
        else:
            lines.append((lines[-1][0], lines[-1][1], []))
        myLog(frame)
        myLog(frame.f_code.co_filename)
    if event == 'call':
        if func_name in ["booleans", "integers", "dr"]:
            call = func_name
        myLog(f"Calling {func_name} with args {arg}")
    if event == 'return':
        myLog(f"Returning from {func_name} with result {arg}")
    return trace_calls

draw_log = []

draw_stack: list[DrawResult] = []

def getDraws() -> list[DrawResult]:
    return captured_values.copy()

def clear():
    global lines
    captured_values.clear()
    lines.clear()
    draw_stack.clear()

def instrument_hypothesis():
    from hypothesis.internal.conjecture.data import ConjectureData

    original_draw = ConjectureData.draw

    def instrumented_draw(self, strategy, observe_as=None):
        node = None
        if recordStarts:
            node = DrawResult(strategy)
            if draw_stack:
                parent = draw_stack[-1]
                if parent.innerBody is None:
                    parent.innerBody = []
                parent.innerBody.append(node)
                node.parent = parent
            else:
                captured_values.append(node)
            draw_stack.append(node)

        try:
            result = original_draw(self, strategy, observe_as=observe_as)
        except BaseException:
            if node is not None:
                assert draw_stack[-1] is node
                draw_stack.pop()
                if node.parent is None:
                    captured_values.remove(node)
                else:
                    node.parent.innerBody.remove(node)
            raise
        else:
            if node is not None:
                assert draw_stack[-1] is node
                draw_stack.pop()
                node.result = result
            return result

    ConjectureData.draw = instrumented_draw