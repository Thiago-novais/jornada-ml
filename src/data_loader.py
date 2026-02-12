import pandas as pd
import os

def carregar_dados_projeto(nome_arquivo):
    """
    Função para carregar dados da pasta data/raw de forma automatizada.
    Ideal para manter o padrão em projetos de Machine Learning.
    """
    # Identifica o diretório onde o script está rodando
    diretorio_atual = os.getcwd()
    
    # Constrói o caminho completo: jornada-ml/data/raw/nome_do_seu_arquivo.csv
    caminho_completo = os.path.join(diretorio_atual, 'data', 'raw', nome_arquivo)
    
    try:
        # O sep=None faz o Pandas tentar identificar se o CSV usa vírgula ou ponto e vírgula
        df = pd.read_csv(caminho_completo, sep=None, engine='python')
        print(f"✅ Sucesso: {nome_arquivo} carregado!")
        print(f"📊 Shape: {df.shape[0]} linhas e {df.shape[1]} colunas.")
        return df
    
    except FileNotFoundError:
        print(f"❌ Erro: O arquivo '{nome_arquivo}' não foi encontrado na pasta data/raw.")
        return None
    except Exception as e:
        print(f"⚠️ Ocorreu um erro inesperado: {e}")
        return None