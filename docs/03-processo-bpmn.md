# 03 · Processo de negócio (BPMN) – U2

Critério 2. Modelar em **Bizagi Modeler** (ou bpmn.io) com raias *Solicitante*, *Coordenação* e *Sistema*. Exportar `.bpmn` e `.png` para `docs/diagramas/`. Abaixo, o desenho de referência (Mermaid) a ser reproduzido.

## AS-IS (situação atual)
```mermaid
flowchart LR
  A([Início: precisa de sala]) --> B[Solicitante envia WhatsApp/e-mail]
  B --> C[Secretaria consulta planilha]
  C --> D{Horário livre?}
  D -- Sim --> E[Confirma manualmente]
  D -- Não --> F[Negocia novo horário]
  F --> C
  E --> G[Atualiza planilha]
  G --> H([Fim])
```
**Problemas:** planilha desatualizada, conflitos, sem histórico, gargalo na secretaria.

## TO-BE (com o sistema)
```mermaid
flowchart LR
  A([Início]) --> B[Solicitante escolhe recurso, data e hora]
  B --> C[Sistema valida regras RN01–RN04]
  C --> D{Válido?}
  D -- Não --> B
  D -- Sim --> E{Conflito?}
  E -- Sim --> B
  E -- Não --> F[Sistema confirma e registra]
  F --> G{Cancelar?}
  G -- Sim --> H[Cancela e libera horário]
  G -- Não --> I([Fim: usa o recurso])
  H --> I
```
**Ganhos:** validação automática, zero duplicidade, histórico.
