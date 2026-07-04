# Sentence Embeddings using Sentence Transformers

This project demonstrates how to generate sentence embeddings using the `sentence-transformers` library and the **all-MiniLM-L6-v2** pre-trained model.

## 📌 Overview

The program:

- Loads a pre-trained Sentence Transformer model.
- Converts a sentence into a numerical embedding (vector).
- Prints the embedding values.
- Prints the embedding vector length.

## 🛠️ Technologies Used

- Python 3.12+
- Sentence Transformers
- Hugging Face Transformers
- PyTorch

## 📂 Project Structure

```
.
├── sentence.py
├── README.md
└── requirements.txt
```

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/<repository-name>.git
```

### 2. Navigate to the project directory

```bash
cd <repository-name>
```

### 3. Create a virtual environment (Recommended)

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install sentence-transformers
```

or if a `requirements.txt` file is available:

```bash
pip install -r requirements.txt
```

## ▶️ Run the Project

```bash
python sentence.py
```

## ✅ Sample Output

```
[-0.0215, 0.1043, ..., 0.0892]

Vector Length : 384
```

> The exact embedding values may differ depending on the model version.

## 📖 How It Works

The program loads the pre-trained model:

```python
model = SentenceTransformer("all-MiniLM-L6-v2")
```

It then converts a sentence into a dense numerical vector:

```python
embedding = model.encode(sentence)
```

The resulting embedding can be used for:

- Semantic Search
- Text Similarity
- Clustering
- Recommendation Systems
- Question Answering
- Retrieval-Augmented Generation (RAG)

## 📌 Model Used

**all-MiniLM-L6-v2**

- Embedding Size: 384
- Fast and lightweight
- Suitable for semantic similarity tasks

## 📄 License

This project is available under the MIT License.