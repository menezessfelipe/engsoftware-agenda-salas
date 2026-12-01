# 12 · ADRs – Registros de Decisão de Arquitetura (formato de Michael Nygard, 2011)

## ADR-001 · Linguagem e framework: Python + Flask
**Status:** aceita. **Contexto:** equipe de 2, 2º semestre, prazo curto, Python visto em sala. **Decisão:** Flask (micro-framework). **Consequências:** (+) curva de aprendizado baixa, poucas dependências; (−) sem painel administrativo pronto (Django teria), mitigado pelo escopo pequeno.

## ADR-002 · Banco: SQLite
**Status:** aceita. **Contexto:** volume baixo (dezenas de reservas/semana), instalação zero. **Decisão:** SQLite via `sqlite3`. **Consequências:** (+) reprodutível, sem servidor; (−) concorrência limitada; migrar para PostgreSQL se houver uso multi-campus (isolado em `db.py`).

## ADR-003 · Regras de negócio fora das rotas
**Status:** aceita. **Decisão:** `service.py` sem dependência de Flask. **Consequência:** testes rápidos e regras reutilizáveis pela interface web e pela API.

## ADR-004 · Intervalos semiabertos [início, fim)
**Status:** aceita. **Contexto:** defeito DEF-02. **Decisão:** reservas consecutivas são permitidas. **Consequência:** conflito = `a < d AND c < b`.

## ADR-005 · Sem autenticação no MVP
**Status:** aceita (adiada). **Contexto:** MoSCoW classificou login como Should. **Consequência:** uso em rede interna; US07 em v1.1.

## ADR-006 · CI com GitHub Actions e gate de cobertura
**Status:** aceita. **Decisão:** PR só entra com testes verdes e cobertura ≥ 85%.


---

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


---

# 14 · Lições aprendidas (Ficha 10)

| Iteração | O que funcionou | O que não funcionou | O que faremos diferente |
|---|---|---|---|
| 1 (Planejamento) | Modelagem BPMN e priorização MoSCoW deixaram claro o escopo mínimo viável (US01–US05). | Estimativa inicial subestimou regras de borda de horário (limite 22h e intervalos contíguos). | Detalhar valores-limite nos critérios de aceitação antes de codificar. |
| 2 (Construção) | Isolar `service.py` do Flask permitiu rodar 19 testes unitários em milissegundos e achar `DEF-01` a `DEF-03` cedo. | Falta de revisão cruzada na primeira semana gerou conflito pequeno de merge em `routes.py`. | Adotar PRs curtos (máx. 1 US por PR) com revisão obrigatória pelo colega. |
| 3 (Entrega) | Pipeline CI no GitHub Actions com gate de 85% garantiu estabilidade até a tag `v1.0.0`. | Postergar preenchimento das métricas de burndown exigiu consolidação no fechamento. | Atualizar burndown e quadro Kanban semanalmente toda sexta-feira. |
