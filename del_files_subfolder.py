import os

def excluir_arquivos_subpastas(pasta_raiz):
    if not os.path.exists(pasta_raiz):
        print(f"A pasta {pasta_raiz} não existe.")
        return
    
    log_path = os.path.join(pasta_raiz, "log_exclusao.txt")
    
    with open(log_path, "w") as log_file:
        for raiz, subpastas, arquivos in os.walk(pasta_raiz):
            for arquivo in arquivos:
                caminho_arquivo = os.path.join(raiz, arquivo)
                try:
                    os.remove(caminho_arquivo)
                    log_file.write(f"Arquivo removido: {caminho_arquivo}\n")
                except Exception as e:
                    log_file.write(f"Erro ao remover {caminho_arquivo}: {e}\n")

if __name__ == "__main__":
    caminho_pasta = input("Informe o caminho da pasta raiz: ")
    excluir_arquivos_subpastas(caminho_pasta)
