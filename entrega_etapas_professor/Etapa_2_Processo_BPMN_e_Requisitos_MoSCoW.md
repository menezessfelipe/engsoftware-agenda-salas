# 03 · Processo de negócio (BPMN) – U2

Critério 2. Modelar em **Bizagi Modeler** (ou bpmn.io) com raias *Solicitante*, *Coordenação* e *Sistema*. Exportar `.bpmn` e `.png` para `docs/diagramas/`. Abaixo, o desenho de referência (Mermaid) a ser reproduzido.

## AS-IS (situação atual)
```mermaid
flowchart LR
  A([Início: precisa de sala]) --> B[Solicitante envia WhatsApp/e-mail]
  B --> C[Secretaria consulta planilha]
  C --> D{Horário livre?}
  D -- Sim --> E[Confirma manualmente]
  D -- Não --> F[Negocia novo horário]
  F --> C
  E --> G[Atualiza planilha]
  G --> H([Fim])
```
**Problemas:** planilha desatualizada, conflitos, sem histórico, gargalo na secretaria.

## TO-BE (com o sistema)
```mermaid
flowchart LR
  A([Início]) --> B[Solicitante escolhe recurso, data e hora]
  B --> C[Sistema valida regras RN01–RN04]
  C --> D{Válido?}
  D -- Não --> B
  D -- Sim --> E{Conflito?}
  E -- Sim --> B
  E -- Não --> F[Sistema confirma e registra]
  F --> G{Cancelar?}
  G -- Sim --> H[Cancela e libera horário]
  G -- Não --> I([Fim: usa o recurso])
  H --> I
```
**Ganhos:** validação automática, zero duplicidade, histórico.


---

# 04 · Requisitos e backlog (MoSCoW) – U3

## Regras de negócio
| ID | Regra |
|---|---|
| RN01 | O fim deve ser posterior ao início |
| RN02 | Não reservar no passado |
| RN03 | Funcionamento seg–sáb, 07:00–22:00, no mesmo dia |
| RN04 | Duração máxima de 4 h |
| RN05 | Um recurso não pode ter duas reservas confirmadas sobrepostas (intervalo [início, fim)) |
| RN06 | Reserva cancelada libera o horário |

## Requisitos não funcionais
RNF01 reservar em < 1 min · RNF02 resposta < 1 s · RNF03 funciona em navegador desktop/mobile · RNF04 cobertura de testes ≥ 85% · RNF05 execução reproduzível em um comando.

## Histórias de usuário e critérios de aceitação
Formato (Cohn): *Como [papel], quero [ação], para [benefício]*.

| ID | História | Critérios de aceitação (Dado/Quando/Então) | MoSCoW |
|---|---|---|---|
| US01 | Como professor, quero reservar uma sala ou equipamento, para garantir o uso. | Dado horário livre, quando envio o formulário, então a reserva é confirmada e listada. | **Must** |
| US02 | Como coordenador, quero que o sistema impeça conflitos, para evitar duplicidade. | Dado recurso reservado 10–12h, quando peço 11–13h, então recebo "Conflito" (HTTP 409). 10–11 e 11–12 são permitidos. | **Must** |
| US03 | Como solicitante, quero cancelar minha reserva, para liberar o recurso. | Dado reserva confirmada, quando cancelo, então o horário fica livre; cancelar duas vezes retorna erro. | **Must** |
| US04 | Como secretaria, quero consultar reservas por dia e tipo, para organizar o atendimento. | Dado filtro por dia/tipo, então apenas reservas correspondentes aparecem. | **Must** |
| US05 | Como coordenador, quero que horário e duração sejam validados, para respeitar as regras da instituição. | RN01–RN04 geram mensagens claras. | **Must** |
| US06 | Como desenvolvedor, quero uma API JSON, para integrar futuramente. | Endpoints retornam 201/409/422/204 conforme o caso. | **Should** |
| US07 | Como coordenador, quero login com perfis, para controlar quem cancela. | Fora do MVP. | **Should** |
| US08 | Como solicitante, quero receber e-mail de confirmação. | Fora do MVP. | **Could** |
| US09 | Como professor, quero reserva recorrente semanal. | Fora do MVP. | **Could** |
| US10 | Integração com o calendário institucional. | Não será feito neste ciclo. | **Won't** |

Priorização: Must = sem eles o sistema não resolve o problema; Should = importante, mas contornável; Could = desejável; Won't = adiado conscientemente (Clegg & Barker, *Case Method Fast-Track*, 1994 – origem do MoSCoW/DSDM).
Backlog operacional: quadro Kanban (GitHub Projects) com colunas *Backlog → Pronto p/ fazer → Em andamento → Em revisão (PR) → Feito*; issues em `scripts/criar_issues.sh`.


---

# 05 · Modelo de desenvolvimento (justificado)

**Escolha: Scrum leve com Kanban (Scrumban), 3 iterações de ~3 semanas, mais a defesa.**

| Alternativa | Por que não / por que sim |
|---|---|
| Cascata | Requisitos ainda eram hipóteses; o cliente precisa ver o MVP cedo. Sommerville (*Engenharia de Software*, cap. de processos) indica modelo incremental quando requisitos evoluem. |
| Scrum completo | Cerimônias demais para 2 pessoas; adotamos o essencial: sprint goal, planning, review e retrospectiva curtos (Schwaber & Sutherland, *Scrum Guide*, 2020). |
| **Kanban** | Visualizar fluxo e limitar trabalho em andamento – WIP máx. 2 por pessoa (Anderson, *Kanban*, 2010). **Adotado.** |

Iterações: (1) Jornada e planejamento · (2) Construção e qualidade · (3) Entrega e sustentação, alinhadas ao método de avaliação.
Práticas: TDD nas regras de negócio (Beck, *Test-Driven Development*, 2002), integração contínua (Humble & Farley, *Continuous Delivery*, 2010), pull request para `main`.
