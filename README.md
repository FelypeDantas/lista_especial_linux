<h1 align="center">🛰️ filesystem-radar </h1>

<p align="center">
  Um explorador interativo de filesystem feito em Python <br/>
  Navegue, analise e detecte tipos especiais de arquivos diretamente no terminal.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-concluído-green"/>
  <img src="https://img.shields.io/badge/license-MIT-blue"/>
  <img src="https://img.shields.io/badge/python-3.x-yellow"/>
  <img src="https://img.shields.io/badge/interface-TUI-purple"/>
  <img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg"/>
</p>

---

## 🧠 Sobre o Projeto

- Projeto de uma ferramenta de exploração de filesystem inspirada em utilitários como `ls`, `htop` e `tree`.
- Permite navegar por diretórios diretamente dentro do terminal.
- Identifica diferentes tipos de arquivos do sistema automaticamente.
- Mostra permissões, tamanho e tipo de cada item.
- Possui estatísticas em tempo real dos tipos de arquivos encontrados.
- Inclui sistema de filtro por tipo de arquivo.

Tipos detectados pelo scanner:

- 📁 Diretórios
- 📄 Arquivos comuns
- 🔗 Links simbólicos
- 🔌 Dispositivos de caractere
- 💽 Dispositivos de bloco
- 📡 Sockets
- 📬 Pipes (FIFO)

Esse projeto é interessante para estudar:

- manipulação de arquivos e diretórios
- metadados de filesystem
- programação de interfaces em terminal (TUI)
- bibliotecas padrão do Python
- ferramentas CLI

---

## 🚀 Tecnologias Utilizadas

Este projeto foi desenvolvido com as seguintes tecnologias:

- ✅ Python 3
- ✅ pathlib
- ✅ curses (interface no terminal)
- ✅ stat (metadados do filesystem)
- ✅ collections
- ✅ operações de sistema (`os`)

---

## 📦 Como usar

Execute o scanner:

```
python scanner_tui.py
```
Clone o repositório:

``` bash
git clone https://github.com/SEU_USUARIO/filesystem-radar.git
cd filesystem-radar
```

<h2> 🎮 Controles da Interface </h2>

| Tecla | Função                      |
|------|------------------------------|
| ↑ ↓  | Navegar pela lista           |
| ENTER| Abrir diretório              |
| f    | Filtrar por tipo de arquivo  |
| q    | Sair                         |
