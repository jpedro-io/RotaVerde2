# RotaVerde · Sistema de Gerenciamento de Aluguel de Veículos

Aplicativo desktop em **Java + JavaFX** para o tópico **C.2 (Reservas e Aluguéis)** da disciplina
de **Estruturas de Dados** — Grupo C.2, Bacharelado em Sistemas de Informação,
IFBA Campus Vitória da Conquista.

O projeto implementa fielmente o relatório entregue: as mesmas entidades, as mesmas operações e
as mesmas estruturas de dados (lista dinâmica, fila FIFO e fila de prioridade), agora com
persistência no **Neon (PostgreSQL)** e interface baseada no protótipo do Figma.

---

## 1. O que o app faz

| Perfil | Telas | Principais operações |
|---|---|---|
| **Cliente** | C1 login · C2 início · C3 disponíveis · C4 detalhe · C5 nova reserva · C6 confirmada · C7 fila de espera · C8 minhas reservas · C9 histórico | buscar por período, reservar por veículo ou por categoria, entrar/acompanhar a fila FIFO, cancelar antes da retirada, consultar histórico |
| **Atendente** | A1 operação do dia · A2 retirada com checklist · A3 devolução com vistoria · A4 cancelamentos | registrar retirada (veículo vira "alugado"), registrar devolução (calcula valor, avaria manda para manutenção), cancelar no balcão com promoção da fila |
| **Gestão** | G1 painel · G2 relatórios · G3 frota · G4 cadastro | utilização da frota, receita do mês, locações por categoria, ranking de veículos e de clientes, cadastro de veículo e categoria |

### Estruturas de dados (o núcleo da disciplina)

| Estrutura | Onde está | Para quê |
|---|---|---|
| `ArrayList` (lista dinâmica) | `LocadoraService`: `clientes`, `veiculos`, `reservasAtivas`, `historico` | cadastros, buscas e o histórico completo de contratos |
| `ArrayDeque` (fila FIFO) | `LocadoraService.filasPorCategoria`, `filaDeRetiradas` | ordem de chegada na espera e ordem das retiradas do balcão |
| `PriorityQueue` | `LocadoraService.buscarDisponiveisPorCategoria` + `Veiculo.compareTo` | associação automática: menor diária, desempate pela **placa** |

Métodos do relatório presentes com o mesmo nome e comportamento:
`cadastrarCliente`, `buscarClientePorDocumento`, `solicitarReservaPorVeiculo`,
`solicitarReservaPorCategoria`, `verificarDisponibilidade`, `existeConflitoDePeriodo`,
`associarVeiculoAutomaticamente`, `adicionarNaFilaDeEspera`, `consultarPosicaoNaFila`,
`cancelarReserva`, `promoverProximaReserva`, `registrarRetirada`, `registrarDevolucao`,
`calcularValorTotal`, `identificarVeiculosMaisUtilizados`, `identificarClientesComMaisLocacoes`.

---

rotaverse/
├── pom.xml                          Maven (JavaFX, PostgreSQL, H2, shade)
├── db/
│   ├── schema.sql                   esquema completo para o Neon
│   ├── seed.sql                     dados de demonstração
│   └── gen_seed.py                  gerador do seed (opcional)
├── .vscode/                         tarefas, depuração e extensões do VS Code
├── mvnw / mvnw.cmd                  Maven Wrapper (baixa o Maven sozinho)
├── compilar.bat / compilar.sh       compilação sem Maven (javac)
├── gerar-jar.bat                    gera o .jar pelo Maven Wrapper (acha o JAVA_HOME sozinho)
├── dist/
│   ├── rotaverde-1.0.0.jar          JAR executável (Windows/Linux/macOS)
│   ├── rodar.bat / rodar.sh         atalhos com as variáveis do Neon
│   └── telas/                       capturas das 18 telas do app
├── preview/                         capturas geradas pelo utilitário de desenvolvimento
└── src/main/
    ├── java/br/edu/ifba/rotaverse/
    │   ├── App.java                 janela, navegação, sessão
    │   ├── Launcher.java            main do JAR
    │   ├── model/                   Cliente, Veiculo, Reserva, Contrato, CategoriaVeiculo, enums
    │   ├── dao/                     Database, UsuarioDAO, VeiculoDAO, ReservaDAO, ContratoDAO
    │   ├── service/LocadoraService  núcleo: listas, filas, prioridade, regras
    │   ├── ui/                      Layout, Ui, Icone, Contexto, componentes e telas
    │   └── dev/                     Captura.java (telas), FluxoTeste.java (teste do núcleo)
    │                                e Diagnostico.java (teste de conexão com o banco)
    └── resources/
        ├── application.properties   configuração do banco
        ├── db/                      schema.sql + seed.sql empacotados (modo demonstração)
        └── br/edu/ifba/rotaverse/   estilo.css e imagens dos veículos
```

