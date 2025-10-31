import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk, scrolledtext
import re

class TreeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tree Structure Builder")
        self.root.geometry("850x600")

        self.output_dir = ""
        self.checked_items = set()
        self._level_parents = {}

        self.setup_ui()

    def setup_ui(self):
        # Top buttons
        top_frame = tk.Frame(self.root)
        top_frame.pack(fill=tk.X, padx=10, pady=5)

        tk.Button(top_frame, text="Select Output Folder", command=self.select_output).pack(side=tk.LEFT)
        tk.Button(top_frame, text="Build Tree from Text", command=self.build_tree_from_text).pack(side=tk.LEFT, padx=10)
        tk.Button(top_frame, text="Generate", bg="green", fg="white", command=self.generate_structure).pack(side=tk.RIGHT)

        # Paste area label and textbox
        tk.Label(self.root, text="Paste Folder Tree Text (from `tree` command):").pack(anchor="w", padx=10)
        self.text_area = scrolledtext.ScrolledText(self.root, height=10)
        self.text_area.pack(fill=tk.X, padx=10, pady=5)

        # Treeview label and widget
        tk.Label(self.root, text="Toggle folders/files to generate:").pack(anchor="w", padx=10)
        self.tree = ttk.Treeview(self.root, show="tree")
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self.tree.bind("<Double-1>", self.toggle_item)

    def select_output(self):
        path = filedialog.askdirectory()
        if path:
            self.output_dir = path

    def build_tree_from_text(self):
        tree_text = self.text_area.get("1.0", tk.END).strip()
        if not tree_text:
            messagebox.showwarning("Empty Input", "Paste a directory tree first.")
            return

        self.tree.delete(*self.tree.get_children())
        self.checked_items.clear()
        self._level_parents = {}

        lines = tree_text.splitlines()

        for line in lines:
            line_expanded = line.expandtabs(4)
            level = 0
            pos = 0
            # Count indent level based on groups of '│   ' or '    '
            while True:
                if line_expanded[pos:pos+4] == '│   ' or line_expanded[pos:pos+4] == '    ':
                    level += 1
                    pos += 4
                else:
                    break

            # Remove tree symbols and spaces after indent
            name = re.sub(r'[├└│─]+', '', line_expanded[pos:]).strip()
            if not name:
                continue

            parent_id = self._level_parents.get(level - 1, '')
            item_id = self.tree.insert(parent_id, 'end', text='[ ] ' + name, open=True)
            self._level_parents[level] = item_id

    def toggle_item(self, event):
        item_id = self.tree.focus()
        if not item_id:
            return
        self._toggle_recursive(item_id)

    def _toggle_recursive(self, item_id, force_state=None):
        text = self.tree.item(item_id, 'text')
        is_checked = text.startswith('[x]')
        new_state = not is_checked if force_state is None else force_state
        new_prefix = '[x] ' if new_state else '[ ] '
        name = text[4:]
        self.tree.item(item_id, text=new_prefix + name)

        if new_state:
            self.checked_items.add(item_id)
        else:
            self.checked_items.discard(item_id)

        for child in self.tree.get_children(item_id):
            self._toggle_recursive(child, force_state=new_state)

    def get_full_path_from_tree(self, item_id):
        parts = []
        while item_id:
            name = self.tree.item(item_id, 'text')[4:]  # Remove [ ] or [x]
            parts.insert(0, name)
            item_id = self.tree.parent(item_id)
        return os.path.join(*parts)

    def generate_structure(self):
        if not self.output_dir:
            messagebox.showerror("Missing Output", "Please select an output folder.")
            return

        if not self.checked_items:
            messagebox.showerror("Nothing Selected", "Please toggle some items to generate.")
            return

        try:
            for item_id in self.checked_items:
                rel_path = self.get_full_path_from_tree(item_id)
                full_path = os.path.join(self.output_dir, rel_path)

                if '.' in os.path.basename(rel_path):
                    # Looks like a file
                    os.makedirs(os.path.dirname(full_path), exist_ok=True)
                    with open(full_path, 'w') as f:
                        pass
                else:
                    # Folder
                    os.makedirs(full_path, exist_ok=True)

            messagebox.showinfo("Done", "Structure created successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Something went wrong:\n{e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = TreeApp(root)
    root.mainloop()
