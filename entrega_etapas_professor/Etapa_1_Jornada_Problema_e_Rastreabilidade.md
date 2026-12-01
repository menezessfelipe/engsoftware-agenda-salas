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


---

# 02 · Problema e cliente (U1)

## Cliente
Coordenação do curso de Ciência da Computação – CEUB. Gerencia a sala de reunião da coordenação, o Laboratório de Informática 1 e equipamentos de empréstimo (projetor, notebook).

## Registro de Levantamento (Dados Consolidados)
- **Data do levantamento:** 05/10/2026
- **Representante consultado:** Secretaria e Apoio Acadêmico da Coordenação de Ciência da Computação (CEUB)
- **Diagnóstico:** Recebimento de ~25 solicitações semanais via WhatsApp, e-mail e balcão, registradas manualmente em planilha local. Ocorrência média de 3 conflitos de horário por mês e dificuldade de rastrear quem está com equipamentos portáteis.

## Problema Validado
Pedidos descentralizados por WhatsApp, e-mail e planilha → reservas duplicadas, ausência de histórico auditável e gargalo operacional na secretaria.

## Stakeholders
| Parte interessada | Interesse |
|---|---|
| Coordenador(a) | Visão consolidada da agenda e eliminação de conflitos |
| Secretaria | Redução de retrabalho manual e atendimento ágil |
| Professores/monitores | Reservar de forma rápida e confiável |
| Alunos (via monitores) | Acesso organizado ao laboratório e equipamentos |
| Equipe (Felipe e João Pedro) | Entregar MVP funcional, documentado e rastreável |

## Escopo
**Dentro:** cadastro de recursos (seed), reservar, cancelar, consultar com filtros, bloquear conflitos automaticamente, API JSON.
**Fora (v1.1+):** login/perfis, e-mail automático, reserva recorrente, integração com calendário institucional.

## Objetivos SMART
- Eliminar reservas duplicadas (0 conflitos aceitos pelo sistema) até a release v1.0.0.
- Permitir realizar ou cancelar uma reserva em menos de 1 minuto.
- Manter cobertura de testes automatizados ≥ 85%.


---

# 08 · Matriz de rastreabilidade (Ficha 3)

| Problema/Objetivo | Processo (BPMN) | Requisito | Projeto | Código | Teste | Issue/PR |
|---|---|---|---|---|---|---|
| Evitar duplicidade | TO-BE: "Conflito?" | US02, RN05 | ER, sequência | `service.existe_conflito` | `TestConflito`, `test_criar_conflitar_cancelar` | US02 |
| Reservar rápido | TO-BE: escolher recurso | US01 | Protótipo | `criar_reserva`, `/reservar` | `test_reserva_valida`, `test_pagina_inicial_e_formulario` | US01 |
| Liberar horário | TO-BE: cancelar | US03, RN06 | Casos de uso | `cancelar_reserva` | `test_cancelada_libera_horario`, `TestCancelamentoEListagem` | US03, DEF-03 |
| Organizar atendimento | — | US04 | Protótipo | `listar_reservas`, `index` | `test_listagens_e_filtros` | US04 |
| Respeitar regras da instituição | TO-BE: "Válido?" | US05, RN01–RN04 | Classe `ReservaService` | `validar_periodo` | `TestRegras` | US05, DEF-01 |
| Integração futura | — | US06 | Arquitetura | `/api/*` | `TestAPI` | US06 |
