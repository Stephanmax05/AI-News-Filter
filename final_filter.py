import feedparser
import ollama

# 1. SETUP: Your interests and the AI model
MODEL = "llama3.2"  # or "llama3" depending on what you downloaded
MY_INTERESTS = "I am an AI student. Keep news about Python, GPUs, and LLMs. Ignore politics and sports."

def ask_ai_if_relevant(title):
    prompt = f"User Interests: {MY_INTERESTS}\nNews Title: {title}\nIs this relevant? Answer ONLY YES or NO."
    response = ollama.generate(model=MODEL, prompt=prompt)
    return "YES" in response['response'].upper()

def run_pipeline():
    # 2. INGEST: Get the raw data
    url = "https://techcrunch.com/feed/"
    print(f"📡 Fetching latest news from {url}...")
    feed = feedparser.parse(url)
    
    # 3. FILTER: Process each article through the AI
    keepers = []
    
    for entry in feed.entries[:8]: # Check the first 8 articles
        title = entry.title
        if ask_ai_if_relevant(title):
            print(f"✅ [KEEP] {title}")
            keepers.append(title)
        else:
            print(f"❌ [SKIP] {title}")

    # 4. OUTPUT: Show your personalized list
    print("\n" + "="*30)
    print("🎯 YOUR PERSONALIZED NEWS FEED")
    print("="*30)
    if not keepers:
        print("Nothing interesting today!")
    for item in keepers:
        print(f"⭐ {item}")

if __name__== "__main__":
    run_pipeline()
    def run_pipeline():
    url = "https://techcrunch.com/feed/"
    print(f"📡 Fetching latest news...")
    feed = feedparser.parse(url)
    
    # 1. Open a file in 'append' mode (add to the end)
    with open("my_daily_news.txt", "a", encoding="utf-8") as f:
        for entry in feed.entries[:8]:
            if ask_ai_if_relevant(entry.title):
                print(f"✅ [KEEP] {entry.title}")
                
                # 2. Write the title and link to the file
                f.write(f"TITLE: {entry.title}\n")
                f.write(f"LINK: {entry.link}\n")
                f.write("-" * 20 + "\n")
    
    print("\n✅ All interesting news has been saved to 'my_daily_news.txt'!")