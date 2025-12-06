def compute_page_range(toc, idx, page_count):
    """
     Given the full TOC and index of the selected entry,
     compute [start_page, end_page] (0-based, inclusive).

     Logic:
     - start at this entry's page
     - end at the page before the next entry with level <= this level
       (or last page of the document if none).
     """
    level, _, start_page_1based = toc[idx]
    start = start_page_1based - 1 # 0-based index

    end = page_count - 1 #default to last page of doc

    for j in range(idx + 1, len(toc)):
        next_level, _, next_page_1based = toc[j]
        if next_level <= level:
            end = next_page_1based - 2
            break

    if end < start:
        end = start

    return start, end
