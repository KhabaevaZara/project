import tkinter as tk
from tkinter import messagebox
from section import Section
from registration_form import RegistrationForm

class MainForm(tk.Tk):
    
    def __init__ (self):
        super().__init__()
        self.title ("Спортивные секции")
        self.geometry("500*500")
        self.sections = [
            Section("Футбол", "Иван", 10),
            Section("Баскетбол", "Петр", 8)
        ]
        self.listbox = tk.Listbox(self)
        self.listbox.pack(fill="both", expand=True)
        self.listbox.bind("<Double-Button-1>", self.on_select)

        tk.Button(self, text="ПРОВЕРКА", command=self.on_check).pack(fill="x")
        self.refresh()

    def refresh(self):
        self.listbox.delete(0, tk.END)
        self.listbox.insert(tk.END, *self.sections)



        