import chromadb

# This creates a folder named 'news_vault' in your project directory
client = chromadb.PersistentClient(path="./news_vault")
collection = client.get_or_create_collection(name="important_news")

def add_to_vault(title, link):
    import uuid
    # We give each piece of news a unique ID
    collection.add(
        documents=[title],
        metadatas=[{"url": link}],
        ids=[str(uuid.uuid4())]
    )
    print(f"✅ Vault Updated: {title}")

# Example test:
if __name__ == "__main__":
    add_to_vault("NVIDIA H200 chips are shipping", "https://techcrunch.com/example")
