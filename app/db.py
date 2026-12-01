"""Camada de persistência (SQLite). Ver docs/06-arquitetura.md e ADR-002."""
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS recurso (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL UNIQUE,
    tipo TEXT NOT NULL CHECK (tipo IN ('sala','laboratorio','equipamento')),
    capacidade INTEGER NOT NULL DEFAULT 1 CHECK (capacidade > 0),
    local TEXT NOT NULL DEFAULT '',
    ativo INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE IF NOT EXISTS reserva (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    recurso_id INTEGER NOT NULL REFERENCES recurso(id),
    solicitante TEXT NOT NULL,
    email TEXT NOT NULL,
    finalidade TEXT NOT NULL,
    inicio TEXT NOT NULL,
    fim TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'confirmada' CHECK (status IN ('confirmada','cancelada'))
);
CREATE INDEX IF NOT EXISTS idx_reserva_recurso ON reserva(recurso_id, inicio, fim);
"""

SEED = [
    ("Sala de Reunião da Coordenação", "sala", 10, "Bloco 1 – Coordenação CC"),
    ("Laboratório de Informática 1", "laboratorio", 30, "Bloco 4 – Térreo"),
    ("Projetor Portátil 01", "equipamento", 1, "Almoxarifado da Coordenação"),
    ("Notebook Empréstimo 01", "equipamento", 1, "Almoxarifado da Coordenação"),
]


def connect(db_path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(db_path: str) -> None:
    conn = connect(db_path)
    conn.executescript(SCHEMA)
    if conn.execute("SELECT COUNT(*) FROM recurso").fetchone()[0] == 0:
        conn.executemany(
            "INSERT INTO recurso (nome, tipo, capacidade, local) VALUES (?,?,?,?)", SEED
        )
    conn.commit()
    conn.close()
