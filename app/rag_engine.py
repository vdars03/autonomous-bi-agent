from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


with open(
    "knowledge_base/business_rules.txt",
    "r"
) as f:
    DOCUMENT = f.read()


document_embedding = model.encode(
    [DOCUMENT]
)


def retrieve_context(question):

    question_embedding = model.encode(
        [question]
    )

    similarity = np.dot(
        question_embedding,
        document_embedding.T
    )

    return DOCUMENT