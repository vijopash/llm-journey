# Prompting vs RAG vs fine-tuning: sorting patient messages

## Task
Our OpsMedic project needs to understand what a patient wants from a short message. Each message gets one of four labels: reschedule, cancel, confirm or question. A wrong label matters, for example cancelling a slot the patient only wanted to move.

## Data
We wrote 60 sample messages, 15 per label, including typos and some Hinglish. 40 are used as examples and 20 (5 per label) are kept for testing. These are made-up messages, not real patient data.

## Methods
**Prompting.** We describe the labels and ask the model to choose, first without examples, then with five.

**RAG.** For every test message we fetch the three most similar labelled examples and add them to the prompt. The model sees cases close to the one it is judging.

**Fine-tuning with LoRA (conceptual).** We would take a small open model, keep its weights frozen and train small LoRA adapters on the 40 examples with Hugging Face PEFT on a free Colab GPU. We would check it on the same 20 messages. We did not run this step. 40 examples is very little, so we would first collect a few hundred.

## Results
| Method | Correct (out of 20) | Time spent | Cost |
|---|---|---|---|
| Zero-shot | 20/20 | 2 Minits | 0$ |
| Few-shot | 20/20 | 1 Minits | 0$ |
| RAG | 20/20 | 10 Seconds | 0$ |
| LoRA | not run | estimated: 1 Hour | estimated: Free GPU 0$ |

## Mistakes we saw
None of the three methods labelled a test message wrongly. Our first scoring showed 5/20 for zero-shot and few-shot, but that was our own data entry error: the replies came in mixed order and were typed into the wrong rows. After matching each answer to its message number, both scored 20/20.
## Effort
Prompting needs only a few minutes of writing. RAG also needs the example set and a way to find similar messages. LoRA needs more data, a GPU, training, testing and retraining whenever labels change.

## Limits
The test set is small and we wrote it ourselves, so one mistake changes accuracy by 5% and real messages may be harder.
