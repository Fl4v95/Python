import tkinter as tk
from tkinter import filedialog, messagebox

class Notepad:
    def __init__(self, root):
        self.root = root
        self.root.title("Bloc Note")
        self.root.geometry("600x400")

        self.text_area = tk.Text(self.root, wrap='word')
        self.text_area.pack(expand=True, fill='both')

        self.menu = tk.Menu(self.root)
        self.root.config(menu=self.menu)

        self.file_menu = tk.Menu(self.menu, tearoff=0)
        self.menu.add_cascade(label='Fichier', menu=self.file_menu)
        self.file_menu.add_command(label='Nouveau', command=self.new_file)
        self.file_menu.add_command(label='Ouvrir', command=self.open_file)
        self.file_menu.add_command(label='Enregistrer', command=self.save_file)
        self.file_menu.add_separator()
        self.file_menu.add_command(label='Quitter', command=self.root.quit)

    def new_file(self):
        self.text_area.delete(1.0, tk.END)

    def open_file(self):
        file_path = filedialog.askopenfilename(defaultextension='.txt',
                                                filetypes=[('Text Files', '*.txt'), ('All Files', '*.*')])
        if file_path:
            with open(file_path, 'r') as file:
                self.text_area.delete(1.0, tk.END)
                self.text_area.insert(tk.END, file.read())

    def save_file(self):
        file_path = filedialog.asksaveasfilename(defaultextension='.txt',
                                                   filetypes=[('Text Files', '*.txt'), ('All Files', '*.*')])
        if file_path:
            with open(file_path, 'w') as file:
                file.write(self.text_area.get(1.0, tk.END))

if __name__ == '__main__':
    root = tk.Tk()
    notepad = Notepad(root)
    root.mainloop()
