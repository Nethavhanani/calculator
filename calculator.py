import math
import ast
import operator
import tkinter as tk
from tkinter import messagebox

class SafeMathEvaluator:
    """Safely evaluates mathematical expressions using Python 3 AST parsing."""
    
    OPERATORS = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }

    FUNCTIONS = {
        'sin': math.sin,
        'cos': math.cos,
        'tan': math.tan,
        'sqrt': math.sqrt,
        'log': math.log10,
        'ln': math.log,
        'abs': abs,
        'factorial': math.factorial,
    }

    CONSTANTS = {
        'pi': math.pi,
        'e': math.e,
    }

    @classmethod
    def evaluate(cls, expression: str):
        expression = expression.replace('^', '**').replace('÷', '/').replace('×', '*')
        try:
            node = ast.parse(expression, mode='eval').body
            return cls._eval_node(node)
        except ZeroDivisionError:
            raise ValueError("Division by zero")
        except Exception as e:
            raise ValueError(f"Invalid Expression: {e}")

    @classmethod
    def _eval_node(cls, node):
        if isinstance(node, ast.Constant):
            return node.value
        elif isinstance(node, ast.BinOp):
            left = cls._eval_node(node.left)
            right = cls._eval_node(node.right)
            op_type = type(node.op)
            if op_type in cls.OPERATORS:
                return cls.OPERATORS[op_type](left, right)
        elif isinstance(node, ast.UnaryOp):
            operand = cls._eval_node(node.operand)
            op_type = type(node.op)
            if op_type in cls.OPERATORS:
                return cls.OPERATORS[op_type](operand)
        elif isinstance(node, ast.Call):
            func_name = node.func.id
            if func_name in cls.FUNCTIONS:
                args = [cls._eval_node(arg) for arg in node.args]
                return cls.FUNCTIONS[func_name](*args)
        elif isinstance(node, ast.Name):
            if node.id in cls.CONSTANTS:
                return cls.CONSTANTS[node.id]

        raise ValueError("Unsupported operation")


class AdvancedCalculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Advanced Python 3 Calculator")
        self.geometry("400x550")
        self.resizable(False, False)
        self.configure(bg="#1e1e2e")

        self.expression = ""
        self._build_ui()

    def _build_ui(self):
        self.display = tk.Entry(
            self, font=("Helvetica", 22), bg="#181825", fg="#cdd6f4",
            bd=0, justify="right", insertbackground="#cdd6f4"
        )
        self.display.pack(fill="both", ipadx=8, ipady=25, padx=15, pady=15)

        buttons = [
            ('C', 1, 0), ('(', 1, 1), (')', 1, 2), ('÷', 1, 3),
            ('sin', 2, 0), ('cos', 2, 1), ('tan', 2, 2), ('×', 2, 3),
            ('sqrt', 3, 0), ('^', 3, 1), ('log', 3, 2), ('-', 3, 3),
            ('7', 4, 0), ('8', 4, 1), ('9', 4, 2), ('+', 4, 3),
            ('4', 5, 0), ('5', 5, 1), ('6', 5, 2), ('pi', 5, 3),
            ('1', 6, 0), ('2', 6, 1), ('3', 6, 2), ('e', 6, 3),
            ('0', 7, 0), ('.', 7, 1), ('DEL', 7, 2), ('=', 7, 3)
        ]

        grid_frame = tk.Frame(self, bg="#1e1e2e")
        grid_frame.pack(fill="both", expand=True, padx=10, pady=5)

        for col in range(4):
            grid_frame.columnconfigure(col, weight=1)
        for row in range(1, 8):
            grid_frame.rowconfigure(row, weight=1)

        for (text, row, col) in buttons:
            self._create_button(grid_frame, text, row, col)

    def _create_button(self, parent, text, row, col):
        bg_color = "#313244"
        fg_color = "#cdd6f4"
        if text in ['÷', '×', '-', '+', '=']:
            bg_color = "#fab387"
            fg_color = "#11111b"
        elif text in ['C', 'DEL']:
            bg_color = "#f38ba8"
            fg_color = "#11111b"
        elif text in ['sin', 'cos', 'tan', 'sqrt', 'log', '^', 'pi', 'e', '(', ')']:
            bg_color = "#45475a"

        btn = tk.Button(
            parent, text=text, font=("Helvetica", 13, "bold"),
            bg=bg_color, fg=fg_color, bd=0, activebackground="#585b70",
            command=lambda: self._on_button_click(text)
        )
        btn.grid(row=row, column=col, sticky="nsew", padx=3, pady=3)

    def _on_button_click(self, char):
        if char == 'C':
            self.expression = ""
        elif char == 'DEL':
            self.expression = self.expression[:-1]
        elif char == '=':
            try:
                result = SafeMathEvaluator.evaluate(self.expression)
                self.expression = str(result)
            except Exception as e:
                messagebox.showerror("Error", str(e))
                return
        elif char in ['sin', 'cos', 'tan', 'sqrt', 'log']:
            self.expression += f"{char}("
        else:
            self.expression += str(char)

        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)


if __name__ == "__main__":
    app = AdvancedCalculator()
    app.mainloop()