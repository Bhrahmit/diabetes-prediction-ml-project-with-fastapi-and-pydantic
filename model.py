# import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import OrdinalEncoder
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
import pickle

# load the dataset
data = pd.read_csv("C:/Users/Smit Kumavat/Downloads/diabetes_prediction_dataset.csv")
print("Real data:")
print(data.head())
print("\nData info:")
print(data.info())
print("\nData types:")
print(data.dtypes)
print("shape of data")
print(data.shape)
# separate label and features
X = data.drop("diabetes", axis=1)
y = data["diabetes"]

# identify categorical and numerical columns
categorical_cols = X.select_dtypes(include=["object"]).columns.tolist()
numerical_cols = X.select_dtypes(include=["int64", "float64"]).columns.tolist()

print(f"\nCategorical columns: {categorical_cols}")
print(f"Numerical columns: {numerical_cols}")

# Create preprocessing pipeline
preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numerical_cols),
        ('cat', OrdinalEncoder(handle_unknown='use_encoded_value', unknown_value=-1), categorical_cols)
    ]
)

# Create full pipeline with preprocessing and model
pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('classifier', SVC(kernel="linear", probability=True))
])

# train test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=47
)
print(
    f"\nShapes - X_train: {X_train.shape}, X_test: {X_test.shape}, y_train: {y_train.shape}, y_test: {y_test.shape}"
)

# model training
pipeline.fit(X_train, y_train)

# model evaluation (checking accuracy)
X_train_prediction = pipeline.predict(X_train)
training_data_accuracy = accuracy_score(y_train, X_train_prediction)
print(f"\nTraining data accuracy score: {training_data_accuracy:.4f}")

# apply model on test data
X_test_prediction = pipeline.predict(X_test)
test_data_accuracy = accuracy_score(y_test, X_test_prediction)
print(f"Test data accuracy score: {test_data_accuracy:.4f}")

# save the complete pipeline (includes preprocessing)
with open("diabetes_model.pkl", "wb") as model_file:
    pickle.dump(pipeline, model_file)

print("\nComplete pipeline saved successfully!")
print("Now your API can handle raw input data directly!")