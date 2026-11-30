# Tiny Transformer – Python Q&A

This project explores how a small character-level Transformer learns a custom dataset and how training hardware and model architecture affect its performance. It is based on the [Tiny-2.1 repository](https://github.com/WollyMonjac/Tiny-2.1).

## 1. Dataset and model

The custom dataset contains 100 training question-answer pairs covering 25 basic Python concepts, with four question variations per concept. Ten additional paraphrased questions are reserved for testing and are not used in training. Each pair uses printable ASCII characters and newline separators and is shorter than 128 characters.

Example: `What is a variable?` → `A variable stores a value.`

The custom CPU and GPU models share the following configuration:

| Setting | Value |
| --- | ---: |
| Vocabulary size | 97 |
| Context length | 128 |
| Embedding dimension (D) | 64 |
| Transformer blocks (L) | 3 |
| Attention heads (H) | 4 |
| Feed-forward hidden dimension (HID) | 128 |
| Trainable parameters | 113,152 |
| Batch size | 32 |

The model uses token and positional embeddings, RMS normalization, causal multi-head attention, residual connections, a ReLU feed-forward network and weight-tied output logits. It generates answers one character at a time. The Keras implementation uses masked next-token cross-entropy, AdamW with norm gains excluded from weight decay, gradient clipping and a dynamic TensorFlow input signature.

## 2. Project files

| Path | Description |
| --- | --- |
| `training/train2.py` | Original PyTorch implementation |
| `training/my_data.py` | Custom training and test dataset |
| `training/train_hw.py` | Custom CPU training and evaluation |
| `training/chat_local.py` | Original baseline interactive test |
| `training/chat_custom.py` | Custom model interactive demonstration |
| `local_3m.pt`, `local_3m.bin` | Original baseline checkpoint and 8-bit binary |
| `my_pc_model.pt`, `my_pc_tiny.bin` | Custom CPU checkpoint and 8-bit binary |
| `colab/Tiny_Transformer.ipynb` | Keras implementation and experiments |
| `colab/my_gpu_model.weights.h5` | Custom GPU model weights |
| `colab/my_gpu_tiny.bin` | Custom GPU 8-bit binary |
| `colab/experiment_results.csv` | Architecture experiment results |

The original repository documentation and licenses are retained.

## 3. How to run locally (Windows)

Open PowerShell in the repository root. The local experiments used Python 3.14.0, PyTorch 2.15.0+cpu and NumPy 2.5.4.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install torch numpy --index-url https://download.pytorch.org/whl/cpu
```

Run the original CPU benchmark and three-minute baseline:

```powershell
python .\training\train2.py bench
python .\training\train2.py train 3 local_3m.pt
python .\training\train2.py eval local_3m.pt 15
python .\training\train2.py export local_3m.pt local_3m.bin
python .\training\chat_local.py
```

Validate the custom dataset and train the custom model for five minutes:

```powershell
python .\training\my_data.py
python .\training\train_hw.py 5
```

To test the existing custom checkpoint without retraining:

```powershell
python .\training\chat_custom.py
```

Enter a question or type `exit` to stop.

## 4. How to run in Google Colab

1. Open `colab/Tiny_Transformer.ipynb` in Google Colab.
2. Select Runtime → Change runtime type → T4 GPU.
3. Run Sections 1–4 and upload `training/my_data.py` when prompted.
4. Run Sections 5–12 to define and verify the Keras model and training function.
5. Run Sections 13–20 to train for five minutes, evaluate the model, save its weights, export the 8-bit binary and compare CPU/GPU results.
6. Run Sections 21–26 to reproduce the seven architecture configurations and their analysis. Training uses 21 minutes in total, plus evaluation and setup time.
7. Run Section 27 to download the generated artifacts.

The notebook uses TensorFlow 2.21.0 and Keras 3.13.2 in the recorded run, together with NumPy, pandas, Matplotlib and PyTorch (for binary export). Colab versions and performance may vary.

To use saved Keras weights without training, run the setup and model definitions (Sections 1–10), upload `my_gpu_model.weights.h5` to the current Colab directory, and execute:

```python
gpu_model = TinyTransformer(d=64, l=3, h=4, hid=128)
gpu_model(tf.zeros((1, 20), dtype=tf.int32))
gpu_model.load_weights("my_gpu_model.weights.h5")
```

Then run Sections 15–16 to generate and evaluate answers.

## 5. Original CPU baseline

| D | L | H | HID | Parameters | Seconds/step |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 96 | 3 | 4 | 192 | 243,456 | 0.207 |
| 96 | 4 | 4 | 256 | 366,528 | 0.325 |
| 112 | 4 | 4 | 224 | 427,616 | 0.486 |

The original model completed 768 steps in 180 seconds. Its last logged loss was 1.760, and its reported float32 and 8-bit evaluation accuracy were both 4.6%. The exported binary was 381,808 bytes. The short run on the original dataset produced many incorrect answers.

## 6. Custom CPU vs. GPU results

Both models used the same custom dataset, architecture, batch size and five-minute training budget.

| Metric | PyTorch CPU | Keras GPU |
| --- | ---: | ---: |
| Parameters | 113,152 | 113,152 |
| Training time (seconds) | 300 | 300 |
| Training steps | 5,545 | 20,424 |
| Seconds/step | 0.054103 | 0.014689 |
| Steps/second | 18.48 | 68.08 |
| Last recorded loss | 0.000 (rounded) | 8.011e-08 |
| Correct seen demo questions | 3/3 | 3/3 |
| Correct unseen demo questions | 0/3 | 0/3 |
| Correct unknown demo questions | 0/1 | 0/1 |

The Keras GPU pipeline achieved approximately 3.68 times the training throughput of the local PyTorch CPU pipeline. Both models memorized the tested training questions but struggled with unfamiliar wording. This is a comparison of complete training pipelines, not an isolated hardware benchmark, because the frameworks, batch preparation and training implementations differ.

A key lesson from porting to Keras was that the same architecture can be implemented in different frameworks. The dynamic TensorFlow input signature avoids unnecessary graph retracing when batch lengths change. The Keras weights were transferred to the equivalent PyTorch model, and the outputs matched within the numerical verification tolerance before export.

### Model file sizes

| Format | CPU model (bytes) | GPU model (bytes) |
| --- | ---: | ---: |
| Float32 checkpoint file | 462,230 | 548,984 |
| Exported 8-bit binary | 120,784 | 120,784 |

The 8-bit exports are approximately 73.9% and 78.0% smaller than the CPU and GPU checkpoint files, respectively. Checkpoint formats have different storage overhead; raw float32 weights occupy 452,608 bytes in either model. The custom binary sizes were verified, but their answer accuracy was not independently evaluated after quantization.

## 7. Architecture experiments

Seven Keras GPU configurations were trained for three minutes each, with batch size 32, the same dataset, learning-rate settings and random seed. The shared baseline was reused across depth, width and attention-head comparisons.

| Configuration | D | L | H | HID | Parameters | Steps | Steps/s | Final loss | Weight size (KiB) | Seen | Unseen |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Depth-1 | 96 | 1 | 4 | 256 | 107,904 | 22,122 | 122.90 | 3.268e-08 | 421.50 | 100% | 0% |
| Baseline | 96 | 4 | 4 | 256 | 366,528 | 9,776 | 54.31 | 6.620e-06 | 1,431.75 | 100% | 10% |
| Depth-6 | 96 | 6 | 4 | 256 | 538,944 | 7,200 | 39.99 | 1.804e-05 | 2,105.25 | 100% | 0% |
| Width-64 | 64 | 4 | 4 | 128 | 146,048 | 10,124 | 56.24 | 1.043e-05 | 570.50 | 100% | 0% |
| Width-128 | 128 | 4 | 4 | 384 | 685,312 | 9,632 | 53.51 | 4.399e-06 | 2,677.00 | 100% | 0% |
| Heads-1 | 96 | 4 | 1 | 256 | 366,528 | 10,159 | 56.44 | 5.782e-06 | 1,431.75 | 100% | 10% |
| Heads-8 | 96 | 4 | 8 | 256 | 366,528 | 9,499 | 52.77 | 7.353e-06 | 1,431.75 | 100% | 0% |

Accuracy is based on exact answer matches across all 100 training questions and 10 held-out questions. Weight size is estimated as four bytes per float32 parameter, excluding file overhead.

Increasing depth reduced training speed, while increasing width increased the parameter count and model size without consistently improving unseen accuracy. Changing the number of attention heads did not change the parameter count because the total embedding dimension remained fixed. All configurations correctly answered every training question.

Depth-1 was the best observed choice for speed and size when memorization was the objective. Heads-1 offered a slightly better observed speed/accuracy trade-off than the shared baseline, with the same model size and unseen accuracy. However, both answered only one of ten unseen questions correctly, so neither can be considered a reliably generalizing model.

## 8. Demonstration

The following outputs were recorded using `training/chat_custom.py` and the saved CPU checkpoint.

| Category | Question | Model answer |
| --- | --- | --- |
| Seen | What is a variable? | A variable stores a value. |
| Seen | What is a list? | A list is an ordered mutable collection. |
| Seen | What does print do? | Print displays output. |
| Unseen | Can you explain variables? | A blooor ie ials or mue. |
| Unseen | Describe a Python list. | A cioreplan is oreded cersabla ction is. |
| Unknown | What is the capital of Mars? | A stes stan seroring a s. |

## 9. Conclusion and limitations

The project demonstrates the difference between memorization and generalization. Very low training loss and perfect training-question accuracy did not guarantee correct answers to unseen questions. Larger models did not consistently improve generalization under the tested time budgets. The dataset was small, the unseen test set contained only ten questions, and each configuration was trained once. A more diverse dataset and repeated experiments would help assess these findings more reliably.

## 10. AI assistant reflection

I used ChatGPT to help create the custom dataset, port the PyTorch Transformer to Keras and interpret the experimental results. It accelerated the work by providing a reusable training function. One limitation was that the initial estimate of the architecture experiments' duration did not fully account for character-by-character answer evaluation, which made the experiments take longer than expected. I ran the code myself and checked the actual training outputs, model answers and conversion verification before documenting the results.

## Credits

Original model and repository: [WollyMonjac/Tiny-2.1](https://github.com/WollyMonjac/Tiny-2.1). See the original repository's license and data license documentation.
