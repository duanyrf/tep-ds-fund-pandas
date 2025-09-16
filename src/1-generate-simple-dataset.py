import random
import pandas as pd
from faker import Faker

fake = Faker("pt_BR")

# Colunas: nome, idade, nota_final, frequencia, turma

turmas = ["1A", "1B", "2A", "2B", "3A", "3B"]
num_registros = 1_000
dados_alunos = []

for i in range(num_registros):
    isMale = random.choice([True, False])

    if isMale:
        nome = fake.name_male()
    else:
        nome = fake.name_female()

    idade = random.randint(14, 17)
    nota_final = round(random.uniform(0, 10), 1)
    frequencia = random.randint(50, 100)
    turma = random.choice(turmas)

    dados_alunos.append(
        [
            nome,
            idade,
            turma,
            nota_final,
            frequencia,
        ]
    )

# Criar Dataframe e salvar CSV
df = pd.DataFrame(
    dados_alunos,
    columns=[
        "nome_aluno",
        "idade",
        "turma",
        "nota_final",
        "frequencia (%)",
    ],
)

df.to_csv("src/datasets/simple_dataset.csv")
