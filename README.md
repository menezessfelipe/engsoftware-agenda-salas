# Agenda de Salas e Equipamentos – Coordenação de Ciência da Computação (CEUB)

Projeto Integrador – Ciclo 2 (Out–Dez/2026) · Engenharia de Software · Prof. Uender Amaral · Turma B · **Opção B – Projeto pessoal**

| Integrante | RA |
|---|---|
| Felipe Menezes da Costa Marinello | 22602246 |
| João Pedro Abs de Rezende Cruvinel | 22601344 |

**Cliente:** Coordenação do curso de Ciência da Computação do CEUB (sala de reunião, Laboratório de Informática e equipamentos de empréstimo).

## Problema
Hoje os pedidos de sala e equipamentos chegam por WhatsApp, e-mail e planilha, causando reservas duplicadas, falta de histórico e retrabalho. O sistema centraliza o agendamento e **impede conflitos de horário automaticamente**. Detalhes em [`docs/02-problema-e-cliente.md`](docs/02-problema-e-cliente.md).

## Como executar (reprodutível)
```bash
git clone https://github.com/<usuario>/agenda-salas-ceub.git
cd agenda-salas-ceub
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
python run.py                    # abre em http://127.0.0.1:5000
pytest --cov=app                 # roda os testes e mede cobertura
```
Requisitos: Python 3.12+. O banco SQLite (`agenda.db`) é criado e populado automaticamente.

## API
| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/recursos?tipo=sala` | Lista recursos |
| GET | `/api/reservas?recurso_id=1&dia=2026-12-10` | Lista reservas confirmadas |
| POST | `/api/reservas` | Cria reserva (201, 409 conflito, 422 regra violada) |
| DELETE | `/api/reservas/<id>` | Cancela reserva |

## Documentação (pasta `docs/`)
| Critério | Documento |
|---|---|
| 1 Jornada | [01-jornada](docs/01-jornada.md) · [08-rastreabilidade](docs/08-rastreabilidade.md) |
| 2 Processo e requisitos | [03-processo-bpmn](docs/03-processo-bpmn.md) · [04-requisitos](docs/04-requisitos.md) · [05-modelo-de-desenvolvimento](docs/05-modelo-de-desenvolvimento.md) |
| 3 Projeto do sistema | [06-arquitetura](docs/06-arquitetura.md) · [07-prototipo](docs/07-prototipo.md) |
| 4 Ambiente/versionamento | [09-ambiente-e-versionamento](docs/09-ambiente-e-versionamento.md) |
| 5 Qualidade | [10-qualidade-e-testes](docs/10-qualidade-e-testes.md) |
| 6 Gestão | [11-plano-gerenciamento](docs/11-plano-gerenciamento.md) |
| 7 Sustentação | [12-adrs](docs/12-adrs.md) · [13-handover](docs/13-handover-e-aceite.md) · [14-licoes-aprendidas](docs/14-licoes-aprendidas.md) |
| 8 Defesa | [15-roteiro-de-defesa](docs/15-roteiro-de-defesa.md) |

## Estrutura
```
app/ (db, service, routes, templates)   tests/   docs/   .github/workflows/ci.yml   scripts/
```
Licença MIT.
