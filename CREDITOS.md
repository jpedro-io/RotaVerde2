# RotaVerde · créditos

**Disciplina:** Estruturas de Dados — Grupo C (tópico C.2: Reservas e Aluguéis)
**Curso:** Bacharelado em Sistemas de Informação — IFBA, Campus Vitória da Conquista
**Professor:** Cláudio Rodolfo S. de Oliveira

| Integrante | Frente no projeto |
|---|---|
| Raphael Veiga Miranda de Oliveira | modelagem conceitual e estrutura de dados |
| João Pedro Campos Rocha | design de interface (UI/UX) no Figma |
| Wesley Campos | diagramas UML, em conjunto com João Vitor |
| João Vitor E Souza Guimarães | diagramas UML, em conjunto com Wesley |
| Hiago do Prado Oliveira | gestão do projeto no Jira |

## De onde veio cada parte deste código

- **Modelo de domínio, operações e estruturas de dados** (`model`, `service`): seguem a seção 3.2
  e os trechos da seção 4 do relatório do grupo — mesmos nomes de classes, atributos,
  construtores, assinaturas e justificativas de estrutura.
- **Telas e navegação** (`ui`): reproduzem o protótipo do Figma "RotaVerde UI Design"
  (telas C1–C9, A1–A4, G1–G4), incluindo a paleta Green/50…Green/950, os componentes
  (segmented control, chips, badges, chips de status, linha do tempo da fila FIFO) e a
  nomenclatura dos textos. As fotos dos veículos foram recortadas do próprio protótipo.
- **Persistência** (`dao`, `db/`): esquema relacional novo, criado para hospedar as mesmas
  entidades no Neon (PostgreSQL), mantendo o app funcional também sem banco (H2 em memória).

## Referências de apoio
- Enunciado da disciplina, Grupo C, tópico C.2.
- Protótipo de interface no Figma, produzido por João Pedro Campos Rocha.
- Diagramas UML de classes e de atividades, produzidos por Wesley Campos e João Vitor E Souza Guimarães.
- Quadro de gestão no Jira, organizado por Hiago do Prado Oliveira.
