# 05 · Modelo de desenvolvimento (justificado)

**Escolha: Scrum leve com Kanban (Scrumban), 3 iterações de ~3 semanas, mais a defesa.**

| Alternativa | Por que não / por que sim |
|---|---|
| Cascata | Requisitos ainda eram hipóteses; o cliente precisa ver o MVP cedo. Sommerville (*Engenharia de Software*, cap. de processos) indica modelo incremental quando requisitos evoluem. |
| Scrum completo | Cerimônias demais para 2 pessoas; adotamos o essencial: sprint goal, planning, review e retrospectiva curtos (Schwaber & Sutherland, *Scrum Guide*, 2020). |
| **Kanban** | Visualizar fluxo e limitar trabalho em andamento – WIP máx. 2 por pessoa (Anderson, *Kanban*, 2010). **Adotado.** |

Iterações: (1) Jornada e planejamento · (2) Construção e qualidade · (3) Entrega e sustentação, alinhadas ao método de avaliação.
Práticas: TDD nas regras de negócio (Beck, *Test-Driven Development*, 2002), integração contínua (Humble & Farley, *Continuous Delivery*, 2010), pull request para `main`.
