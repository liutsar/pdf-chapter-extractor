import os
import re
import fitz


def save_chapter_slice(doc, start_page, end_page, title, pdf_path):
    """
    Save selected chapter pages into:
        <folder_of_pdf>/output/<sanitized_title>.pdf
    """

    safe_title = sanitize_title(title)

    # Get absolute directory where the PDF lives
    pdf_dir = os.path.dirname(os.path.abspath(pdf_path))
    output_dir = os.path.join(pdf_dir, "output")
    os.makedirs(output_dir, exist_ok=True)

    out_file = os.path.join(output_dir, f"{safe_title}.pdf")

    new_doc = fitz.open()
    new_doc.insert_pdf(doc, from_page=start_page, to_page=end_page)
    new_doc.save(out_file)
    new_doc.close()

    return out_file


def sanitize_title(title: str) -> str:
    """
    Convert chapter title into safe filename:
    - lowercase
    - only [a-z0-9_-]
    - spaces → underscore
    """
    title = title.lower()
    title = title.replace(" ", "_")
    # replace anything not allowed
    title = re.sub(r"[^a-z0-9_-]", "_", title)
    # collapse multiple underscores
    title = re.sub(r"_+", "_", title)
    return title.strip("_")
