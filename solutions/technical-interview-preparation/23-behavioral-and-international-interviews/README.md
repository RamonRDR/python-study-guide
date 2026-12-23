# Behavioral and International Interviews: reference solution

[🇺🇸 English](README.md) · [🇧🇷 Português](README.pt-BR.md) · [🇪🇸 Español](README.es.md)

## How to use this page

Try the exercise in the [lesson](../../../technical-interview-preparation/23-behavioral-and-international-interviews/README.md) before you read on. This is one good solution, not the only one: compare the result and the reasons, not every word.

This exercise has no single right answer. Use the example and the list to evaluate yours.

The two stories below are fictional. Yours must be true.

## Fictional story: a bug

- **Situation:** the report of my study group showed more completed lessons than existed.
- **Task:** I was responsible for the count.
- **Action:** I reproduced it with three lines, saw that one lesson was repeated, wrote a test that failed and counted unique IDs.
- **Result:** the test passed and the total matched the list that we checked by hand. I did not investigate why the lesson was stored twice, and today I would do that first.

## Fictional story: a disagreement

- **Situation and task:** a colleague wanted a cache, and I wanted to change the query. The two of us had to choose.
- **Action:** I asked which problem the cache solved, we agreed on a target time and measured the two options with the same data.
- **Result:** the query reached the target, so we did not add the cache. We wrote when to look at it again.

## Sentences in English

- **Clarification:** "Before I start: should an empty list return zero or raise an error?"
- **Complexity:** "It reads the list once, so the time grows with the number of items. It keeps the values it has seen, so in the worst case the memory grows too."
- **Status:** "The main case works and I tested the empty list. I have not tested repeated values yet. That is my next step."

## How to evaluate your answer

- The action says "I" for your part and "we" for the part of the group.
- Each number has a source. If it has none, take it out.
- There is no name of a client, internal code or private data.
- The listener can repeat the contract and the trade-off. Ask, and revise the sentence that they did not understand. The accent does not count.
