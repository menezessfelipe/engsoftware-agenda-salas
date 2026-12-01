# 08 · Matriz de rastreabilidade (Ficha 3)

| Problema/Objetivo | Processo (BPMN) | Requisito | Projeto | Código | Teste | Issue/PR |
|---|---|---|---|---|---|---|
| Evitar duplicidade | TO-BE: "Conflito?" | US02, RN05 | ER, sequência | `service.existe_conflito` | `TestConflito`, `test_criar_conflitar_cancelar` | US02 |
| Reservar rápido | TO-BE: escolher recurso | US01 | Protótipo | `criar_reserva`, `/reservar` | `test_reserva_valida`, `test_pagina_inicial_e_formulario` | US01 |
| Liberar horário | TO-BE: cancelar | US03, RN06 | Casos de uso | `cancelar_reserva` | `test_cancelada_libera_horario`, `TestCancelamentoEListagem` | US03, DEF-03 |
| Organizar atendimento | — | US04 | Protótipo | `listar_reservas`, `index` | `test_listagens_e_filtros` | US04 |
| Respeitar regras da instituição | TO-BE: "Válido?" | US05, RN01–RN04 | Classe `ReservaService` | `validar_periodo` | `TestRegras` | US05, DEF-01 |
| Integração futura | — | US06 | Arquitetura | `/api/*` | `TestAPI` | US06 |
