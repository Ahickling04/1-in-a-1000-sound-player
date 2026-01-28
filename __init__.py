
import json
import tkinter as tk
from tkinter import filedialog



#dialogue box opening code
def openFileDialogue():
    file_path = filedialog.askopenfilename(title="Select a file", filetypes=[("Media files", "*.mp3 *.aac *.ogg *.flac *.wav"), ("All Files", "*")])
    if file_path:
        selected_file_label.config(text = f"Selected File: {file_path}")
        process_file(file_path)

def process_file(file_path):
    data = {"file_path": file_path}

    # Write to a new JSON file named "file.json"
    with open("file.json", "w") as fp:
        json.dump(data, fp)

root = tk.Tk()
root.title("Random Player Initialiser")

open_button = tk.Button(root, text="Find Your File", command=openFileDialogue)
open_button.pack(padx=20, pady=20)

selected_file_label = tk.Label(root, text="Selected file: ")
selected_file_label.pack()

file_text = tk.Text(root, wrap=tk.WORD, height=10, width=40)
file_text.pack(padx= 20, pady= 20)

root.mainloop()
