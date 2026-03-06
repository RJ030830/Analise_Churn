import pandas as pd
import matplotlib.pyplot as plt

# Importa o caminho até o dataset (disponível no Kaggle.com)
df = pd.read_csv(r"\Users\renat\Downloads\archive (2)\Bank Customer Churn Prediction.csv")
print(df.head())

# Churn x Faixa de Idade
bins = [18, 30, 45, 60, 100]
labels = ["18-30", "31-45", "46-60", "60+"]

df["age_group"] = pd.cut(df['age'], bins=bins, labels=labels, right=True)

# Função de taxa de churn
def churn_rate(coluna):
    return df.groupby(coluna)['churn'].mean() * 100

# Criação dos Gráficos
# axes usado para montar um Dashboard
fig, axes = plt.subplots(2, 3, figsize=(18, 10))
fig.suptitle('Análise de Churn — Visão Geral', fontsize=16, fontweight='bold', y=1.01)

cor_principal = '#E74C3C'  # vermelho para destacar churn

# Churn por País
churn_pais = churn_rate('country')
axes[0, 0].bar(churn_pais.index, churn_pais.values, color=cor_principal)
axes[0, 0].set_title('Churn por País')
axes[0, 0].set_xlabel('País')
axes[0, 0].set_ylabel('Taxa de Churn (%)')
# Define pares índice + valor
for i, v in enumerate(churn_pais.values):
    axes[0, 0].text(i, v + 0.5, f'{v:.1f}%', ha='center', fontweight='bold')

# Churn por Faixa Etária 
churn_idade = churn_rate('age_group')
axes[0, 1].bar(churn_idade.index, churn_idade.values, color=cor_principal)
axes[0, 1].set_title('Churn por Faixa Etária')
axes[0, 1].set_xlabel('Faixa Etária')
axes[0, 1].set_ylabel('Taxa de Churn (%)')
for i, v in enumerate(churn_idade.values):
    axes[0, 1].text(i, v + 0.5, f'{v:.1f}%', ha='center', fontweight='bold')

# Churn por Número de Produtos 
churn_produto = churn_rate('products_number')
axes[0, 2].bar(churn_produto.index.astype(str), churn_produto.values, color=cor_principal)
axes[0, 2].set_title('Churn por Nº de Produtos')
axes[0, 2].set_xlabel('Nº de Produtos')
axes[0, 2].set_ylabel('Taxa de Churn (%)')
for i, v in enumerate(churn_produto.values):
    axes[0, 2].text(i, v + 0.5, f'{v:.1f}%', ha='center', fontweight='bold')

# Churn por Status de Membro Ativo 
churn_ativos = churn_rate('active_member')
labels_ativo = ['Inativo', 'Ativo']
axes[1, 0].bar(labels_ativo, churn_ativos.values, color=cor_principal)
axes[1, 0].set_title('Churn por Status de Atividade')
axes[1, 0].set_xlabel('Status')
axes[1, 0].set_ylabel('Taxa de Churn (%)')
for i, v in enumerate(churn_ativos.values):
    axes[1, 0].text(i, v + 0.5, f'{v:.1f}%', ha='center', fontweight='bold')

# Churn por Saldo (Zero vs Positivo) 
df['balance_group'] = df['balance'].apply(lambda x: 'Saldo = 0' if x == 0 else 'Saldo > 0')
churn_saldo = churn_rate('balance_group')
axes[1, 1].bar(churn_saldo.index, churn_saldo.values, color=cor_principal)
axes[1, 1].set_title('Churn por Saldo')
axes[1, 1].set_xlabel('Grupo de Saldo')
axes[1, 1].set_ylabel('Taxa de Churn (%)')
for i, v in enumerate(churn_saldo.values):
    axes[1, 1].text(i, v + 0.5, f'{v:.1f}%', ha='center', fontweight='bold')

# Remove o 6º painel vazio 
axes[1, 2].set_visible(False)


plt.tight_layout()
plt.show()

# Confirmações adicionais:
"""
Foi Notado que clientes com 4 produtos tinham 100% de churn, então a linha de código abaixo foi feita pra confirmar 
quantas pessoas esse 100% representava.
"""
print(df['products_number'].value_counts())

"""
A definição das correlações serviu como ponto de validação das análises anteriores, confirmando que os achados dos 
gráficos estavam na direção correta, com exceção da questão de produtos, no qual a correlação encontrou erro por não ser linear
"""
print(df.corr(numeric_only=True)['churn'].sort_values(ascending=False))

"""
Os groupby abaixo foram utilizados para validar informações de gênero, se a base tivesse valores equilibrados
sobre os registros dos gêneros.
"""
print(df.groupby('gender')['churn'].mean() * 100)
print(df.groupby('gender')['churn'].count())

# Segmentação de Risco

# Calcular score de risco por cliente conforme os achados até aqui:
df['risk_score'] = 0

df.loc[df['age'] >= 46,               'risk_score'] += 2
df.loc[df['active_member'] == 0,      'risk_score'] += 2
df.loc[df['country'] == 'Germany',    'risk_score'] += 1
df.loc[df['gender'] == 'Female',      'risk_score'] += 1
df.loc[df['balance'] > 0,             'risk_score'] += 1

# Classificação em faixas de risco
def classificar_risco(score):
    if score >= 4:
        return 'Alto'
    elif score >= 2:
        return 'Médio'
    else:
        return 'Baixo'

df['risk_segment'] = df['risk_score'].apply(classificar_risco)

# Validar — taxa de churn real por segmento 
validacao = df.groupby('risk_segment').agg(
    total_clientes   = ('churn', 'count'),
    churned          = ('churn', 'sum'),
    taxa_churn_pct   = ('churn', lambda x: round(x.mean() * 100, 1))
).reindex(['Alto', 'Médio', 'Baixo'])

print("=== VALIDAÇÃO DOS SEGMENTOS ===")
print(validacao)

# Distribuição dos segmentos
print("\n=== DISTRIBUIÇÃO DE RISCO ===")
dist = df['risk_segment'].value_counts()
dist_pct = (dist / len(df) * 100).round(1)
for seg in ['Alto', 'Médio', 'Baixo']:
    print(f"{seg}: {dist[seg]} clientes ({dist_pct[seg]}%)")

# Visualização da Análise de Segmentação de Risco

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('Segmentação de Risco de Churn', fontsize=15, fontweight='bold')

# Cores distintas para diferenciar segmentos
cores = {'Alto': '#E74C3C', 'Médio': '#F39C12', 'Baixo': '#27AE60'}
segmentos = ['Alto', 'Médio', 'Baixo']

# Gráfico 1 — Volume por segmento
volumes = [dist[s] for s in segmentos]
volume_segmento = axes[0].bar(segmentos, volumes,
                    color=[cores[s] for s in segmentos])
axes[0].set_title('Volume de Clientes por Segmento')
axes[0].set_xlabel('Segmento de Risco')
axes[0].set_ylabel('Nº de Clientes')
for i, v in enumerate(volumes):
    pct = dist_pct[segmentos[i]]
    axes[0].text(i, v + 30, f'{v}\n({pct}%)', ha='center', fontweight='bold')

# Gráfico 2 — Taxa de churn real por segmento
taxas = [validacao.loc[s, 'taxa_churn_pct'] for s in segmentos]
churn_real_segmento = axes[1].bar(segmentos, taxas,
                    color=[cores[s] for s in segmentos])
axes[1].set_title('Taxa de Churn Real por Segmento')
axes[1].set_xlabel('Segmento de Risco')
axes[1].set_ylabel('Taxa de Churn (%)')
axes[1].axhline(y=20.37, color='black', linestyle='--',
                linewidth=1.2, label='Média geral (20.4%)')
axes[1].legend()
for i, v in enumerate(taxas):
    axes[1].text(i, v + 0.5, f'{v}%', ha='center', fontweight='bold')

plt.tight_layout()
plt.show()
