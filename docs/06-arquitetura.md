# 06 · Projeto do sistema (U4)

## Arquitetura (em camadas) – justificada em ADR-001/002
```mermaid
flowchart TB
  UI[Navegador: HTML/Jinja2] --> R[routes.py: Flask Blueprint]
  API[Cliente API JSON] --> R
  R --> S[service.py: regras de negócio RN01-RN06]
  S --> D[db.py: SQLite]
```
Separar `service` de `routes` permite testar regras sem HTTP e trocar a interface sem mexer nas regras (Sommerville, arquitetura em camadas; Martin, *Clean Architecture*, 2017).

## Modelo de dados (ER)
```mermaid
erDiagram
  RECURSO ||--o{ RESERVA : possui
  RECURSO { int id PK
    string nome UK
    string tipo "sala|laboratorio|equipamento"
    int capacidade
    string local
    bool ativo }
  RESERVA { int id PK
    int recurso_id FK
    string solicitante
    string email
    string finalidade
    datetime inicio
    datetime fim
    string status "confirmada|cancelada" }
```

## UML – Casos de uso
```mermaid
flowchart LR
  P((Professor/Monitor)) --> U1[Reservar recurso]
  P --> U3[Cancelar reserva]
  P --> U4[Consultar agenda]
  S((Secretaria/Coordenação)) --> U4
  S --> U3
  U1 -. include .-> V[Validar regras e conflito]
```

## UML – Diagrama de classes
```mermaid
classDiagram
  class Recurso { +int id +str nome +str tipo +int capacidade +str local }
  class Reserva { +int id +str solicitante +str email +str finalidade +datetime inicio +datetime fim +str status }
  class ReservaService { +criar_reserva() +cancelar_reserva() +listar_reservas() +existe_conflito() +validar_periodo() }
  Recurso "1" --> "0..*" Reserva
  ReservaService ..> Reserva
  ReservaService ..> Recurso
```

## UML – Sequência "Reservar"
```mermaid
sequenceDiagram
  actor U as Usuário
  participant R as routes
  participant S as service
  participant D as SQLite
  U->>R: POST /reservar
  R->>S: criar_reserva()
  S->>S: validar_periodo() (RN01-RN04)
  S->>D: existe_conflito()
  D-->>S: sim/não
  alt conflito
    S-->>R: RegraDeNegocioError
    R-->>U: mensagem de erro
  else livre
    S->>D: INSERT reserva
    R-->>U: "Reserva confirmada"
  end
```
