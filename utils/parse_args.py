import os
import sys


def parse_args(argv):
    if len(argv) < 2:
        print("You need to provide path to pdf: pdfchapters <path_to_pdf>")
        sys.exit(1)

    pdf_path = argv[1]

    if not os.path.isfile(pdf_path):
        print(f"ERROR: PDF file not found: {pdf_path}")
        sys.exit(1)

    # Default level
    level = 1

    if len(argv) > 2:
        arg = argv[2]

        if not arg.startswith("--level="):
            print("ERROR: Invalid argument. Use: --level=N")
            sys.exit(1)

        value = arg.split("=", 1)[1]

        if not value.isdigit():
            print("ERROR: Level must be an integer.")
            sys.exit(1)

        level = int(value)

        if level < 1 or level > 20:
            print("ERROR: Level must be between 1 and 20.")
            sys.exit(1)

    return pdf_path, level
