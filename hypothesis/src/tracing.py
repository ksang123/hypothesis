from types import FrameType
import linecache
from typing import Set, List, Any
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

def clear():
    global captured_values, lines
    clearStrats()
    captured_values = []
    lines = []

def getDraws():
    return captured_values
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
lines = []
def getLines():
    return lines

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
        if not lines or str(lines[-1][0]) == str(frame.f_code.co_filename):
            lines.append((frame.f_code.co_filename, frame.f_lineno))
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

def instrument_hypothesis():
    return
    from hypothesis.internal.conjecture.data import ConjectureData, Status
    from hypothesis.internal.conjecture.engine import ConjectureRunner

    # Add tracking attributes to ConjectureData
    original_init = ConjectureData.__init__

    def instrumented_init(self, *args, **kwargs):
        original_init(self, *args, **kwargs)
        # self.draw_log = []
        if not hasattr(self, 'arg_slices'):
            self.arg_slices = set()
        if not hasattr(self, 'slice_comments'):
            self.slice_comments = {}

    ConjectureData.__init__ = instrumented_init

    # Instrument the draw method
    original_draw = ConjectureData.draw

    def instrumented_draw(self, strategy, label=None, observe_as=None):
        # Track draw index
        draw_index = len(self.nodes)
        add_strat(strategy)
        # Call original
        result = original_draw(self, strategy, label, observe_as)

        # Log the draw
        draw_log.append({
            "index": draw_index,
            "strategy": strategy,
            "result": result
        })

        # If this is an interesting (failing) example, show draws
        if hasattr(self, 'status') and self.status == Status.INTERESTING:
            in_failing_arg = False
            arg_name = "unknown"

            # Check if this draw is part of a failing argument slice
            if hasattr(self, 'arg_slices'):
                for start_idx, end_idx in self.arg_slices:
                    if start_idx <= draw_index < end_idx:
                        in_failing_arg = True
                        arg_name = self.slice_comments.get((start_idx, end_idx), "unknown arg")
                        break

            print(f"Draw #{draw_index} contributed to failure:")
            print(f"  Strategy: {strategy}")
            print(f"  Value: {result}")
            if in_failing_arg:
                print(f"  Part of failing argument: {arg_name}")

        return result

    ConjectureData.draw = instrumented_draw

    # Hook into test execution
    original_run = ConjectureRunner.run

    def instrumented_run(self, *args, **kwargs):
        result = original_run(self, *args, **kwargs)

        # After run completes, check if we found interesting examples
        if hasattr(self, 'interesting_examples') and self.interesting_examples:
            print(f"\n{'=' * 30} DRAWS THAT LED TO FAILING TEST {'=' * 30}")
            for key, example in self.interesting_examples.items():
                print(f"Failing example key: {key}")

                # Access buffer correctly - try different attributes
                if hasattr(example, 'buffer'):
                    print(f"  Buffer: {example.buffer.hex() if hasattr(example.buffer, 'hex') else example.buffer}")

                # Print arg_slices if available
                if hasattr(example, 'arg_slices') and example.arg_slices:
                    print("  Argument slices:")
                    for start_idx, end_idx in example.arg_slices:
                        arg_name = example.slice_comments.get((start_idx, end_idx), "unknown")
                        print(f"    {arg_name}: draws {start_idx} to {end_idx}")

                # Print all logged draws
                if True:  # hasattr(example, 'draw_log') and example.draw_log:
                    print("  Draw log:")
                    for entry in draw_log:
                        print(f"    Draw #{entry['index']}: {entry['result']} from {entry['strategy']}")
                print("=" * 30)
        return result

    ConjectureRunner.run = instrumented_run
