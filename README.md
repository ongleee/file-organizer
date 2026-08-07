# File Organizer CLI

A simple, lightweight Python CLI tool that automatically categorizes and organizes messy files in any directory based on their file extensions.

---

## ✨ Features

- **Automatic Sorting:** Groups files into categorized subfolders (`Images`, `PDF`, `Videos`, `Music`, `Documents`, and `Others`).
- **Conflict Prevention:** Safely handles duplicate filenames by auto-incrementing suffixes (e.g., `file(1).png`) to prevent overwriting existing files.
- **Undo Functionality:** Reverts organized files back to the main directory and cleans up empty category folders.
- **Zero External Dependencies:** Built entirely using Python's standard library (`pathlib` and `shutil`).

---

## 📁 Supported Categories

| Category | File Extensions |
| :--- | :--- |
| **Images** | `.jpg`, `.jpeg`, `.png` |
| **PDF** | `.pdf` |
| **Videos** | `.mp4` |
| **Music** | `.mp3` |
| **Documents** | `.docx` |
| **Others** | All unrecognized file extensions |

---

## 🚀 Getting Started

### Prerequisites

- [Python 3.6+](https://www.python.org/downloads/) installed on your system.

### Installation

Clone this repository or download the source files:

```bash
git clone https://github.com/your-username/file-organizer.git
cd file-organizer
```

---

## 💡 How to Use

1. Run the script:
   ```bash
   python organizer.py
   ```

2. Enter the path of the folder you wish to organize when prompted:
   ```text
   Folder: /path/to/your/target_folder
   ```

3. Choose an option from the menu:
   - `1. Organize`: Sorts all loose files in the folder into subfolders.
   - `2. Undo`: Moves all files back out of category subfolders into the main directory and removes empty category folders.
   - `3. Exit`: Exits the program.

---

## ⚙️ Customization

You can easily add or modify file categories by editing the `CATEGORIES` dictionary in [`organizer.py`](file:///c:/Projects/file-organizer/organizer.py):

```python
CATEGORIES = {
    ".jpg": "Images",
    ".png": "Images",
    ".zip": "Archives",      # Add custom category
    ".rar": "Archives",
    # ...
}
```

---

## 📜 License

This project is open-source and available under the [MIT License](LICENSE).
