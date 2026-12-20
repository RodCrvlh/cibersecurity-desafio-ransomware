import os
import pyaes
from pathlib import Path


def encrypt(file_name):
    ## abrir o arquivo a ser criptografado
    file = open(file_name, "rb")
    file_data = file.read()
    file.close()

    ## remover o arquivo
    os.remove(file_name)

    ## chave de criptografia
    key = b"testeransomwares"
    aes = pyaes.AESModeOfOperationCTR(key)

    ## criptografar o arquivo
    crypto_data = aes.encrypt(file_data)

    ## salvar o arquivo criptografado
    new_file = file_name 
    new_file = open(f'{new_file}','wb')
    new_file.write(crypto_data)
    new_file.close()

def decrypt(file_name):

    ## abrir o arquivo criptografado
    file = open(file_name, "rb")
    file_data = file.read()
    file.close()

    ## chave para descriptografia
    key = b"testeransomwares"
    aes = pyaes.AESModeOfOperationCTR(key)
    decrypt_data = aes.decrypt(file_data)

    ## remover o arquivo criptografado
    os.remove(file_name)

    ## criar o arquivo descriptografado
    new_file = file_name 
    new_file = open(f'{new_file}', "wb")
    new_file.write(decrypt_data)
    new_file.close()

def prompt_existing_file(default: str = "teste.txt") -> str:
    while True:
        raw = input(f"Escreva o nome do arquivo (padrão '{default}'): ").strip()
        file_name = raw or default
        path = Path(file_name)

        if path.is_file():
            return str(path)

        print(f"Arquivo '{file_name}' não encontrado ou não é um arquivo válido.")
        retry = input("Tentar novamente? (s/n): ").strip().lower()
        if retry != "s":
            return ""
        
def main():
    while True:

        print("Bem-vindo ao programa de criptografia e descriptografia!")
        print("Este programa permite criptografar e descriptografar arquivos usando AES.")
        print("Digite o nome do arquivo que deseja criptografar ou descriptografar (por padrão, 'teste.txt').")

        file_name = prompt_existing_file()
        if not file_name:
            print("Nenhum arquivo válido fornecido. Saindo do programa.")
            break

        print("Escolha uma opção:")
        print("1 - Criptografar")
        print("2 - Descriptografar")
        print("3 - Visualizar conteúdo do arquivo")
        print("4 - Sair")
        choice = input("Digite sua escolha (1, 2, 3 ou 4): ")
        if choice == "1":
            encrypt(file_name)
            print("Arquivo criptografado com sucesso!")
        elif choice == "2":
            decrypt(file_name)
            print("Arquivo descriptografado com sucesso!")
        elif choice == "3":
            print("Visualizando conteúdo do arquivo...")
            with open(file_name, "r") as f:
                print(f.read())
        elif choice == "4":
            print("Saindo...")
            break
        else:
            print("Opção inválida. Por favor, escolha 1, 2, 3 ou 4.")

if __name__ == "__main__":
    main()