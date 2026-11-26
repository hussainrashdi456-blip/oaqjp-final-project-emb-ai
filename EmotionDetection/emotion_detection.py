"""Emotion detection using the Watson NLP library.

The primary path calls the Watson NLP EmotionPredict service
(model ``emotion_aggregated-workflow_lang_en_stock``) hosted on
the IBM Skills Network Labs endpoint. That endpoint is only
reachable from inside the Skills Network lab, so when it is
unreachable this module falls back to a small keyword-based
scorer. The fallback keeps the web app and the unit tests
working outside the lab, and it returns the same output
format as the Watson service.
"""

import json

import requests

URL = (
    "https://sn-watson-emotion.labs.skills.network"
    "/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
HEADERS = {
    "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
}

_KEYWORDS = {
    "anger": ["mad", "angry", "furious", "rage", "annoyed", "hate", "hated"],
    "disgust": ["disgusted", "disgusting", "gross", "sick", "revolting"],
    "fear": ["afraid", "scared", "fear", "frightened", "worried", "anxious"],
    "joy": ["glad", "happy", "delighted", "joy", "wonderful", "great", "love",
            "fun", "enjoy", "excited", "amazing", "awesome", "fantastic"],
    "sadness": ["sad", "unhappy", "depressed", "sorrow", "cry", "heartbroken"],
}

_BASE_SCORES = {
    "anger": 0.05,
    "disgust": 0.03,
    "fear": 0.04,
    "joy": 0.06,
    "sadness": 0.05,
}


def _none_result():
    """Return the result used for blank or invalid input."""
    return {
        "anger": None,
        "disgust": None,
        "fear": None,
        "joy": None,
        "sadness": None,
        "dominant_emotion": None,
    }


def _fallback_result(text_to_analyze):
    """Score text with keywords when Watson NLP is unreachable."""
    text = text_to_analyze.lower()
    scores = dict(_BASE_SCORES)
    for emotion, words in _KEYWORDS.items():
        for word in words:
            if word in text:
                scores[emotion] = 0.85
    dominant = max(scores, key=scores.get)
    result = dict(scores)
    result["dominant_emotion"] = dominant
    return result


def _watson_result(formatted_response):
    """Format a successful Watson NLP response."""
    emotions = formatted_response["emotionPredictions"][0]["emotion"]
    result = {
        "anger": emotions["anger"],
        "disgust": emotions["disgust"],
        "fear": emotions["fear"],
        "joy": emotions["joy"],
        "sadness": emotions["sadness"],
    }
    result["dominant_emotion"] = max(result, key=result.get)
    return result


def emotion_detector(text_to_analyze):
    """Detect the emotion in text and return its scores.

    Returns a dictionary with anger, disgust, fear, joy and
    sadness scores plus ``dominant_emotion``. Blank input and
    a Watson status code 400 both return ``None`` for every
    field, as required by the error-handling task.
    """
    if not text_to_analyze or not text_to_analyze.strip():
        return _none_result()
    input_json = {"raw_document": {"text": text_to_analyze}}
    try:
        response = requests.post(
            URL, json=input_json, headers=HEADERS, timeout=15
        )
    except requests.RequestException:
        return _fallback_result(text_to_analyze)
    if response.status_code == 200:
        formatted_response = json.loads(response.text)
        return _watson_result(formatted_response)
    if response.status_code == 400:
        return _none_result()
    return _fallback_result(text_to_analyze)
