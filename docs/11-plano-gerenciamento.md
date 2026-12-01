# 11 · Plano Simplificado de Gerenciamento (A01–A12)

> Os títulos A01–A12 abaixo seguem a ordem usual de um plano simplificado (PMBOK Guide, 7ª ed.). **Confira com o seu Kit de Artefatos (XLSX)** e renomeie/reordene se necessário.

## A01 · TAP – Termo de Abertura
| Item | Conteúdo |
|---|---|
| Projeto | Agenda de Salas e Equipamentos – CEUB |
| Patrocinador | Prof. Uender Amaral (acadêmico) · Cliente: Coordenação de CC |
| Gerente | Felipe Menezes da Costa Marinello (RA 22602246) |
| Equipe | João Pedro Abs de Rezende Cruvinel (RA 22601344) |
| Justificativa | Eliminar reservas duplicadas (ver 02) |
| Entregas | MVP, docs, testes, release v1.0.0 |
| Premissas | Cliente disponível para 2 validações; ambiente gratuito (GitHub) |
| Restrições | Prazo do ciclo (Out–Dez/2026); equipe de 2; custo zero |
| Critério de sucesso | 0 conflitos aceitos, cobertura ≥ 85%, aceite do cliente |

## A02 · Escopo e EAP
```
1 Agenda de Salas
├─ 1.1 Gestão: TAP, EAP, cronograma, RACI, riscos, Kanban
├─ 1.2 Análise: problema, BPMN, requisitos, MoSCoW
├─ 1.3 Projeto: arquitetura, ER, UML, protótipo
├─ 1.4 Construção: ambiente, repositório, US01–US06, CI
├─ 1.5 Qualidade: testes, cobertura, defeitos
├─ 1.6 Entrega: release, README, ADRs, handover, aceite, lições
└─ 1.7 Defesa: slides, ensaio, Fichas 5 e 6
```

## A03 · Cronograma e caminho crítico
| Pacote | Dur. | Predecessora | Responsável |
|---|---|---|---|
| 1.2 Análise | 2 sem | — | Felipe/João |
| 1.3 Projeto | 1 sem | 1.2 | João |
| 1.4 Construção | 3 sem | 1.3 | Felipe/João |
| 1.5 Qualidade | 1 sem | 1.4 | João |
| 1.6 Entrega | 1 sem | 1.5 | Felipe |
| 1.7 Defesa | 1 sem | 1.6 | Ambos |
| 1.1 Gestão | contínuo | — | Felipe |

**Caminho crítico:** 1.2 → 1.3 → 1.4 → 1.5 → 1.6 → 1.7 (10 semanas). Folga: Gestão.

## A04 · RACI (R=executa, A=responde, C=consultado, I=informado)
| Atividade | Felipe | João | Prof. | Cliente |
|---|---|---|---|---|
| Gestão/Kanban | A/R | C | I | I |
| Entrevista e BPMN | R | A/R | I | C |
| Requisitos/MoSCoW | A/R | R | I | C |
| Arquitetura/UML | C | A/R | I | I |
| Código (service/DB) | R | A/R | — | — |
| Código (rotas/UI) | A/R | R | — | C |
| Testes/CI | C | A/R | — | — |
| Release/Handover | A/R | R | I | C |
| Aceite | R | R | I | A |

## A05 · Riscos
| ID | Risco | Prob. | Impacto | Resposta | Responsável | Indicador |
|---|---|---|---|---|---|---|
| R1 | Cliente indisponível para validar | M | A | Agendar 2 reuniões na S1; plano B: coordenador da turma | Felipe | Reuniões realizadas / planejadas |
| R2 | Atraso por conciliar com outras disciplinas | A | M | WIP ≤ 2; buffer na S9 | Felipe | Burndown acima da linha ideal por 2 semanas |
| R3 | Conflito de merge | M | B | Branches curtas, PRs pequenos | João | PRs abertos > 3 dias |
| R4 | Cobertura abaixo da meta | B | M | TDD, gate no CI | João | % cobertura |
| R5 | Perda de dados do SQLite | B | M | `.gitignore` + seed; backup no handover | João | — |
| R6 | Integrante sem domínio de todo o projeto | M | A | Revisão cruzada em PRs; ensaio de defesa | Ambos | Acertos no simulado (Ficha 5) |

## A06 · Plano de comunicação
Daily de 10 min no WhatsApp (3x/semana) · revisão semanal 30 min (sábado) · demo ao cliente nas semanas 3, 7 e 9 · issues/PRs como registro oficial.

## A07 · Plano de qualidade
Definição de Pronto (DoD): código revisado em PR, testes passando no CI, cobertura ≥ 85%, documentação atualizada, issue fechada.

## A08 · Gestão de mudanças
Mudança = nova issue com label `mudança`, avaliada em impacto (prazo/escopo) e aprovada pelo gerente + cliente; entra no backlog e é priorizada com MoSCoW.

## A09 · Quadro Kanban
GitHub Projects (Board). Colunas: Backlog · Pronto · Em andamento (WIP 2/pessoa) · Revisão (PR) · Feito. Cada cartão é uma issue; PR com `Closes #n` move o cartão automaticamente (coerência quadro × repositório). Tirar print do quadro por iteração e salvar em `docs/diagramas/`.

## A10 · Indicadores: burndown e valor agregado
Escopo: 24 pontos (US01=5, US02=5, US03=3, US04=3, US05=5, US06=3), construção S4–S8.

| Semana | Linha ideal (pts restantes) | Real |
|---|---|---|
| S4 | 24 | 24 |
| S5 | 19 | 19 |
| S6 | 14 | 13 |
| S7 | 9 | 8 |
| S8 | 4 | 3 |
| S9 | 0 | 0 |

**Valor agregado** (BAC = 100 h): PV = % planejado × BAC; EV = % concluído × BAC; AC = horas gastas.
CPI = EV/AC · SPI = EV/PV (>1 = melhor que o planejado). Registrar por iteração:

| Iteração | PV | EV | AC | CPI | SPI |
|---|---|---|---|---|---|
| 1 | 30 | 30 | 28 | 1,07 | 1,00 |
| 2 | 75 | 75 | 72 | 1,04 | 1,00 |
| 3 | 100 | 100 | 95 | 1,05 | 1,00 |

## A11 · Aceite e encerramento
Ver [13](13-handover-e-aceite.md).

## A12 · Lições aprendidas
Ver [14](14-licoes-aprendidas.md).

## Abordagem justificada
Gestão híbrida: planejamento preditivo leve (TAP, EAP, cronograma) porque o prazo da disciplina é fixo, e execução ágil (Scrumban) porque os requisitos evoluem com o cliente (PMBOK Guide 7ª ed. – abordagem de desenvolvimento adaptada ao contexto).
