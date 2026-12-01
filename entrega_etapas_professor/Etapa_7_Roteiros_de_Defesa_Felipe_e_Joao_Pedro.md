# 15 · Roteiro de defesa (Fichas 5 e 6) · 15–20 min

| Tempo | Conteúdo | Quem |
|---|---|---|
| 0–2 | Problema e cliente | Felipe |
| 2–5 | Jornada U1–U7 e rastreabilidade | Felipe |
| 5–8 | BPMN, requisitos, MoSCoW, modelo de desenvolvimento | João |
| 8–11 | Arquitetura, ER, UML, protótipo | João |
| 11–14 | **Demo do MVP**, repositório, PRs, CI, testes | Ambos |
| 14–17 | Gestão: EAP, caminho crítico, riscos, burndown/EVA | Felipe |
| 17–20 | Release, handover, lições; perguntas individuais | Ambos |

## Decisões e autores/obras para citar
| Decisão | Referência |
|---|---|
| Processo incremental/ágil | Sommerville, *Engenharia de Software*; Schwaber & Sutherland, *Scrum Guide* |
| Kanban, WIP | Anderson, *Kanban* (2010) |
| Histórias de usuário | Cohn, *User Stories Applied* (2004) |
| MoSCoW | Clegg & Barker, *Case Method Fast-Track* (1994) |
| BPMN | OMG, *BPMN 2.0* (2011) |
| UML | Fowler, *UML Distilled* |
| Arquitetura em camadas | Sommerville; Martin, *Clean Architecture* (2017) |
| TDD / testes | Beck, *TDD by Example* (2002); Myers, *The Art of Software Testing* |
| CI/CD | Humble & Farley, *Continuous Delivery* (2010) |
| ADR | Nygard, *Documenting Architecture Decisions* (2011) |
| Gestão, EAP, riscos, EVA | PMI, *PMBOK Guide* 7ª ed. |
| Engenharia de requisitos | Pressman & Maxim, *Engenharia de Software: Uma Abordagem Profissional* |

## Perguntas prováveis (treinar ambos)
1. Por que intervalo semiaberto? (ADR-004, DEF-02)
2. Qual o caminho crítico e por quê?
3. Por que Flask e SQLite? Quando migraria?
4. Como rastrear o requisito US02 até o teste? (Matriz 08)
5. Que risco se concretizou e como respondeu?
6. O que muda se o sistema for para vários campi?
7. Como outra pessoa assume o projeto? (Handover)
8. Como o CI protege a `main`?
Cada integrante deve saber responder sobre **qualquer** parte, inclusive a do colega.


---

# Roteiro de Defesa (10 Minutos) — Divisão Individual

- **Integrantes:** Felipe Menezes da Costa Marinello (RA 22602246) e João Pedro Abs de Rezende Cruvinel (RA 22601344)
- **Duração total:** 10 minutos (5 minutos por integrante) + arguição individual

## Parte 1 — Felipe Menezes da Costa Marinello (00:00 – 02:30 e 05:00 – 07:30)
1. **Abertura, Problema, Jornada e Requisitos (00:00 – 02:30):** Apresentar o cenário da Coordenação de Ciência da Computação do CEUB, o problema de reservas descentralizadas, a rastreabilidade U1–U7 (`docs/01-jornada.md`, `docs/08-rastreabilidade.md`) e o backlog priorizado com MoSCoW (`docs/04-requisitos.md`), citando Sommerville e Mike Cohn.
2. **Implementação, Versionamento e Qualidade/Testes (05:00 – 07:30):** Demonstrar a reprodutibilidade do ambiente, fluxo de branches/PRs, pipeline CI no GitHub Actions (gate de 85% de cobertura), os 22 testes automatizados com `pytest` (`tests/test_service.py` e `tests/test_api.py`) e os defeitos registrados (`DEF-01` a `DEF-03`), citando Myers e Kent Beck.

## Parte 2 — João Pedro Abs de Rezende Cruvinel (02:30 – 05:00 e 07:30 – 10:00)
1. **Processo BPMN, Arquitetura e Demonstração do MVP (02:30 – 05:00):** Explicar a evolução AS-IS → TO-BE (`docs/03-processo-bpmn.md`), a arquitetura em 3 camadas desacoplada (`routes.py`, `service.py`, `db.py` — `docs/06-arquitetura.md`) e executar ao vivo no sistema (`http://127.0.0.1:5000`) uma reserva válida, um bloqueio de conflito e um cancelamento, citando Sommerville e Robert Martin.
2. **Gestão (A01–A12), Sustentação e Encerramento (07:30 – 10:00):** Apresentar o Plano Simplificado `A01`–`A12` (`docs/11-plano-gerenciamento.md`) com caminho crítico, RACI, riscos, burndown e valor agregado (CPI/SPI), além das ADRs (`docs/12-adrs.md`), handover/aceite (`docs/13-handover-e-aceite.md`) e lições aprendidas (`docs/14-licoes-aprendidas.md`), citando PMI/PMBOK, David Anderson e Michael Nygard.
