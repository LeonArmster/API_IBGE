# Bibliotecas
import requests
from pprint import pprint
import streamlit as st
import pandas as pd


# Funções
def do_request(url:str, parametros=None)-> dict:
    """
    Função para iterar direto com url
    
    url: endereço da página que fará o requests
    parametros: parametros do requests para filtrar dentro do requests

    return: retorna um dicionário json
    """

    resposta = requests.get(url, params=parametros)

    try:
        resposta.raise_for_status()
    except requests.HTTPError as e:
        print(f'Impossível fazer o requests! Erro: {e}')
        resultado = None
    else:
        resultado = resposta.json()
    
    return resultado




def id_uf()-> dict:
    """
    Função para pegar o id do estado de origem

    return: um dicionario com o id e o estado
    """
    url = f'https://servicodados.ibge.gov.br/api/v1/localidades/estados'

    parametros = {
        'view':'nivelado'
        }

    dados_estado = do_request(url=url, parametros=parametros)

    dict_estado = {}
    for dados in dados_estado:
        id_estado = dados['UF-id']
        nom_estado = dados['UF-nome']
        dict_estado[id_estado] = nom_estado

    return dict_estado


def name_frequency(nome:str)-> dict:
    """
    Função que faz o request e trás as quantidades do nome digitado por decada

    nome: string com o nome da pessoa que deseja ser buscado

    return: um dicionario com os dados da quantidade por decada
    """

    url = f'https://servicodados.ibge.gov.br/api/v2/censos/nomes/{nome}'

    frequency_date = do_request(url=url)

    if not frequency_date:
        return {}

    dict_frequency = {}

    for dados in frequency_date[0]['res']:
        decada = dados['periodo']
        quantidade = dados['frequencia']
        dict_frequency[decada] = quantidade 
    return dict_frequency



def main():
    "Função que fará a configuração do nome buscado para o streamlit"

    # Titulo do datafrmae
    st.title('Web app nomes')
    st.write('Dados do IBGE (https://servicodados.ibge.gov.br/api/docs/nomes?versao=2)')
    
    # Busca o nome
    nome = st.text_input('Consulte um nome')

    # Se não achar o nome o streamlit não funcionará
    if not nome:
        st.stop()
    
    dict_decadas = name_frequency(nome)

    if not dict_decadas:
        st.warning(f'Nenhum dado encontrado para o nome {nome}')
        st.stop()

    df = pd.DataFrame.from_dict(dict_decadas, orient="index")

    col1, col2 = st.columns([0.3, 0.7])

    with col1:
        st.write('Frequência por década')
        st.dataframe(df)

    with col2:
        st.write('Evolução por década')
        st.line_chart(df)


if __name__ == '__main__':
    main()