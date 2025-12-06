# PDF Chapter Extractor

A fast, terminal-based tool for navigating a PDF’s Table of Contents, searching chapters interactively, and exporting selected chapters as clean PDF slices.  
Built with Python, PyMuPDF, and a custom curses UI.

## ✨ Features
- **Interactive TOC viewer**  
  Browse chapter titles using arrow keys or `j/k`.
- **Live search mode (`Ctrl+F`)**  
  Start typing to filter chapters instantly.  
  - `Ctrl+U` clears search  
  - `Esc` or `Ctrl+F` exits search mode
- **Safe chapter exporting**  
  Selected chapter (or part) is saved into an `output/` folder located next to your source PDF.

- **Automatic filename sanitizing**  
  Chapter titles are converted to lowercase, underscore-separated filenames:

```
"Part II: Advanced Topics" → part_ii_advanced_topics.pdf
```

- **Robust page range detection**  
Uses PDF outline levels to discover chapter boundaries correctly.

## 🚀 Usage

```
python main.py <path_to_pdf> [--level=N]
````

### Example

```
python main.py ~/books/BigBook.pdf --level=2
```

`--level` controls how deep the TOC levels go.
For example:

* `--level=1` → only top-level chapters
* `--level=2` → chapters + sub-chapters

## 🧭 Controls

### **Selection Mode**

| Key              | Action                     |
| ---------------- | -------------------------- |
| ↑ / ↓            | Move selection             |
| j / k            | Move selection (Vim style) |
| Enter            | Select chapter             |
| Ctrl+F           | Enter search mode          |
| q / Esc / Ctrl+C | Quit without selecting     |

### **Search Mode**

| Key            | Action                                  |
| -------------- | --------------------------------------- |
| Start typing   | Filter TOC entries live                 |
| Ctrl+U         | Clear search query                      |
| ↑ / ↓ or j / k | Navigate filtered results               |
| Enter          | Select the currently highlighted result |
| Esc / Ctrl+F   | Exit search mode                        |
| Ctrl+C         | Cancel                                  |

## 📁 Output Folder

When you select a chapter, a new PDF slice is created:

```
<folder_of_pdf>/output/<sanitized_title>.pdf
```

Example:

```
books/
  BigBook.pdf
  output/
    part_ii_advanced_topics.pdf
```

## 🧩 How It Works

1. The PDF outline is parsed via PyMuPDF (`doc.get_toc()`).
2. The user interacts with an ncurses UI to pick a chapter or search.
3. A function computes the **start** and **end** pages:

   * until the next TOC entry of equal or higher level
   * or until the end of the document
4. The PDF slice is written to `output/` folder next to your source PDF file.

---

## 🛠 Requirements

* Python 3.9+
* PyMuPDF

Install dependencies:

```bash
pip install pymupdf
```