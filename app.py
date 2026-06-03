import pickle

with open("model/sentiment_model.pkl", "rb") as file:
    model = pickle.load(file)

print("="*50)
print("TWITTER SENTIMENT ANALYZER")
print("="*50)

while True:

    tweet = input("\nEnter Tweet: ")

    prediction = model.predict([tweet])[0]

    print(f"\nSentiment: {prediction}")

    again = input("\nCheck another tweet? (y/n): ")

    if again.lower() != 'y':
        break