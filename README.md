# Financial Stress Prediction Using Machine Learning

## 📌 Introduction
Financial stress is a growing problem that affects an individual’s mental well-being, productivity, and quality of life. It is influenced by multiple financial and personal factors such as income, expenses, savings, and debt. Traditional methods of assessing financial stress are often manual, subjective, and inefficient.

This project presents a **machine learning–based financial stress prediction system** that automatically analyzes financial data and classifies individuals into different stress levels. The system helps in identifying high-risk individuals early and supports data-driven decision-making.

---

## 🎯 Objectives
The main objectives of this project are:
- To study and analyze financial factors contributing to stress
- To perform data cleaning and exploratory data analysis on financial data
- To build and compare multiple machine learning classification models
- To accurately predict financial stress levels
- To derive insights that can help in early intervention and planning

---

## 🧠 Problem Statement
Financial stress depends on a combination of income patterns, spending behavior, debt levels, and savings. Manual evaluation of these parameters is time-consuming and may lead to inconsistent results.

**Problem:**  
How can financial stress be predicted accurately using data-driven techniques?

**Proposed Solution:**  
A machine learning model trained on historical financial data can learn hidden patterns and automatically classify stress levels with better accuracy and consistency.

---

## 🛠️ Technologies Used
- **Programming Language:** Python  
- **Libraries & Tools:**
  - Pandas – data manipulation and analysis
  - NumPy – numerical computations
  - Matplotlib & Seaborn – data visualization
  - Scikit-learn – machine learning algorithms
- **Development Environment:** Jupyter Notebook  

---

## 📊 Dataset Description
- The dataset is structured and contains financial and demographic attributes
- Important features include:
  - Income
  - Monthly expenses
  - Savings
  - Debt
  - Other relevant financial indicators
- **Target Variable:** Financial Stress Level (Low / Medium / High)

### Data Preprocessing
The following preprocessing steps were performed:
- Handling missing and inconsistent values
- Encoding categorical variables
- Feature scaling and normalization
- Preparing data for machine learning models

---

## 🔍 Exploratory Data Analysis (EDA)
EDA was carried out to understand the dataset and extract insights:
- Distribution analysis of income, expenses, and savings
- Correlation analysis between financial factors and stress levels
- Identification of trends and patterns using visualizations
- Detection of outliers that may affect predictions

Visual tools such as histograms, bar plots, and heatmaps were used.

---

## ⚙️ Project Workflow
1. Data collection and loading  
2. Data cleaning and preprocessing  
3. Exploratory Data Analysis (EDA)  
4. Feature engineering  
5. Model selection  
6. Model training  
7. Model evaluation  
8. Financial stress prediction  

---

## 🤖 Machine Learning Models Used

### 1. Logistic Regression
- Used as a baseline classification model
- Simple, fast, and interpretable

### 2. Decision Tree Classifier
- Handles non-linear relationships
- Easy to interpret and visualize

### 3. Random Forest Classifier
- Ensemble learning technique
- Reduces overfitting and improves accuracy
- Selected as the final model based on performance

---

## 📈 Model Evaluation
The models were evaluated using:
- Accuracy
- Precision
- Recall
- Confusion Matrix

The Random Forest model provided the best balance between accuracy and reliability.

---

## 🚀 How to Run the Project

### Step 1: Clone the Repository
```bash
git clone https://github.com/yashrenuse/financial_stress_project.git
cd financial_stress_project

pip install -r requirements.txt

jupyter notebook

financial_stress_project/
│
├── data/               # Dataset files
├── notebooks/          # Jupyter notebooks
├── models/             # Saved machine learning models
├── requirements.txt    # Project dependencies
├── README.md           # Project documentation

✅ Results and Insights

The system successfully predicts financial stress levels

Income, expenses, and debt were identified as major contributing factors

The Random Forest model achieved the highest accuracy

The model demonstrates strong potential for real-world financial analysis

Future Enhancements

Use larger and real-world datasets

Deploy the model using Flask or Streamlit

Integrate real-time financial data

Apply advanced deep learning techniques

Build a user-friendly dashboard for stress monitoring

👤 Author

Yash Renuse

GitHub: https://github.com/yashrenuse

LinkedIn: https://www.linkedin.com/in/yash-renuse08

📌 Conclusion

This project demonstrates how machine learning can be effectively used to solve real-world financial problems. By automating financial stress prediction, the system provides an objective, scalable, and efficient solution that can support better financial planning and early intervention.
"
📄 License
This project is developed for academic and research purposes, with potential for commercial scalability in future versions.

👤 Author
Yash Renuse

GitHub: https://github.com/yashrenuse
LinkedIn: https://www.linkedin.com/in/yash-renuse08
⭐ If you find this project useful, consider giving it a star!

