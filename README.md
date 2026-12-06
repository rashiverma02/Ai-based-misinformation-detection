# TruthLens – AI-Based Misinformation Detection

## About the Project
TruthLens is an AI-based misinformation detection system designed to identify potentially fake or misleading news using Machine Learning and Natural Language Processing (NLP).

The project analyzes news content and predicts whether the information is **Fake or Real**. It also includes OCR functionality to extract text from uploaded news images for analysis.

## Key Features
- Fake and real news classification using Machine Learning.
- Text preprocessing and feature extraction using NLP techniques.
- OCR-based text extraction from news images.
- Multiple trained ML models for misinformation detection.
- Interactive web interface for submitting news content and viewing predictions.

## Machine Learning Models
The project includes the following trained models:

- Logistic Regression
- Support Vector Machine (SVM)
- Random Forest
- IFND Text Classification Model

## Datasets
The project uses the following datasets:

- **WELFake Dataset:** Contains fake and real news articles.
- **IFND Dataset:** Indian Fake News Dataset containing labelled news information.

## Technologies Used
- Python
- Machine Learning
- Natural Language Processing (NLP)
- Scikit-learn
- OCR
- Streamlit
- Pandas and NumPy

## Project Structure

```text
truthlensee/
│
├── app.py
├── ui.py
├── predict.py
├── ocr.py
├── requirements.txt
├── packages.txt
├── config.toml
│
├── models/
│   ├── ifnd_text_model.joblib
│   ├── lr_original.joblib
│   ├── random_forest.joblib
│   └── svm_model.joblib
│
└── datasets/
    ├── IFND.csv
    └── WELFake_Dataset.csv
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/rashiverma02/Ai-based-misinformation-detection.git
```

2. Navigate to the project directory:

```bash
cd Ai-based-misinformation-detection/truthlensee
```

3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
streamlit run app.py
```

## Project Objective
The main objective of TruthLens is to explore how Machine Learning, NLP, and OCR technologies can help identify misinformation and support more informed consumption of digital news.

## Future Scope
- Improve model performance and generalization.
- Expand multilingual misinformation detection.
- Enhance image-based news verification.
- Integrate explainable AI for prediction transparency.
