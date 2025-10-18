## 498R — Transformer Sequence Model

- Notebook: `rec.ipynb` — trains a small Transformer decoder (PyTorch) on token sequences from `data.txt` and includes a simple predict helper.
- Data: `data.txt` — whitespace‑separated tokens; special tokens are added internally (`<pad>`, `<unk>`, `<sos>`, `<eos>`).
- Report: see [498R-Final-Report.pdf](./498R-Final-Report.pdf).

### Quick start
- Requirements: Python 3, PyTorch, `tqdm`, `colorama`.
- Open `rec.ipynb`, adjust hyperparameters if needed (e.g., `NUM_EPOCHS`), ensure `data.txt` exists in the repo root, then run the cells.

