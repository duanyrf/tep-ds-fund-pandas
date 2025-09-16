# Data Science com Pandas - Fundamentos

---

## 📋 Funções Básicas do Pandas

| Função | Descrição |
|--------|-----------|
| `pd.read_csv()` | Lê arquivos CSV e os transforma em um DataFrame. |
| `pd.read_excel()` | Lê arquivos Excel (`.xlsx`) e os transforma em um DataFrame. |
| `df.head()` | Exibe as primeiras 5 linhas do DataFrame. |
| `df.tail()` | Exibe as últimas 5 linhas do DataFrame. |
| `df['coluna']` | Seleciona uma coluna específica como uma Series. |
| `df[['coluna1', 'coluna2']]` | Seleciona múltiplas colunas como um novo DataFrame. |
| `df[coluna] > valor` | Cria uma série booleana para aplicar filtros. |
| `df[condição]` | Aplica um filtro ao DataFrame com base em uma condição booleana. |
| `df['nova_coluna'] = ...` | Cria uma nova coluna com base em cálculos ou transformações. |
| `df.drop('coluna', axis=1)` | Remove uma coluna do DataFrame. |
| `df.info()` | Mostra informações gerais sobre o DataFrame (tipos de dados, valores nulos, etc). |
| `df.describe()` | Retorna estatísticas descritivas das colunas numéricas. |
| `df['coluna'].sum()` | Soma os valores da coluna. |
| `df['coluna'].mean()` | Calcula a média dos valores da coluna. |
| `df['coluna'].median()` | Retorna a mediana dos valores da coluna. |
| `df['coluna'].max()` | Retorna o maior valor da coluna. |
| `df['coluna'].min()` | Retorna o menor valor da coluna. |
| `df.dropna()` | Remove linhas com valores nulos. |
| `df.dropna(subset=['coluna'])` | Remove linhas com valores nulos apenas em colunas específicas. |
| `df['coluna'].fillna(valor)` | Preenche valores nulos com um valor específico. |
| `df['coluna'] = df['coluna'].astype(tipo)` | Converte o tipo de dados da coluna. |
| `df['coluna'].value_counts()` | Conta a frequência de cada valor único na coluna. |
| `df.groupby('coluna')` | Agrupa os dados por valores únicos de uma coluna. |
| `df.groupby('coluna').mean()` | Calcula a média para cada grupo. |
| `df.groupby('coluna').sum()` | Soma os valores para cada grupo. |
| `df.groupby('coluna').max()` | Retorna o maior valor de cada grupo. |
| `df.sort_values(by='coluna')` | Ordena os dados com base em uma coluna. |
| `df.sort_values(by='coluna', ascending=False)` | Ordena os dados em ordem decrescente. |
| `pd.merge(df1, df2)` | Junta dois DataFrames com base em colunas comuns. |
| `pd.concat([df1, df2], ignore_index=True)` | Empilha dois DataFrames verticalmente. |
| `df.to_csv('arquivo.csv')` | Exporta o DataFrame para um arquivo CSV. |
| `df.to_excel('arquivo.xlsx')` | Exporta o DataFrame para um arquivo Excel. |

---

## 📚 Análise de Dados Educacionais com Pandas

### Cenário Simnples

Imagine que temos um arquivo chamado `alunos.csv` com dados de estudantes de uma escola ou universidade. Ele pode conter colunas como:

- `nome`
- `idade`
- `nota_final`
- `frequencia`
- `turma`
- `aprovado` (sim/não)

Aqui está um roteiro prático para analisar esses dados com Pandas:

#### 1. **Importar bibliotecas e carregar os dados**
```python
import pandas as pd

df = pd.read_csv('alunos.csv')
print(df.head())
```

#### 2. **Explorar os dados**
```python
print(df.info())        # Verifica tipos e nulos
print(df.describe())    # Estatísticas das notas e frequências
```

#### 3. **Filtrar alunos com baixo desempenho**
```python
# Alunos com nota abaixo de 6
df_baixa_nota = df[df['nota_final'] < 6]

# Alunos com frequência abaixo de 75%
df_baixa_freq = df[df['frequencia'] < 75]
```

#### 4. **Criar nova coluna: situação final**
```python
df['situacao'] = df.apply(
    lambda x: 'Reprovado' if x['nota_final'] < 6 or x['frequencia'] < 75 else 'Aprovado',
    axis=1
)
```

#### 5. **Limpar dados**
```python
# Preencher notas faltantes com média da turma
media_nota = df['nota_final'].mean()
df['nota_final'] = df['nota_final'].fillna(media_nota)
```

#### 6. **Agrupar por turma**
```python
# Média de notas por turma
media_por_turma = df.groupby('turma')['nota_final'].mean()

# Taxa de aprovação por turma
taxa_aprovacao = df.groupby('turma')['aprovado'].value_counts(normalize=True).unstack()
```

#### 7. **Ordenar alunos por desempenho**
```python
df_ordenado = df.sort_values(by='nota_final', ascending=False)
```

#### 8. **Exportar relatório**
```python
df.to_csv('relatorio_final_alunos.csv', index=False)
```
---

### Cenário mais Complexo

Vamos transformar nossa análise educacional em algo mais robusto e realista, incluindo dados de **professores**, **disciplinas** e **avaliações**. Isso nos permite responder perguntas como:

- Qual professor tem a maior média de notas?
- Quais disciplinas têm maior taxa de reprovação?
- Como os alunos estão se saindo em diferentes turmas e matérias?

#### 🧠 Estrutura dos dados

#### 📄 Arquivos simulados:
- `alunos.csv`: nome, idade, turma, disciplina, nota_final, frequência
- `professores.csv`: id_professor, nome_professor, disciplina
- `avaliacoes.csv`: id_avaliacao, aluno, disciplina, nota, tipo_avaliacao (prova, trabalho, etc)

---

### 🛠️ Etapas da análise com Pandas

#### 1. **Importar bibliotecas e arquivos**
```python
import pandas as pd

alunos = pd.read_csv('alunos.csv')
professores = pd.read_csv('professores.csv')
avaliacoes = pd.read_csv('avaliacoes.csv')
```

#### 2. **Unir dados de alunos com professores**
```python
# Supondo que 'disciplina' seja a chave comum
dados_completos = pd.merge(alunos, professores, on='disciplina')
```

#### 3. **Analisar desempenho por disciplina e professor**
```python
# Média de notas por disciplina
media_por_disciplina = dados_completos.groupby('disciplina')['nota_final'].mean()

# Média de notas por professor
media_por_professor = dados_completos.groupby('nome_professor')['nota_final'].mean()
```

#### 4. **Taxa de reprovação por disciplina**
```python
dados_completos['situacao'] = dados_completos.apply(
    lambda x: 'Reprovado' if x['nota_final'] < 6 or x['frequencia'] < 75 else 'Aprovado',
    axis=1
)

reprovacoes = dados_completos.groupby('disciplina')['situacao'].value_counts(normalize=True).unstack()
```

#### 5. **Análise detalhada das avaliações**
```python
# Média por tipo de avaliação
media_por_tipo = avaliacoes.groupby('tipo_avaliacao')['nota'].mean()

# Média por aluno e disciplina
media_aluno_disciplina = avaliacoes.groupby(['aluno', 'disciplina'])['nota'].mean().reset_index()
```

#### 6. **Combinar avaliações com dados de alunos**
```python
avaliacoes_com_alunos = pd.merge(avaliacoes, alunos, left_on='aluno', right_on='nome')
```

#### 7. **Exportar relatório final**
```python
dados_completos.to_csv('relatorio_educacional.csv', index=False)
```
---

### 🔧 Geração do Dataset

Vamos criar uma tabela fictícia com 1000 registros simulando um cenário educacional. A estrutura será baseada nos arquivo simulados, contendo as colunas alunos, disciplinas, professores e avaliações. Aqui está uma amostra da estrutura que vou gerar:

#### 🧾 Estrutura da tabela `avaliacoes.csv`

| aluno_id | nome_aluno     | idade | turma | disciplina       | professor         | tipo_avaliacao | nota | frequencia (%) |
|----------|----------------|-------|--------|------------------|-------------------|----------------|------|----------------|
| 001      | Ana Beatriz    | 17    | 2A     | Matemática       | Prof. Ricardo     | Prova          | 8.5  | 92             |
| 002      | João Pedro     | 18    | 3B     | História         | Profª. Camila     | Trabalho       | 6.0  | 85             |
| 003      | Lucas Martins  | 16    | 1C     | Física           | Prof. Eduardo     | Prova          | 7.2  | 78             |
| ...      | ...            | ...   | ...    | ...              | ...               | ...            | ...  | ...            |

#### 🔧 Geração dos dados
A tabela terá:
- 1000 alunos fictícios com nomes variados
- Idades entre 15 e 22 anos
- Turmas como “1A”, “2B”, “3C” etc.
- Disciplinas como Matemática, Português, História, Física, Química, Biologia, Geografia
- Professores atribuídos por disciplina
- Tipos de avaliação: Prova, Trabalho, Projeto, Seminário
- Notas entre 0 e 10 (com distribuição realista)
- Frequência entre 50% e 100%

#### Código Python para a criação do dataset

```python
import pandas as pd
import random

# Dados base
nomes = ['Ana', 'João', 'Lucas', 'Mariana', 'Pedro', 'Beatriz', 'Carlos', 'Fernanda', 'Rafael', 'Juliana']
sobrenomes = ['Silva', 'Souza', 'Oliveira', 'Martins', 'Costa', 'Lima', 'Alves', 'Pereira', 'Gomes', 'Barros']
disciplinas = {
    'Matemática': 'Prof. Ricardo',
    'Português': 'Profª. Aline',
    'História': 'Profª. Camila',
    'Física': 'Prof. Eduardo',
    'Química': 'Profª. Vanessa',
    'Biologia': 'Prof. Marcelo',
    'Geografia': 'Profª. Renata'
}
tipos_avaliacao = ['Prova', 'Trabalho', 'Projeto', 'Seminário']
turmas = ['1A', '1B', '2A', '2B', '3A', '3B']

# Gerar dados
dados = []
for i in range(1000):
    nome = f"{random.choice(nomes)} {random.choice(sobrenomes)}"
    idade = random.randint(15, 22)
    turma = random.choice(turmas)
    disciplina = random.choice(list(disciplinas.keys()))
    professor = disciplinas[disciplina]
    tipo = random.choice(tipos_avaliacao)
    nota = round(random.uniform(0, 10), 1)
    frequencia = random.randint(50, 100)
    dados.append([i+1, nome, idade, turma, disciplina, professor, tipo, nota, frequencia])

# Criar DataFrame e salvar
df = pd.DataFrame(dados, columns=[
    'aluno_id', 'nome_aluno', 'idade', 'turma', 'disciplina',
    'professor', 'tipo_avaliacao', 'nota', 'frequencia (%)'
])
df.to_csv('avaliacoes.csv', index=False)
```

---

### 👓 Enriquecimento da Análise

Vamos enriquecer ainda mais a tabela fictícia de avaliações educacionais incluindo as variáveis **gênero** e **semestre letivo**. Isso permitirá análises como:

- Diferenças de desempenho entre gêneros
- Evolução das notas ao longo dos semestres
- Comparações entre turmas e disciplinas em diferentes períodos

#### 🧾 Estrutura atualizada da tabela `avaliacoes.csv`

| aluno_id | nome_aluno     | gênero | idade | turma | semestre | disciplina       | professor         | tipo_avaliacao | nota | frequencia (%) |
|----------|----------------|--------|-------|--------|----------|------------------|-------------------|----------------|------|----------------|
| 001      | Ana Beatriz    | F      | 17    | 2A     | 2023.1   | Matemática       | Prof. Ricardo     | Prova          | 8.5  | 92             |
| 002      | João Pedro     | M      | 18    | 3B     | 2023.2   | História         | Profª. Camila     | Trabalho       | 6.0  | 85             |
| 003      | Lucas Martins  | M      | 16    | 1C     | 2024.1   | Física           | Prof. Eduardo     | Prova          | 7.2  | 78             |
| ...      | ...            | ...    | ...   | ...    | ...      | ...              | ...               | ...            | ...  | ...            |

#### 🧪 Código Python para gerar os dados com as novas variáveis

```python
import pandas as pd
import random

# Dados base
nomes = ['Ana', 'João', 'Lucas', 'Mariana', 'Pedro', 'Beatriz', 'Carlos', 'Fernanda', 'Rafael', 'Juliana']
sobrenomes = ['Silva', 'Souza', 'Oliveira', 'Martins', 'Costa', 'Lima', 'Alves', 'Pereira', 'Gomes', 'Barros']
generos = ['M', 'F']
disciplinas = {
    'Matemática': 'Prof. Ricardo',
    'Português': 'Profª. Aline',
    'História': 'Profª. Camila',
    'Física': 'Prof. Eduardo',
    'Química': 'Profª. Vanessa',
    'Biologia': 'Prof. Marcelo',
    'Geografia': 'Profª. Renata'
}
tipos_avaliacao = ['Prova', 'Trabalho', 'Projeto', 'Seminário']
turmas = ['1A', '1B', '2A', '2B', '3A', '3B']
semestres = ['2023.1', '2023.2', '2024.1', '2024.2']

# Gerar dados
dados = []
for i in range(1000):
    nome = f"{random.choice(nomes)} {random.choice(sobrenomes)}"
    genero = random.choice(generos)
    idade = random.randint(15, 22)
    turma = random.choice(turmas)
    semestre = random.choice(semestres)
    disciplina = random.choice(list(disciplinas.keys()))
    professor = disciplinas[disciplina]
    tipo = random.choice(tipos_avaliacao)
    nota = round(random.uniform(0, 10), 1)
    frequencia = random.randint(50, 100)
    dados.append([i+1, nome, genero, idade, turma, semestre, disciplina, professor, tipo, nota, frequencia])

# Criar DataFrame e salvar
df = pd.DataFrame(dados, columns=[
    'aluno_id', 'nome_aluno', 'gênero', 'idade', 'turma', 'semestre',
    'disciplina', 'professor', 'tipo_avaliacao', 'nota', 'frequencia (%)'
])
df.to_csv('avaliacoes.csv', index=False)
```

---
