import streamlit as st
import chromadb
import ollama
import feedparser
import uuid

# 1. Setup the Page and Database Connection
st.set_page_config(page_title="AI News Intelligence", layout="wide")
st.title("📰 Personal AI News Filter")

# We connect to the DB at the very top so both columns can see it
client = chromadb.PersistentClient(path="./news_vault")
collection = client.get_or_create_collection(name="important_news")

# 2. SIDEBAR
with st.sidebar:
    st.header("Settings")
    user_interests = st.text_area("Your Interests:", "Python, LLMs, and NVIDIA GPUs")
    
    if st.button("🔄 Fetch & Filter Latest News"):
        with st.spinner("Scraping and AI filtering..."):
            feed = feedparser.parse("https://techcrunch.com/feed/")
            for entry in feed.entries[:5]:
                prompt = f"User Interests: {user_interests}\nTitle: {entry.title}\nIs this relevant? YES or NO."
                response = ollama.generate(model='llama3.2', prompt=prompt)
                
                if "YES" in response['response'].upper():
                    collection.add(
                        documents=[entry.title],
                        metadatas=[{"url": entry.link}],
                        ids=[str(uuid.uuid4())]
                    )
            st.success("Done!")
            st.rerun()

# 3. MAIN AREA
col1, col2 = st.columns([1, 1])

with col1:
    st.header("Saved News")
    recent = collection.get(limit=10) # Get last 10 items
    if recent['documents']:
        for doc in recent['documents']:
            st.info(doc)
    else:
        st.write("No news saved yet. Click 'Fetch' in the sidebar!")

with col2:
    st.header("Chat with your News")
    user_query = st.text_input("Ask about your news:")
    if user_query:
        # Search the database for relevant news
        results = collection.query(query_texts=[user_query], n_results=3)
        if results['documents'][0]:
            context = "\n".join(results['documents'][0])
            full_prompt = f"Context: {context}\n\nQuestion: {user_query}"
            response = ollama.generate(model='llama3.2', prompt=full_prompt)
            st.markdown(f"🤖 *AI:* {response['response']}")
        else:
            st.warning("I don't have any saved news to answer that yet.")