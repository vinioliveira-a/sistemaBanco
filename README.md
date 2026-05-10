# Sistema de Fila de Banco com Prioridade

## Descrição do Projeto

Este projeto em Python simula um sistema de fila de atendimento para um banco, incorporando a funcionalidade de atendimento prioritário para clientes idosos. O objetivo é demonstrar a aplicação de estruturas de dados como **listas** e **dicionários** na resolução de um problema prático do mundo real, conforme proposto em uma atividade acadêmica de Estruturas de Dados.

## Funcionalidades

O sistema oferece as seguintes opções:

*   **Adicionar Cliente na Fila**: Permite que um novo cliente entre na fila. O sistema solicita o nome e a idade do cliente e gera uma senha automaticamente. Clientes com 60 anos ou mais são automaticamente direcionados para a fila prioritária.
*   **Chamar Próximo Cliente**: Realiza a chamada do próximo cliente para atendimento. A prioridade é dada à fila prioritária; somente se esta estiver vazia, clientes da fila normal são chamados.
*   **Mostrar Fila Atual**: Exibe o estado atual das filas, separando clientes prioritários e normais.
*   **Sair**: Encerra a execução do programa.

## Tecnologias Utilizadas

*   **Python**: Linguagem de programação principal.
*   **Listas**: Utilizadas para gerenciar as filas de clientes (fila normal e fila prioritária).
*   **Dicionários**: Empregados para armazenar os dados de cada cliente (nome, idade, senha).

## Estrutura do Código

O código é estruturado em um loop principal que apresenta um menu de opções ao usuário. As operações de adicionar e chamar clientes manipulam duas listas (`filaNormal` e `filaPrioritaria`), onde cada elemento da lista é um dicionário contendo as informações do cliente. A lógica de prioridade é implementada verificando a idade do cliente ao ser adicionado à fila.

## Como Executar Localmente

Para executar este projeto, siga os passos abaixo:

1.  Certifique-se de ter o Python instalado em sua máquina.
2.  Clone o repositório para a sua máquina local:
    ```bash
    git clone https://github.com/vinioliveira-a/sistemaBanco.git
    ```
3.  Acesse a pasta do projeto:
    ```bash
    cd sistemaBanco
    ```
4.  Execute o comando:
    ```bash
    python sistemaBanco.py
    ```
5.  Siga as instruções do menu interativo no terminal.