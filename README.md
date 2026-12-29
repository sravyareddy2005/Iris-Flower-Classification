# 🌸 Iris Flower Classification

A Machine Learning project that predicts the species of an Iris flower based on its sepal and petal measurements using the **K-Nearest Neighbors (KNN)** algorithm.

## 🚀 Live Demo

**Try the application here:**

[🌐 Iris Flower Classification – Live App](https://iris-flower-classification-usz7xanswbsknl42zxjpbf.streamlit.app/)

## 📌 Project Overview

This project uses the built-in Iris dataset from Scikit-learn to classify flowers into three different species based on four input features.

The application allows users to enter flower measurements and predicts the corresponding Iris species.

## 🛠️ Technologies Used

- Python
- Pandas
- Scikit-learn
- Matplotlib
- Streamlit
- Google Colab
- GitHub

## 📊 Dataset Information

The Iris dataset contains 150 samples with four features:

- Sepal Length (cm)
- Sepal Width (cm)
- Petal Length (cm)
- Petal Width (cm)

**Target Classes:**

1. Iris Setosa
2. Iris Versicolor
3. Iris Virginica

## ⚙️ Machine Learning Algorithm

**K-Nearest Neighbors (KNN)**

- Training and testing split: 80% Training, 20% Testing
- Number of Neighbors (K): 3
- Random State: 42
- Test Accuracy: 100% on the selected test split (30 samples)

## ✨ Features

- Interactive web application.
- User input for four flower measurements.
- Predicts the Iris flower species.
- Displays model accuracy.
- Simple and user-friendly interface.

## 🔄 Project Workflow

1. Load the Iris dataset.
2. Explore and understand the dataset.
3. Check for missing values.
4. Visualize the dataset.
5. Split data into training and testing sets.
6. Train the KNN classification model.
7. Evaluate model performance.
8. Predict flower species.
9. Deploy the application using Streamlit Community Cloud.

## 📂 Project Structure

```text
Iris-Flower-Classification/
│
├── Iris-Flower-Classification.ipynb
├── app.py
├── requirements.txt
└── README.md
```

## 💻 Run Locally

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project folder:

```bash
cd Iris-Flower-Classification
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

## 🎯 Project Outcome

Successfully developed and deployed an interactive Machine Learning application that predicts Iris flower species using the KNN classification algorithm.

## 🔗 Project Link

- **Live Demo:** https://iris-flower-classification-usz7xanswbsknl42zxjpbf.streamlit.app/
