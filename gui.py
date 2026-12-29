"""Simple Tkinter GUI for the Student class."""

import tkinter as tk
from tkinter import messagebox, ttk

from student_store import FIELDS, StudentStore

LABELS = ("Student ID", "Name", "Surname", "Age", "Department", "GPA")


class StudentApp:

    def __init__(self, root):
        self.store = StudentStore()
        root.title("Student Management")

        form = ttk.Frame(root, padding=10)
        form.pack(fill="x")
        self.entries = {}
        for row, (field, label) in enumerate(zip(FIELDS, LABELS)):
            ttk.Label(form, text=label).grid(row=row, column=0, sticky="w", pady=2)
            entry = ttk.Entry(form, width=30)
            entry.grid(row=row, column=1, sticky="ew", padx=8, pady=2)
            self.entries[field] = entry
        form.columnconfigure(1, weight=1)

        buttons = ttk.Frame(root, padding=(10, 0))
        buttons.pack(fill="x")
        for text, command in (("Add Student", self.add),
                              ("Update GPA", self.update_gpa),
                              ("Delete", self.delete),
                              ("Clear", self.clear)):
            ttk.Button(buttons, text=text, command=command).pack(side="left", padx=(0, 6))

        self.table = ttk.Treeview(root, columns=FIELDS, show="headings", height=8)
        for field, label in zip(FIELDS, LABELS):
            self.table.heading(field, text=label)
            self.table.column(field, width=100)
        self.table.pack(fill="both", expand=True, padx=10, pady=10)
        self.table.bind("<<TreeviewSelect>>", self.fill_form)

    def form_data(self):
        return {field: entry.get() for field, entry in self.entries.items()}

    def selected_id(self):
        selection = self.table.selection()
        if not selection:
            messagebox.showwarning("No selection", "Select a student in the table first.")
            return None
        return int(selection[0])

    def refresh(self):
        self.table.delete(*self.table.get_children())
        for student in self.store.all():
            values = [getattr(student, field) for field in FIELDS]
            values[-1] = f"{student.gpa:.2f}"
            self.table.insert("", "end", iid=str(student.student_id), values=values)

    def add(self):
        try:
            self.store.add(self.form_data())
        except ValueError as error:
            messagebox.showerror("Invalid input", str(error))
            return
        self.refresh()
        self.clear()

    def update_gpa(self):
        student_id = self.selected_id()
        if student_id is None:
            return
        try:
            self.store.update_gpa(student_id, self.entries["gpa"].get())
        except ValueError as error:
            messagebox.showerror("Invalid input", str(error))
            return
        self.refresh()
        self.table.selection_set(str(student_id))

    def delete(self):
        student_id = self.selected_id()
        if student_id is None:
            return
        self.store.delete(student_id)
        self.refresh()
        self.clear()

    def clear(self):
        for entry in self.entries.values():
            entry.delete(0, "end")

    def fill_form(self, _event):
        selection = self.table.selection()
        if not selection:
            return
        self.clear()
        for field, value in zip(FIELDS, self.table.item(selection[0], "values")):
            self.entries[field].insert(0, value)


def run():
    root = tk.Tk()
    StudentApp(root)
    root.mainloop()


if __name__ == "__main__":
    run()
