import os
import sys

# Lista com os nomes dos meses
meses = [
    "01-Janeiro", "02-Fevereiro", "03-Março", "04-Abril",
    "05-Maio", "06-Junho", "07-Julho", "08-Agosto",
    "09-Setembro", "10-Outubro", "11-Novembro", "12-Dezembro"
]

def criar_pastas_mensais(diretorio_base):
    if not os.path.isdir(diretorio_base):
        print(f"Erro: O caminho '{diretorio_base}' não existe.")
        return

    for mes in meses:
        caminho_completo = os.path.join(diretorio_base, mes)
        try:
            os.makedirs(caminho_completo, exist_ok=True)
            print(f"Pasta '{caminho_completo}' criada com sucesso.")
        except Exception as e:
            print(f"Erro ao criar a pasta '{mes}': {e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python criar_pastas.py <caminho_do_diretorio>")
    else:
        caminho = sys.argv[1]
        criar_pastas_mensais(caminho)
