from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from backend.vector_store import portfolio_collection
from pprint import pprint


load_dotenv(Path(__file__).resolve().parent.parent / ".env")
client = OpenAI()

# replacing this question = "What technologies were used in the AI Resume Analyzer?" with def answer_portfolio (question: str)
def answer_portfolio(question):
     #  Request an embedding for the question

    question_embedding_response = client.embeddings.create(
        model = "text-embedding-3-small",
        input = question,

    )

    # Extract and check the question vector
    # The first line extracts the vector; the second checks its number of dimensions.
    question_embedding = question_embedding_response.data[0].embedding
    print("Question embedding dimensions:", len(question_embedding))

    # Search for similar chunks
    search_results = portfolio_collection.query(
        query_embeddings=[question_embedding],
        n_results=2,
        include=["documents", "metadatas", "distances"]
    )
    print(search_results)

    # Prepare the context for the LLM
    retrieved_texts = search_results["documents"][0]
    context = "\n\n".join(retrieved_texts)

    # Tell LLM how to answer
    instructions = """
    You answer questions about Padmasujah Rajan's portfolio.
    Use only the provided portfolio context to answer.
    If the context does not contain the answer, say:
    "I don't have that information in the portfolio."
    Do not invent projects, skills, or experience.
    Keep the answer concise.
    """

    # Request your first generated answer
    answer_response = client.responses.create(
        model="gpt-4.1-mini",
        instructions=instructions,
        input=f"Portfolio context:\n{context}\n\nQuestion:\n{question}"
    )

    # Extract and display the generated answer
    answer = answer_response.output_text
    print("Answer:", answer)
    # Extract the source information
    retrieved_metadata = search_results["metadatas"][0]

    # Collect each source filename once
    sources = []

    for metadata in retrieved_metadata:
        source = metadata["source"]
        if source not in sources:
            sources.append(source)

    print("Sources:", sources)

    #Packaging the result for FastAPI
    result = {
        "answer": answer,
        "sources": sources
    }
    return result