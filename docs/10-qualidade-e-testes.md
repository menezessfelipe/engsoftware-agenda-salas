# 10 · Qualidade e testes

- **Suíte:** 22 testes automatizados (`tests/test_service.py` – regras; `tests/test_api.py` – HTTP/API), executados com `pytest`.
- **Pipeline:** `.github/workflows/ci.yml` roda em cada push/PR, com cobertura mínima de 85% (`--cov-fail-under=85`).
- **Cobertura:** medir com `pytest --cov=app --cov-report=term-missing` e registrar o valor na release.
- **Técnicas:** TDD nas regras; valores-limite (22:00, horários consecutivos); partições (conflito parcial/contido/outro recurso).
- **Defeitos:** registrados como issues com label `defeito`.

| ID | Defeito | Causa | Correção | Teste de regressão |
|---|---|---|---|---|
| DEF-01 | Fim às 22:00 rejeitado | comparação só de hora | comparar (hora, minuto) | `test_limite_22h_permitido` |
| DEF-02 | Reservas consecutivas bloqueadas | intervalo fechado | intervalo semiaberto | `test_horarios_consecutivos_sao_permitidos` |
| DEF-03 | Cancelada continuava bloqueando | conflito ignorava status | filtrar `status='confirmada'` | `test_cancelada_libera_horario` |

> Estes são os defeitos do desenvolvimento; confirme-os no seu histórico real e registre-os como issues (`scripts/criar_issues.sh`). Se não ocorreram assim, substitua pelos reais: a honestidade do registro é avaliada na defesa.
Referência: Sommerville (verificação e validação) e Myers, *The Art of Software Testing*.
