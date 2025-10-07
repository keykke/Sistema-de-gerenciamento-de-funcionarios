# Sistema de Gerenciamento Básico de Funcionários

## Descrição do Projeto

Este projeto, desenvolvido como um trabalho em meu curso de SI, é um **sistema de cadastro e consulta de funcionários** implementado em **Python**. Ele simula operações básicas de um sistema CRUD (Create, Read, Update, Delete - neste caso, Cadastro, Consulta e Remoção) usando estruturas de dados simples (listas e dicionários).

O código foi desenvolvido como exercício prático durante a disciplina de Programação Estruturada para aplicar conceitos de:
* Estruturas de repetição (`while`, `for`).
* Estruturas de dados (listas e dicionários).
* Tratamento de exceções (`try-except`).
* Modularização de código através de **funções**.

## Funcionalidades Principais

O sistema oferece um menu interativo com as seguintes opções:

* **Cadastrar Funcionário:** Permite a inserção de novos funcionários com Nome, Setor e Salário. Um ID é gerado automaticamente (`id_global`).
* **Consultar Funcionários:** Oferece 3 opções de consulta:
    1.  Listar todos os funcionários cadastrados.
    2.  Buscar por ID específico.
    3.  Buscar por Setor.
* **Remover Funcionário:** Permite a exclusão de um registro a partir do ID do funcionário.

## Tecnologias Utilizadas

O projeto foi desenvolvido inteiramente com:
| **Linguagem** | Python 3.13 |

## Como Executar o Código

Para rodar este script simples em sua máquina, siga os passos abaixo:

1.  **Clone o Repositório:**
    ```bash
    git clone https://github.com/keykke/Sistema-de-gerenciamento-de-funcionarios.git
    cd Sistema-de-gerenciamento-de-funcionarios
    ```

2.  **Execute o Script:**
    Como o projeto não possui dependências externas, basta executar o arquivo Python diretamente:
    ```bash
    python Cadastro-funcionarios.py
    ```

---

## Status do Projeto

✅ **Concluído**