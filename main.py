import sys
import fitz

from utils.parse_args import parse_args
from utils.entries_from_toc import entries_from_toc
from utils.compute_page_range import compute_page_range
from utils.entries_selection import entries_selection
from utils.save_chapter_slice import save_chapter_slice


def main():
    pdf_path, arg_lvl = parse_args(sys.argv)

    doc = fitz.open(pdf_path)
    toc = doc.get_toc(simple=True)

    if not toc:
        print("No table of contents found in this PDF.")
        quit_with_error(doc)

    entries = entries_from_toc(toc, arg_lvl)

    if not entries:
        print(f"No TOC entries.")
        quit_with_error(doc)

    selected = entries_selection(entries)

    if not selected:
        print("No selection made.")
        quit_with_error()

    start_page, end_page = compute_page_range(toc, selected["idx"], doc.page_count)
    page_count = end_page - start_page + 1

    print()
    print(f"Selected: {selected['title']} (level {selected['level']}, starts at page {selected['page']})")
    print(f"Covers pages {start_page + 1}-{end_page + 1} ({page_count} pages)")

    out_file = save_chapter_slice(
        doc=doc,
        start_page=start_page,
        end_page=end_page,
        title=selected["title"],
        pdf_path=pdf_path
    )

    print(f"\nSaved to: {out_file}")

    doc.close()


def quit_with_error(doc=None):
    if doc:
        doc.close()
    sys.exit(1)


if __name__ == "__main__":
    main()
