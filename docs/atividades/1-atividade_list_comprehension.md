### **Desafios de Prática com *List Comprehension* (10 questões)**

-----

#### **Questão 1 de 10 (Nível: Fácil)**

**Título:** Padronização de Categorias

  * **Contexto:** Você recebeu uma lista de categorias de produtos de um e-commerce, mas os dados vieram todos em letras minúsculas. Para padronizar, você precisa criar uma nova lista com todas as categorias em letras maiúsculas.
    ```python
    categorias = ["eletrônicos", "livros", "casa e decoração", "esportes", "moda"]
    ```
  * **Objetivo:** Crie uma lista chamada `categorias_maiusculas` usando *List Comprehension*. A nova lista deve conter cada categoria da lista original, mas convertida para maiúsculas.
  * **O que você vai praticar:** Aplicar um método de string (`.upper()`) a cada item de uma lista durante a sua criação.

#### **Questão 2 de 10 (Nível: Fácil)**

**Título:** Extração de Iniciais

  * **Contexto:** Você tem uma lista com nomes de cidades do Piauí. Seu objetivo é criar uma nova lista contendo apenas a primeira letra de cada cidade.
    ```python
    cidades_pi = ["Teresina", "Parnaíba", "Picos", "Floriano", "Campo Maior"]
    ```
  * **Objetivo:** Usando *List Comprehension*, crie uma lista chamada `iniciais` que contenha o primeiro caractere de cada nome de cidade da lista original.
  * **O que você vai praticar:** Acessar um elemento de uma string por seu índice (lembre-se que o primeiro caractere está no índice `[0]`).

#### **Questão 3 de 10 (Nível: Fácil)**

**Título:** Filtragem de Números Pares

  * **Contexto:** Dada uma lista de números inteiros, você precisa criar uma nova lista que contenha apenas os números que são pares.
    ```python
    numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    ```
  * **Objetivo:** Crie uma lista chamada `pares` usando *List Comprehension* que contenha somente os números pares da lista `numeros`.
  * **O que você vai praticar:** O uso da cláusula `if` para filtrar itens com base em uma condição.
  * **Dica:** Um número é par se o resto da sua divisão por 2 for igual a 0. O operador para "resto da divisão" em Python é o `%` (módulo).

#### **Questão 4 de 10 (Nível: Fácil)**

**Título:** Comprimento das Palavras

  * **Contexto:** Você tem uma frase e a dividiu em uma lista de palavras. Agora, você quer saber o comprimento de cada palavra.
    ```python
    frase = "A inteligência artificial está transformando o mundo"
    palavras = frase.split() # Isso transforma a string em uma lista de palavras
    ```
  * **Objetivo:** Crie uma lista chamada `comprimentos` usando *List Comprehension*. A nova lista deve conter o número de caracteres de cada palavra da lista `palavras`.
  * **O que você vai praticar:** O uso da função `len()` para obter o comprimento de cada item (string) em uma lista.

-----

#### **Questão 5 de 10 (Nível: Moderado)**

**Título:** Bônus para Alunos Aprovados

  * **Contexto:** Você tem uma lista com as notas finais dos alunos de uma disciplina. A direção decidiu dar um bônus de **2.0 pontos** para todos os alunos que foram **aprovados** (nota final maior ou igual a 7.0), para ser usado na próxima matéria.
    ```python
    notas_finais = [8.5, 6.0, 9.8, 5.5, 7.2, 4.9, 10.0]
    ```
  * **Objetivo:** Usando *List Comprehension*, crie uma nova lista chamada `notas_com_bonus` que contenha **apenas as notas dos alunos aprovados**, já com o bônus de 2.0 pontos somado.
  * **O que você vai praticar:** Combinar uma **condição de filtro (`if`)** com uma **operação de transformação (soma)** dentro da mesma *List Comprehension*.

#### **Questão 6 de 10 (Nível: Moderado)**

**Título:** Classificação Climática Simplificada

  * **Contexto:** Dada a lista de temperaturas médias diárias de Teresina, você precisa criar uma nova lista que classifique cada dia como "Quente" ou "Ameno".
    ```python
    temperaturas = [34.5, 31.0, 36.8, 33.2, 30.5, 29.8]
    ```
  * **Objetivo:** Crie uma lista chamada `classificacao_clima` usando *List Comprehension*. Para cada temperatura na lista original, se o valor for **maior que 33.0**, o item correspondente na nova lista deve ser a string `"Quente"`. Caso contrário, deve ser a string `"Ameno"`.
  * **O que você vai praticar:** O uso de uma expressão condicional (operador ternário `if/else`) dentro de uma *List Comprehension*.
  * **Dica:** A sintaxe é `[valor_se_verdadeiro if condicao else valor_se_falso for item in lista]`.

#### **Questão 7 de 10 (Nível: Moderado)**

**Título:** Seleção de Produtos de Alto Valor

  * **Contexto:** Você recebeu dados de um catálogo de produtos no formato de uma lista de dicionários.
    ```python
    catalogo = [
        {"nome": "Smartphone", "preco": 1500.00},
        {"nome": "Fone de Ouvido", "preco": 89.90},
        {"nome": "Notebook", "preco": 3500.00},
        {"nome": "Cadeira Gamer", "preco": 950.00},
        {"nome": "Mousepad", "preco": 45.00}
    ]
    ```
  * **Objetivo:** Usando *List Comprehension*, crie uma lista chamada `produtos_caros` que contenha apenas o **nome** dos produtos cujo preço seja **maior que R$ 500,00**.
  * **O que você vai praticar:** Iterar sobre uma lista de dicionários, acessando valores por suas chaves (`dicionario['chave']`) e aplicando um filtro.

#### **Questão 8 de 10 (Nível: Moderado)**

**Título:** Consolidação de Vendas (Achatamento de Lista)

  * **Contexto:** Você tem uma lista de listas. Cada lista interna representa as vendas individuais (em Reais) de um vendedor durante um dia.
    ```python
    vendas_por_vendedor = [
        [150, 220, 180],  # Vendedor 1
        [300, 120],       # Vendedor 2
        [90, 450, 510]    # Vendedor 3
    ]
    ```
  * **Objetivo:** Crie uma lista única e "achatada" (flat list) chamada `todas_as_vendas` que contenha todas as vendas de todos os vendedores juntas.
  * **O que você vai praticar:** O uso de **laços `for` aninhados** dentro de uma *List Comprehension*.
  * **Dica:** A sintaxe é `[item for lista_interna in lista_principal for item in lista_interna]`.

-----

#### **Questão 9 de 10 (Nível: Complexo)**

**Título:** Matriz Transposta

  * **Contexto:** Em matemática, a transposta de uma matriz é obtida trocando suas linhas por colunas. Você tem uma matriz representada como uma lista de listas.
    ```python
    matriz = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    ```
  * **Objetivo:** Usando *List Comprehension* aninhada, crie a matriz transposta. O resultado esperado é `[[1, 4, 7], [2, 5, 8], [3, 6, 9]]`.
  * **O que você vai praticar:** Laços aninhados e acesso a elementos por índice de forma mais complexa para inverter a estrutura de uma matriz.
  * **Dica:** Pense em como construir cada nova linha. A primeira linha da nova matriz é composta pelos primeiros elementos de cada linha da matriz original (`matriz[0][0]`, `matriz[1][0]`, `matriz[2][0]`).

#### **Questão 10 de 10 (Nível: Complexo)**

**Título:** Pares de um Baralho

  * **Contexto:** Você tem dois baralhos simplificados: um com naipes e outro com valores.
    ```python
    naipes = ["Copas", "Ouros", "Espadas", "Paus"]
    valores = ["Ás", "7", "Rei"]
    ```
  * **Objetivo:** Crie uma lista chamada `baralho_completo` que contenha todas as combinações possíveis de valor e naipe, mas **excluindo** qualquer carta que seja o **"Ás de Espadas"**. O resultado deve ser uma lista de strings, como `["Ás de Copas", "7 de Copas", ..., "Rei de Paus"]`.
  * **O que você vai praticar:** *List Comprehension* com `for` aninhado para gerar combinações (produto cartesiano) e uma condição `if` complexa (usando `and`) para excluir um item específico.