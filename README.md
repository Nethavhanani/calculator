# Advanced Scientific Calculator (Python 3 & Tkinter)

An advanced desktop scientific calculator built with Python 3, Tkinter, and Python's `ast` (Abstract Syntax Tree) module. It provides a modern GUI, safe mathematical expression evaluation, complex function support, and full macOS physical keyboard integration.

---

## Features

- **Safe AST Parsing**: Evaluates complex mathematical expressions safely without using insecure `eval()`.
- **Scientific Operations**: Supports trigonometric functions (`sin`, `cos`, `tan`), logarithms (`log`, `ln`), square roots (`sqrt`), powers (`^`), and constants ($\pi$, $e$).
- **Keyboard Controls**: Full physical macOS keyboard support for fast calculations.
- **Modern Dark UI**: Designed with custom palette styling for scannability and contrast.
- **VS Code Debugging**: Pre-configured `launch.json` for step-by-step AST execution debugging.

---

## Technical Stack

| Component | Technology |
| --- | --- |
| **Language** | Python 3.10+ |
| **GUI Framework** | Tkinter |
| **Parsing Engine** | Python `ast` & `operator` |
| **Math Library** | Python `math` |

---

## Keyboard Shortcuts

| Mac Key | Action |
| --- | --- |
| `0 - 9` | Enter digits |
| `. (Period)` | Decimal point |
| `+ - * /` | Operators (`+`, `-`, `×`, `÷`) |
| `Return / Enter` | Evaluate expression (`=`) |
| `Delete` / `Backspace` | Backspace single character (`DEL`) |
| `Escape` | Clear entry completely (`C`) |

---

## Installation & Setup

### 1. Prerequisites (macOS)
Tkinter requires native Tcl/Tk bindings. Install Python and Tkinter via Homebrew:

```bash
brew install python python-tk
