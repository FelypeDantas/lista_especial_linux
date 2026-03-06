import os
import stat
import curses
from pathlib import Path
from collections import Counter


def obter_tipo(modo):

    if stat.S_ISBLK(modo):
        return "BLOCK"
    if stat.S_ISCHR(modo):
        return "CHAR"
    if stat.S_ISFIFO(modo):
        return "FIFO"
    if stat.S_ISSOCK(modo):
        return "SOCKET"
    if stat.S_ISLNK(modo):
        return "LINK"
    if stat.S_ISDIR(modo):
        return "DIR"
    if stat.S_ISREG(modo):
        return "FILE"

    return "UNKNOWN"


def escanear(path):

    resultados = []

    for item in path.iterdir():

        try:

            info = item.lstat()

            resultados.append({
                "name": item.name,
                "path": str(item),
                "type": obter_tipo(info.st_mode),
                "size": info.st_size,
                "perm": stat.filemode(info.st_mode)
            })

        except Exception:
            pass

    return resultados


def interface(stdscr, path):

    curses.curs_set(0)

    dados = escanear(path)

    pos = 0
    filtro = None

    while True:

        stdscr.clear()

        altura, largura = stdscr.getmaxyx()

        stdscr.addstr(0, 0, f"Filesystem Scanner | Path: {path}")
        stdscr.addstr(1, 0, "↑↓ navegar | ENTER abrir | f filtrar | q sair")

        lista = dados

        if filtro:
            lista = [x for x in dados if x["type"] == filtro]

        contador = Counter(x["type"] for x in lista)

        for i, item in enumerate(lista[:altura-5]):

            linha = f"{item['perm']} {item['type']:<6} {item['size']:>8} {item['name']}"

            if i == pos:
                stdscr.addstr(i+3, 0, linha, curses.A_REVERSE)
            else:
                stdscr.addstr(i+3, 0, linha)

        stats = " | ".join([f"{k}:{v}" for k,v in contador.items()])
        stdscr.addstr(altura-1, 0, f"Stats -> {stats}")

        tecla = stdscr.getch()

        if tecla == curses.KEY_DOWN:
            pos = min(pos+1, len(lista)-1)

        elif tecla == curses.KEY_UP:
            pos = max(pos-1, 0)

        elif tecla == ord("q"):
            break

        elif tecla == ord("f"):

            tipos = ["FILE","DIR","LINK","BLOCK","CHAR","FIFO","SOCKET"]

            idx = 0

            while True:

                stdscr.clear()
                stdscr.addstr(0,0,"Escolha filtro (ENTER confirma, ESC cancela)")

                for i,t in enumerate(tipos):

                    if i==idx:
                        stdscr.addstr(i+2,0,t,curses.A_REVERSE)
                    else:
                        stdscr.addstr(i+2,0,t)

                k = stdscr.getch()

                if k == curses.KEY_DOWN:
                    idx = min(idx+1,len(tipos)-1)

                elif k == curses.KEY_UP:
                    idx = max(idx-1,0)

                elif k == 10:
                    filtro = tipos[idx]
                    pos = 0
                    break

                elif k == 27:
                    break

        elif tecla == 10:

            selecionado = lista[pos]

            if selecionado["type"] == "DIR":

                path = Path(selecionado["path"])
                dados = escanear(path)
                pos = 0
                filtro = None


def main():

    caminho = Path("/dev" if os.name != "nt" else "C:\\")

    curses.wrapper(interface, caminho)


if __name__ == "__main__":
    main()
