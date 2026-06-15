## Project Overview

This project implements a Machine Learning based **MBTI (Myers--Briggs
Type Indicator) personality prediction system**.\
The model analyzes text data (such as social media posts) and predicts a
person's personality type based on their writing patterns.

The project includes: - Text preprocessing and cleaning - Feature
extraction using TF-IDF - Training and evaluation of multiple ML
models - Model performance comparison - Saving the trained model for
future predictions - New text classification

------------------------------------------------------------------------

## Dataset

The project uses an MBTI personality dataset containing:

-   **text**: User-generated text/posts
-   **label**: MBTI personality category

The model learns patterns from text to classify users into MBTI
personality types.

------------------------------------------------------------------------

## Technologies Used

-   Python
-   Pandas
-   NumPy
-   Scikit-learn
-   NLTK
-   Matplotlib
-   Seaborn
-   XGBoost
-   Joblib
-   Flask (for future API deployment)

------------------------------------------------------------------------

## Machine Learning Workflow

1.  Import required libraries
2.  Configure preprocessing and model parameters
3.  Clean and preprocess text:
    -   Convert text to lowercase
    -   Remove URLs
    -   Remove special characters and numbers
    -   Tokenization
    -   Stopword removal
    -   Lemmatization
4.  Convert text into numerical features using:

**TF-IDF Vectorization**

5.  Train different classification models
6.  Evaluate models using:
    -   Accuracy
    -   F1 Score
    -   Cross-validation
7.  Save the best performing model

------------------------------------------------------------------------

## Models Used

The notebook compares multiple machine learning algorithms including:

-   Logistic Regression
-   Random Forest
-   Support Vector Machine (SVM)
-   XGBoost

The best-performing model is saved as:

    model.pkl
    vectorizer.pkl

------------------------------------------------------------------------

## Installation

Clone the repository:

``` bash
git clone <repository-url>
cd <repository-folder>
```

Install dependencies:

``` bash
pip install pandas numpy scikit-learn nltk matplotlib seaborn xgboost wordcloud flask flask-cors joblib
```

------------------------------------------------------------------------

## Running the Project

Open the notebook:

``` bash
jupyter notebook mbti.ipynb
```

Run the cells sequentially.

------------------------------------------------------------------------

## Prediction Example

After training, the model can classify new text:

Example input:

    "I enjoy solving problems, learning new things, and working independently."

Output:

    Predicted MBTI Personality Type

------------------------------------------------------------------------

## Project Structure

    MBTI-Personality-Prediction/
    │
    ├── mbti.ipynb
    ├── model.pkl
    ├── vectorizer.pkl
    ├── README.md
    │
    └── dataset/
        └── twitter_MBTI.csv

------------------------------------------------------------------------

## Future Improvements

-   Build a Flask REST API
-   Create a web interface
-   Improve accuracy using deep learning models
-   Add real-time social media text analysis
-   Deploy the model using cloud platforms

------------------------------------------------------------------------

## Author

Created as a Machine Learning / Data Science project.

------------------------------------------------------------------------

## License

This project is for educational and research purposes.
