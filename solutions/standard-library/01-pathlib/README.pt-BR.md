# Trabalhando com Caminhos do Sistema de Arquivos Usando `pathlib`: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../standard-library/01-pathlib/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [study_folders.py](study_folders.py).

```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as temporary_name:
    study = Path(temporary_name) / "study"
    notes = study / "notes"
    archive = study / "archive"
    notes.mkdir(parents=True)
    archive.mkdir()

    (notes / "paths.txt").write_text("Paths are objects.\n", encoding="utf-8")
    (notes / "files.txt").write_text("Always choose an encoding.\n", encoding="utf-8")

    print("Children of notes:")
    for child in sorted(notes.iterdir()):
        print("-", child.name)

    print("Text files:")
    for path in sorted(study.rglob("*.txt")):
        print("-", path.relative_to(study).as_posix())

    print("Content:", (notes / "files.txt").read_text(encoding="utf-8").strip())

print("Still exists:", study.exists())
```

### Saída

```text
Children of notes:
- files.txt
- paths.txt
Text files:
- notes/files.txt
- notes/paths.txt
Content: Always choose an encoding.
Still exists: False
```

## Por que funciona

- `iterdir()` e `rglob()` não prometem uma ordem, então `sorted()` torna a saída estável.
- `as_posix()` mostra `/` em todo sistema. Sem ele, o Windows mostraria `\`.
- A pasta temporária some no fim do bloco `with`, e a última linha confirma isso.

## Respostas

1. Só os resultados de `relative_to(study)`, como `notes/files.txt`. Os outros começam na pasta temporária, cujo caminho é absoluto.
2. `mkdir()`, `write_text()`, `iterdir()`, `rglob()`, `read_text()`, `exists()` e a pasta temporária acessam o disco. O operador `/`, `.name`, `relative_to()` e `as_posix()` só trabalham com o texto do caminho.
3. Outro programa pode apagar o arquivo entre as duas chamadas, e pode faltar permissão de leitura. Leia e trate a exceção.
4. Para analisar ou montar um caminho do Windows no Linux ou macOS, por exemplo de um relatório, sem acesso àquele disco.
