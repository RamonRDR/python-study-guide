# Escolhendo e Combinando o Fluxo do Programa: solução de referência

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## Como usar esta página

Tente fazer o exercício da [aula](../../../program-flow/08-choosing-and-combining-program-flow/README.pt-BR.md) antes de continuar a leitura. Esta é uma boa solução, não a única: compare o resultado e os motivos, não cada palavra.

## Solução

Arquivo: [event_flow.py](event_flow.py).

```python
events = ["ready", "skip", "running", "done", "running"]

for position, event in enumerate(events, start=1):
    if event == "skip":
        continue

    match event:
        case "ready" | "running":
            print(f"{position}: {event}")
        case "done":
            print(f"Done at position {position}")
            break
        case _:
            print(f"{position}: unknown event {event}")
else:
    print("No done event")
```

### Saída

```text
1: ready
3: running
Done at position 4
```

## A responsabilidade de cada ferramenta

`for` percorre os eventos, `enumerate()` dá as posições, `continue` ignora um evento, `match` escolhe a ação, `break` para no primeiro `"done"`, e `else` avisa que não houve nenhum.

## Respostas

1. A quantidade de eventos já é conhecida. `for` avança sozinho; `while` precisa de um índice e pode repetir para sempre se você esquecer de mudá-lo.
2. Ele dá a posição e o evento juntos. Com `range(len(events))`, também é preciso escrever `events[index]` e somar 1.
3. Ele encerra aquela iteração antes do `match`. A posição continua contando, então `running` tem o número 3.
4. O `else` só é executado quando o laço chega ao fim natural, e `break` evita esse fim.
5. Há um só valor, comparado com um pequeno grupo de opções fixas, e duas delas têm a mesma ação.
6. Sim. `if event in ("ready", "running")`, `elif event == "done"` e `else` dão a mesma saída.
7. Não há uma resposta única. Uma boa resposta dá um motivo, por exemplo: a versão com `if` usa menos ideias novas, e a versão com `match` mostra todos os estados em um lugar.
