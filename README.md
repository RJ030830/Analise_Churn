# 📊 Análise de Churn — Instituição Bancária

> Projeto de análise de dados com foco em retenção de clientes, desenvolvido como parte de um pipeline analítico completo: da exploração dos dados à segmentação de risco e relatório executivo interativo.

🔗 **[Acessar Relatório Interativo](https://rj030830.github.io/Analise_Churn/churn_report.html)**

---
# Acesso aos Dados utilizados na Análise
**[Bank Customer Churn Prediction](https://www.kaggle.com/code/nasirislamsujan/bank-customer-churn-prediction)**

---

## 🎯 Contexto de Negócio

Uma instituição bancária enfrenta uma taxa de churn de **20,4%** em sua base de 10.000 clientes. Perder um cliente custa em média 5x mais do que retê-lo. O objetivo deste projeto é identificar **quem está saindo, por quê, e o que pode ser feito antes que isso aconteça.**

---

## 📁 Estrutura do Projeto

```
Analise_Churn/
│
├── churn_report.html        # Relatório executivo interativo
├── analise_churn.ipynb      # Notebook com EDA e análises
├── segmentacao_risco.png    # Dashboard de segmentação
├── dashboard_churn.png      # Dashboard de perfil de churn
└── README.md
```

---

## 🔍 Etapas da Análise

### 1. Análise Exploratória (EDA)
- Dataset com 10.000 clientes, 12 variáveis, zero nulos e zero duplicatas
- Identificação de desbalanceamento da variável target (80/20)
- Descoberta: 36,17% da base possui saldo zero

### 2. Análise Descritiva de Churn
- Taxa de churn segmentada por país, faixa etária, número de produtos, status de atividade e saldo
- Identificação de padrões e anomalias em cada dimensão

### 3. Correlação e Features Relevantes
- Análise de correlação de Pearson para variáveis numéricas
- Análise de proporção para variáveis categóricas (país, gênero)
- Identificação das top 5 variáveis associadas ao churn

### 4. Segmentação de Risco
- Sistema de pontuação baseado nos fatores de maior peso
- Classificação da base em Alto, Médio e Baixo risco
- Validação pelo gradiente de churn real entre segmentos

---

## 📌 Principais Insights

| # | Insight | Dado |
|---|---------|------|
| 1 | Germany concentra o dobro do churn | 32,4% vs ~16% nos demais países |
| 2 | Faixa 46–60 anos em situação crítica | 51,1% de taxa de churn |
| 3 | Inatividade quase dobra o risco | 26,9% inativo vs 14,3% ativo |
| 4 | Saldo alto é sinal de alerta | 24,1% com saldo vs 13,8% sem saldo |
| 5 | 2 produtos é o ponto ótimo | Apenas 7,6% de churn — menor da base |
| 6 | Público feminino com churn sistematicamente maior | 25,1% vs 16,5% masculino |

---

## 🎯 Segmentação de Risco

| Segmento | Clientes | % da Base | Churn Real |
|----------|----------|-----------|------------|
| 🔴 Alto | 3.008 | 30,1% | 40,6% |
| 🟡 Médio | 4.680 | 46,8% | 14,3% |
| 🟢 Baixo | 2.312 | 23,1% | 6,4% |

**Critérios de pontuação:**
- `+2pts` Idade ≥ 46 anos
- `+2pts` Cliente inativo
- `+1pt` País: Germany
- `+1pt` Gênero feminino
- `+1pt` Saldo positivo

---

## 🛠️ Tecnologias Utilizadas

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.0-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7-11557c)
![HTML](https://img.shields.io/badge/HTML5-Relatório-E34F26?logo=html5&logoColor=white)
![Chart.js](https://img.shields.io/badge/Chart.js-4.4-FF6384?logo=chartdotjs&logoColor=white)

- **Python** — EDA, análise descritiva e segmentação de risco
- **Pandas** — manipulação e agrupamento de dados
- **Matplotlib / Seaborn** — visualizações analíticas
- **HTML + CSS + JavaScript** — relatório executivo interativo
- **Chart.js** — gráficos interativos no relatório
- **Excel** — validações pontuais com MÉDIASE e CONT.SE
- **GitHub Pages** — publicação do relatório

---

## 📊 Dataset

**Bank Customer Churn Prediction** — disponível no [Kaggle](https://www.kaggle.com/datasets/shantanudhakadd/bank-customer-churn-prediction)

| Variável | Descrição |
|----------|-----------|
| `customer_id` | Identificador único do cliente |
| `credit_score` | Score de crédito |
| `country` | País (France, Germany, Spain) |
| `gender` | Gênero |
| `age` | Idade |
| `tenure` | Tempo de relacionamento com o banco (anos) |
| `balance` | Saldo na conta |
| `products_number` | Número de produtos contratados |
| `credit_card` | Possui cartão de crédito (0/1) |
| `active_member` | Cliente ativo (0/1) |
| `estimated_salary` | Salário estimado |
| `churn` | Cancelou (1) ou não (0) — variável target |

---

## 👤 Autor

**Renato Junior**
Analista de Dados Júnior

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Conectar-0077B5?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/renato-junior-data-analyst/)
[![GitHub](https://img.shields.io/badge/GitHub-RJ030830-181717?logo=github&logoColor=white)](https://github.com/RJ030830)

---
