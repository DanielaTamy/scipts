# Documentação do Script de Transferência de Arquivos

## 📌 Descrição

Este script percorre uma pasta raiz e move todos os arquivos encontrados, incluindo arquivos dentro de subpastas, para um diretório de destino especificado.  
Caso exista no destino um arquivo com o mesmo nome, o script renomeia automaticamente o arquivo novo para evitar sobrescrita.

## 🛠️ Funcionalidades

- Percorre recursivamente todos os diretórios dentro da pasta raiz.
- Move arquivos da pasta de origem para o destino.
- Garante que não ocorra substituição de arquivos com mesmo nome.
- Renomeia arquivos duplicados adicionando `_(1)` antes da extensão.
- Exibe no terminal cada transferência realizada.
- Ao final, informa que todo o processo está concluído.

## 📁 Estrutura de Funcionamento

### 1. Entrada do usuário

```python
pasta = input("Digite a pasta raiz que deseja retirar os arquivos: ")
destino = input("Digite o destino da transferência: ")
```

### 2. Percorrer arquivos recursivamente

```python
for root, dirs, files in os.walk(pasta, topdown=False):
```

### 3. Montar o caminho completo de origem e destino

```python
origem = os.path.join(root, file)
destino_final = os.path.join(destino, file)
```

### 4. Tratar arquivos duplicados

```python
if os.path.exists(destino_final):
    nome, ext = os.path.splitext(file)
    novo_nome = f"{nome}_(1){ext}"
    destino_final = os.path.join(destino, novo_nome)
```

### 5. Transferir o arquivo

```python
shutil.move(origem, destino_final)
```

### 6. Mensagem final

```python
print("Transferência concluída")
```

## 🧪 Exemplo de Execução

```
Transferindo C:\meus_arquivos\a.txt -> C:\backup\a.txt
Transferindo C:\meus_arquivos\docs\b.pdf -> C:\backup\b_(1).pdf
Transferência concluída
```

## ⚠️ Cuidados

- O script remove os arquivos do local de origem.
- Deve ter permissão de leitura na origem e escrita no destino.

