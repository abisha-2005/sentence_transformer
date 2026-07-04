from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

sentence = "Artificial Intelligence"

embedding = model.encode(sentence)

print(embedding)

print("Vector Length :", len(embedding))