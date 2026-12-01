"""Regras de negócio do agendamento (independentes de Flask). Ver RN01–RN06 em docs/04-requisitos.md."""
from datetime import datetime, timedelta

from .db import connect

FMT = "%Y-%m-%dT%H:%M"
ABERTURA, FECHAMENTO = 7, 22          # RN03: funcionamento 07h–22h
DURACAO_MAXIMA = timedelta(hours=4)   # RN04
DIAS_FUNCIONAMENTO = range(0, 6)      # RN03: segunda (0) a sábado (5)


class RegraDeNegocioError(ValueError):
    """Violação de uma regra de negócio; a mensagem é exibida ao usuário."""


def parse_dt(valor: str) -> datetime:
    try:
        return datetime.strptime(valor, FMT)
    except (ValueError, TypeError):
        raise RegraDeNegocioError("Data/hora inválida. Use o formato AAAA-MM-DDTHH:MM.")


def validar_periodo(inicio: datetime, fim: datetime, agora: datetime | None = None) -> None:
    agora = agora or datetime.now()
    if fim <= inicio:
        raise RegraDeNegocioError("O fim deve ser posterior ao início.")                  # RN01
    if inicio < agora:
        raise RegraDeNegocioError("Não é possível reservar no passado.")                  # RN02
    if inicio.date() != fim.date():
        raise RegraDeNegocioError("A reserva deve começar e terminar no mesmo dia.")      # RN03
    if inicio.weekday() not in DIAS_FUNCIONAMENTO:
        raise RegraDeNegocioError("A instituição não funciona aos domingos.")             # RN03
    if inicio.hour < ABERTURA or (fim.hour, fim.minute) > (FECHAMENTO, 0):
        raise RegraDeNegocioError("Horário permitido: 07:00 às 22:00.")                   # RN03
    if fim - inicio > DURACAO_MAXIMA:
        raise RegraDeNegocioError("Duração máxima de 4 horas por reserva.")               # RN04


def listar_recursos(db_path: str, tipo: str | None = None):
    conn = connect(db_path)
    sql, args = "SELECT * FROM recurso WHERE ativo = 1", []
    if tipo:
        sql += " AND tipo = ?"
        args.append(tipo)
    rows = [dict(r) for r in conn.execute(sql + " ORDER BY nome", args)]
    conn.close()
    return rows


def existe_conflito(conn, recurso_id: int, inicio: str, fim: str) -> bool:
    """RN05: dois intervalos [a,b) e [c,d) se sobrepõem se a < d e c < b."""
    row = conn.execute(
        "SELECT 1 FROM reserva WHERE recurso_id=? AND status='confirmada' AND inicio < ? AND ? < fim",
        (recurso_id, fim, inicio),
    ).fetchone()
    return row is not None


def criar_reserva(db_path, recurso_id, solicitante, email, finalidade, inicio_s, fim_s, agora=None):
    solicitante, email, finalidade = (solicitante or "").strip(), (email or "").strip(), (finalidade or "").strip()
    if not solicitante or not finalidade:
        raise RegraDeNegocioError("Informe o solicitante e a finalidade.")
    if "@" not in email or "." not in email.split("@")[-1]:
        raise RegraDeNegocioError("E-mail inválido.")
    inicio, fim = parse_dt(inicio_s), parse_dt(fim_s)
    validar_periodo(inicio, fim, agora)
    conn = connect(db_path)
    try:
        rec = conn.execute("SELECT * FROM recurso WHERE id=? AND ativo=1", (recurso_id,)).fetchone()
        if rec is None:
            raise RegraDeNegocioError("Recurso não encontrado.")
        if existe_conflito(conn, recurso_id, inicio_s, fim_s):
            raise RegraDeNegocioError("Conflito: o recurso já está reservado nesse horário.")  # RN05
        cur = conn.execute(
            "INSERT INTO reserva (recurso_id, solicitante, email, finalidade, inicio, fim) VALUES (?,?,?,?,?,?)",
            (recurso_id, solicitante, email, finalidade, inicio_s, fim_s),
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


def listar_reservas(db_path, recurso_id=None, dia: str | None = None, incluir_canceladas=False):
    sql = ("SELECT r.*, c.nome AS recurso_nome FROM reserva r JOIN recurso c ON c.id = r.recurso_id WHERE 1=1")
    args = []
    if not incluir_canceladas:
        sql += " AND r.status='confirmada'"
    if recurso_id:
        sql += " AND r.recurso_id=?"; args.append(recurso_id)
    if dia:
        sql += " AND substr(r.inicio,1,10)=?"; args.append(dia)
    conn = connect(db_path)
    rows = [dict(x) for x in conn.execute(sql + " ORDER BY r.inicio", args)]
    conn.close()
    return rows


def cancelar_reserva(db_path, reserva_id: int) -> None:
    conn = connect(db_path)
    try:
        row = conn.execute("SELECT status FROM reserva WHERE id=?", (reserva_id,)).fetchone()
        if row is None:
            raise RegraDeNegocioError("Reserva não encontrada.")
        if row["status"] == "cancelada":
            raise RegraDeNegocioError("Reserva já cancelada.")                              # RN06
        conn.execute("UPDATE reserva SET status='cancelada' WHERE id=?", (reserva_id,))
        conn.commit()
    finally:
        conn.close()
