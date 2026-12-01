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
