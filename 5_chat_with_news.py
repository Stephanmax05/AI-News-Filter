import chromadb
import ollama

# 1. Connect to your existing vault
client = chromadb.PersistentClient(path="./news_vault")
collection = client.get_or_create_collection(name="important_news")

def ask_news(question):
    # 2. RETRIEVAL: Find the top 3 most relevant saved news items
    results = collection.query(
        query_texts=[question],
        n_results=3
    )
    
    # Combine the found news into one piece of text
    context = "\n".join(results['documents'][0])
    
    # 3. GENERATION: Send the news + your question to the AI
    prompt = f"""
    You are a helpful news assistant. Use the following news snippets to answer the user's question.
    
    NEWS SNIPPETS:
    {context}
    
    USER QUESTION: {question}
    """
    
    response = ollama.generate(model='llama3.2', prompt=prompt)
    return response['response']

# 4. Interactive loop
if __name__ == "__main__":
    print("Welcome to your AI News Assistant! (Type 'quit' to exit)")
    while True:
        query = input("\nWhat would you like to know? > ")
        if query.lower() == 'quit': break
        
        answer = ask_news(query)
        print(f"\n🤖 AI ANSWER:\n{answer}")