import tkinter as tk
from tkinter import ttk,messagebox
from deep_translator import GoogleTranslator

Languages = GoogleTranslator().get_supported_languages(as_dict=True)

lang_names = sorted(Languages.keys())

def get_lang_code(lang_name):
    return Languages.get(lang_name,"en")

window = tk.Tk()
window.title("LANUAGE TRANSLATOR")
window.geometry("640x540")
window.resizable(False, False)
window.config(bg='#1e1e2e')

title_lable = tk.Label(
    window,
    text="Language Translator",
    font=("Helvetica",20,"bold"),
    bg="#1e1e2e",
    fg="#cdd6f4"
)
title_lable.pack(pady=15)

tk.Label(
    window, text="Enter Text:",
    bg="#1e1e2e", fg="#a6adc8",
    font=("Helvetica", 11)
).pack(anchor="w", padx=30)

input_box = tk.Text(
    window,
    height=5, width=68, 
    font = ("Helvetica", 11),
    bg="#313244",fg="#cdd6f4",
    insertbackground="White",
    relief="flat",
    padx=8,pady=8
)
input_box.pack(padx=30,pady=5)


lang_frame = tk.Frame(window, bg="#1e1e2e")
lang_frame.pack(pady=8)

tk.Label(lang_frame, text="From:", bg="#1e1e2e",
          fg="#a6adc8", font=("Helvetica", 11)).grid(row = 0, column=0, padx=5)

src_var = tk.StringVar(value="english")

src_dropdown = ttk.Combobox(
    lang_frame,
    textvariable=src_var,
    values=lang_names,
    width=22,
    state="readonly"
)
src_dropdown.grid(row=0, column=1, padx=5)

tk.Label(lang_frame, text="To:", bg="#1e1e2e", fg= "#a6adc8",
         font=("Helvetica", 11)).grid(row=0, column=3, padx=5)

dest_var = tk.StringVar(value="hindi")
dest_dropdown = ttk.Combobox(
    lang_frame,
    textvariable=dest_var,
    values=lang_names,
    width=22, state="readonly"
)
dest_dropdown.grid(row=0, column=4, padx=5)


def translate():
    text = input_box.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning("Empty!!","Please type some text first.")
        return
    
    src_code = get_lang_code(src_var.get())
    dest_code = get_lang_code(dest_var.get())

    try:
        result = GoogleTranslator(source = src_code, target=dest_code).translate(text)

        output_box.config(state="normal")
        output_box.delete("1.0",tk.END)
        output_box.insert(tk.END, result)
        output_box.config(state="disabled")

    except Exception as e:
         messagebox.showerror("Error",f"Something went wrong:{e}")

translate_btn = tk.Button(
    window,
    text=" Translate ➜  ",
    font=("Helvetica",12,"bold"),
    bg="#cba6f7", fg= "#1e1e2e",
    relief= "flat",
    cursor="hand2",
    command=translate,
    padx=10, pady=6
)
translate_btn.pack(pady=10)

tk.Label(
    window,
    text="translation:",
    bg="#1e1e2e", fg="#a6adc8",
    font=("Helvetica", 11)
).pack(anchor="w", padx=30)

output_box = tk.Text(
    window,
    height=5, width=68,
    font=("Helvetica",11),
    bg="#313244",
    fg="#a6e3a1",
    relief="flat",
    padx=8, pady=8,
    state="disabled"
)
output_box.pack(padx=30, pady=5)



window.mainloop()