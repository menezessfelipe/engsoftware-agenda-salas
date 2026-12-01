import os
import tempfile
import unittest
from datetime import datetime, timedelta

from app import create_app


def proxima_quinta():
    d = datetime.now() + timedelta(days=7)
    while d.weekday() != 3:
        d += timedelta(days=1)
    return d.strftime("%Y-%m-%d")


class TestAPI(unittest.TestCase):
    def setUp(self):
        fd, self.db = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        self.client = create_app(self.db).test_client()
        self.dia = proxima_quinta()

    def tearDown(self):
        os.remove(self.db)

    def payload(self, ini="10:00", fim="11:00"):
        return {"recurso_id": 1, "solicitante": "Ana", "email": "ana@ceub.edu.br",
                "finalidade": "Reunião", "inicio": f"{self.dia}T{ini}", "fim": f"{self.dia}T{fim}"}

    def test_listar_recursos(self):
        r = self.client.get("/api/recursos")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(len(r.get_json()), 4)

    def test_criar_conflitar_cancelar(self):
        r = self.client.post("/api/reservas", json=self.payload())
        self.assertEqual(r.status_code, 201)
        rid = r.get_json()["id"]
        self.assertEqual(self.client.post("/api/reservas", json=self.payload()).status_code, 409)
        self.assertEqual(self.client.post("/api/reservas", json=self.payload("12:00", "11:00")).status_code, 422)
        self.assertEqual(len(self.client.get("/api/reservas").get_json()), 1)
        self.assertEqual(self.client.delete(f"/api/reservas/{rid}").status_code, 204)
        self.assertEqual(self.client.delete(f"/api/reservas/{rid}").status_code, 404)

    def test_pagina_inicial_e_formulario(self):
        self.assertIn(b"Agenda de Salas", self.client.get("/").data)
        form = {k: v for k, v in self.payload().items()}
        r = self.client.post("/reservar", data=form, follow_redirects=True)
        self.assertIn("Reserva confirmada".encode(), r.data)
        r = self.client.post("/reservar", data=form, follow_redirects=True)
        self.assertIn(b"Conflito", r.data)
        r = self.client.post("/cancelar/1", follow_redirects=True)
        self.assertIn(b"Reserva cancelada", r.data)
        r = self.client.post("/cancelar/1", follow_redirects=True)
        self.assertIn(b"j\xc3\xa1 cancelada", r.data)
