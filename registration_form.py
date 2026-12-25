import tkinter as tk
from tkinter import messagebox


class RegistrationForm(tk.Toplevel):
    def __init__(self, parent, section):
        super().__init__(parent)
        self.section = section
        self.result = False

        self.title("Регистрация в " + section.name)
        self.geometry("500x500")
        
        tk.Label(self, text="ФИО").pack()
        self.name_entry = tk.Entry(self)
        self.name_entry.pack()

        tk.Label(self, text="Возраст").pack()
        self.age_entry = tk.Entry(self)
        self.age_entry.pack()

        tk.Label(self, text="Телефон").pack()
        self.phone_entry = tk.Entry(self)
        self.phone_entry.pack()

        tk.Button(self, text="Записать", command=self.on_ok).pack(pady=10)