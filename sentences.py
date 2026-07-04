from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")

s1 = "Artificial Intelligence"

s2 = "Artificial Intelligence"

e1 = model.encode([s1])

e2 = model.encode([s2])

score = cosine_similarity(e1, e2)

print(score)