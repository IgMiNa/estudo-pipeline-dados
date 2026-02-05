import json
import csv

class Dados:
    def __init__(self, dados):
        self.__dados = dados
        self.__nome_colunas = self.__get_columns()
        self.__qtd_linhas = self.__size_data()

    def get_dados(self):
        return self.__dados
    
    def get_nome_colunas(self):
        return self.__nome_colunas
    
    def get_qtd_linhas(self):
        return self.__qtd_linhas

    def __leitura_json(path):
        dados_json = []
        with open(path, 'r') as file:
            dados_json = json.load(file)

        return dados_json    
    
    def __leitura_csv(path):
        dados_csv = []
        with open(path, 'r') as file:
            spamreader = csv.DictReader(file, delimiter=',')
            for row in spamreader:
                dados_csv.append(row)

        return dados_csv

    @classmethod
    def leitura_dados(cls,path,tipo_dados):
        dados = []

        if tipo_dados == 'csv':
            dados = cls.__leitura_csv(path)
        
        elif tipo_dados == 'json':
            dados = cls.__leitura_json(path)

        return cls(dados)
    
    def __get_columns(self):
        return list(self.__dados[-1].keys())
    
    def rename_columns(self, key_mapping):
        new_dados = []

        for old_dict in self.__dados:
            dict_temp = {}
            for old_key, value in old_dict.items():
                dict_temp[key_mapping[old_key]] = value
            new_dados.append(dict_temp)

        self.__dados = new_dados
        self.__nome_colunas = self.__get_columns()
    
    def __size_data(self):
        return len(self.__dados)
    
    @staticmethod
    def join(dadosA,dadosB):
        combined_list = []
        combined_list.extend(dadosA.get_dados())
        combined_list.extend(dadosB.get_dados())
        
        return Dados(combined_list)
    
    def __transform_data_table(self):
        dados_combinados = [self.__nome_colunas]

        for row in self.__dados:
            linha = []
            for coluna in self.__nome_colunas:
                linha.append(row.get(coluna, "Indisponível"))
            dados_combinados.append(linha)

        return dados_combinados
    
    def save_datas(self,path):
        dados_combinados = self.__transform_data_table()

        with open(path, 'w') as file:
            writer = csv.writer(file)
            writer.writerows(dados_combinados)

