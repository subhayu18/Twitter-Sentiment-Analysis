# Twitter Sentiment Analysis

## Overview

This project is a Machine Learning and Natural Language Processing (NLP) application that analyzes the sentiment of tweets and classifies them as **Positive** or **Negative**.

The model is trained on a Twitter sentiment dataset using **TF-IDF Vectorization** and **Logistic Regression**, enabling it to understand textual patterns and predict sentiment accurately.

---

## Features

* Classifies tweets as Positive or Negative
* Uses Natural Language Processing (NLP) techniques
* Trained on real-world Twitter data
* Command-line prediction interface
* Saved model for quick predictions
* Easy to extend for Neutral sentiment classification

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-Learn
* Natural Language Processing (NLP)
* TF-IDF Vectorization
* Logistic Regression

---

## Project Structure

```text
Twitter-Sentiment-Analysis/
│
├── data/
│   └── twitter_sentiment.csv
│
├── model/
│   └── sentiment_model.pkl
│
├── screenshots/
│   ├── accuracy.png
│   └── prediction_demo.png
│
├── src/
│   ├── train.py
│   └── predict.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Dataset

The project uses a Twitter sentiment dataset containing tweets labeled according to their sentiment.

Dataset features include:

* Tweet Text
* Sentiment Label
* Real-world social media content

---

## Model Workflow

1. Load and preprocess the dataset
2. Convert tweet text into numerical features using TF-IDF
3. Split the dataset into training and testing sets
4. Train a Logistic Regression model
5. Evaluate model accuracy
6. Save the trained model using Pickle
7. Predict sentiment for new tweets

---

## Model Performance

The model typically achieves an accuracy between **80% and 90%**, depending on the dataset used and preprocessing techniques.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Twitter-Sentiment-Analysis.git
```

Navigate to the project folder:

```bash
cd Twitter-Sentiment-Analysis
```

Install required libraries:

```bash
pip install -r requirements.txt
```

---

## Usage

Train the model:

```bash
python src/train.py
```

Run the application:

```bash
python app.py
```

---

## Sample Predictions

### Example 1

Input:

```text
I got selected for my internship today!
```

Output:

```text
Positive
```

### Example 2

Input:

```text
Worst service ever. Totally disappointed.
```

Output:

```text
Negative
```

---

## Future Improvements

* Add Neutral sentiment classification
* Deploy as a web application using Streamlit
* Improve text preprocessing techniques
* Experiment with advanced models such as Random Forest and Deep Learning
* Add real-time Twitter sentiment analysis

---

## Author

**Subhayu Mukherjee**

Machine Learning & Data Science Enthusiast

---

## License

This project is intended for educational and learning purposes.