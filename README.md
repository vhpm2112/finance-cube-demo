# FINANCE CUBE Demo

> **Um número bonito sem definição clara continua sendo um número perigoso.**

FINANCE CUBE Demo é um projeto de portfólio em **dados/BI**: uma camada
semântica financeira construída com **Cube.js + DuckDB**, alimentada por uma
base **100% fictícia** e reproduzível.

Ele nasceu de uma pergunta simples: *Cube.js compete com Power BI?*

A resposta curta: **não diretamente**. O Power BI é uma plataforma completa
de BI. O Cube ocupa outra camada — a das métricas governadas que dashboard,
aplicativo, BI ou IA consultam com a mesma definição.

## O que a demonstração mostra

- **Entradas e salário**: salário mensal, freelance, bônus, férias e 13º.
- **Dois relógios financeiros**: mês da compra diferente do mês da fatura.
- **Compras novas**: à vista + primeiras parcelas; parcela antiga é compromisso, não consumo novo.
- **Fluxo mensal**: entradas da competência, fatura que vence no mês, sobra e comprometimento.
- **Reconciliação**: total declarado da fatura igual à soma dos lançamentos.
- **Parcelamentos e projeção**: somente compromissos já contratados.
- **Investimentos separados do cartão**: posição, proventos e evolução fictícios.
- **BRL/USD histórico**: conversão lançamento a lançamento por uma série diária sintética inspirada no conceito de PTAX.
- **Privacidade por desenho**: persona, estabelecimentos, valores e datas inventados.
- **Interface completa**: Dashboard, Cockpit, Análise, Parcelamento e
  Projeção, Investimentos e Reconciliação e Fontes, com busca global
  (Ctrl+K), modo claro/escuro e olho de privacidade.

## Prévia

![Dashboard demonstrativo em desktop](assets/screenshots/dashboard-desktop.png)

## Arquitetura

```text
Gerador sintético (Python)
        ↓
CSVs fictícios versionados
        ↓
DuckDB
        ↓
Cube.js — medidas, dimensões e regras
        ↓
API de métricas
        ↓
Dashboard demonstrativo
```

Numa versão real, a primeira etapa seria substituída por planilhas ou APIs
financeiras reconciliadas, e a série cambial sintética pela fonte oficial
escolhida. Os dados reais nunca fariam parte deste repositório.

## Como rodar

Pré-requisitos: Node.js 18+ e Python 3.10+.

```bash
npm install
cp .env.example .env
npm run generate
npm run validate
npm run privacy
npm start
```

Depois:

- Cube Playground: <http://localhost:4000>
- Dashboard: abra `dashboard/index.html` no navegador

O modo de desenvolvimento do Cube é apenas para a demonstração local.
Não exponha essa configuração na internet.

## Estrutura

```text
data/synthetic/       CSVs fictícios gerados com semente fixa
model/cubes/          medidas e dimensões do Cube
model/views/          visões consumidas pelo dashboard/BI/IA
dashboard/            interface demonstrativa
docs/                 arquitetura, métricas, dados, decisões e privacidade
scripts/              geração, validação e varredura de privacidade
```

## Documentação

- [Arquitetura](docs/arquitetura.md)
- [Catálogo de métricas](docs/catalogo-de-metricas.md)
- [Dicionário de dados](docs/dicionario-de-dados.md)
- [Decisões de modelagem](docs/decisoes.md)
- [Privacidade](docs/privacidade.md)
- [Case study](docs/case-study.md)

## Transparência sobre a construção

As regras de negócio, a validação dos números e o acabamento foram conduzidos
por Victor Hugo Passos, com implementação acelerada por um assistente de IA.
O foco do case é modelagem de dados, governança de métricas e leitura crítica
de BI — não a afirmação de que todo o código foi escrito manualmente.

## Declarações

- **Dados fictícios.** Persona (Marina Alves), estabelecimentos, valores,
  datas, cartões, ativos e a série cambial são inventados e gerados por
  script com semente fixa. Nenhum dado financeiro real faz parte deste
  repositório, e qualquer semelhança com pessoas ou empresas reais é
  coincidência.
- **Não é recomendação financeira.** Este projeto é um estudo de modelagem
  de dados e BI. Nada aqui é consultoria, recomendação de investimento ou
  promessa de resultado.
- **Construção assistida por IA.** As regras de negócio, a validação dos
  números e o acabamento foram conduzidos pelo autor, com implementação
  acelerada por um assistente de IA, como declarado acima.
- **Demonstração local.** O Cube roda em modo de desenvolvimento, sem
  autenticação. Não exponha essa configuração na internet e não conecte o
  código a dados reais sem autenticação, HTTPS e controle de acesso.
  Veja [SECURITY.md](SECURITY.md).
- **Marcas de terceiros.** Mastercard, Visa, Elo, Cube.js, DuckDB, Power BI,
  GitHub e LinkedIn são marcas de seus titulares, citadas apenas de forma
  descritiva/ilustrativa, sem afiliação ou endosso. Veja
  [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).

## Licença

MIT. Veja [LICENSE](LICENSE). Componentes de terceiros seguem suas próprias
licenças, listadas em [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).
