# Abrindo Arquivos com Segurança com `open()` e `with`: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../errors-files-and-modules/03-open-and-with/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [study_notes.py](study_notes.py).

```python
topics = ["exceptions", "files", "context managers"]
file_name = "study_notes.txt"

# "w" creates the file, or empties an old one, so every run starts equal.
with open(file_name, "w", encoding="utf-8") as notes:
    for topic in topics:
        notes.write(topic + "\n")

# "a" keeps the three topics and writes after them.
with open(file_name, "a", encoding="utf-8") as notes:
    notes.write("encodings\n")

with open(file_name, "r", encoding="utf-8") as notes:
    for line in notes:
        print(line.rstrip("\n"))
```

### Saída

```text
exceptions
files
context managers
encodings
```

## Por que funciona

- `write()` não acrescenta quebra de linha, então o programa acrescenta `\n`.
- Cada linha lida do arquivo mantém o seu `\n`, e `print()` acrescenta outro. `rstrip("\n")` remove só o primeiro e mantém espaços que façam parte do tópico.
- `with` fecha o arquivo no fim de cada bloco, também quando ocorre um erro.

## Respostas

1. `open()` lançaria `FileExistsError` e o arquivo antigo não mudaria. O modo `"x"` é bom quando substituir seria um engano.
2. `FileNotFoundError`, que é um tipo de `OSError`.
3. `read()` põe todo o conteúdo na memória de uma vez. O laço mantém só uma linha por vez.
