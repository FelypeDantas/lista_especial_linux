from __future__ import annotations

import os
import stat
from pathlib import Path
from dataclasses import dataclass
from collections import Counter
from typing import List

try:
    import curses
except ImportError:
    raise SystemExit(
        "Curses não encontrado. "
        "No Windows execute: pip install windows-curses"
    )


# ==========================================================
# MODELO
# ==========================================================

@dataclass(slots=True)
class FileEntry:
    name: str
    path: Path
    file_type: str
    size: int
    permissions: str


# ==========================================================
# SCANNER
# ==========================================================

def get_file_type(mode: int) -> str:
    """Retorna um tipo amigável compatível com Windows/Linux."""

    if stat.S_ISDIR(mode):
        return "DIR"

    if stat.S_ISLNK(mode):
        return "LINK"

    if stat.S_ISREG(mode):
        return "FILE"

    if os.name != "nt":
        if stat.S_ISBLK(mode):
            return "BLOCK"

        if stat.S_ISCHR(mode):
            return "CHAR"

        if stat.S_ISFIFO(mode):
            return "FIFO"

        if stat.S_ISSOCK(mode):
            return "SOCKET"

    return "OTHER"


def scan_directory(path: Path) -> List[FileEntry]:

    results: List[FileEntry] = []

    try:
        items = sorted(
            path.iterdir(),
            key=lambda p: (
                not p.is_dir(),
                p.name.lower()
            )
        )
    except PermissionError:
        return []

    # item para voltar ao diretório pai
    if path.parent != path:
        results.append(
            FileEntry(
                name="..",
                path=path.parent,
                file_type="DIR",
                size=0,
                permissions="d---------"
            )
        )

    for item in items:

        try:
            info = item.lstat()

            results.append(
                FileEntry(
                    name=item.name,
                    path=item,
                    file_type=get_file_type(info.st_mode),
                    size=info.st_size,
                    permissions=stat.filemode(info.st_mode)
                )
            )

        except (PermissionError, OSError):
            continue

    return results


# ==========================================================
# UI
# ==========================================================

def choose_filter(stdscr):

    types = [
        "ALL",
        "FILE",
        "DIR",
        "LINK",
        "OTHER"
    ]

    idx = 0

    while True:

        stdscr.clear()
        stdscr.addstr(0, 0, "Filtro (ENTER confirma | ESC cancela)")

        for i, t in enumerate(types):

            attr = curses.A_REVERSE if i == idx else 0
            stdscr.addstr(i + 2, 0, t, attr)

        key = stdscr.getch()

        if key == curses.KEY_DOWN:
            idx = min(idx + 1, len(types) - 1)

        elif key == curses.KEY_UP:
            idx = max(idx - 1, 0)

        elif key in (10, 13):
            return None if types[idx] == "ALL" else types[idx]

        elif key == 27:
            return None


def run_ui(stdscr, start_path: Path):

    curses.curs_set(0)
    stdscr.keypad(True)

    current_path = start_path
    entries = scan_directory(current_path)

    position = 0
    offset = 0
    current_filter = None

    while True:

        filtered = (
            entries
            if current_filter is None
            else [
                e for e in entries
                if e.file_type == current_filter
            ]
        )

        if filtered:
            position = min(position, len(filtered) - 1)
        else:
            position = 0

        height, width = stdscr.getmaxyx()

        visible_rows = max(1, height - 5)

        if position < offset:
            offset = position

        if position >= offset + visible_rows:
            offset = position - visible_rows + 1

        stdscr.clear()

        title = f"Filesystem Scanner | {current_path}"
        stdscr.addnstr(0, 0, title, width - 1)

        stdscr.addstr(
            1,
            0,
            "↑↓ navegar | ENTER abrir | f filtro | q sair"
        )

        visible = filtered[offset:offset + visible_rows]

        for row, item in enumerate(visible):

            line = (
                f"{item.permissions} "
                f"{item.file_type:<6} "
                f"{item.size:>10} "
                f"{item.name}"
            )

            attr = (
                curses.A_REVERSE
                if offset + row == position
                else 0
            )

            stdscr.addnstr(
                row + 3,
                0,
                line,
                width - 1,
                attr
            )

        stats = Counter(x.file_type for x in filtered)

        footer = " | ".join(
            f"{k}:{v}"
            for k, v in sorted(stats.items())
        )

        stdscr.addnstr(
            height - 1,
            0,
            footer,
            width - 1
        )

        stdscr.refresh()

        key = stdscr.getch()

        if key == ord("q"):
            break

        elif key == curses.KEY_DOWN:
            position = min(
                position + 1,
                max(0, len(filtered) - 1)
            )

        elif key == curses.KEY_UP:
            position = max(position - 1, 0)

        elif key == ord("f"):
            current_filter = choose_filter(stdscr)
            position = 0
            offset = 0

        elif key in (10, 13):

            if not filtered:
                continue

            selected = filtered[position]

            if selected.file_type == "DIR":

                current_path = selected.path
                entries = scan_directory(current_path)

                position = 0
                offset = 0


# ==========================================================
# MAIN
# ==========================================================

def main():

    start_path = (
        Path.home()
        if os.name == "nt"
        else Path("/")
    )

    curses.wrapper(
        lambda stdscr: run_ui(stdscr, start_path)
    )


if __name__ == "__main__":
    main()
