
import streamlit as st
import pandas as pd

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

st.set_page_config(
    page_title="Iris Flower Classification",
    page_icon="🌸"
)

st.title("🌸 Iris Flower Classification")
st.write("Predict the Iris flower species using KNN Machine Learning.")

# Load dataset
iris = load_iris()

X = pd.DataFrame(iris.data, columns=iris.feature_names)
y = iris.target

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train KNN model
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)

# Model evaluation
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

st.subheader("Enter Flower Measurements")

sepal_length = st.number_input(
    "Sepal Length (cm)", min_value=0.0, value=5.1
)

sepal_width = st.number_input(
    "Sepal Width (cm)", min_value=0.0, value=3.5
)

petal_length = st.number_input(
    "Petal Length (cm)", min_value=0.0, value=1.4
)

petal_width = st.number_input(
    "Petal Width (cm)", min_value=0.0, value=0.2
)

if st.button("Predict Flower"):
    new_flower = pd.DataFrame(
        [[sepal_length, sepal_width, petal_length, petal_width]],
        columns=X.columns
    )

    prediction = model.predict(new_flower)

    flower_name = iris.target_names[prediction[0]]

    st.success(f"Predicted Flower: {flower_name.title()}")

st.divider()

st.subheader("Model Performance")
st.metric("Test Accuracy", f"{accuracy * 100:.2f}%")

st.write("Algorithm Used: K-Nearest Neighbors (KNN)")
st.write("Number of Neighbors: 3")
