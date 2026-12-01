# 07 · Protótipo de interface

Fluxo: **Tela única** com (1) formulário "Nova reserva" e (2) tabela "Reservas confirmadas" com filtros por dia/tipo e botão Cancelar. Mensagens de sucesso/erro no topo.

Wireframe de baixa fidelidade (desenhar no Miro/Figma e salvar em `docs/diagramas/prototipo.png`):
```
+------------------------------------------------+
| Agenda de Salas e Equipamentos – CEUB          |
+------------------------------------------------+
| [mensagem de sucesso/erro]                     |
| NOVA RESERVA                                   |
| [Recurso v] [Solicitante] [E-mail]             |
| [Finalidade] [Início] [Fim]   (Reservar)       |
+------------------------------------------------+
| RESERVAS   [Dia] [Tipo v] (Filtrar)            |
| Recurso | Início | Fim | Quem | Finalidade | X  |
+------------------------------------------------+
```
O protótipo evoluiu para o MVP em `app/templates/index.html` (coerente com US01, US03, US04). Validar com o cliente e registrar o feedback em `14-licoes-aprendidas.md`.
