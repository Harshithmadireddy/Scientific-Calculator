import customtkinter as ctk
import math

class ScientificCalculator(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window setup
        self.title("Scientific Calculator with History")
        self.geometry("720x720")
        self.resizable(False, False)

        # Expression and history
        self.expression = ""
        self.history = []

        # --- Left side: calculator frame ---
        main_frame = ctk.CTkFrame(self)
        main_frame.pack(side="left", padx=10, pady=10)

        # Display entry
        self.display = ctk.CTkEntry(main_frame, width=400, height=80, font=("Arial", 28))
        self.display.pack(pady=20)

        # Buttons
        self.create_buttons(main_frame)

        # --- Right side: history frame ---
        self.history_frame = ctk.CTkScrollableFrame(self, width=250, height=680, label_text="History")
        self.history_frame.pack(side="right", padx=10, pady=10, fill="y")

        # Exit shortcut
        self.bind("<q>", lambda event: self.quit())

    # --- Create buttons ---
    def create_buttons(self, parent):
        button_frame = ctk.CTkFrame(parent)
        button_frame.pack()

        buttons = [
            ["7", "8", "9", "/", "sin"],
            ["4", "5", "6", "*", "cos"],
            ["1", "2", "3", "-", "tan"],
            ["0", ".", "^", "+", "√"],
            ["(", ")", "log", "ln", "π"],
            ["e", "C", "DEL", "=", "Exit"]
        ]

        for r, row in enumerate(buttons):
            for c, char in enumerate(row):
                if char == "=":
                    btn = ctk.CTkButton(button_frame, text=char, width=70, height=70,
                                        fg_color="#2ecc71", hover_color="#27ae60",
                                        font=("Arial", 20, "bold"),
                                        command=self.evaluate)
                elif char == "C":
                    btn = ctk.CTkButton(button_frame, text=char, width=70, height=70,
                                        fg_color="#e74c3c", hover_color="#c0392b",
                                        font=("Arial", 20, "bold"),
                                        command=self.clear)
                elif char == "DEL":
                    btn = ctk.CTkButton(button_frame, text=char, width=70, height=70,
                                        fg_color="#f39c12", hover_color="#e67e22",
                                        font=("Arial", 20, "bold"),
                                        command=self.delete)
                elif char == "Exit":
                    btn = ctk.CTkButton(button_frame, text=char, width=70, height=70,
                                        fg_color="#ff4d4d", hover_color="#ff3333",
                                        font=("Arial", 20, "bold"),
                                        command=self.quit)
                else:
                    btn = ctk.CTkButton(button_frame, text=char, width=70, height=70,
                                        font=("Arial", 20, "bold"),
                                        command=lambda ch=char: self.button_click(ch))
                btn.grid(row=r, column=c, padx=5, pady=5)

    # --- Button click handler ---
    def button_click(self, char):
        if char == "√":
            self.expression += "sqrt("
        elif char == "π":
            self.expression += "pi"
        elif char == "^":
            self.expression += "**"
        elif char == "log":
            self.expression += "log10("
        elif char == "ln":
            self.expression += "log("
        elif char in ["sin", "cos", "tan"]:
            self.expression += f"{char}("
        else:
            self.expression += str(char)
        self.update_display()

    # --- Update display ---
    def update_display(self):
        self.display.delete(0, ctk.END)
        self.display.insert(0, self.expression)

    # --- Clear expression ---
    def clear(self):
        self.expression = ""
        self.update_display()

    # --- Delete last character ---
    def delete(self):
        self.expression = self.expression[:-1]
        self.update_display()

    # --- Evaluate expression safely ---
    def evaluate(self):
        try:
            result = eval(self.expression, {"__builtins__": None}, math.__dict__)
            result = round(result, 6) if isinstance(result, float) else result
            self.add_to_history(self.expression, result)
            self.expression = str(result)
        except Exception:
            self.expression = "Error"
        self.update_display()

    # --- Add entry to history ---
    def add_to_history(self, expression, result):
        entry_text = f"{expression} = {result}"
        self.history.append(entry_text)

        # Create a clickable label
        label = ctk.CTkLabel(self.history_frame, text=entry_text, anchor="w", font=("Consolas", 14))
        label.pack(fill="x", pady=2, padx=5)
        label.bind("<Button-1>", lambda e, expr=expression: self.load_history(expr))

    # --- Load previous expression from history ---
    def load_history(self, expr):
        self.expression = expr
        self.update_display()


if __name__ == "__main__":
    app = ScientificCalculator()
    app.mainloop()
