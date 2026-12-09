# Smart Compiler Error Assistant

A beginner-friendly Python CLI prototype that compiles C/C++ source files with GCC/G++,
captures compiler diagnostics, and explains several common errors in simple language.

> **Project status:** Early prototype / V1. Explanations are rule-based hints, not AI-generated
> fixes. Always verify suggestions before changing your code.

## Features

- Compiles `.c` files with GCC and `.cpp` files with G++.
- Captures compiler output instead of leaving the user to interpret raw diagnostics.
- Extracts error type, file, line, and column when GCC uses its standard diagnostic format.
- Explains a few common errors and suggests what to check.
- Displays the source line associated with each diagnostic.
- Uses only the Python standard library.

## Requirements

- Python 3.9 or newer
- GCC/G++ installed and available on your system PATH
  - On Windows, you can install a GCC toolchain such as MinGW-w64 or MSYS2.
  - Confirm the compiler is available by running `g++ --version` or `gcc --version`.

## Run it

Open CMD or PowerShell in this project folder.

Compile a C++ file:

```powershell
python smartfix.py examples/buggy.cpp
```

Try a working example:

```powershell
python smartfix.py examples/working.cpp
```

Compile a C file:

```powershell
python smartfix.py path/to/program.c
```

Choose a standard and output name:

```powershell
python smartfix.py main.cpp --std c++20 --output myprogram.exe
```

Pass additional compiler flags:

```powershell
python smartfix.py main.cpp --extra-flags -Wall -Wextra
```

## Run the tests

```powershell
python -m unittest discover -s tests -v
```

## Example workflow

1. The user supplies a C/C++ source file.
2. SmartFix runs GCC/G++ using Python's `subprocess` module.
3. The program captures standard error and standard output.
4. It parses familiar GCC diagnostic lines.
5. It matches the message against a small explanation library.
6. It prints the likely cause, a suggested next step, and the source line.

## Current limitations

- It does not edit source files or apply fixes automatically.
- It recognizes only a limited set of GCC/G++ diagnostic patterns.
- Compiler messages may differ by compiler version, language, or operating system.
- It does not yet explain linker errors, runtime errors, or warnings in depth.
- It currently compiles one source file at a time.

## Roadmap

### V1 — Working prototype
- [x] Run GCC/G++ from Python
- [x] Capture compiler diagnostics
- [x] Show file and line information
- [x] Explain a starter set of common errors

### V2 — Better diagnostics
- [ ] Add more error patterns and examples
- [ ] Improve parsing for multi-line diagnostics
- [ ] Show nearby source lines
- [ ] Add a confidence indicator to suggestions

### V3 — Smarter explanations
- [ ] Add an optional AI explanation provider
- [ ] Explain errors using surrounding code
- [ ] Offer corrected code snippets with user approval

### V4 — Windows workflow
- [ ] Add a convenient command that can be used from CMD/PowerShell
- [ ] Support project folders and multiple source files
- [ ] Add configuration for compiler paths

### V5 — Standalone assistant
- [ ] Build a desktop or terminal interface
- [ ] Add support for more languages and compilers

## Contributing

This is a learning project. Fork it, create a branch, make a change, and open a pull request.

## License

This project is released under the MIT License. See `LICENSE`.
