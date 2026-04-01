# main.py — GUI Application

import tkinter as tk
from tkinter import font
from parser import match_pattern, get_tokens

# ─── Convert Button Action ───
def convert():
    user_input = input_entry.get("1.0", tk.END).strip()
    if not user_input:
        return

    # Token output
    token_result = get_tokens(user_input)
    token_box.config(state="normal")
    token_box.delete("1.0", tk.END)
    token_box.insert(tk.END, token_result)
    token_box.config(state="disabled")

    # Code output
    code_result = match_pattern(user_input)
    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, code_result)
    output_box.config(state="disabled")

def clear_all():
    input_entry.delete("1.0", tk.END)
    token_box.config(state="normal")
    token_box.delete("1.0", tk.END)
    token_box.config(state="disabled")
    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.config(state="disabled")

# ─── Window Setup ───
root = tk.Tk()
root.title("🧠 NL → Code Parser")
root.geometry("700x600")
root.config(bg="#0f0f1a")
root.resizable(False, False)

title_font  = font.Font(family="Arial", size=16, weight="bold")
label_font  = font.Font(family="Arial", size=11, weight="bold")
code_font   = font.Font(family="Courier", size=11)
normal_font = font.Font(family="Arial", size=11)

# ─── Title ───
tk.Label(root, text="🧠 Natural Language → Code Parser",
         font=title_font, fg="#a78bfa", bg="#0f0f1a").pack(pady=15)

# ─── Input ───
tk.Label(root, text="📝 Enter English Statement:",
         font=label_font, fg="white", bg="#0f0f1a").pack(anchor="w", padx=30)

input_entry = tk.Text(root, height=3, width=75,
                      font=normal_font, bg="#1e1e2e",
                      fg="#ffffff", insertbackground="white",
                      relief="flat", padx=8, pady=8)
input_entry.pack(padx=30, pady=5)

# ─── Buttons ───
btn_frame = tk.Frame(root, bg="#0f0f1a")
btn_frame.pack(pady=8)

tk.Button(btn_frame, text="▶  Convert to Code",
          command=convert, font=label_font,
          bg="#7c3aed", fg="white",
          padx=20, pady=6, relief="flat",
          cursor="hand2").pack(side="left", padx=10)

tk.Button(btn_frame, text="🗑  Clear",
          command=clear_all, font=label_font,
          bg="#374151", fg="white",
          padx=20, pady=6, relief="flat",
          cursor="hand2").pack(side="left", padx=10)

# ─── Token Output ───
tk.Label(root, text="🔍 Tokens Identified:",
         font=label_font, fg="#facc15", bg="#0f0f1a").pack(anchor="w", padx=30)

token_box = tk.Text(root, height=3, width=75,
                    font=code_font, bg="#1a1a2e",
                    fg="#facc15", relief="flat",
                    padx=8, pady=8, state="disabled")
token_box.pack(padx=30, pady=5)

# ─── Code Output ───
tk.Label(root, text="💻 Generated C Code:",
         font=label_font, fg="#34d399", bg="#0f0f1a").pack(anchor="w", padx=30)

output_box = tk.Text(root, height=7, width=75,
                     font=code_font, bg="#1a1a2e",
                     fg="#34d399", relief="flat",
                     padx=8, pady=8, state="disabled")
output_box.pack(padx=30, pady=5)

# ─── Examples hint ───
tk.Label(root,
         text='💡 Try: "Print numbers from 1 to 10"  |  "Find sum from 1 to 100"  |  "Check if 7 is even"',
         font=("Arial", 9), fg="#6b7280", bg="#0f0f1a").pack(pady=5)

root.mainloop()