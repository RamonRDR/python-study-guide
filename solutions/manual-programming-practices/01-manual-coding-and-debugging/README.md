# Manual Coding and Debugging: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../manual-programming-practices/01-manual-coding-and-debugging/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

## Solution

File: [practice.py](practice.py).

```python
def remaining_pages(total_pages, pages_read):
    return total_pages - pages_read


print(remaining_pages(20, 7))
print(remaining_pages(0, 0))
print(remaining_pages(20, 0))
print(remaining_pages(20, 20))
```

### Output

```text
13
0
20
0
```

## Why it works

- The only defect was the operator: `+` instead of `-`. The case (20, 0) gives 20 with both operators, so alone it would not reveal the defect. The case (20, 20) does.

## Answers

1. **Predictions:** 0, 20 and 0.
2. **Questions to record:** What should happen when the pages read are more than the total? Is a negative number an error? Are `"20"`, `7.0` and `True` accepted? Today the function returns -1 for (20, 21) without a warning. The next lesson decides.
3. **Syntax error:** a file with only `print("hello"` shows `SyntaxError: '(' was never closed`. Add the last parenthesis and run it again.
4. **The three errors:** with a syntax error, Python cannot read the file and executes no line. With a runtime error, the program starts and stops at one line, with a traceback. With a logic error, the program finishes normally and the answer is wrong, so only the comparison with the expected value reveals it.
