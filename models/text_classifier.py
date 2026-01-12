import os
os.environ["ACCELERATE_DISABLE_RICH"] = "1"

from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# FORCE NORMAL LOADING (NO META)
model = SentenceTransformer(
    "all-MiniLM-L6-v2",
    device="cpu"
)

GENUINE_TEXTS = [
    "2BHK flat in gated society with parking and security",
    "Well maintained boys PG near office with food facility",
    "Family preferred apartment with lift and water supply"
]

FAKE_TEXTS = [
    "Luxury flat cheap price pay online immediately",
    "Owner abroad no visit allowed pay token amount",
    "Urgent booking transfer advance now"
]

def predict_scam(text):
    input_emb = model.encode([text], convert_to_numpy=True)
    gen_emb = model.encode(GENUINE_TEXTS, convert_to_numpy=True)
    fake_emb = model.encode(FAKE_TEXTS, convert_to_numpy=True)

    gen_score = np.mean(cosine_similarity(input_emb, gen_emb))
    fake_score = np.mean(cosine_similarity(input_emb, fake_emb))

    return "❌ Fake / Scam Advertisement" if fake_score > gen_score else "✅ Genuine Advertisement"
