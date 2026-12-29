# Week 7: Prompting vs RAG vs Fine-tuning

I compared ways of sorting patient messages (for an appointment system) into four labels: `reschedule`, `cancel`, `confirm` and `question`. I took the comparison option (Option B) for this week.

## Results

| Method | Basic test | Harder test |
|---|---|---|
| Zero-shot | 20/20 | 20/20 |
| Few-shot | 20/20 | 20/20 |
| RAG | 20/20 | 20/20 |
| LoRA fine-tuning | not run | not run |

Plain prompting was enough for these messages, so fine-tuning was not justified.

Both test sets are small, made-up messages, and each method was run once. A full score here does not mean it will be perfect on real patients.

## Run

Needs Python 3 only, no packages.

```
python week7.py rag                        # build RAG prompts for the basic test
python week7.py score                      # score results.csv
python advanced.py prompt                  # build prompts for the harder test
python advanced.py score reply_zero.txt    # also reply_few.txt, reply_rag.txt
```

The prompts are pasted into an AI chat by hand and the replies are saved as text files.

## Files

| File | What it is |
|---|---|
| `comparison.md` | Written comparison of the methods |
| `data.csv` | 60 labelled messages (40 examples, 20 test) |
| `results.csv` | Answers for the basic test |
| `hard.csv` | 20 trickier messages with correct labels |
| `prompts.md` | Zero-shot, few-shot and RAG prompts |
| `reply_*.txt` | AI replies for the harder test |
| `Prompting vs RAG vs Fine-Tuning.txt` | My study notes |

The RAG step picks examples by spelling similarity (`difflib`), not embeddings.
