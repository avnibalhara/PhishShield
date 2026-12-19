# 🛡️ PhishShield

PhishShield is a simple machine learning project that checks SMS messages and predicts whether they are spam or legitimate.

I built this project using Python and machine learning to understand how text classification works.

## Features

- Predicts whether a message is spam or legitimate.
- Uses machine learning to analyse message text.
- Shows the model's spam confidence score.
- Highlights suspicious words and links.
- Keeps a history of analysed messages.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Streamlit
- Joblib

## Dataset

This project uses the **SMS Spam Collection Dataset** from the UCI Machine Learning Repository.

The dataset contains SMS messages labelled as spam or ham (legitimate).

## How to Run

1. Clone this repository.
2. Open the project folder in Terminal.
3. Create and activate a virtual environment.
4. Install the required libraries:

```bash
pip install -r requirements.txt
```

5. Train the model:

```bash
python train_model.py
```

6. Start the application:

```bash
streamlit run app.py
```

## Project Structure

```text
PhishShield/
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
├── data/
├── models/
└── .gitignore
```

## Note

PhishShield is an educational project. Its predictions are not a guarantee that a message is safe or malicious. It is a basic spam classifier, not a fully validated phishing detection system.

## Author

Built as a beginner machine learning and cybersecurity project.
