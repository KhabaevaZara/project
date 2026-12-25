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
