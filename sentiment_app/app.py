from flask import Flask, render_template, request
from textblob import TextBlob

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    if request.method == 'POST':
        rawtext = request.form['rawtext']
        blob = TextBlob(rawtext)
        
        polarity = round(blob.sentiment.polarity, 2)
        subjectivity = round(blob.sentiment.subjectivity, 2)
        
        if polarity > 0.1:
            res_class = "Positive"
        elif polarity < -0.1:
            res_class = "Negative"
        else:
            res_class = "Neutral"
            
        return render_template('index.html', 
                               text=rawtext, 
                               result=res_class, 
                               pol=polarity, 
                               subj=subjectivity)

if __name__ == '__main__':
    app.run(debug=True)