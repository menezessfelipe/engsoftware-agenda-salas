import os
import tempfile
import unittest
from datetime import datetime

from app import service
from app.db import init_db
from app.service import RegraDeNegocioError

AGORA = datetime(2026, 12, 1, 8, 0)      # terça-feira
DIA = "2026-12-03"                        # quinta-feira


class BaseTest(unittest.TestCase):
    def setUp(self):
        fd, self.db = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        init_db(self.db)

    def tearDown(self):
        os.remove(self.db)

    def reservar(self, ini="10:00", fim="11:00", dia=DIA, rid=1):
        return service.criar_reserva(self.db, rid, "Ana", "ana@ceub.edu.br", "Reunião",
                                     f"{dia}T{ini}", f"{dia}T{fim}", agora=AGORA)


class TestRegras(BaseTest):
    def test_reserva_valida(self):
        self.assertEqual(self.reservar(), 1)

    def test_fim_antes_do_inicio(self):                       # RN01
        with self.assertRaises(RegraDeNegocioError):
            self.reservar("11:00", "10:00")

    def test_passado(self):                                   # RN02
        with self.assertRaises(RegraDeNegocioError):
            self.reservar(dia="2026-11-30")

    def test_domingo(self):                                   # RN03
        with self.assertRaises(RegraDeNegocioError):
            self.reservar(dia="2026-12-06")

    def test_fora_do_horario(self):                           # RN03
        with self.assertRaises(RegraDeNegocioError):
            self.reservar("06:00", "07:30")
        with self.assertRaises(RegraDeNegocioError):
            self.reservar("21:00", "22:30")

    def test_limite_22h_permitido(self):
        self.assertTrue(self.reservar("21:00", "22:00"))

    def test_duracao_maxima(self):                            # RN04
        with self.assertRaises(RegraDeNegocioError):
            self.reservar("08:00", "12:30")

    def test_dias_diferentes(self):
        with self.assertRaises(RegraDeNegocioError):
            service.criar_reserva(self.db, 1, "Ana", "a@b.com", "x", f"{DIA}T20:00", "2026-12-04T08:00", agora=AGORA)

    def test_email_invalido_e_campos_vazios(self):
        with self.assertRaises(RegraDeNegocioError):
            service.criar_reserva(self.db, 1, "Ana", "sem-arroba", "x", f"{DIA}T10:00", f"{DIA}T11:00", agora=AGORA)
        with self.assertRaises(RegraDeNegocioError):
            service.criar_reserva(self.db, 1, " ", "a@b.com", "x", f"{DIA}T10:00", f"{DIA}T11:00", agora=AGORA)

    def test_data_invalida(self):
        with self.assertRaises(RegraDeNegocioError):
            service.criar_reserva(self.db, 1, "Ana", "a@b.com", "x", "ontem", "hoje", agora=AGORA)

    def test_recurso_inexistente(self):
        with self.assertRaises(RegraDeNegocioError):
            self.reservar(rid=999)


class TestConflito(BaseTest):
    def test_sobreposicao_parcial(self):                      # RN05
        self.reservar("10:00", "12:00")
        with self.assertRaises(RegraDeNegocioError):
            self.reservar("11:00", "13:00")

    def test_contida(self):
        self.reservar("10:00", "13:00")
        with self.assertRaises(RegraDeNegocioError):
            self.reservar("11:00", "12:00")

    def test_horarios_consecutivos_sao_permitidos(self):
        self.reservar("10:00", "11:00")
        self.assertTrue(self.reservar("11:00", "12:00"))

    def test_outro_recurso_nao_conflita(self):
        self.reservar("10:00", "11:00", rid=1)
        self.assertTrue(self.reservar("10:00", "11:00", rid=2))

    def test_cancelada_libera_horario(self):                  # RN06
        rid = self.reservar("10:00", "11:00")
        service.cancelar_reserva(self.db, rid)
        self.assertTrue(self.reservar("10:00", "11:00"))


class TestCancelamentoEListagem(BaseTest):
    def test_cancelar_duas_vezes(self):
        rid = self.reservar()
        service.cancelar_reserva(self.db, rid)
        with self.assertRaises(RegraDeNegocioError):
            service.cancelar_reserva(self.db, rid)

    def test_cancelar_inexistente(self):
        with self.assertRaises(RegraDeNegocioError):
            service.cancelar_reserva(self.db, 123)

    def test_listagens_e_filtros(self):
        self.reservar()
        self.assertEqual(len(service.listar_reservas(self.db, dia=DIA)), 1)
        self.assertEqual(len(service.listar_reservas(self.db, dia="2026-12-04")), 0)
        self.assertEqual(len(service.listar_reservas(self.db, recurso_id=1)), 1)
        self.assertEqual(len(service.listar_recursos(self.db, "equipamento")), 2)
