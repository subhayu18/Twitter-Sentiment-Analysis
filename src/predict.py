import pickle

with open("model/spam_classifier.pkl", "rb") as file:
    model = pickle.load(file)

message = input("Enter Email/SMS Text: ")

prediction = model.predict([message])[0]

if prediction == 1:
    print("\nSpam Message")
else:
    print("\nNot Spam")