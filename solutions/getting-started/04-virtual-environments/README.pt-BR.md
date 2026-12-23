# Ambientes virtuais: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../getting-started/04-virtual-environments/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

Os comandos abaixo são para macOS e Linux. No PowerShell do Windows, use `.venv\Scripts\python.exe` no lugar de `.venv/bin/python`, e o seu comando verificado no lugar de `python3`.

## Solução

```shell
mkdir practice-one practice-two
python3 -m venv practice-one/.venv
python3 -m venv practice-two/.venv
practice-one/.venv/bin/python -c "import sys; print(sys.executable)"
practice-two/.venv/bin/python -c "import sys; print(sys.executable)"
practice-one/.venv/bin/python -m pip --version
```

## Como é um bom resultado

- Os dois caminhos são diferentes, e cada um contém o nome da própria pasta.
- O caminho que o pip mostra está dentro de `practice-one/.venv`. Se apontar para o sistema, você usou outro interpretador.
- Copie `first_program.py` para `practice-one` e execute com o Python daquela pasta. A saída é a mesma de antes, porque o programa não precisa de pacotes.
- Por que dois ambientes: um pacote instalado em um não aparece no outro, então dois projetos podem usar versões diferentes.
