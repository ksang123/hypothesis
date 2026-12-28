import os
from collections import defaultdict
from functools import reduce
from typing import List, Tuple

from ..strategies._internal.core import CompositeStrategy
from ..strategies._internal.lazy import unwrap_strategies
from ..control import BuildContext
from .conjecture.data import ConjectureData
from pathlib import Path
import inspect
import ast

from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[2]))
from tracing import trace_calls, getDraws, open_recording, close_recording, clear, getLines


class UnitTestGenerator:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return
        self._COPY_CODE = False
        self._KEEP_FUNCS = False
        self._PRINT_SOURCE = False
        self._tests = {}
        self._initialized = True
        script_path = Path(__file__).resolve()
        src_path = script_path.parents[2]
        self.output_file = f"{src_path}/failing_test.py"

    def add_test(self, test_name, test_info, of):
        self.output_file = of
        self._tests[test_name] = test_info

    def _extract_source_code(self, func):
        """Extract the source code of a function without decorators."""
        try:
            source_lines, _ = inspect.getsourcelines(func)
            # Skip decorator lines (starting with @)
            function_lines = []
            for line in source_lines:
                if not line.strip().startswith('@'):
                    function_lines.append(line)
            return "".join(function_lines)
        except (OSError, TypeError):
            return None

    def _collect_types(self, value, seen):
        if id(value) in seen:
            return
        seen.add(id(value))
        if isinstance(value, (list, tuple, set, frozenset)):
            for item in value:
                yield from self._collect_types(item, seen)
        elif isinstance(value, dict):
            for k, v in value.items():
                yield from self._collect_types(k, seen)
                yield from self._collect_types(v, seen)
        else:
            cls = value.__class__
            if cls.__module__ != "builtins":
                yield cls.__module__, cls.__name__

    def _eval_strategies(self, given_kwargs, choices, wrapped_test):
        data = ConjectureData.for_choices(choices)
        values = {}
        draws = {}
        with BuildContext(data, wrapped_test=wrapped_test) as ctx:
            with open("hypothesis_trace.log", "a") as f:
                print("=" * 50, file=f)
            open_recording()
            sys.settrace(trace_calls) #Todo: try swapping with settrace and track only strat lines
            for name, strat in given_kwargs.items():
                st = strat._LazyStrategy__wrapped_strategy
                if isinstance(st, CompositeStrategy):
                    local = []

                    def dr(s):
                        v = ctx.data.draw(s)
                        local.append(v)
                        return v

                    values[name] = st.definition(dr, *st.args, **st.kwargs)
                    draws[name] = local
                else:
                    values[name] = ctx.data.draw(st)
                    draws[name] = [values[name]]
            sys.settrace(None)
        return values, draws

    class _Prefixer(ast.NodeTransformer):
        def __init__(self, mapping):
            super().__init__()
            self.mapping = mapping

        def visit_Name(self, node):
            if node.id in self.mapping:
                return ast.copy_location(ast.Name(id=self.mapping[node.id], ctx=node.ctx), node)
            return node

    class _DrawReplacer(ast.NodeTransformer):
        def __init__(self, draws, unitTestGen, lines, n, pa, mapping):
            super().__init__()
            self.draws = draws
            self.mapping = mapping
            self.unitTestGenerator = unitTestGen
            self.lines = lines
            self.var_name = n
            self.prefixAll = pa
            self.idx = 0
            self.funs = set()

        def visit_Name(self, node):
            if node.id not in self.funs:
                pass
                # return ast.Name(id=self.prefixAll + node.id, ctx=node.ctx)
            return node

        def visit_Call(self, node):
            if (
                isinstance(node.func, ast.Name)
                and node.func.id == "draw"
                and self.idx < len(self.draws)
            ):
                if not isinstance(unwrap_strategies(self.draws[self.idx].strategy), CompositeStrategy) or self.draws[self.idx].innerBody is None:
                    val = self.draws[self.idx].result
                else:
                    self.lines.append(f"#{"+"*50}")
                    newName = f"{self.var_name}_composite_strat{self.idx}"
                    st = self.draws[self.idx].strategy.wrapped_strategy.definition
                    prefixer = self.unitTestGenerator._Prefixer(self.mapping)
                    self.unitTestGenerator.writeParams(st, [ast.unparse(prefixer.visit(self.visit(k.value))) for k in node.args[0].keywords], self.lines, prefix=f"{newName}_")
                    self.unitTestGenerator._render_strategy_lines(st, self.draws[self.idx].innerBody, newName, self.lines, f"{newName}_")
                    self.lines.append(f"#{"-"*50}")
                    val = ast.Name(newName)#ast.Call(func=ast.Name(id=f"Strat from: {self.draws[self.idx].strategy}"), args=[], keywords=[])
                    self.idx += 1
                    return val
                    # val = f"Need to copy {name} into here and call it with {args}"#self.draws[self.idx]
                self.idx += 1
                return ast.copy_location(ast.Constant(value=val), node)
            elif node.func.id == "draw":
                self.lines += ["#The next thing is null because it is out of bounds"]
                return ast.Constant(value=None)
            self.funs.add(node.func.id)
            return self.generic_visit(node)


    def swap(self, stmt, prefix, var_name, mapping, lines, indent=1):
        indent_str = "\t" * indent

        # Keep names replaced
        if isinstance(stmt, ast.Assign) and len(stmt.targets) == 1 and isinstance(stmt.targets[0], ast.Name):
            orig = stmt.targets[0].id
            new_name = prefix + orig
            mapping[orig] = new_name
            value = self._Prefixer(mapping).visit(stmt.value)
            src = ast.unparse(value)
            for l in src.split("\n"):
                lines.append(f"{indent_str}{new_name} = {l}")
            return

        # Treat return uniformly no matter where it appears
        if isinstance(stmt, ast.Return):
            value = self._Prefixer(mapping).visit(stmt.value) if stmt.value is not None else ast.Constant(value=None)
            src = ast.unparse(value)
            for l in src.split("\n"):
                lines.append(f"{indent_str}{var_name} = {l}")
            return

        # Recurse into blocks (if/for/while/with) so inner returns are handled the same
        if isinstance(stmt, ast.If):
            test = self._Prefixer(mapping).visit(stmt.test)
            lines.append(f"{indent_str}if {ast.unparse(test)}:")
            for s in stmt.body:
                self.swap(s, prefix, var_name, mapping, lines, indent + 1)
            if stmt.orelse:
                lines.append(f"{indent_str}else:")
                for s in stmt.orelse:
                    self.swap(s, prefix, var_name, mapping, lines, indent + 1)
            return

        if isinstance(stmt, (ast.For, ast.While)):
            node = stmt
            # Prefix target and iter/test
            node = self._Prefixer(mapping).visit(node)
            header = ast.unparse(node).split(":", 1)[0] + ":"
            lines.append(f"{indent_str}{header}")
            body = node.body
            orelse = node.orelse
            for s in body:
                self.swap(s, prefix, var_name, mapping, lines, indent + 1)
            if orelse:
                lines.append(f"{indent_str}else:")
                for s in orelse:
                    self.swap(s, prefix, var_name, mapping, lines, indent + 1)
            return

        if isinstance(stmt, ast.With):
            node = self._Prefixer(mapping).visit(stmt)
            header = ast.unparse(node).split(":", 1)[0] + ":"
            lines.append(f"{indent_str}{header}")
            for s in node.body:
                self.swap(s, prefix, var_name, mapping, lines, indent + 1)
            return

        # Fallback: apply prefixer and unparse, preserving indentation for multi-line output
        value = self._Prefixer(mapping).visit(stmt)
        for l in ast.unparse(value).split("\n"):
            lines.append(f"{indent_str}{l}")

    def _render_strategy_lines(self, df, draws, var_name, lines, scope_prefix = ""):
        source = self._extract_source_code(df)
        tree = ast.parse(source)
        body = tree.body[0].body
        prefix = f"{var_name}_"
        mapping = {a.arg: scope_prefix + a.arg for a in tree.body[0].args.args[1:]}
        # lines = []
        replacer = self._DrawReplacer(draws, self, lines, var_name, scope_prefix, mapping)
        self._render_body(body, replacer, prefix, var_name, mapping, lines)
        # return lines

    def _render_body(self, body, replacer, prefix, var_name, mapping, lines):
        for i, stmt in enumerate(body):
            stmt = replacer.visit(stmt)
            self.swap(stmt, prefix, var_name, mapping, lines)
            # `if ...: return x` must skip the rest of the body, so put the rest under an else
            if isinstance(stmt, ast.If) and not stmt.orelse and isinstance(stmt.body[-1], ast.Return) and body[i + 1:]:
                rest = []
                replacer.lines = rest
                self._render_body(body[i + 1:], replacer, prefix, var_name, mapping, rest)
                replacer.lines = lines
                lines.append("\telse:")
                lines.extend(f"\t{l}" for l in rest)
                return

    def writeParams(self, df, args, lines, prefix = ""):
        for default in zip(ast.parse(self._extract_source_code(df)).body[0].args.args[1:], args):
            lines.append(f"\t{prefix}{default[0].arg}={default[1]}")

    def extractCommands(self, commands: Tuple[str, str, List[int]]) -> str:
        class Filter(ast.NodeTransformer):
            def __init__(self, ints: List[int], name: str):
                self.ints = ints
                self.name = name
            def generic_visit(self, node):
                if hasattr(node, 'lineno'):
                    if node.lineno in self.ints:
                        self.ints.remove(node.lineno)
                        return super().generic_visit(node)
                    else:
                        return None
                return super().generic_visit(node)
            def visit_FunctionDef(self, node):
                if node.name == self.name:
                    node.body = [self.generic_visit(x) for x in node.body]
                    return node
                return None
            def visit_ImportFrom(self, node): #TODO
                return None
            def visit_Import(self, node): #TODO
                return None
        with open(commands[0], "r") as f:
            tree = ast.parse(f.read())
        return ast.unparse(Filter(commands[2], commands[1]).visit(tree))
            # func: ast.FunctionDef = list(filter(lambda x: isinstance(x, ast.FunctionDef) and x.name == commands[1], tree.body))[0]
            # func.body = list(filter(lambda x: any([i in range(x.lineno, x.end_lineno) for i in commands[2]]), func.body))
            # return "\n".join([ast.unparse(x) for x in func.body])
        # def f(acc, x):
        #     pass
        # reduce(f, l, )


    def _generate_test_body(self, test_name, test):


        lines = []
        filename = os.path.basename(test["filename"])
        lineno = test.get("lineno")
        lines.append(f"# Failure occurred in: {filename}")
        if lineno:
            lines.append(f"# Line number: {lineno}")
        lines.append(f"def test_run_failing_test_{test_name}():")
        given_kwargs = test.get("given_kwargs", {})
        values, draws = self._eval_strategies(given_kwargs, test.get("choices", []), test["test_func"])

        # if self._PRINT_SOURCE:
        #     lines.append('\t"""')
        #     for var_name, strat in given_kwargs.items():
        #         lines.append(f"\t{var_name}:")
        #         st = strat._LazyStrategy__wrapped_strategy  # private? nah
        #         if isinstance(st, CompositeStrategy):
        #             df = st.definition
        #             lines.append("STRATEGY CODE:")
        #             lines.append(strip_leading_indent_after_first_line(self._extract_source_code(df)))
        #         else:
        #             # For built-in strategies we only show the strategy name
        #             name = repr(strat)
        #             if "(" in name:
        #                 name = name.split("(")[0] + "()"
        #             value = values.get(var_name)
        #             lines.append(f"\t{name} -> {value!r}")
        #     lines.append('\t"""')

        for var_name, strat in given_kwargs.items():
            st = strat._LazyStrategy__wrapped_strategy  # private? nah
            if isinstance(st, CompositeStrategy):
                self.writeParams(st.definition, st.args, lines)
                # lines.extend(self._render_strategy_lines(st.definition, captured_values, var_name))
                l: List[Tuple[str, str, List[int]]] = getLines()
                from types import FrameType
                # def r(f):
                #     with open(f[0], 'r') as fi:
                #         x = fi.readlines()
                #     return "\n".join([f"{x[i - 1]}" for i in f[2]])
                lines.extend(map(lambda x: self.extractCommands(x), l))
                self._render_strategy_lines(st.definition, getDraws(), var_name, lines)
            else:
                lines.append(f"\t{var_name} = {values[var_name]!r}")

        if self._COPY_CODE:
            lines.append(f"\t{test['func_name']}(")
        else:
            lines.append(f"\t{test['func_name']}.hypothesis.inner_test(")
        for arg in test["args"]:
            lines.append(f"        {arg!r},")
        for k, v in test["kwargs"].items():
            if k in given_kwargs:
                lines.append(f"\t\t{k}={k},")
            else:
                lines.append(f"\t\t{k}={v!r},")
        lines.append("\t)")
        with open("hypothesis_trace.log", "a") as f:
            print("=" * 50, file=f)
        clear()
        close_recording()
        return "\n".join(lines) + "\n"

    def render(self) -> None:
        output_file = self.output_file

        existing_imports = defaultdict(set)
        existing_funcs = {}
        if os.path.exists(output_file) and self._KEEP_FUNCS:
            try:
                with open(output_file, "r", encoding="utf-8") as f:
                    source = f.read()

                tree = ast.parse(source)
                for node in tree.body:
                    if isinstance(node, ast.ImportFrom) and node.module:
                        for alias in node.names:
                            existing_imports[node.module].add(alias.name)
                    elif isinstance(node, ast.FunctionDef):
                        name = node.name
                        start, end = node.lineno - 1, node.end_lineno
                        func_src = "\n".join(source.splitlines()[start:end])
                        existing_funcs[name] = func_src
            except Exception:
                print("failed to keep tests :(")

        module_to_names = defaultdict(set)
        new_funcs = {}
        for test_name, test in self._tests.items():
            if not self._COPY_CODE:
                module_to_names[test["module"]].add(test["func_name"])
            elif self._KEEP_FUNCS:
                existing_imports[test["module"]].discard(test["func_name"])
            seen = set()
            for arg in list(test["args"]) + list(test["kwargs"].values()):
                for mod, cls in self._collect_types(arg, seen):
                    module_to_names[mod].add(cls)

            # Only add the original test function if copy_code is True
            if self._COPY_CODE and "test_func" in test:
                source_code = self._extract_source_code(test["test_func"])
                if source_code:
                    # Add the original test function
                    new_funcs[test_name] = source_code

            func_code = self._generate_test_body(test_name, test)
            new_funcs[f"test_run_failing_test_{test_name}"] = func_code

        if self._KEEP_FUNCS:
            for mod, names in existing_imports.items():
                if names:
                    module_to_names[mod].update(names)

        final_funcs = existing_funcs if self._KEEP_FUNCS else {}
        final_funcs.update(new_funcs)

        if not new_funcs:
            return

        with open(output_file, "w", encoding="utf-8") as f:
            f.write("# Failing tests extracted from Hypothesis\n\n")

            for module, names in sorted(module_to_names.items()):
                if not names:
                    continue
                f.write(f"from {module} import (\n")
                for name in sorted(names):
                    f.write(f"    {name},\n")
                f.write(")\n\n")

            for name, code in final_funcs.items():
                f.write(code.rstrip() + "\n\n")

        print(f"[unit-test-generator] Wrote {len(new_funcs)} test(s) to {output_file}")


def strip_leading_indent_after_first_line(source: str) -> str:
    first, _, rest = source.partition("\n")
    if not rest:
        return ''

    lines = rest.splitlines()
    first_line_indent = len(lines[0]) - len(lines[0].lstrip())

    return "\n".join(line[first_line_indent:] if len(line) >= first_line_indent else line for line in lines)


# def save_failing_test_info(self, data: ConjectureResult, output_file: str = None) -> None:
#     """Save complete information needed to reproduce a failing test."""
#     import os.path
#     from ...control import BuildContext
#     from ...vendor.pretty import RepresentationPrinter
#
#     # Get test function details
#     state = self._test_function.__self__
#     tmp = ConjectureData.for_choices(data.choices)
#     test_func = state.test  # The actual test function
#
#     # Get the failing file path and directory
#     if hasattr(self.tree.root.transition, 'interesting_origin'):
#         source_filename = self.tree.root.transition.interesting_origin.filename
#         source_dir = os.path.dirname(source_filename)
#         module_name = os.path.basename(source_filename)
#         if module_name.endswith('.py'):
#             module_name = module_name[:-3]
#
#         # Set the output file to be in the same directory
#         if output_file is None:
#             output_file = os.path.join(source_dir, "failing_test.py")
#     else:
#         print("Probably a State machine")
#         return
#
#     with open(output_file, "a") as f:
#         # Simple header
#         f.write("# Failing test extracted from Hypothesis\n\n")
#
#         # Save the failure location as a comment
#         f.write(f"# Failure occurred in: {os.path.basename(source_filename)}\n")
#         if hasattr(self.tree.root.transition.interesting_origin, 'lineno'):
#             f.write(f"# Line number: {self.tree.root.transition.interesting_origin.lineno}\n\n")
#
#         # Save the direct values for reproduction
#         f.write("# Test reproduction with exact failing values:\n")
#
#         # Create the function call with exact values
#         with BuildContext(tmp) as ctx:
#             args = state.stuff.args
#             kwargs = dict(state.stuff.kwargs)
#             kw, arg_slices = ctx.prep_args_kwargs_from_strategies(state.stuff.given_kwargs)
#             kwargs.update(kw)
#
#             # Write a function that calls the test with exact values
#             f.write(f"def test_run_failing_test_{test_func.__name__}():\n")
#
#             # Simple import statement without path
#             f.write(f"    from {module_name} import {test_func.__name__}\n\n")
#
#             # Create the function call representation
#             printer = RepresentationPrinter(context=ctx)
#             printer.repr_call(
#                 f"{test_func.__name__}.hypothesis.inner_test", # access the actual internal function
#                 args,
#                 kwargs,
#                 force_split=True,
#                 arg_slices=arg_slices,
#             )
#
#             # Format and write the actual call with proper indentation
#             call_str = printer.getvalue().replace("Trying example: ", "")
#             # Ensure proper indentation for all lines
#             indented_call = "\n".join(("    " + line) if line.strip() else line
#                                       for line in call_str.splitlines())
#             f.write(f"{indented_call}\n\n")
#
#     print(f"Saved clean failing test to {output_file}")
