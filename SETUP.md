# 🛠️ Guia de Configuração e Aprendizado - Machine Learning

Este documento detalha as etapas técnicas para replicar o ambiente de estudos e desenvolvimento utilizado neste repositório.

## 🐍 1. Gerenciamento de Ambiente (Python)
Utilizamos um ambiente virtual para garantir que as bibliotecas de estudo não interfiram em outros projetos.
* **Criação:** `python -m venv venv`
* **Ativação:** `.\venv\Scripts\Activate` (Windows)

## 📦 2. Bibliotecas Instaladas
O kit de ferramentas focado em Ciência de Dados e Machine Learning:
* `pandas` & `numpy`: Manipulação e cálculo de dados.
* `matplotlib` & `seaborn`: Visualização estatística.
* `scikit-learn`: Modelagem de Machine Learning.
* `ipykernel`: Suporte para Jupyter Notebooks no VS Code.

## 🐙 3. Comandos Essenciais do Git (Cheat Sheet)
Para manter o portfólio atualizado no GitHub:
* `git add .` : Prepara as alterações.
* `git commit -m "descrição"` : Salva o progresso localmente.
* `git push` : Sobe as alterações para o servidor.

## 📂 4. Estrutura do Projeto
* `data/`: Datasets brutos (`/raw`) e processados (`/processed`).
* `notebooks/`: Análises exploratórias e estudos dos livros.
* `src/`: Scripts Python definitivos e lógica de modelos.