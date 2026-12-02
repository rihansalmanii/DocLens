# from sentence_transformers import SentenceTransformer

# model = SentenceTransformer("BAAI/bge-base-en-v1.5")

# def get_embeddings(chunks):
#     embeddings = model.encode(chunks)
#     return embeddings.tolist()



from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "BAAI/bge-base-en-v1.5",
    device="cuda"
)

print(f"[INFO] Embedding model loaded on: {model.device}")


def get_embeddings(chunks):
    embeddings = model.encode(
        chunks,
        batch_size=32,
        show_progress_bar=True,
        convert_to_numpy=True
    )

    return embeddings.tolist()

