# Pacotes e gerenciamento de dependências: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../getting-started/05-packages-and-dependencies/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

Os comandos abaixo são para macOS e Linux, dentro da pasta de prática. No PowerShell do Windows, use `.venv\Scripts\python.exe` no lugar de `.venv/bin/python`.

## Solução

```shell
.venv/bin/python -m pip --version
.venv/bin/python -m pip install requests
.venv/bin/python -m pip show requests
.venv/bin/python -m pip check
.venv/bin/python -m pip freeze > requirements.txt

mkdir ../practice-copy
cp requirements.txt ../practice-copy/
cd ../practice-copy
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -c "import requests; print(requests.__version__)"
```

## Como é um bom resultado

- `pip check` informa que não há requisitos quebrados.
- `requirements.txt` tem `requests` e também os pacotes de que ele precisa, como `urllib3`, cada um com `==` e uma versão.
- O último comando, na segunda pasta, mostra a mesma versão que `pip show` mostrou na primeira.

## Respostas

1. O código e o `requirements.txt` são pequenos, escritos ou revisados por você, e bastam para criar todo o resto. A `.venv` tem milhares de arquivos gerados, com caminhos e programas de um computador, então não funciona em outro e pode ser recriada a qualquer momento.
