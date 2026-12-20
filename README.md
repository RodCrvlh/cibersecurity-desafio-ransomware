# AES File Cipher (CLI em Python)

Script interativo de linha de comando (CLI) para criptografar, descriptografar e visualizar o conteúdo de arquivos usando **AES em modo CTR** com a biblioteca `pyaes`, incluindo validação de existência de arquivo via `pathlib.Path.is_file()`.

## Funcionalidades

- **Validação de arquivo existente (`prompt_existing_file`):** solicita o nome do arquivo (padrão `teste.txt`), verifica se é um arquivo regular (`is_file()`) e permite tentar novamente ou encerrar.

- **Criptografia (`encrypt`):** lê o arquivo em modo binário (`rb`), remove o arquivo original, aplica `AESModeOfOperationCTR` com chave fixa de 16 bytes e sobrescreve o mesmo caminho com os bytes cifrados.

- **Descriptografia (`decrypt`):** lê o arquivo cifrado em modo binário (`rb`), remove o arquivo cifrado, reverte `AESModeOfOperationCTR` com a mesma chave e grava o conteúdo recuperado no mesmo caminho.

- **Visualização (`main` - opção `3`):** abre o arquivo em modo texto (`r`) e imprime o conteúdo no terminal.

- **Fluxo em loop (`main`):** permite executar operações em sequência até escolher `4 - Sair` ou desistir de informar um arquivo válido.
