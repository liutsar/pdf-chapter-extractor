def entries_from_toc(toc, max_level):
    """
    toc: list of [level, title, page]
    returns list of dicts with original index + display text
    """
    entries = []
    for idx, (level, title, page) in enumerate(toc):
        if level <= max_level:
            display_title = f"{title} (page {page})"

            display_title = ("\t" * (level - 1)) + display_title
            entries.append(
                {
                    "idx": idx,
                    "level": level,
                    "title": title,
                    "page": page,
                    "display": display_title
                }
            )
    return entries
