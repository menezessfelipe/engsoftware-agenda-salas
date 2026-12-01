# 09 · Ambiente, implementação e versionamento (U5)

## Ambiente
Python 3.12 · Flask 3 · SQLite · VS Code · pytest · GitHub Actions. Reprodução em 4 comandos (ver README). Dependências fixadas em `requirements*.txt`.

## Fluxo de Git (GitHub Flow simplificado)
- `main`: sempre estável, protegida (exige PR + CI verde).
- Branches: `feature/us01-reservar`, `feature/us02-conflito`, `fix/def-01-limite-22h`, `docs/bpmn`.
- Commits no padrão *Conventional Commits*: `feat:`, `fix:`, `test:`, `docs:`, `ci:`.
- Todo PR referencia a issue (`Closes #n`), passa no CI e é revisado pelo outro integrante.
- Releases por tag semântica: `v1.0.0`.

## Divisão de trabalho
Ver RACI em [11](11-plano-gerenciamento.md). Os dois integrantes devem ter commits e PRs próprios.
