from tkinter import *
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

window = Tk()
window.title("LANGUAGE TRANSLATOR")
window.geometry("1040x480")
window.config(background="light pink")

# List of languages supported by deep-translator (as dict: name -> code)
lang_dict = GoogleTranslator().get_supported_languages(as_dict=True)
languages = list(lang_dict.keys())

def change_label():
    c1 = one_combo.get()
    c2 = two_combo.get()
    Label_1.configure(text=c1.upper())
    Label_2.configure(text=c2.upper())

def current_trans():
    text_ = text_1.get(1.0, END).strip()
    if not text_:
        messagebox.showwarning("Warning", "Please enter text to translate.")
        return

    try:
        source_code = lang_dict.get(one_combo.get())
        target_code = lang_dict.get(two_combo.get())
        if not source_code or not target_code:
            messagebox.showerror("Error", "Please select valid source and target languages.")
            return

        translated = GoogleTranslator(source=source_code, target=target_code).translate(text_)
        text_2.delete(1.0, END)
        text_2.insert(END, translated)
    except Exception as e:
        messagebox.showerror("Error", f"Translation failed!\n{e}")

# Left-side combo
one_combo = ttk.Combobox(window, values=languages, font="Arial 15 bold", state="r")
one_combo.place(x=110, y=20)
one_combo.set("english")
one_combo.bind("<<ComboboxSelected>>", lambda e: change_label())

Label_1 = Label(window, text="ENGLISH", font="Arial 31 bold", bg="light green", width=16, bd=4, relief=GROOVE)
Label_1.place(x=10, y=50)

f_1 = Frame(window, bg="black", bd=5)
f_1.place(x=10, y=118, width=440, height=210)

text_1 = Text(f_1, font="Arial 21", bg="light blue", relief=GROOVE, wrap=WORD)
text_1.place(x=0, y=0, width=430, height=200)

Scrollbar_one = Scrollbar(f_1, command=text_1.yview)
Scrollbar_one.pack(side="right", fill="y")
text_1.config(yscrollcommand=Scrollbar_one.set)

# Right-side combo
two_combo = ttk.Combobox(window, values=languages, font="Arial 15 bold", state="r")
two_combo.place(x=730, y=20)
two_combo.set("english")
two_combo.bind("<<ComboboxSelected>>", lambda e: change_label())

Label_2 = Label(window, text="ENGLISH", font="Arial 31 bold", bg="light green", width=16, bd=4, relief=GROOVE)
Label_2.place(x=600, y=50)

f_2 = Frame(window, bg="black", bd=5)
f_2.place(x=590, y=118, width=440, height=210)

text_2 = Text(f_2, font="Arial 21", bg="light blue", relief=GROOVE, wrap=WORD)
text_2.place(x=0, y=0, width=430, height=200)

Scrollbar_two = Scrollbar(f_2, command=text_2.yview)
Scrollbar_two.pack(side="right", fill="y")
text_2.config(yscrollcommand=Scrollbar_two.set)

# Translate button
button_translate = Button(window, text="TRANSLATE", font="Arial 18 bold", activebackground="red",
                          cursor="hand2", bd=4, fg="white", bg="red", command=current_trans,
                          padx=30, pady=10)
button_translate.place(x=450, y=350)

change_label()
window.mainloop()
