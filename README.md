# Emotion Detector

This is a web-based emotion detection application built with Python and Flask. It utilizes the Watson NLP library to analyze user-provided text and determine the dominant emotion (anger, disgust, fear, joy, or sadness).

## Features
- Provides an easy-to-use web interface for entering text.
- Connects to the IBM Watson NLP service for robust emotion classification.
- Gracefully handles empty inputs and invalid entries.
- Fully tested using Python's `unittest` framework.
- Passes static code analysis via `pylint`.

## Usage
1. Clone this repository to your local machine.
2. Ensure you have the required dependencies installed (`Flask`, `requests`).
3. Run the application:
   ```bash
   python server.py
   ```
4. Navigate to `http://localhost:5000` in your web browser.

## Project Structure
- `EmotionDetection/`: Contains the package module for emotion detection.
  - `emotion_detection.py`: Main logic for communicating with the Watson NLP API.
- `templates/`: Contains the HTML interface.
  - `index.html`: The main web page.
- `server.py`: The Flask server that handles routes and API requests.
- `test_emotion_detection.py`: Unit tests to verify the emotion detection logic.
