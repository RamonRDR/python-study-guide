# Understanding Technical Interviews: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/01-understanding-technical-interviews/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

This exercise has no single right answer. Use the example and the list to evaluate yours.

## An example

- **Problem and input:** "My program receives a list with the minutes studied each day and a goal."
- **Decision and result:** "I used one loop with a counter, because one pass is enough. It returns how many days reached the goal."
- **Test and limitation:** "I ran it with a value equal to the goal, and it is counted. I did not test negative values: the contract says that they do not occur."
- **Requirement change:** "Now return the longest sequence of days." The filter stays, but the counter returns to zero on each day below the goal, and another variable keeps the largest value. The tests need days in sequence and days apart.

## How to evaluate your answer

- It takes two minutes or less, and a person who never saw the code understands the result.
- "I ran" and "I saw" describe evidence. "I think" and "it should" describe an assumption. Change any sentence that mixes the two.
- You said the effect of the change on the contract, the code and the tests, and not only on the code.
