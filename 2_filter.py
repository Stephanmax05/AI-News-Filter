import ollama

# 1. Define your personal interests
# As an AI&DS student, you can change this to whatever you want to track!
MY_INTERESTS = """
I am interested in:
- New Python libraries for Data Science.
- Updates on Large Language Models (LLMs) like Llama, GPT, or Claude.
- NVIDIA GPU news and AI hardware.
- MLOps and deploying models.

IGNORE:
- General celebrity news.
- Sports results.
- Company stock price daily fluctuations (unless it's a major merger).
"""

def screen_article(title):
    print(f"🤖 AI is thinking about: {title}...")
    
    # 2. Craft the prompt for the AI
    prompt = f"""
    You are a personal news filter for an AI & Data Science student.
    USER INTERESTS: {MY_INTERESTS}
    
    ARTICLE TO CHECK: "{title}"
    
    Does this article match the user's interests? 
    Answer with ONLY one word: 'YES' or 'NO'.
    """
    
    # 3. Call your local Llama model
    response = ollama.generate(model='llama3.2', prompt=prompt)
    
    # Get the text response and clean it
    decision = response['response'].strip().upper()
    return "YES" in decision

# 4. Let's test it with two examples
test_titles = [
    "NVIDIA announces new Blackwell GPUs for AI training",
    "Local football team wins state championship"
]

for t in test_titles:
    if screen_article(t):
        print(f"✅ KEEP: {t}")
    else:
        print(f"🗑️ SKIP: {t}")