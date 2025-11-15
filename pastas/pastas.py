import os
import shutil

pasta = input("Digite a pasta raiz que deseja retirar os arquivos: ")
destino = input("Digite o destino da transferência: ")

for root, dirs, files in os.walk(pasta, topdown=False):
    for file in files:
        origem = os.path.join(root, file)
        destino_final = os.path.join(destino, file)

        # Se já existe arquivo com o mesmo nome -> renomeia como duplicado
        if os.path.exists(destino_final):
            nome, ext = os.path.splitext(file)
            novo_nome = f"{nome}_(1){ext}"
            destino_final = os.path.join(destino, novo_nome)

        shutil.move(origem, destino_final)
        print(f"Transferindo {origem} -> {destino_final}")

print("Transferência concluída")