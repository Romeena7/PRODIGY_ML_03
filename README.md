# Cats vs Dogs Classifier

A lightweight CNN-based binary image classifier deployed via Streamlit. Built for rapid prototyping and portfolio visibility.

## Features

- Binary classification using CNN
- Streamlit web app for interactive predictions
- Modular, reproducible codebase
- Clean repo structure with environment setup

## 🧱 Project Structure

PRODIGY_ML_01
├── 📁data/
├── 📁plots/
├── 📁venv/
├── app.py
├── requirements.txt
├── README.md
|── .gitignore
|__ Classification.ipynb

## Streamlit Demo

Launch the app locally:

```bash
streamlit run app.py
```

## Setup

```bash
# Clone repo
git clone https://github.com/yourusername/PRODIGY_ML_01.git
cd PRODIGY_ML_01

# Create environment
conda create -n catsdogs python=3.9
conda activate catsdogs
pip install -r requirements.txt
```

## Training Logs

Plots saved in `plots/:`

- `LossVal_loss.png`
- `AccVal_acc.png`

## Notes

- Model saved as .h5 for easy reuse
- Repo follows clean commit history and modular layout
- Ideal for showcasing reproducible ML workflows

Built by Romeena Shaikh
