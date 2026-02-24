# Linear Regression Housing Model

A machine learning project demonstrating linear regression for house price prediction. This project showcases data preprocessing, feature engineering, model training, and performance evaluation using scikit-learn and pandas.

## Features

- **Linear Regression Model**: Train models for continuous price prediction
- **Feature Engineering**: One-hot encoding for categorical variables
- **Data Preprocessing**: Data loading and normalization with pandas
- **Train/Test Split**: Proper data separation for unbiased evaluation
- **Database Integration**: SQLAlchemy for structured data storage
- **Model Evaluation**: Coefficient analysis and prediction accuracy

## Tech Stack

- **Language**: Python 3
- **Machine Learning**: scikit-learn
- **Data Processing**: pandas, numpy
- **Database**: SQLite with SQLAlchemy ORM
- **Jupyter**: Notebook-based experimentation

## Getting Started

### Prerequisites

- Python 3.7+
- pip

### Installation

```bash
pip install scikit-learn pandas numpy sqlalchemy
```

### Running the Model

```bash
python model_encoding.py
```

## Project Structure

```
linear-regression-housing/
├── model_encoding.py      # Main ML pipeline with one-hot encoding
├── lrmodel.ipynb         # Jupyter notebook for experimentation
├── data.db               # SQLite database
└── houses.sqlite         # Alternative data storage
```

## Model Pipeline

1. **Data Storage**: House records stored in SQLite with features (size, location, price)
2. **Data Loading**: Pandas reads data from database
3. **Feature Engineering**: One-hot encoding of categorical location variable
4. **Data Splitting**: 80% training, 20% testing with random seed
5. **Model Training**: Linear regression fit on training data
6. **Predictions**: Generate price predictions on test set
7. **Evaluation**: Display intercept, coefficients, and feature importance

## Features

- **Categorical Encoding**: One-hot encoding converts location strings to numerical features
- **Model Coefficients**: Analyze impact of each feature on house price
- **Train/Test Evaluation**: Separate datasets prevent overfitting
- **Scalable Design**: Easily extend with additional features or data

## Sample Data

The model is trained on housing data with:

- **Features**: House size (sqft), location (categorical)
- **Target**: Price (continuous variable)
- **Locations**: suburb, city, rural

## Usage

The script trains a model, displays coefficients, and provides prediction capabilities for new houses based on size and location.

