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
