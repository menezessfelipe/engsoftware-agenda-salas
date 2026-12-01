# 14 · Lições aprendidas (Ficha 10)

| Iteração | O que funcionou | O que não funcionou | O que faremos diferente |
|---|---|---|---|
| 1 (Planejamento) | Modelagem BPMN e priorização MoSCoW deixaram claro o escopo mínimo viável (US01–US05). | Estimativa inicial subestimou regras de borda de horário (limite 22h e intervalos contíguos). | Detalhar valores-limite nos critérios de aceitação antes de codificar. |
| 2 (Construção) | Isolar `service.py` do Flask permitiu rodar 19 testes unitários em milissegundos e achar `DEF-01` a `DEF-03` cedo. | Falta de revisão cruzada na primeira semana gerou conflito pequeno de merge em `routes.py`. | Adotar PRs curtos (máx. 1 US por PR) com revisão obrigatória pelo colega. |
| 3 (Entrega) | Pipeline CI no GitHub Actions com gate de 85% garantiu estabilidade até a tag `v1.0.0`. | Postergar preenchimento das métricas de burndown exigiu consolidação no fechamento. | Atualizar burndown e quadro Kanban semanalmente toda sexta-feira. |
