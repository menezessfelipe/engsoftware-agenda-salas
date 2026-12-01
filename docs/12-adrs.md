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
