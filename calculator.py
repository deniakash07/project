"""
Simple Calculator App
----------------------
A GUI calculator built with Python's built-in tkinter library.
Run with: python calculator.py
"""

import tkinter as tk

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.resizable(False, False)
        self.configure(bg="#1e1e1e")

        self.expression = ""
        self.input_text = tk.StringVar(value="0")

        self._build_display()
        self._build_buttons()

        # Allow keyboard input too
        self.bind("<Key>", self._on_key_press)

    def _build_display(self):
        display_frame = tk.Frame(self, bg="#1e1e1e")
        display_frame.pack(fill="both", padx=10, pady=(15, 5))

        display = tk.Entry(
            display_frame,
            textvariable=self.input_text,
            font=("Segoe UI", 28),
            bd=0,
            bg="#1e1e1e",
            fg="white",
            justify="right",
            state="readonly",
            readonlybackground="#1e1e1e",
        )
        display.pack(fill="both", ipady=15)

    def _build_buttons(self):
        button_frame = tk.Frame(self, bg="#1e1e1e")
        button_frame.pack(padx=10, pady=10)

        buttons = [
            ("C", "clear"), ("⌫", "back"), ("%", "op"), ("÷", "op"),
            ("7", "num"), ("8", "num"), ("9", "num"), ("×", "op"),
            ("4", "num"), ("5", "num"), ("6", "num"), ("-", "op"),
            ("1", "num"), ("2", "num"), ("3", "num"), ("+", "op"),
            ("0", "num"), (".", "num"), ("=", "eq"), ("", "blank"),
        ]

        colors = {
            "num": ("#333333", "white"),
            "op": ("#ff9500", "white"),
            "eq": ("#ff9500", "white"),
            "clear": ("#a5a5a5", "black"),
            "back": ("#a5a5a5", "black"),
            "blank": ("#1e1e1e", "#1e1e1e"),
        }

        row, col = 0, 0
        for label, kind in buttons:
            bg, fg = colors[kind]
            if kind == "blank":
                col += 1
                continue

            btn = tk.Button(
                button_frame,
                text=label,
                font=("Segoe UI", 18),
                width=5,
                height=2,
                bd=0,
                bg=bg,
                fg=fg,
                activebackground="#555555",
                activeforeground="white",
                command=lambda l=label, k=kind: self._on_button(l, k),
            )
            btn.grid(row=row, column=col, padx=4, pady=4)

            col += 1
            if col > 3:
                col = 0
                row += 1

    def _on_button(self, label, kind):
        if kind == "clear":
            self.expression = ""
        elif kind == "back":
            self.expression = self.expression[:-1]
        elif kind == "eq":
            self._evaluate()
            return
        elif kind in ("num", "op"):
            symbol_map = {"×": "*", "÷": "/", "%": "%"}
            self.expression += symbol_map.get(label, label)

        self.input_text.set(self.expression if self.expression else "0")

    def _evaluate(self):
        try:
            # Only allow safe characters before evaluating
            allowed = set("0123456789.+-*/% ")
            if not set(self.expression) <= allowed:
                raise ValueError("Invalid characters")
            result = eval(self.expression, {"__builtins__": {}})
            self.input_text.set(str(result))
            self.expression = str(result)
        except (ZeroDivisionError, SyntaxError, ValueError):
            self.input_text.set("Error")
            self.expression = ""

    def _on_key_press(self, event):
        key = event.char
        if key in "0123456789.+-*/%":
            self.expression += key
            self.input_text.set(self.expression)
        elif key in ("\r", "="):
            self._evaluate()
        elif event.keysym == "BackSpace":
            self.expression = self.expression[:-1]
            self.input_text.set(self.expression if self.expression else "0")
        elif key.lower() == "c":
            self.expression = ""
            self.input_text.set("0")


if __name__ == "__main__":
    app = Calculator()
    app.mainloop()
