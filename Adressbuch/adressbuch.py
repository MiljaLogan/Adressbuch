import tkinter as tk
from tkinter import ttk, messagebox
from dataclasses import dataclass
from typing import Dict, Optional
from faker import Faker




@dataclass
class Contact:
    name: str
    adresse: str
    telefon: str

class Adressbuch:
    def __init__(self):
        self.contacts: Dict[int, Contact] = {}
        self.next_id = 1

    def add_contact(self, name: str, adresse: str, telefon: str) -> int:
        new_contact = Contact(name, adresse, telefon)
        current_id = self.next_id
        self.contacts[current_id] = new_contact
        self.next_id += 1
        return current_id

    def delete_contact(self, contact_id: int) -> bool:
        if contact_id in self.contacts:
            del self.contacts[contact_id]
            return True
        return False

    def edit_contact(self, contact_id: int, name: str = None, adresse: str = None, telefon: str = None) -> bool:
        if contact_id not in self.contacts:
            return False
        
        contact = self.contacts[contact_id]
        if name: contact.name = name
        if adresse: contact.adresse = adresse
        if telefon: contact.telefon = telefon
        return True

    def get_contact(self, contact_id: int) -> Optional[Contact]:
        return self.contacts.get(contact_id)

    def get_all_contacts(self):
        return self.contacts


# ==========================================
# 2. DIE NEUE TKINTER OBERFLÄCHE
# ==========================================

class AdressbuchGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Adressbuch")
        self.root.geometry("800x600")

        # Logik und Faker initialisieren
        self.book = Adressbuch()
        self.fake = Faker("de_DE")

        # --- Linke Seite: Die Liste (TreeView) ---
        self.frame_list = tk.Frame(self.root)
        self.frame_list.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Spalten definieren
        columns = ("id", "name", "adresse", "telefon")
        self.tree = ttk.Treeview(self.frame_list, columns=columns, show="headings")
        
        # Spaltenüberschriften
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Name")
        self.tree.heading("adresse", text="Adresse")
        self.tree.heading("telefon", text="Telefon")

        # Spaltenbreiten
        self.tree.column("id", width=30, anchor="center")
        self.tree.column("name", width=150)
        self.tree.column("adresse", width=200)
        self.tree.column("telefon", width=100)

        self.tree.pack(fill=tk.BOTH, expand=True)

        # Scrollbar für die Liste
        scrollbar = ttk.Scrollbar(self.frame_list, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Event: Wenn man auf eine Zeile klickt, sollen die Daten in die Felder kopiert werden
        self.tree.bind("<<TreeviewSelect>>", self.on_select)


        # --- Rechte Seite: Eingabefelder und Buttons ---
        self.frame_controls = tk.Frame(self.root)
        self.frame_controls.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)

        # Eingabefelder
        tk.Label(self.frame_controls, text="Name:").pack(anchor="w")
        self.entry_name = tk.Entry(self.frame_controls, width=30)
        self.entry_name.pack(pady=5)

        tk.Label(self.frame_controls, text="Adresse:").pack(anchor="w")
        self.entry_adresse = tk.Entry(self.frame_controls, width=30)
        self.entry_adresse.pack(pady=5)

        tk.Label(self.frame_controls, text="Telefon:").pack(anchor="w")
        self.entry_telefon = tk.Entry(self.frame_controls, width=30)
        self.entry_telefon.pack(pady=5)

        # Trennlinie
        ttk.Separator(self.frame_controls, orient='horizontal').pack(fill='x', pady=20)

        # Buttons
        tk.Button(self.frame_controls, text="Hinzufügen", command=self.add_entry, bg="#d9ffcc").pack(fill=tk.X, pady=5)
        tk.Button(self.frame_controls, text="Bearbeiten (Markierte)", command=self.edit_entry, bg="#fff5cc").pack(fill=tk.X, pady=5)
        tk.Button(self.frame_controls, text="Löschen (Markierte)", command=self.delete_entry, bg="#ffcccc").pack(fill=tk.X, pady=5)
        
        ttk.Separator(self.frame_controls, orient='horizontal').pack(fill='x', pady=20)
        
        tk.Button(self.frame_controls, text="Faker: 5 Generieren", command=self.generate_faker).pack(fill=tk.X, pady=5)
        tk.Button(self.frame_controls, text="Felder leeren", command=self.clear_entries).pack(fill=tk.X, pady=5)

    def refresh_list(self):
        """Löscht die Liste in der GUI und lädt sie neu aus dem Adressbuch-Objekt."""
        # Alte Einträge in der GUI löschen
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Neue Daten holen
        contacts = self.book.get_all_contacts()
        for c_id, contact in sorted(contacts.items()):
            self.tree.insert("", tk.END, values=(c_id, contact.name, contact.adresse, contact.telefon))

    def clear_entries(self):
        """Leert die Eingabefelder."""
        self.entry_name.delete(0, tk.END)
        self.entry_adresse.delete(0, tk.END)
        self.entry_telefon.delete(0, tk.END)

    def on_select(self, event):
        """Wird aufgerufen, wenn man auf eine Zeile in der Liste klickt."""
        selected_item = self.tree.selection()
        if not selected_item:
            return
        
        # Werte aus der Zeile holen
        values = self.tree.item(selected_item[0])['values']
        # values ist z.B. (1, "Max", "Weg 1", "123")
        
        # Felder leeren und neu befüllen
        self.clear_entries()
        self.entry_name.insert(0, values[1])
        self.entry_adresse.insert(0, values[2])
        self.entry_telefon.insert(0, str(values[3])) # str() sicherheitshalber, falls es als int kommt

    def add_entry(self):
        name = self.entry_name.get()
        adresse = self.entry_adresse.get()
        telefon = self.entry_telefon.get()

        if not name:
            messagebox.showwarning("Warnung", "Der Name darf nicht leer sein!")
            return

        self.book.add_contact(name, adresse, telefon)
        self.refresh_list()
        self.clear_entries()

    def delete_entry(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Warnung", "Bitte wähle einen Kontakt aus der Liste aus.")
            return

        # ID aus der ausgewählten Zeile holen (Spalte 0)
        values = self.tree.item(selected_item[0])['values']
        c_id = values[0]

        self.book.delete_contact(c_id)
        self.refresh_list()
        self.clear_entries()

    def edit_entry(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Warnung", "Bitte wähle einen Kontakt zum Bearbeiten aus.")
            return

        values = self.tree.item(selected_item[0])['values']
        c_id = values[0]

        # Neue Werte aus den Textfeldern holen
        new_name = self.entry_name.get()
        new_addr = self.entry_adresse.get()
        new_tel = self.entry_telefon.get()

        self.book.edit_contact(c_id, name=new_name, adresse=new_addr, telefon=new_tel)
        self.refresh_list()

    def generate_faker(self):
        for _ in range(5):
            self.book.add_contact(
                self.fake.name(), 
                self.fake.address().replace("\n", ", "), 
                self.fake.phone_number()
            )
        self.refresh_list()

# --- HAUPTPROGRAMM STARTEN ---
if __name__ == "__main__":
    root = tk.Tk()
    app = AdressbuchGUI(root)
    root.mainloop()