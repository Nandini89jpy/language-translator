from tkinter import *
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

# Function to translate text
def translate_text():
    text = input_text.get("1.0", END).strip()

    if not text:
        messagebox.showwarning("Warning", "Please enter some text!")
        return

    translated = GoogleTranslator(
        source='auto',
        target=language_codes[target_lang.get()]
    ).translate(text)

    output_text.delete("1.0", END)
    output_text.insert(END, translated)
# Language dictionary
language_codes = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Chinese": "zh-cn",
    "Japanese": "ja"
}

# Create main window
root = Tk()
root.title("Language Translation Tool")
root.geometry("700x500")

# Heading
Label(root, text="Language Translation Tool",
      font=("Arial", 18, "bold")).pack(pady=10)

# Input Text
Label(root, text="Enter Text:").pack()
input_text = Text(root, height=6, width=70)
input_text.pack(pady=5)

# Language Selection Frame
frame = Frame(root)
frame.pack(pady=10)

Label(frame, text="Source Language").grid(row=0, column=0, padx=20)
Label(frame, text="Target Language").grid(row=0, column=1, padx=20)

source_lang = ttk.Combobox(
    frame, values=list(language_codes.keys()), state="readonly"
)
source_lang.grid(row=1, column=0, padx=20)
source_lang.set("English")

target_lang = ttk.Combobox(
    frame, values=list(language_codes.keys()), state="readonly"
)
target_lang.grid(row=1, column=1, padx=20)
target_lang.set("Hindi")

# Translate Button
Button(root, text="Translate",
       command=translate_text,
       font=("Arial", 12),
       bg="lightblue").pack(pady=10)

# Output Text
Label(root, text="Translated Text:").pack()
output_text = Text(root, height=6, width=70)
output_text.pack(pady=5)

# Run Application
root.mainloop()