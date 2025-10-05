# Improved theme and font styling for the Turing Machine GUI
import tkinter as tk
from tkinter import messagebox

class TuringMachine:
    def __init__(self, tape, update_gui_callback):
        self.tape = list(tape) + (['_'] * 3)
        self.head = 0
        self.state = 'even'
        self.update_gui_callback = update_gui_callback
        self.count_ones = 0
        self.result_mode = None
        self.result_write_step = 0

    def step(self):
        symbol = self.tape[self.head]
        self.update_gui_callback(self.tape, self.head, self.state)

        if symbol == '1':
            self.count_ones += 1

        if self.state == 'even':
            if symbol == '1':
                self.state = 'odd'
                self.move_right()
            elif symbol == '0':
                self.move_right()
            elif symbol == '_':
                return "accept" if self.count_ones > 0 else "zero_ones"
        elif self.state == 'odd':
            if symbol == '1':
                self.state = 'even'
                self.move_right()
            elif symbol == '0':
                self.move_right()
            elif symbol == '_':
                return "reject"
        return "continue"

    def move_right(self):
        self.head += 1

    def run(self, root):
        if self.result_mode:
            if self.result_write_step < len(self.result_mode):
                self.tape[self.head] = self.result_mode[self.result_write_step]
                self.update_gui_callback(self.tape, self.head, self.state)
                self.result_write_step += 1
                self.head += 1
                root.after(400, lambda: self.run(root))
            elif self.result_write_step == len(self.result_mode):
                self.tape[self.head] = '_'
                self.update_gui_callback(self.tape, self.head, self.state)
                self.result_write_step += 1
                self.head += 1
                root.after(400, lambda: self.run(root))
            else:
                if self.final_result == "reject":
                    messagebox.showerror("Result", "Rejected (odd number of 1's)!")
                elif self.final_result == "zero_ones":
                    messagebox.showinfo("Result", "Accepted (0 ones present)!")
                else:
                    messagebox.showinfo("Result", "Accepted (even number of 1's)!")
                self.result_mode = None
        else:
            result = self.step()
            if result == "continue":
                root.after(400, lambda: self.run(root))
            else:
                self.tape[-3:] = ['_', '_', '_']
                self.head = len(self.tape) - 3
                self.result_mode = (
                    ['=', '1'] if result == "accept" else
                    ['=', '1'] if result == "zero_ones" else
                    ['=', '0']
                )
                self.result_write_step = 0
                self.final_result = result
                self.update_gui_callback(self.tape, self.head, self.state)
                root.after(400, lambda: self.run(root))


class TuringMachineGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Turing Machine Simulator for even 1's")

        self.theme = "dark"
        self.set_theme_colors()

        font_main = ("Segoe UI", 13)
        font_tape = ("Consolas", 22, "bold")

        self.input_label = tk.Label(root, text="Enter Binary string:", fg="#00D2FF", bg=self.bg, font=("Segoe UI", 14, "bold"))
        self.input_label.pack(pady=5)

        self.input_entry = tk.Entry(root, bg=self.entry_bg, fg=self.fg, insertbackground=self.fg, font=("Consolas", 14))
        self.input_entry.pack(pady=5)

        button_frame = tk.Frame(root, bg=self.bg)
        button_frame.pack(pady=(10, 10))

        self.start_button = tk.Button(button_frame, text="Start Machine", bg=self.button_bg, fg=self.button_fg, font=("Segoe UI", 12, "bold"), command=self.start_machine)
        self.start_button.pack(side="left", padx=5)

        self.clear_button = tk.Button(button_frame, text="Clear", bg=self.button_bg, fg=self.button_fg, font=("Segoe UI", 12, "bold"), command=self.clear)
        self.clear_button.pack(side="left", padx=5)

        tape_frame = tk.Frame(root, bg=self.bg)
        tape_frame.pack()

        self.canvas = tk.Canvas(tape_frame, height=80, bg=self.bg, highlightthickness=0)
        self.scrollbar = tk.Scrollbar(tape_frame, orient="horizontal", command=self.canvas.xview)
        self.canvas.configure(xscrollcommand=self.scrollbar.set)

        self.tape_inner_frame = tk.Frame(self.canvas, bg=self.bg)
        self.canvas.create_window((0, 0), window=self.tape_inner_frame, anchor="nw")

        self.canvas.pack(side="top", fill="x")
        self.scrollbar.pack(side="bottom", fill="x")

        key_frame = tk.Frame(root, bg=self.bg)
        key_frame.pack(pady=5)

        key_color = tk.Label(key_frame, bg="#FFD700", width=2, height=1)
        key_color.pack(side="left", padx=(0,5))

        key_label = tk.Label(key_frame, text="= Head Position", fg=self.fg, bg=self.bg, font=("Segoe UI", 12))
        key_label.pack(side="left")

        self.state_display = tk.Label(root, text="", font=("Segoe UI", 14, "bold"), fg="#00FFAA", bg=self.bg)
        self.state_display.pack(pady=5)

        self.tape_labels = []
        self.font_tape = font_tape

    def set_theme_colors(self):
        if self.theme == "dark":
            self.bg = "#1C1C1C"
            self.fg = "#EEEEEE"
            self.button_fg = "#FFFFFF"
            self.entry_bg = "#2C2C2C"
            self.button_bg = "#444444"
        else:
            self.bg = "#F0F0F0"
            self.fg = "black"
            self.button_fg = "black"
            self.entry_bg = "white"
            self.button_bg = "#E0E0E0"
        self.root.configure(bg=self.bg)

    def update_gui(self, tape, head, state):
        for label in self.tape_labels:
            label.destroy()
        self.tape_labels = []

        for idx, symbol in enumerate(tape):
            if idx == head:
                bg_color = "#FFD700"
                fg_color = "black"
            else:
                bg_color = "#333333"
                fg_color = "#EEEEEE"

            lbl = tk.Label(self.tape_inner_frame, text=symbol, font=self.font_tape, width=2,
                           bg=bg_color, fg=fg_color, relief="solid", bd=1)
            lbl.grid(row=0, column=idx, padx=2, pady=10)
            self.tape_labels.append(lbl)

        self.canvas.update_idletasks()
        self.canvas.config(scrollregion=self.canvas.bbox("all"))

        total_width = self.canvas.bbox("all")[2]
        head_pos = (head * 45)
        canvas_width = self.canvas.winfo_width()

        target_scroll = (head_pos - canvas_width // 2) / total_width
        target_scroll = max(0, min(1, target_scroll))

        self.canvas.xview_moveto(target_scroll)
        self.state_display.config(text=f"Current State: {state}")

    def start_machine(self):
        tape = self.input_entry.get()
        if any(c not in '01' for c in tape) or not tape:
            messagebox.showerror("Error", "Input must be a non-empty binary string (only 0 and 1).")
            return

        self.tm = TuringMachine(tape, self.update_gui)
        self.tm.run(self.root)

    def clear(self):
        self.input_entry.delete(0, tk.END)
        for label in self.tape_labels:
            label.destroy()
        self.tape_labels.clear()
        self.state_display.config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    gui = TuringMachineGUI(root)
    root.mainloop()