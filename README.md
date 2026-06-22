# 📊 Análise Estatística — SoftTech Analytics
**Universidade Católica de Brasília — UCB**  
Curso: Engenharia de Software | Disciplina: Estatística  
Professor: Giancarlo Andrade Machado  

**Grupo:**
- Maria Luiza Ricardo Fernandes
- Marcos Vinicius Nunes Moreira
- Mariana Cardoso Honorato
- Paulo Vinícius Sousa Lima

---

## 📁 Estrutura do Repositório

```
├── Contagem.py                                     # Código fonte principal
├── Dados_Brutos_estatistica_estudo_caso.xlsx       # Base de dados
└── README.md
```

---

## 📌 Sobre o Projeto

Este projeto aplica técnicas de **estatística descritiva e inferencial** sobre uma base de dados fictícia da empresa **SoftTech Analytics**, contendo 220 projetos de desenvolvimento de software concluídos entre 2024 e 2025.

O objetivo é identificar padrões de desempenho operacional, gargalos de qualidade e subsidiar decisões estratégicas para a diretoria.

---

## ▶️ Como Executar

### Pré-requisitos
```bash
pip install pandas numpy matplotlib seaborn scipy openpyxl
```

### Execução
```bash
python Contagem.py
```

> O arquivo `Dados_Brutos_estatistica_estudo_caso.xlsx` deve estar na **mesma pasta** que o script.

---

## ⚙️ O que o Código Faz

O script está dividido em 4 blocos principais:

### Bloco 1 — Carregamento dos Dados
- Lê a planilha `Dados_Brutos` do arquivo Excel
- Exibe informações gerais do dataset (colunas, tipos, total de linhas)

### Bloco 2 — Estatística Descritiva (Seções 3.2 e 3.3)
- Resumo estatístico de todas as variáveis numéricas (média, mediana, desvio padrão, mínimo, máximo)
- Desempenho médio por equipe operacional (custo, atraso, bugs, satisfação)
- Impacto da metodologia no atraso e satisfação do cliente
- Taxa percentual de entrega no prazo
- Distribuição por porte do projeto e por equipe
- Estatísticas de duração planejada vs duração real e experiência dos desenvolvedores

### Bloco 3 — Correlação entre Variáveis (Seção 3.4)
Gera 5 gráficos:
- **Gráfico 1:** Matriz de correlação de Pearson (heatmap) entre variáveis operacionais
- **Gráfico 2:** Boxplot da satisfação do cliente por nível de complexidade
- **Gráfico 3:** Scatterplot de desvio orçamentário (custo estimado vs custo real)
- **Gráfico 4:** Scatterplot de experiência da equipe vs quantidade de bugs
- **Gráfico 5:** Scatterplot de horas de retrabalho vs satisfação do cliente

### Bloco 4 — Inferência Estatística (Seções 3.5 e 3.6)
- **Intervalo de Confiança (95%)** para o custo real médio
- **Intervalo de Confiança (95%)** para a nota média de satisfação
- **Teste t de Welch 1:** Satisfação — Metodologia Ágil vs Tradicional
- **Teste t de Welch 2:** Atraso médio — Equipe Sigma vs Equipe Gamma

---

## 📤 Saídas do Código

### Informações Gerais
```
Total de Observações Mapeadas: 220
```

### Resumo Estatístico das Variáveis Numéricas
```
                             count    mean     std    min     50%     max
experiencia_media_anos       220    4.28    1.45    0.80    4.30    9.10
duracao_planejada_dias       220  127.94   56.70   35.00  121.50  303.00
duracao_real_dias            220  145.47   70.73   28.00  136.00  381.00
atraso_dias                  220   17.54   22.15  -34.00   16.00  111.00
horas_extras                 220   96.56   56.76    0.00   88.60  290.90
bugs_total                   220   30.77   17.39    0.00   29.00   86.00
bugs_criticos                220    4.75    4.00    0.00    4.00   17.00
retrabalho_horas             220  161.98   83.89    0.00  160.00  421.00
custo_estimado_mil           220  245.01  132.21   68.90  220.85  672.10
custo_real_mil               220  309.82  162.23   68.30  280.20  784.90
satisfacao_cliente           220    6.29    1.80    1.10    6.40    9.40
```

### Desempenho Médio por Equipe
```
  Equipe   Custo Médio (R$mil)   Atraso Médio (dias)   Bugs Médios   Satisfação
  Alpha         271.16                14.82               28.00          6.41
  Beta          305.90                21.34               30.12          6.25
  Delta         342.75                12.91               32.46          6.26
  Gamma         259.43                13.90               28.13          6.63  ✅ melhor
  Omega         309.25                17.69               30.06          6.51
  Sigma         372.85                23.97               35.97          5.64  ❌ pior
```

### Impacto da Metodologia
```
  Metodologia   Atraso Médio (dias)   Satisfação Média   Qtd Projetos
  Ágil               11.37                 6.73              97   ✅
  Híbrida            16.65                 6.28              48
  Tradicional        26.08                 5.72              75   ❌
```

### Taxa de Entrega no Prazo
```
Não: 80.45%
Sim: 19.55%
```

### Distribuição por Porte do Projeto
```
Médio      97
Pequeno    89
Grande     34
```

### Distribuição por Equipe
```
Beta     41
Gamma    39
Omega    36
Sigma    36
Delta    35
Alpha    33
```

### Intervalos de Confiança (95%)
```
IC Custo Real Médio:  R$ 288,26 mil  a  R$ 331,37 mil
IC Satisfação Média:  6,05           a  6,53
```

### Testes de Hipóteses
```
Teste 1 — Satisfação Ágil > Tradicional
  Estatística t: 3.6754
  p-valor:       0.000165  → Rejeita H0 ✅ (p < 0.05)

Teste 2 — Atraso Sigma > Gamma
  Estatística t: 1.7027
  p-valor:       0.047177  → Rejeita H0 ✅ (p < 0.05)
```

---

## 🗂️ Gráficos Gerados

| Arquivo | Descrição |
|---|---|
| `matriz_correlacao.png` | Heatmap de correlação de Pearson entre variáveis operacionais |
| `scatterplot_experiencia_bugs.png` | Experiência da equipe vs quantidade de defeitos |
| `scatterplot_retrabalho_satisfacao.png` | Horas de retrabalho vs satisfação do cliente |

> Os demais gráficos (boxplot e scatterplot de custos) são exibidos em tela mas não salvos em arquivo.

---

## 📚 Bibliotecas Utilizadas

| Biblioteca | Uso |
|---|---|
| `pandas` | Manipulação e análise da base de dados |
| `numpy` | Cálculos numéricos e estatísticos |
| `matplotlib` | Geração de gráficos |
| `seaborn` | Visualizações estatísticas (heatmap, boxplot, scatterplot) |
| `scipy.stats` | Intervalos de confiança e testes de hipóteses |
| `openpyxl` | Leitura do arquivo Excel |
