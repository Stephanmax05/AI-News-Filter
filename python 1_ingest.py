import feedparser

# This is a 'link' to a list of news articles
url = "https://techcrunch.com/feed/"
feed = feedparser.parse(url)

print("--- LATEST NEWS TITLES ---")
for entry in feed.entries[:5]:
    print("- " + entry.title)