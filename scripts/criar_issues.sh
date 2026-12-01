#!/usr/bin/env bash
# Cria issues no GitHub a partir do backlog (requer GitHub CLI: https://cli.github.com, `gh auth login`).
set -e
gh label create "must" --color B60205 -f; gh label create "should" --color FBCA04 -f
gh label create "could" --color 0E8A16 -f; gh label create "defeito" --color D93F0B -f
gh issue create -t "US01 Reservar sala/equipamento" -l must -b "Ver docs/04-requisitos.md. Aceite: reserva confirmada sem conflito."
gh issue create -t "US02 Impedir conflito de horário" -l must -b "RN05. Aceite: sobreposição retorna erro 409."
gh issue create -t "US03 Cancelar reserva" -l must -b "RN06."
gh issue create -t "US04 Consultar agenda por dia e tipo" -l must -b "Filtros na tela inicial."
gh issue create -t "US05 Validar horário de funcionamento e duração" -l must -b "RN03 e RN04."
gh issue create -t "US06 API JSON" -l should -b "Endpoints /api/*."
gh issue create -t "US07 Autenticação de coordenador" -l should -b "Fora do MVP (v1.1)."
gh issue create -t "US08 Aviso por e-mail" -l could -b "Fora do MVP (v1.1)."
gh issue create -t "US09 Reserva recorrente semanal" -l could -b "Fora do MVP (v1.1)."
gh issue create -t "DEF-01 Fim às 22:00 rejeitado indevidamente" -l defeito -b "Corrigido: comparação (hora, minuto) > (22, 0). Teste test_limite_22h_permitido."
gh issue create -t "DEF-02 Reservas consecutivas (10-11 e 11-12) bloqueadas" -l defeito -b "Corrigido: intervalo semiaberto [início, fim). Teste test_horarios_consecutivos_sao_permitidos."
gh issue create -t "DEF-03 Reserva cancelada continuava bloqueando horário" -l defeito -b "Corrigido: conflito só considera status confirmada. Teste test_cancelada_libera_horario."
