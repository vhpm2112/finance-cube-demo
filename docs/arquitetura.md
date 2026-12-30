# Arquitetura

## Pergunta de partida

Cube.js compete com Power BI? A investigação mostrou que eles ocupam camadas
diferentes:

| Tema | Cube.js | Power BI |
|---|---|---|
| Papel | Camada semântica headless | Plataforma completa de BI |
| Métricas | Definidas em YAML/código e servidas por API | Medidas DAX no modelo/relatório |
| Consumidores | Dashboard, app, BI, IA e serviços | Relatórios e dashboards |
| Visualização | Outra ferramenta consome | Gráficos prontos |
| Operação | Exige hospedagem e autenticação próprias | Ecossistema Microsoft |
| Melhor uso | Métricas reutilizáveis como produto | BI corporativo e análise visual |

Eles podem coexistir: o Cube governa a definição; o Power BI pode ser um dos
consumidores.

## Fluxo da demonstração

1. `scripts/gerar_dados_ficticios.py` cria a persona e todas as tabelas.
2. Os CSVs ficam em `data/synthetic/` e podem ser versionados.
3. O DuckDB lê os CSVs diretamente.
4. Os arquivos em `model/cubes/` definem medidas, dimensões e filtros.
5. As views em `model/views/` expõem conjuntos coerentes para consumo.
6. O dashboard consulta a API do Cube; ele não recalcula regra de negócio.

## Por que DuckDB nesta demo?

Porque o objetivo é reproduzibilidade local sem custo e sem servidor de banco.
Numa versão real multiusuário, a mesma camada semântica poderia apontar para
PostgreSQL ou outro warehouse, com autenticação, backup e controle de acesso.
