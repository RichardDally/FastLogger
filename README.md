# FastLogger

A blazing fast Python logger written in C++ as a drop-in replacement for the standard `logging` module.

## Architecture

This project consists of two main parts:
1. **C++ Core Engine**: A high-performance logging backend powered by `spdlog`. It is built natively via CMake.
2. **Python Extension Wheel**: A Python package wrapper (`fastlog`) that embeds the compiled C++ code (a dynamic library loaded via `pybind11`). When installed, it exposes the C++ objects and functions directly to Python.

## Building from Scratch

To build the project from scratch, `scikit-build-core` serves as the bridge between Python packaging and CMake. It will automatically orchestrate CMake to compile the C++ extension and then bundle the native library into a standard Python wheel (`.whl`).

### Prerequisites
* A modern C++ compiler (MSVC on Windows, GCC/Clang on Linux/macOS)
* CMake 3.15 or newer
* Python 3.11+
* `uv` or `pip`

### Build Instructions

You can build the source distribution (`.tar.gz`) and platform-specific wheel (`.whl`) using `uv`:

```bash
uv build
```
*Wait for the compilation to finish. The output wheel will be placed in the `dist/` directory, named appropriately for your system.*

To install directly from source for local development in your current environment:
```bash
uv pip install -e .
```

Alternatively, using standard `pip`:
```bash
python -m pip install .
```
