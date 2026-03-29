from transformers import pipeline
import datetime
 
# 1. Load sentiment analysis model
sentiment_model = pipeline("sentiment-analysis")
 
# 2. Store mood log entries
mood_log = []
 
# 3. Start monitoring loop
print("Welcome to MindTrack. Type your daily journal entry. Type 'exit' to stop.\n")
 
while True:
    entry = input("Your Entry: ")
    if entry.lower() == "exit":
        break
 
    # Analyze sentiment
    result = sentiment_model(entry)[0]
    mood = result["label"]
    score = result["score"]
    
    # Save entry with timestamp
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    mood_log.append({"time": timestamp, "entry": entry, "mood": mood, "confidence": round(score, 2)})
 
    # Feedback to user
    print(f"Detected mood: {mood} (Confidence: {score:.2f})")
    print("-" * 50)
 
# 4. Summary report
print("\nMood Monitoring Summary:")
for log in mood_log:
    print(f"[{log['time']}] Mood: {log['mood']} | Entry: {log['entry'][:50]}...")