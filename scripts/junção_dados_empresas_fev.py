from processamento_dados import Dados

def main(path_json, path_csv,key_mapping):
    dados_empresa_A = Dados.leitura_dados(path_json, 'json')
    dados_empresa_B = Dados.leitura_dados(path_csv, 'csv')

    dados_empresa_B.rename_columns(key_mapping)

    dados_juncao = Dados.join(dados_empresa_A, dados_empresa_B)

    path_dados_combinados = 'data_processed/dados_combinados.csv'

    dados_juncao.save_datas(path_dados_combinados)
    print(f"Os dados estão salvos em: {path_dados_combinados}")

if __name__ == "__main__":
    nvs_nomes_colunas = {'Nome do Item': 'Nome do Produto',
                'Classificação do Produto': 'Categoria do Produto',
                'Valor em Reais (R$)': 'Preço do Produto (R$)',
                'Quantidade em Estoque': 'Quantidade em Estoque',
                'Nome da Loja': 'Filial',
                'Data da Venda': 'Data da Venda'}
    main(path_json='data_raw/dados_empresaA.json',path_csv='data_raw/dados_empresaB.csv',key_mapping=nvs_nomes_colunas)