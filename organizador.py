import os
from tkinter.filedialog import askdirectory

caminho = askdirectory(title='Selecione uma pasta: ')

arquivos = os.listdir(caminho)

locais = {
    'planilhas': ['.xlsx', '.csv', '.xls', '.XLSX'],
    'pdfs': ['.pdf', '.PDF'],
    'emails': ['.msg'],
    'documentos': ['.doc', '.docx', '.txt', '.TXT'],
    'certificados': ['.cer']
    
}

for arquivo in arquivos:
    nome, extensao = os.path.splitext(f'{caminho}/{arquivo}')
    for pasta in locais:
        if extensao in locais[pasta]:
            if not os.path.exists(f'{caminho}/{pasta}'):
                os.mkdir(f'{caminho}/{pasta}')
            os.rename(f'{caminho}/{arquivo}', f'{caminho}/{pasta}/{arquivo}')