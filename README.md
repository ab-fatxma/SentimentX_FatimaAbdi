# SentimentX_FatimaAbdi
Final Project – Sentiment Analysis App (COMP 318)

## Overview
SentimentX is a simple Python-based sentiment analysis program that classifies text as **Very Positive, Positive, Slightly Positive, Neutral, Slightly Negative, Negative, or Very Negative**.

This script uses:
- A scoring dictionary for common positive and negative words  
- Negation handling (e.g., “not happy”, “never good”)  
- Token processing  
- A weighted scoring system  
- A final sentiment classification  

The goal of this project is to demonstrate basic NLP logic without using machine learning models.

---

## Features
### ✔ Tokenization  
The input sentence is split into tokens for analysis.

### ✔ Sentiment Scoring  
Each word contributes a positive or negative score based on the sentiment dictionary.

### ✔ Negation Handling  
Words such as **not**, **never**, and **no** flip the meaning of the next sentiment word.

### ✔ Word-Level Contribution Display  
Shows how each token affects the final score.

### ✔ Final Sentiment Output  
Displays the resulting sentiment category.

---

## Example Outputs
Sample classifications (positive, negative, etc.) can be found in the `screenshots/` folder.

---

## How to Run
1. Make sure you have Python 3 installed.  
2. Download the script:  
   `sentimentx_fatima_abdi.py`  
3. Open a terminal and run:
4. Type any sentence when prompted to see its sentiment classification.

---

## Project Files
- `sentimentx_fatima_abdi.py` – main Python script  
- `screenshots/` – sample outputs  
- `README.md` – project documentation  

---

## Video Presentation
A short video demonstration of this project is available here:  
➡️ **YouTube:** https://www.youtube.com/watch?v=DHw5HY5JsK8

---

## GitHub Repository
This repository contains all code and documentation for the SentimentX project, submitted as part of the final course assignment.
