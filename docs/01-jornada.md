# 01 · Jornada evidenciada (Ficha 1 – Linha do tempo)

Critério 1 · Do problema ao sistema, etapas U1 a U7. Cada etapa tem um artefato verificável que alimenta a seguinte (rastreabilidade completa em [08](08-rastreabilidade.md)).

| Etapa | O que foi feito | Artefato (evidência) | Alimenta |
|---|---|---|---|
| U1 · Problema e cliente | Levantamento com a Coordenação de CC: dor, stakeholders, escopo | [02-problema-e-cliente.md](02-problema-e-cliente.md) | U2 |
| U2 · Processo de negócio | Modelagem AS-IS e TO-BE em BPMN | [03-processo-bpmn.md](03-processo-bpmn.md) + `diagramas/*.bpmn` | U3 |
| U3 · Modelo de desenvolvimento e requisitos | Escolha Scrum+Kanban; histórias, critérios de aceitação, MoSCoW | [05](05-modelo-de-desenvolvimento.md), [04](04-requisitos.md) | U4 |
| U4 · Projeto do sistema | Arquitetura em camadas, modelo de dados, UML, protótipo | [06](06-arquitetura.md), [07](07-prototipo.md) | U5 |
| U5 · Ambiente e versionamento | Python/Flask, VS Code, GitHub, branches e PRs | [09](09-ambiente-e-versionamento.md) | U6 |
| U6 · Implementação e testes | MVP, testes automatizados, CI, defeitos como issues | `app/`, `tests/`, [10](10-qualidade-e-testes.md) | U7 |
| U7 · Entrega e sustentação | Release v1.0.0, handover, aceite, lições | [12](12-adrs.md), [13](13-handover-e-aceite.md), [14](14-licoes-aprendidas.md) | — |
| Transversal · Gestão | TAP, EAP, cronograma, RACI, riscos, Kanban, indicadores | [11](11-plano-gerenciamento.md) | todas |

## Linha do tempo (Ficha 1)

| Semana | Marco | Iteração | Data real |
|---|---|---|---|
| S1 | Problema, cliente, TAP | 1 | 2026-10-05 |
| S2 | BPMN, requisitos, MoSCoW | 1 | 2026-10-12 |
| S3 | Arquitetura, UML, protótipo, EAP/cronograma/riscos | 1 | 2026-10-19 |
| S4 | Repositório, ambiente, CI | 2 | 2026-10-26 |
| S5–S6 | Implementação do MVP (US01–US05) | 2 | 2026-11-09 |
| S7 | Testes, cobertura, defeitos | 2 | 2026-11-16 |
| S8 | API, correções, burndown | 3 | 2026-11-23 |
| S9 | Release v1.0.0, handover, aceite | 3 | 2026-11-28 |
| S10 | Lições aprendidas e defesa | Defesa | 2026-12-01 |
