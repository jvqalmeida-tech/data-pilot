# 🚀 Data Pilot

## 📊 Sobre o projeto

O Data Pilot é uma aplicação de análise de vendas desenvolvida em Python, utilizando Streamlit, Pandas, Plotly e inteligência artificial.

O sistema permite visualizar indicadores comerciais e conversar com os dados por meio de um assistente conectado ao OpenRouter.

O principal diferencial é que os cálculos são realizados pelo Python, enquanto a inteligência artificial utiliza ferramentas para consultar e explicar os resultados.

**O Python calcula e a inteligência artificial explica.**

## 🎯 Objetivo

Desenvolver uma aplicação capaz de:

- Analisar dados de vendas.
- Calcular indicadores comerciais.
- Visualizar a evolução mensal da receita.
- Filtrar resultados por categoria.
- Consultar indicadores utilizando linguagem natural.
- Utilizar ferramentas Python para responder às perguntas.

## 🛠️ Tecnologias utilizadas

- Python
- Pandas
- Streamlit
- Plotly Express
- OpenRouter
- Python-dotenv
- GitHub Codespaces
- Jupyter Notebook

## 📁 Estrutura do projeto

```text
data-pilot/
│
├── data/
│   └── sales.csv
│
├── src/
│   ├── app.py
│   ├── llm.py
│   ├── metrics.py
│   └── preprocess.py
│
├── README.md
├── main.ipynb
├── main.py
├── requirements.txt
├── pyproject.toml
├── uv.lock
├── .gitignore
├── .env.example
├── painel-data-pilot.png
└── chat-data-pilot.png
```

O arquivo `data_processed/sales_clean.csv` é gerado automaticamente durante a preparação dos dados.

## 📊 Base de dados

O projeto utiliza o arquivo `data/sales.csv`, disponibilizado no repositório original.

A base utilizada nos testes possui 500 registros de pedidos de uma loja.

Entre as informações disponíveis estão:

- Identificador do pedido.
- Data da venda.
- Produto.
- Categoria.
- Cliente.
- Cidade.
- Canal de venda.
- Quantidade.
- Preço unitário.
- Status do pedido.

## ⚙️ Preparação dos dados

O arquivo `src/preprocess.py` é responsável pelo tratamento dos dados.

As principais operações são:

1. Leitura dos dados com Pandas.
2. Remoção de registros duplicados.
3. Padronização dos textos.
4. Conversão das datas.
5. Conversão dos valores numéricos.
6. Tratamento de registros inválidos.
7. Padronização dos status.
8. Criação da coluna de receita.
9. Agrupamento das datas por mês.
10. Exportação do arquivo tratado.

O arquivo processado é salvo em:

`data_processed/sales_clean.csv`

O CSV utiliza ponto e vírgula como separador e vírgula como separador decimal.

## 📈 Painel de vendas

A aplicação apresenta os seguintes indicadores:

- Receita total.
- Pedidos concluídos.
- Ticket médio.
- Receita média por cliente.
- Receita mensal.

Também permite aplicar filtros por categoria.

O gráfico de receita mensal é desenvolvido utilizando Plotly.

## 📊 Resultados obtidos

Durante os testes, foram utilizados 500 registros de pedidos.

| Indicador | Resultado |
|---|---|
| Receita total | R$ 653.416,96 |
| Pedidos concluídos | 295 |
| Ticket médio | R$ 2.214,97 |
| Receita média por cliente | R$ 6.951,24 |

Os indicadores de receita consideram os pedidos concluídos.

Os valores apresentados correspondem à execução realizada com a base utilizada no projeto, sem filtros de categoria.

## ⭐ Melhoria implementada: Receita média por cliente

Como evolução do projeto original, foi implementada uma nova métrica chamada **Receita média por cliente**.

Essa métrica permite identificar quanto cada cliente gerou de receita, em média, considerando apenas pedidos concluídos.

### Fórmula

**Receita média por cliente = Receita total / Clientes únicos**

### Implementação

A melhoria envolveu três arquivos:

**1. src/metrics.py**

Foi criada a função:

`receita_media_por_cliente()`

Ela calcula a receita total dos pedidos concluídos e divide pelo número de clientes únicos.

**2. src/llm.py**

Foi adicionada a ferramenta:

`average_revenue_per_customer`

Essa ferramenta permite que o agente solicite ao Python o cálculo da nova métrica.

**3. src/app.py**

Foi adicionado um indicador de receita média por cliente ao painel Streamlit.

O chat também foi conectado à função `run_agent()`.

## 🤖 Assistente de inteligência artificial

O Data Pilot utiliza o OpenRouter para conectar a aplicação a um modelo de linguagem.

A função `run_agent()`, localizada em `src/llm.py`, permite que o modelo selecione ferramentas disponíveis.

O funcionamento segue estas etapas:

1. O usuário envia uma pergunta.
2. O modelo interpreta a solicitação.
3. O modelo pode selecionar uma ferramenta.
4. O Python executa o cálculo.
5. O resultado é enviado ao modelo.
6. O assistente apresenta a resposta em português.

### Ferramentas disponíveis

| Ferramenta | Finalidade |
|---|---|
| sales_summary | Consultar os principais indicadores |
| monthly_revenue | Consultar a receita mensal |
| cancellation_rate | Consultar a taxa de cancelamento |
| average_revenue_per_customer | Consultar a receita média por cliente |

A inteligência artificial utiliza os resultados dos cálculos realizados pelo código Python.

## 🧪 Teste do agente

Foi realizada a seguinte pergunta:

**Qual foi a receita média por cliente da loja?**

O assistente respondeu:

**A receita média por cliente da loja foi de R$ 6.951,24, considerando apenas pedidos concluídos.**

O resultado corresponde ao valor apresentado no painel de vendas.

Esse teste demonstra a consistência entre o indicador calculado pelo Python e a resposta apresentada pelo assistente.

## 🖼️ Demonstração do projeto

### 📊 Painel de vendas

![Painel de vendas do Data Pilot](painel-data-pilot.png)

### 🤖 Conversa com os dados

![Assistente de inteligência artificial do Data Pilot](chat-data-pilot.png)

## 💻 Como executar o projeto

### 1. Requisitos

- Python 3.11 ou superior.
- Bibliotecas listadas no `requirements.txt`.
- Conexão com a internet para utilizar o OpenRouter.

### 2. Instalar as dependências

Na pasta principal do projeto, execute:

```bash
python -m pip install -r requirements.txt
```

Recomenda-se utilizar um ambiente virtual Python.

### 3. Configurar o OpenRouter

O projeto utiliza as variáveis:

- `OPENROUTER_API_KEY`
- `OPENROUTER_MODEL`

Copie o arquivo `.env.example` para `.env` e configure sua chave de API.

Para utilizar o modelo gratuito:

```text
OPENROUTER_MODEL=openrouter/free
```

No GitHub Codespaces, a chave também pode ser configurada como um Secret.

**Nunca publique sua chave de API no GitHub.**

### 4. Preparar os dados

Execute:

```bash
python src/preprocess.py
```

Esse comando gera:

`data_processed/sales_clean.csv`

### 5. Executar o painel

No Linux ou GitHub Codespaces, execute a partir da pasta principal do projeto:

```bash
PYTHONPATH=. python -m streamlit run src/app.py
```

O comando `PYTHONPATH=.` permite que o Python encontre corretamente os módulos da pasta `src`.

### 6. Abrir a aplicação

Após iniciar o Streamlit, abra o endereço disponibilizado no terminal.

No GitHub Codespaces, a aplicação pode ser acessada pela porta 8501.

## 🔐 Segurança

A chave do OpenRouter não é armazenada diretamente no código.

Durante os testes, ela foi configurada como um Secret do GitHub Codespaces.

O arquivo `.gitignore` impede o versionamento de arquivos privados, como `.env`, além de ambientes virtuais e arquivos temporários.

O arquivo `.env.example` apresenta as configurações necessárias sem revelar informações sensíveis.

## 📚 Principais aprendizados

O desenvolvimento deste projeto permitiu praticar:

- Tratamento de dados com Pandas.
- Construção de dashboards com Streamlit.
- Visualizações com Plotly.
- Cálculo de indicadores comerciais.
- Integração com modelos de linguagem.
- Uso de ferramentas por agentes de IA.
- Proteção de credenciais.
- Organização de projetos em módulos.
- Documentação técnica no GitHub.

## 🚀 Possíveis melhorias futuras

- Implementar filtros por período.
- Adicionar gráficos de vendas por cidade.
- Criar ferramentas com parâmetros de datas.
- Comparar os resultados por canal de venda.
- Expandir os testes das ferramentas do agente.
- Publicar a aplicação em um serviço de hospedagem.

## 👨‍💻 Créditos

Este projeto foi desenvolvido como atividade prática de aprendizado a partir de um fork do repositório:

[namaca/data-pilot](https://github.com/namaca/data-pilot)

O projeto original foi utilizado como referência.

As melhorias realizadas incluem:

- Implementação da receita média por cliente.
- Integração da nova métrica ao agente de IA.
- Adaptação da interface Streamlit.
- Configuração do modelo gratuito do OpenRouter.
- Documentação dos resultados.
- Inclusão de capturas de tela da aplicação.

## 🏆 Desafio DIO

Projeto desenvolvido para o desafio de construção do Data Pilot, envolvendo análise de dados, visualização de indicadores e inteligência artificial com chamadas de ferramentas.
