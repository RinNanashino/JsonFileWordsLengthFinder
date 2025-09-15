import json
import tkinter as tk
from tkinter import filedialog

def main():
    # ここにメインの処理を記述
    root = tk.Tk()
    root.withdraw() 

    filetypes = [("JSON files", "*.json")]
    file_path = filedialog.askopenfilename(title="Select a JSON file", filetypes=filetypes)

    json_open = None

    if file_path:
        json_open = open(file_path, "r")
    else:
        print("No file selected.")

    json_load = json.load(json_open) # type: ignore
    for word in json_load:
        print(word , len(word))

if __name__ == "__main__":
    main()