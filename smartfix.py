#!/usr/bin/env python3
"""
Smart Compiler Error Assistant
A small starter tool that runs GCC/G++, explains common diagnostics,
and shows the source line where an error was reported.
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

DIAGNOSTIC_RE = re.compile(
    r"^(?P<file>.*?):(?P<line>\d+):(?P<column>\d+):\s*"
    r"(?P<kind>fatal error|error|warning|note):\s*(?P<message>.*)$"
)

EXPLANATIONS = [
    (("expected ';'", "expected ‘;’"),
     "A statement may be missing a semicolon at the end.",
     "Check the end of the statement on this line and the line immediately above it."),
    (("was not declared in this scope", "undeclared identifier"),
     "The name is being used before it has been declared, or it is misspelled.",
     "Check spelling, declaration order, and whether the variable is inside the correct scope."),
    (("no such file or directory",),
     "The compiler cannot find an included file or the source file.",
     "Check the file name, path, and whether the required library/header is installed."),
    (("expected '}'", "expected ‘}’"),
     "A closing curly brace may be missing.",
     "Match every opening { with a closing }. Check the block immediately above this line."),
    (("expected ')'", "expected ‘)’"),
     "A closing parenthesis may be missing.",
     "Check function calls, conditions, and expressions for matching parentheses."),
    (("redefinition of", "already defined"),
     "Something appears to have been defined more than once.",
     "Check for duplicate variable/function definitions and repeated header contents."),
    (("cannot convert", "invalid conversion"),
     "A value is being assigned or passed using an incompatible type.",
     "Check the variable types and use a suitable conversion or matching function parameter."),
    (("too few arguments",),
     "A function was called without all the arguments it requires.",
     "Compare the function call with the function declaration and provide the missing arguments."),
    (("too many arguments",),
     "A function was called with more arguments than its declaration accepts.",
     "Compare the call with the function declaration and remove or correct extra arguments."),
    (("was not declared",),
     "The compiler does not recognize this name.",
     "Check spelling, declarations, includes, and scope."),
]

def explain(message: str):
    lowered = message.lower()
    # GCC may phrase this as "expected ',' or ';'" rather than "expected ';'".
    if "expected" in lowered and ";" in lowered:
        return (
            "A statement may be missing a semicolon at the end.",
            "Check the end of the statement on this line and the line immediately above it."
        )
    for fragments, cause, suggestion in EXPLANATIONS:
        if any(fragment.lower() in lowered for fragment in fragments):
            return cause, suggestion
    return (
        "The compiler reported a problem, but this starter version does not yet have a specific explanation for it.",
        "Read the compiler message carefully and inspect the reported line and nearby code."
    )

def show_source_line(source_file: str, line_number: int):
    path = Path(source_file)
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        if 1 <= line_number <= len(lines):
            print(f"    {line_number}: {lines[line_number - 1]}")
            print("       " + " " * len(str(line_number)) + " ^")
    except OSError:
        pass

def analyze_output(output: str):
    found = False
    for raw_line in output.splitlines():
        match = DIAGNOSTIC_RE.match(raw_line.strip())
        if not match:
            continue

        found = True
        data = match.groupdict()
        line_number = int(data["line"])
        print(f"\n[{data['kind'].upper()}] {data['message']}")
        print(f"Location: {data['file']}  |  line {line_number}, column {data['column']}")
        cause, suggestion = explain(data["message"])
        print(f"Likely cause: {cause}")
        print(f"Suggested next step: {suggestion}")
        print("Source:")
        show_source_line(data["file"], line_number)

    if not found and output.strip():
        print("\nCompiler output:")
        print(output)

    return found

def main():
    parser = argparse.ArgumentParser(
        description="Compile a C/C++ file and explain common compiler errors."
    )
    parser.add_argument("source", help="Path to a .c or .cpp source file")
    parser.add_argument("--compiler", help="Compiler executable (default: g++ for C++, gcc for C)")
    parser.add_argument("--std", default=None, help="Language standard, e.g. c++17 or c11")
    parser.add_argument("-o", "--output", default=None, help="Name of the compiled executable")
    parser.add_argument("--extra-flags", nargs="*", default=[], help="Additional compiler flags")
    args = parser.parse_args()

    source = Path(args.source)
    if not source.is_file():
        print(f"Error: source file not found: {source}", file=sys.stderr)
        return 2

    is_c = source.suffix.lower() == ".c"
    compiler = args.compiler or ("gcc" if is_c else "g++")
    executable = args.output or ("program.exe" if sys.platform == "win32" else "./program")
    command = [compiler, str(source), "-o", executable]

    if args.std:
        command.append(f"-std={args.std}")
    elif not is_c:
        command.append("-std=c++17")

    command.extend(args.extra_flags)

    print("Smart Compiler Error Assistant")
    print("Running:", " ".join(command))

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            errors="replace",
            check=False
        )
    except FileNotFoundError:
        print(f"\nCould not find '{compiler}'. Install GCC/G++ and add it to PATH.")
        return 2

    compiler_output = (result.stderr or "") + (result.stdout or "")
    if result.returncode == 0:
        print("\nCompilation successful! No compiler errors were reported.")
        if compiler_output.strip():
            print(compiler_output)
        print(f"Executable created: {executable}")
        return 0

    print(f"\nCompilation failed (exit code {result.returncode}).")
    analyze_output(compiler_output)
    print("\nNote: Suggestions are rule-based hints, not guaranteed automatic fixes.")
    return result.returncode or 1

if __name__ == "__main__":
    raise SystemExit(main())
