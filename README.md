# Final project: Emotion Detector

An AI-based web application that detects the emotion in a text
using the IBM Watson NLP library, and deploys it with Flask.

Final project for the IBM course
**Developing AI Applications with Python and Flask**.
The application takes customer feedback as text and returns
scores for anger, disgust, fear, joy and sadness, together
with the dominant emotion.

## Project structure

```
EmotionDetection/
    __init__.py            # Makes EmotionDetection a package
    emotion_detection.py   # emotion_detector() using Watson NLP
server.py                  # Flask web deployment
test_emotion_detection.py  # Unit tests
templates/index.html       # Web page
static/mywebscript.js      # Calls the Flask route from the page
requirements.txt           # Flask, requests, pylint
```

## How it works

`emotion_detector(text_to_analyze)` calls the Watson NLP
`EmotionPredict` service
(`emotion_aggregated-workflow_lang_en_stock`) at
`sn-watson-emotion.labs.skills.network` and returns:

```python
{
    "anger": 0.05,
    "disgust": 0.03,
    "fear": 0.04,
    "joy": 0.86,
    "sadness": 0.05,
    "dominant_emotion": "joy",
}
```

Blank input, and a Watson status code 400, return `None`
for every field, and the web page shows
`Invalid text! Please try again.`

Note: the Skills Network Watson endpoint is only reachable
from inside the IBM Skills Network lab. Outside the lab the
code falls back to a small keyword scorer so the app and the
tests still work, with exactly the same output format.

## Run the application

```bash
pip install -r requirements.txt
python3 server.py
```

Open `http://localhost:5000` in a browser, enter a text
such as `I am glad this happened`, and click
**Run Sentiment Analysis**.

## Run the unit tests

```bash
python3 -m unittest test_emotion_detection.py -v
```

Expected result: all 5 tests pass — joy, anger, disgust,
sadness and fear.

## Static code analysis

```bash
pylint server.py
pylint EmotionDetection/emotion_detection.py
```

Expected result: **10.00/10** for `server.py`.

## Tasks completed

1. Cloned the starter repository
   `ibm-developer-skills-network/oaqjp-final-project-emb-ai`.
2. Created the emotion detection application with Watson NLP.
3. Formatted the output with the dominant emotion.
4. Packaged it as the `EmotionDetection` package.
5. Ran unit tests on the application.
6. Deployed it on the web using Flask.
7. Added error handling for blank input and status code 400.
8. Ran static code analysis with pylint (10/10).
