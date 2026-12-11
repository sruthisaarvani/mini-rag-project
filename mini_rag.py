
import os
from dotenv import load_dotenv

from sentence_transformers import SentenceTransformer, util

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


# STEP 1: Load environment variables
load_dotenv()

# STEP 2: Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3
)

# STEP 3: Load embedding model
embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# STEP 4: Load documents
with open("data/knowledge.txt", "r", encoding="utf-8") as file:
    documents = file.read().split("\n\n")

documents = [doc.strip() for doc in documents if doc.strip()]

# STEP 5: Generate document embeddings
document_embeddings = embedding_model.encode(
    documents,
    convert_to_tensor=True
)

# STEP 6: Create the prompt template
prompt = ChatPromptTemplate.from_template("""
You are a helpful AI assistant.

Answer the user's question using only the
provided context.

If the answer is not available in the context,
say: Information not found in the documents.

Context:
{context}

Question:
{question}

Answer:
""")

# STEP 7: Create the LangChain pipeline
chain = prompt | llm | StrOutputParser()


# STEP 8: Retrieve relevant documents
def retrieve_documents(question):

    question_embedding = embedding_model.encode(
        question,
        convert_to_tensor=True
    )

    results = util.semantic_search(
        question_embedding,
        document_embeddings,
        top_k=3
    )[0]

    relevant_docs = []

    for result in results:
        score = result["score"]

        if score >= 0.30:
            doc = documents[result["corpus_id"]]
            relevant_docs.append(doc)

    return relevant_docs


# STEP 9: Generate an answer
def ask_question(question):

    retrieved_docs = retrieve_documents(question)

    if not retrieved_docs:
        return "Information not found in the documents."

    context = "\n\n".join(retrieved_docs)

    response = chain.invoke({
        "context": context,
        "question": question
    })

    return response


# STEP 10: Chat interface
print("\n===== MINI RAG CHATBOT =====")
print("Ask questions about your documents.")
print("Type 'exit' to stop.\n")

while True:

    question = input("You: ").strip()

    if question.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    if not question:
        print("Chatbot: Please enter a question.")
        continue

    answer = ask_question(question)

    print("\nChatbot:", answer)
    print()