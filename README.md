# Water Quality Prediction and Analysis

## Project Overview

Water Quality Prediction and Analysis is a machine learning project that analyzes water quality parameters and predicts whether a water sample is potable or non-potable.

The project uses machine learning classification algorithms to study water quality data and evaluate their prediction performance.

## Objectives

- Analyze water quality parameters.
- Handle missing values in the dataset.
- Perform exploratory data analysis (EDA).
- Train machine learning classification models.
- Compare model performance using evaluation metrics.
- Predict the potability of a sample water reading.

## Dataset Description

The dataset contains 3,276 records and 10 columns.

The input features include:

- pH
- Hardness
- Solids
- Chloramines
- Sulfate
- Conductivity
- Organic Carbon
- Trihalomethanes
- Turbidity

**Target variable:**
- Potability: 0 = Non-Potable, 1 = Potable

## Technologies Used

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib

## Machine Learning Algorithms

Three classification algorithms were implemented:

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier

## Model Performance

| Model | Accuracy | Precision | Recall | F1 Score |
|---|---:|---:|---:|---:|
| Logistic Regression | 60.98% | 0.00% | 0.00% | 0.00% |
| Decision Tree | 59.60% | 48.13% | 45.31% | 46.68% |
| Random Forest | 66.31% | 64.46% | 30.47% | 41.38% |

Random Forest achieved the highest accuracy, while Decision Tree achieved the highest F1 score among the three models.

## Project Structure

```text
Water-Quality-Prediction-and-Analysis/
│
├── water_quality_prediction.ipynb
├── water_potability.csv
├── README.md
│
└── saved_models/
    ├── decision_tree.pkl
    ├── logistic_regression.pkl
    └── random_forest.pkl
```

## How to Run the Project

1. Clone or download this repository.
2. Install the required Python libraries.
3. Open Jupyter Notebook.
4. Open `water_quality_prediction.ipynb`.
5. Run the notebook cells sequentially.

## Limitations

- Model performance depends on the quality and quantity of the dataset.
- Some water quality features contain missing values.
- The models may not generalize well to all real-world water samples.
- Predictions are not a substitute for laboratory water-quality testing.

## Conclusion

This project demonstrates how machine learning classification algorithms can be applied to analyze water quality data and predict water potability. The performance of three models was evaluated and compared using standard classification metrics.

**Disclaimer:** This project is for educational purposes only. Its predictions should not be used as proof that drinking water is safe. Laboratory testing is necessary to determine water safety.