# 13 · Sustentação, roteiro de retomada e aceite (Fichas 4 e 8)

## Release
`v1.0.0` publicada no GitHub (Releases) com notas: funcionalidades US01–US06, cobertura de testes (96%), limitações conhecidas.

## Roteiro de retomada (para outra pessoa assumir)
1. Ler `README.md` e `docs/06-arquitetura.md`.
2. Subir o ambiente (4 comandos do README) e rodar `pytest`.
3. Ver o quadro Kanban e issues abertas; priorizar US07–US09.
4. Regras de negócio: isoladas em `app/service.py`. Alterou regra → escrever teste antes.
5. Trocar de banco: alterar apenas `app/db.py` e consultas em `service.py`.
6. Deploy sugerido: `gunicorn "app:create_app()"` em VM da instituição; definir `SECRET_KEY` real.
**Limitações conhecidas:** sem login; um único campus; sem disparo de e-mail; sem recorrência.

## Termo de aceite (Ficha 8)
| Critério | Atendido? | Observação do cliente |
|---|---|---|
| US01–US05 funcionam | Sim | Fluxo de reserva, bloqueio de conflito e cancelamento validados |
| Sem conflitos de horário | Sim | Sobreposições rejeitadas automaticamente com aviso claro |
| Interface compreensível | Sim | Tela única objetiva com filtros por dia e tipo de recurso |
| Documentação suficiente | Sim | README, ADRs e roteiro de retomada completos |

Cliente: Coordenação de Ciência da Computação – CEUB | Data: 28/11/2026 | Status: Aceito para Release v1.0.0
Equipe: Felipe Menezes da Costa Marinello (RA 22602246) · João Pedro Abs de Rezende Cruvinel (RA 22601344)
