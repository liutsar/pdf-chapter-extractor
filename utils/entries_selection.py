import curses


def entries_selection(entries):
    """
    entries: list of dicts with 'display'
    returns selected entry dict or None if user quits.
    """

    def _inner(stdscr):
        curses.curs_set(0)  # hide cursor

        all_entries = entries[:]
        filtered = entries[:]
        search_mode = False
        search_query = ""

        current = 0
        offset = 0

        def apply_filter():
            nonlocal filtered, current, offset
            q = search_query.lower()
            if not q:
                filtered = all_entries[:]
            else:
                filtered = [e for e in all_entries if q in e["display"].lower()]
            # reset selection
            current = 0
            offset = 0

        def reset_search():
            nonlocal search_mode, search_query, filtered, current, offset
            search_mode = False
            search_query = ""
            filtered = all_entries[:]
            current = 0
            offset = 0

        while True:
            try:
                stdscr.clear()
                h, w = stdscr.getmaxyx()

                # Lines to show minus header and search box
                visible_height = h - 3

                # --- TOP LINE ---
                if search_mode:
                    header = "SEARCH MODE - type to filter, Ctrl+U clear search box, Enter to select, Esc/Ctrl+F exit"
                else:
                    header = "SELECTION MODE - Use ↑/↓ or j/k to move, Enter to select, Ctrl+F search, q/Esc to quit"

                stdscr.addnstr(0, 0, header, w - 1)
                # --- SEARCH BAR ---
                if search_mode:
                    stdscr.addnstr(1, 0, f"Search: {search_query}", w - 1)
                else:
                    stdscr.addnstr(1, 0, "", w -1)

                # adjust scroll offset so current highlighted item stays visible
                n = len(filtered)
                if n == 0:
                    stdscr.addnstr(3, 0, "(No results)", w - 1)
                else:
                    if current < offset:
                        offset = current
                    elif current >= offset + visible_height:
                        offset = current - visible_height + 1



                    # render visible entries only
                    for screen_row, entry_index in enumerate(range(offset, min(offset + visible_height, n))):
                        entry = filtered[entry_index]
                        y = screen_row + 3
                        text = entry["display"]

                        if entry_index == current:
                            stdscr.attron(curses.A_REVERSE)
                            stdscr.addnstr(y, 0, text, w - 1)
                            stdscr.attroff(curses.A_REVERSE)
                        else:
                            stdscr.addnstr(y, 0, text, w - 1)

                key = stdscr.getch()

                if key == 6: # Ctrl+F
                    if search_mode:
                        reset_search()
                    else:
                        # enter search
                        search_mode = True
                        search_query = ""
                        filtered = all_entries[:]
                        current = 0
                        offset = 0
                    continue

                if search_mode:
                    if key == 27: # Esc
                        reset_search()
                        continue

                    if key == 21: # Ctrl+U
                        search_query = ""
                        apply_filter()
                        continue

                    if key in (curses.KEY_ENTER, 10, 13):
                        if len(filtered) > 0:
                            return filtered[current]
                        continue

                    # navigation inside search
                    if key in (curses.KEY_UP, ord('k')):
                        if len(filtered) > 0:
                            current = (current - 1) % len(filtered)
                        continue

                    if key in (curses.KEY_DOWN, ord('j')):
                        if len(filtered) > 0:
                            current = (current + 1) % len(filtered)
                        continue

                    # accept regular characters
                    if 32 <= key <= 126:
                        search_query += chr(key)
                        apply_filter()
                        continue

                    # Backspace
                    if key in (curses.KEY_BACKSPACE, 127, 8):
                        if search_query:
                            search_query = search_query[:-1]
                            apply_filter()
                        continue

                    # ignore other keys in search mode
                    continue

                if key in (curses.KEY_UP, ord("k")):
                    if len(filtered) > 0:
                        current = (current - 1) % len(filtered)
                elif key in (curses.KEY_DOWN, ord("j")):
                    if len(filtered) > 0:
                        current = (current + 1) % len(filtered)
                elif key in (curses.KEY_ENTER, 10, 13):
                    if len(filtered) > 0:
                        return filtered[current]
                elif key in (27, ord("q"), 3):  # Esc, q, Ctrl+C
                    return None

            except KeyboardInterrupt:
                return None

    return curses.wrapper(_inner)