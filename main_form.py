import tkinter as tk
from tkinter import messagebox
from section import Section
from registration_form import RegistrationForm

class MainForm(tk.Tk):

    def __init__ (self):
        super().__init__()
        self.title ("Спортивные секции")
        self.geometry("500x500")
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
    
    def on_select(self, event):
        section = self.sections[self.listbox.curselection()[0]]

        if section.free == 0:
            messagebox.showwarning("Внимание", "Мест нет!")
            return

        form = RegistrationForm(self, section)
        self.wait_window(form)

        if form.result:
            self.refresh()

    def on_check(self):
        result = ""
        for s in self.sections:
            if s.free < 3:
                result += f"{s.name}: свободно {s.free}\n"

        if not result:
            result = "Все секции в порядке"

        messagebox.showinfo("Проверка", result)

        