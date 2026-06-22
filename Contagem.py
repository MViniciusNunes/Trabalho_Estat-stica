import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats
import os
 
# ==============================================================================
# 1. CARREGAMENTO DOS DADOS
# ==============================================================================
PASTA_RAIZ = os.path.dirname(os.path.abspath(__file__))

# Caminho nominal do arquivo de dados brutos do estudo de caso
caminho_base = os.path.join(PASTA_RAIZ, 'Dados_Brutos_estatistica_estudo_caso.xlsx')
 
# Carregamento do DataFrame principal
df = pd.read_excel(caminho_base, sheet_name='Dados_Brutos')
 
print("--- INFORMAÇÕES GERAIS DO DATASET ---")
print(df.info())
print(f"Total de Observações Mapeadas: {df.shape[0]}")
 
 
# ==============================================================================
# 2. ESTATÍSTICA DESCRITIVA E ANÁLISE DE NEGÓCIO (SEÇÕES 3.2 e 3.3)
# ==============================================================================
 
print("\n--- RESUMO ESTATÍSTICO DAS VARIÁVEIS NUMÉRICAS ---")
# Exclui o 'id_projeto' da análise estatística para focar apenas nas métricas de interesse
colunas_numericas = df.select_dtypes(include=['int64', 'float64']).columns.drop('id_projeto', errors='ignore')
print(df[colunas_numericas].describe().T)
 
print("\n--- DESEMPENHO MÉDIO POR EQUIPE OPERACIONAL ---")
desempenho_equipe = df.groupby('equipe').agg({
    'custo_real_mil': 'mean',
    'atraso_dias': 'mean',
    'bugs_total': 'mean',
    'satisfacao_cliente': 'mean'
}).reset_index()
print(desempenho_equipe)
 
print("\n--- IMPACTO DA METODOLOGIA NO ATRASO E SATISFAÇÃO ---")
desempenho_metodologia = df.groupby('metodologia').agg({
    'atraso_dias': 'mean',
    'satisfacao_cliente': 'mean',
    'id_projeto': 'count'
}).rename(columns={'id_projeto': 'qtd_projetos'}).reset_index()
print(desempenho_metodologia)
 
print("\n--- TAXA PERCENTUAL DE ENTREGA NO PRAZO ---")
taxa_prazo = df['entregue_no_prazo'].value_counts(normalize=True) * 100
print(taxa_prazo)

print(df['porte_projeto'].value_counts())
print(df['equipe'].value_counts())
print(df[['experiencia_media_anos', 'duracao_planejada_dias', 'duracao_real_dias']].describe())
 
 
# ==============================================================================
# 3. CRUTZAMENTO E CORRELAÇÃO DE VARIÁVEIS (SEÇÃO 3.4)
# ==============================================================================
 
print("\n--- GERANDO MATRIZ DE CORRELAÇÃO E SCATTERPLOTS ---")
 
# Configuração global de tema para os gráficos do relatório
sns.set_theme(style="whitegrid")
 
# Gráfico 1: Matriz de Correlação das Variáveis Críticas de Negócio
plt.figure(figsize=(8, 6))
colunas_relacao = ['experiencia_media_anos', 'bugs_total', 'atraso_dias', 'retrabalho_horas', 'satisfacao_cliente']
matriz_corr_relacao = df[colunas_relacao].corr()
sns.heatmap(matriz_corr_relacao, annot=True, cmap='coolwarm', fmt=".2f", vmin=-1, vmax=1, linewidths=.5)
plt.title('Matriz de Correlação - Indicadores Operacionais')
plt.tight_layout()
plt.savefig('matriz_correlacao.png')
plt.show()
 
# Gráfico 2: Distribuição da Satisfação por Complexidade (Boxplot)
plt.figure(figsize=(10, 5))
sns.boxplot(data=df, x='complexidade', y='satisfacao_cliente', order=['Baixa', 'Média', 'Alta', 'Muito alta'], palette='Set2')
plt.title('Distribuição da Satisfação do Cliente por Complexidade do Projeto')
plt.xlabel('Complexidade')
plt.ylabel('Nota de Satisfação (0 a 10)')
plt.tight_layout()
plt.show()
 
# Gráfico 3: Desvio Orçamentário Real versus Planejado (Scatterplot)
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='custo_estimado_mil', y='custo_real_mil', hue='porte_projeto', style='entregue_no_prazo', s=100)
plt.plot([df['custo_estimado_mil'].min(), df['custo_estimado_mil'].max()],
         [df['custo_estimado_mil'].min(), df['custo_estimado_mil'].max()], 
         color='red', linestyle='--', label='Orçamento Nominal Ideal')
plt.title('Desvio Orçamentário: Custo Estimado vs Custo Real')
plt.xlabel('Custo Estimado (em milhares de R$)')
plt.ylabel('Custo Real (em milhares de R$)')
plt.legend()
plt.tight_layout()
plt.show()
 
# Gráfico 4: Impacto da Experiência da Equipe na Geração de Bugs
plt.figure(figsize=(7, 4))
sns.scatterplot(data=df, x='experiencia_media_anos', y='bugs_total', hue='complexidade', palette='viridis')
plt.title('Relação: Experiência da Equipe vs Quantidade de Defeitos')
plt.xlabel('Experiência Média (Anos)')
plt.ylabel('Bugs Totais')
plt.tight_layout()
plt.savefig('scatterplot_experiencia_bugs.png')
plt.show()
 
# Gráfico 5: Deterioração da Satisfação por Horas de Retrabalho
plt.figure(figsize=(7, 4))
sns.scatterplot(data=df, x='retrabalho_horas', y='satisfacao_cliente', hue='entregue_no_prazo', palette='magma')
plt.title('Relação: Horas de Retrabalho vs Satisfação do Cliente')
plt.xlabel('Horas de Retrabalho')
plt.ylabel('Nota de Satisfação')
plt.tight_layout()
plt.savefig('scatterplot_retrabalho_satisfacao.png')
plt.show()
 
 
# ==============================================================================
# 4. INFERÊNCIA ESTATÍSTICA (SEÇÕES 3.5 e 3.6)
# ==============================================================================
 
print("\n=== SEÇÃO 3.5: INTERVALOS DE CONFIANÇA (95%) ===")
 
# Cálculo do Intervalo de Confiança para a Média do Custo Real
custo_real = df['custo_real_mil']
ic_custo = stats.t.interval(0.95, len(custo_real)-1, loc=np.mean(custo_real), scale=stats.sem(custo_real))
print(f"IC de 95% para o Custo Real Médio (em milhares): R$ {ic_custo[0]:.2f} a R$ {ic_custo[1]:.2f}")
 
# Cálculo do Intervalo de Confiança para a Média da Nota de Satisfação
satisfacao = df['satisfacao_cliente']
ic_satisfacao = stats.t.interval(0.95, len(satisfacao)-1, loc=np.mean(satisfacao), scale=stats.sem(satisfacao))
print(f"IC de 95% para a Satisfação Média de Mercado: {ic_satisfacao[0]:.2f} a {ic_satisfacao[1]:.2f}")
 
 
print("\n=== SEÇÃO 3.6: TESTES DE HIPÓTESES ===")
 
# Teste 1: Validação de Performance de Metodologia (Ágil vs Tradicional)
sat_agil = df[df['metodologia'] == 'Ágil']['satisfacao_cliente']
sat_trad = df[df['metodologia'] == 'Tradicional']['satisfacao_cliente']
t_stat1, p_val1 = stats.ttest_ind(sat_agil, sat_trad, equal_var=False, alternative='greater')
print(f"Teste 1 (Satisfação Ágil > Tradicional) -> Estatística t: {t_stat1:.4f} | p-valor: {p_val1:.6f}")
 
# Teste 2: Validação de Discrepância Operacional de Prazos (Equipe Sigma vs Equipe Gamma)
atraso_sigma = df[df['equipe'] == 'Sigma']['atraso_dias']
atraso_gamma = df[df['equipe'] == 'Gamma']['atraso_dias']
t_stat2, p_val2 = stats.ttest_ind(atraso_sigma, atraso_gamma, equal_var=False, alternative='greater')
print(f"Teste 2 (Atraso Equipe Sigma > Equipe Gamma) -> Estatística t: {t_stat2:.4f} | p-valor: {p_val2:.6f}")
