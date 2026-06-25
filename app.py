import tkinter as tk
from tkinter import ttk
from googletrans import Translator, LANGUAGES

# ==========================================
# STEP 1: Core Translation Logic
# ==========================================
def translate_text(text, source_lang, target_lang):
    """Handles sending text to the Google Translate API and returning the response."""
    try:
        translator = Translator()
        if source_lang == "Auto Detect":
            translation = translator.translate(text, dest=target_lang)
        else:
            translation = translator.translate(text, src=source_lang, dest=target_lang)
        return translation.text
    except Exception as e:
        return f"Error: {str(e)}"

# ==========================================
# STEP 2: Interface Interaction Logic
# ==========================================
def on_translate_click():
    input_text = text_input.get("1.0", tk.END).strip()
    src_label = src_lang_combo.get()
    target_label = target_lang_combo.get()
    
    src_code = "auto" if src_label == "Auto Detect" else lang_name_to_code[src_label]
    target_code = lang_name_to_code[target_label]
    
    if input_text:
        result = translate_text(input_text, src_code, target_code)
        text_output.config(state=tk.NORMAL)   
        text_output.delete("1.0", tk.END)     
        text_output.insert(tk.END, result)    
        text_output.config(state=tk.DISABLED) 

# ==========================================
# STEP 3: Designing the Visual Interface (UI)
# ==========================================
lang_name_to_code = {name.title(): code for code, name in LANGUAGES.items()}
lang_options = sorted(list(lang_name_to_code.keys()))

root = tk.Tk()
root.title("CodeAlpha - Language Translation Tool")
root.geometry("600x450")
root.configure(bg="#f4f4f6")

frame_langs = tk.Frame(root, bg="#f4f4f6")
frame_langs.pack(pady=15)

tk.Label(frame_langs, text="Source Language:", bg="#f4f4f6").grid(row=0, column=0, padx=5)
src_lang_combo = ttk.Combobox(frame_langs, values=["Auto Detect"] + lang_options, state="readonly")
src_lang_combo.set("Auto Detect")
src_lang_combo.grid(row=0, column=1, padx=10)

tk.Label(frame_langs, text="Target Language:", bg="#f4f4f6").grid(row=0, column=2, padx=5)
target_lang_combo = ttk.Combobox(frame_langs, values=lang_options, state="readonly")
target_lang_combo.set("English")
target_lang_combo.grid(row=0, column=3, padx=10)

tk.Label(root, text="Enter Text:", bg="#f4f4f6").pack(anchor="w", padx=40)
text_input = tk.Text(root, height=6, width=65)
text_input.pack(pady=5)

btn_translate = tk.Button(root, text="Translate", bg="#e0115f", fg="white", font=("Arial", 10, "bold"), command=on_translate_click)
btn_translate.pack(pady=10)

tk.Label(root, text="Translated Text:", bg="#f4f4f6").pack(anchor="w", padx=40)
text_output = tk.Text(root, height=6, width=65, state=tk.DISABLED, bg="#eef0f2")
text_output.pack(pady=5)

root.mainloop()
