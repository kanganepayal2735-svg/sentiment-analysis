# AI Sentiment Analysis Pro 🚀

A professional, full-screen web application built with **Python (Flask)** and **Natural Language Processing (TextBlob)**. This tool analyzes the emotional tone of any given text and provides real-time feedback on Polarity and Subjectivity using a modern Glassmorphism UI.

## 🌟 Features
- **Real-time NLP Analysis:** Classifies text into Positive, Negative, or Neutral categories.
- **Detailed Metrics:** Displays Polarity scores (-1 to 1) and Subjectivity scores (0 to 1).
- **Dynamic UI:** The interface changes color based on the result (Green for Positive, Red for Negative, Blue for Neutral).
- **Professional Design:** High-contrast Glassmorphism design with responsive typography.

## 🛠️ Tech Stack
- **Backend:** Python 3.x, Flask
- **NLP Library:** TextBlob (based on NLTK)
- **Frontend:** HTML5, CSS3 (Custom Glassmorphism), Google Fonts (Inter)

## 📋 Prerequisites
Before running this project, ensure you have Python installed. You will also need to install the following dependencies:

```bash
pip install Flask textblob
python -m textblob.download_corpora

How to Run
Clone or Download the project folder.

Open your terminal or command prompt and navigate to the project directory:
type=cd sentiment_app
Start the Flask server:
type=python app.py
Open your browser and visit:
http://127.0.0.1:5000