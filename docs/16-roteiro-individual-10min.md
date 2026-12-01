# Roteiro de Defesa (10 Minutos) — Divisão Individual

- **Integrantes:** Felipe Menezes da Costa Marinello (RA 22602246) e João Pedro Abs de Rezende Cruvinel (RA 22601344)
- **Duração total:** 10 minutos (5 minutos por integrante) + arguição individual

## Parte 1 — Felipe Menezes da Costa Marinello (00:00 – 02:30 e 05:00 – 07:30)
1. **Abertura, Problema, Jornada e Requisitos (00:00 – 02:30):** Apresentar o cenário da Coordenação de Ciência da Computação do CEUB, o problema de reservas descentralizadas, a rastreabilidade U1–U7 (`docs/01-jornada.md`, `docs/08-rastreabilidade.md`) e o backlog priorizado com MoSCoW (`docs/04-requisitos.md`), citando Sommerville e Mike Cohn.
2. **Implementação, Versionamento e Qualidade/Testes (05:00 – 07:30):** Demonstrar a reprodutibilidade do ambiente, fluxo de branches/PRs, pipeline CI no GitHub Actions (gate de 85% de cobertura), os 22 testes automatizados com `pytest` (`tests/test_service.py` e `tests/test_api.py`) e os defeitos registrados (`DEF-01` a `DEF-03`), citando Myers e Kent Beck.

## Parte 2 — João Pedro Abs de Rezende Cruvinel (02:30 – 05:00 e 07:30 – 10:00)
1. **Processo BPMN, Arquitetura e Demonstração do MVP (02:30 – 05:00):** Explicar a evolução AS-IS → TO-BE (`docs/03-processo-bpmn.md`), a arquitetura em 3 camadas desacoplada (`routes.py`, `service.py`, `db.py` — `docs/06-arquitetura.md`) e executar ao vivo no sistema (`http://127.0.0.1:5000`) uma reserva válida, um bloqueio de conflito e um cancelamento, citando Sommerville e Robert Martin.
2. **Gestão (A01–A12), Sustentação e Encerramento (07:30 – 10:00):** Apresentar o Plano Simplificado `A01`–`A12` (`docs/11-plano-gerenciamento.md`) com caminho crítico, RACI, riscos, burndown e valor agregado (CPI/SPI), além das ADRs (`docs/12-adrs.md`), handover/aceite (`docs/13-handover-e-aceite.md`) e lições aprendidas (`docs/14-licoes-aprendidas.md`), citando PMI/PMBOK, David Anderson e Michael Nygard.
