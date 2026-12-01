"""Camada de apresentação: páginas HTML e API JSON."""
from flask import Blueprint, current_app, flash, jsonify, redirect, render_template, request, url_for

from . import service
from .service import RegraDeNegocioError

bp = Blueprint("agenda", __name__)


def _db():
    return current_app.config["DB_PATH"]


@bp.get("/")
def index():
    dia = request.args.get("dia") or None
    tipo = request.args.get("tipo") or None
    return render_template(
        "index.html",
        recursos=service.listar_recursos(_db(), tipo),
        reservas=service.listar_reservas(_db(), dia=dia),
        dia=dia or "", tipo=tipo or "",
    )


@bp.post("/reservar")
def reservar():
    f = request.form
    try:
        service.criar_reserva(_db(), int(f.get("recurso_id", 0) or 0), f.get("solicitante"),
                              f.get("email"), f.get("finalidade"), f.get("inicio"), f.get("fim"))
        flash("Reserva confirmada!", "ok")
    except RegraDeNegocioError as e:
        flash(str(e), "erro")
    return redirect(url_for("agenda.index"))


@bp.post("/cancelar/<int:reserva_id>")
def cancelar(reserva_id):
    try:
        service.cancelar_reserva(_db(), reserva_id)
        flash("Reserva cancelada.", "ok")
    except RegraDeNegocioError as e:
        flash(str(e), "erro")
    return redirect(url_for("agenda.index"))


# ---- API JSON -------------------------------------------------------------
@bp.get("/api/recursos")
def api_recursos():
    return jsonify(service.listar_recursos(_db(), request.args.get("tipo")))


@bp.get("/api/reservas")
def api_reservas():
    rid = request.args.get("recurso_id", type=int)
    return jsonify(service.listar_reservas(_db(), rid, request.args.get("dia")))


@bp.post("/api/reservas")
def api_criar():
    d = request.get_json(silent=True) or {}
    try:
        novo = service.criar_reserva(_db(), d.get("recurso_id"), d.get("solicitante"), d.get("email"),
                                     d.get("finalidade"), d.get("inicio"), d.get("fim"))
    except RegraDeNegocioError as e:
        status = 409 if str(e).startswith("Conflito") else 422
        return jsonify({"erro": str(e)}), status
    return jsonify({"id": novo}), 201


@bp.delete("/api/reservas/<int:reserva_id>")
def api_cancelar(reserva_id):
    try:
        service.cancelar_reserva(_db(), reserva_id)
    except RegraDeNegocioError as e:
        return jsonify({"erro": str(e)}), 404
    return "", 204
