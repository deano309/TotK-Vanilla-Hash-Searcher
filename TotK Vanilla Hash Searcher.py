import os
import sys
import ctypes
import customtkinter as ctk
from tkinter import filedialog

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

CSV_FILE = resource_path("zelda-totk.hashes.csv")

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class HashSearchApp:
    def __init__(self, root):
        self.root = root
        self.root.title("TOTK Hash Search")
        self.root.geometry("1200x800")

        self.entries = []

        top_frame = ctk.CTkFrame(root, corner_radius=10)
        top_frame.pack(fill="x", padx=10, pady=10)

        ctk.CTkLabel(
            top_frame,
            text="Search:"
        ).pack(side="left", padx=(10, 5))

        self.search_var = ctk.StringVar()
        self.search_var.trace_add("write", self.filter_results)

        self.search_entry = ctk.CTkEntry(
            top_frame,
            textvariable=self.search_var,
            height=36
        )
        self.search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10),
            pady=10
        )

        ctk.CTkButton(
            top_frame,
            text="Load CSV",
            corner_radius=10,
            command=self.load_csv
        ).pack(side="left", padx=5, pady=10)

        ctk.CTkButton(
            top_frame,
            text="Copy Selected",
            corner_radius=10,
            command=self.copy_selected
        ).pack(side="left", padx=5, pady=10)

        ctk.CTkButton(
            top_frame,
            text="Copy All",
            corner_radius=10,
            command=self.copy_all
        ).pack(side="left", padx=5, pady=10)

        self.result_box = ctk.CTkTextbox(
            root,
            corner_radius=10,
            font=("Consolas", 14)
        )
        self.result_box.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(0, 10)
        )

        self.load_default()

    def load_default(self):
        try:
            self.load_file(CSV_FILE)
        except Exception:
            pass

    def load_csv(self):
        path = filedialog.askopenfilename(
            filetypes=[("CSV Files", "*.csv"), ("All Files", "*.*")]
        )

        if path:
            self.load_file(path)

    def load_file(self, path):
        self.entries.clear()

        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                line = line.strip()

                if not line or line.startswith("#"):
                    continue

                parts = line.split(";")

                if len(parts) >= 3:
                    self.entries.append({
                        "hash": parts[0],
                        "type": parts[1],
                        "name": ";".join(parts[2:])
                    })

        self.filter_results()
        self.root.title(
            f"TOTK Hash Search - {len(self.entries):,} entries"
        )

    def filter_results(self, *args):
        query = self.search_var.get().lower()

        self.result_box.delete("1.0", "end")

        count = 0

        for entry in self.entries:
            if (
                query in entry["hash"].lower()
                or query in entry["type"].lower()
                or query in entry["name"].lower()
            ):
                self.result_box.insert(
                    "end",
                    f'{entry["hash"]} | {entry["type"]} | {entry["name"]}\n'
                )
                count += 1

        self.root.title(
            f"TOTK Hash Search - {count:,} matches"
        )

    def copy_selected(self):
        try:
            text = self.result_box.selection_get()
            self.root.clipboard_clear()
            self.root.clipboard_append(text)
        except Exception:
            pass

    def copy_all(self):
        text = self.result_box.get("1.0", "end")
        self.root.clipboard_clear()
        self.root.clipboard_append(text)


if __name__ == "__main__":

    try:
        myappid = "Dean.TOTK.HashSearch.1.0"
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
    except Exception:
        pass

    root = ctk.CTk()

    try:
        root.iconbitmap(resource_path("icon.ico"))
    except Exception:
        pass

    app = HashSearchApp(root)
    root.mainloop()
