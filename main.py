import sys
import fitz

def main():
    if len(sys.argv) < 2:
        print("You need to provide path to pdf: pdfchapters <path_to_pdf>")
        sys.exit(1)

    pdf_path = sys.argv[1]
    arg_lvl = 1
    if len(sys.argv) > 2:
        arg = sys.argv[2]
        if arg.startswith("--level="):
            arg_lvl = int(arg.split("=", 1)[1])

    doc = fitz.open(pdf_path)

    # Table of Contents
    toc = doc.get_toc(simple=True)

    print("\nChapters:\n")
    for level, title, page in toc:
        if level <= arg_lvl:
            title = f"- {title} (page {page})"
            for i in range(1, level):
                title = "\t" + title
            print(title)

    doc.close()

if __name__ == "__main__":
    main()