from app.rag_engine import retrieve_context

context = retrieve_context(
    "What is revenue?"
)

print(context)