# Folder Tree Structure Generator with GUI

A simple Python Tkinter application that lets you paste a `tree`-style directory structure, toggle which folders/files to create, and then generate that folder/file structure on your local machine.

---

## Features

- Paste folder tree text (e.g., output of `tree` command).
- Automatically parses and builds a toggleable tree view.
- Toggle entire folders or individual files for generation.
- Select an output directory to create the structure.
- Generates folders and empty files matching the toggled items.

---

## How to Use

1. Paste your folder tree text into the top text box.
2. Click **Build Tree from Text** to parse and display the folder structure.
3. Double-click folders or files in the tree to toggle selection (selecting a folder toggles all its contents).
4. Click **Select Output Folder** and choose where to create the structure.
5. Click **Generate** to create folders and files on disk.

---

## Example Input

```text
jb/
├── src/
│   ├── components/
│   │   ├── Header.jsx
│   │   ├── About.jsx
│   │   └── Contact.jsx
│   └── main.jsx
Requirements

Python 3.x

Tkinter (usually included with Python)

Installation

No external libraries required. Just run the Python script:

python folder_tree_generator.py

Contributing

This is an open-source project and I welcome contributions!

Here are some ideas for improvements:

Select/Deselect All toggle buttons.

Save/load tree text from files.

Preview generated folder/file paths before creation.

Add templates for file contents based on extensions.

Drag and drop support for loading tree files.

Replace text checkboxes with real checkbox widgets.

Progress bar or logs during generation.

Undo/Redo toggle actions.

Support for Windows vs Unix path styles.

Drag and drop tree node reordering.

Feel free to fork the repo, create issues, or submit pull requests with your enhancements!

Thank you for checking out this project!
Happy coding! 🚀





