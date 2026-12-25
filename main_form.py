import tkinter as tk
from tkinter import messagebox
from section import Section
from registration_form import RegistrationForm


class MainForm(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("Спортивные секции")
        self.geometry("500x500")

        self.sections = [
            Section("Футбол", "Иван", 10),
            Section("Баскетбол", "Петр", 8),
        ]

        
        tk.Label(self, text="Спортивные секции", font=("Arial", 14, "bold")).pack(pady=(10, 5))

      
        self.listbox = tk.Listbox(self, font=("Arial", 11))
        self.listbox.pack(fill="both", expand=True, padx=10, pady=5)
        self.listbox.bind("<Double-Button-1>", self.on_select)

        
        tk.Button(self, text="ПРОВЕРКА", command=self.on_check).pack(fill="x", padx=10, pady=(5, 5))
        tk.Button(self, text="Обновить", command=self.refresh).pack(fill="x", padx=10, pady=(0, 10))

        self.refresh()

    def refresh(self):
        self.listbox.delete(0, tk.END)
        for s in self.sections:
            self.listbox.insert(tk.END, str(s))

    def on_select(self, event):
        selection = self.listbox.curselection()
        if not selection:
            return

        section = self.sections[selection[0]]

        if section.free == 0:
            messagebox.showwarning("Внимание", f"В секции «{section.name}» мест нет!")
            return

        form = RegistrationForm(self, section)
        self.wait_window(form)

        if form.result:
            self.refresh()
            messagebox.showinfo("Успех", f"Вы записаны в секцию «{section.name}»")

    def on_check(self):
        result = ""
        for s in self.sections:
            if s.free < 3:
                result += f"{s.name}: свободно {s.free}\n"

        if not result:
            result = "Все секции в порядке"

        messagebox.showinfo("Проверка", result)