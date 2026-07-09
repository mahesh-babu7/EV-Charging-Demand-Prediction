# ⚡ Spatial–Temporal EV Charging Demand Prediction and Future Charging Station Recommendation Using a Hybrid GNN–LSTM Architecture

## 📖 Overview

Electric Vehicle (EV) adoption is growing rapidly, increasing the demand for efficient charging infrastructure. This project predicts future EV charging demand using a **Hybrid Graph Neural Network (GNN) and Long Short-Term Memory (LSTM)** model. It also recommends optimal locations for installing new charging stations based on the predicted demand.

The GNN captures spatial relationships among charging stations, while the LSTM learns temporal charging patterns, resulting in accurate demand forecasting and intelligent infrastructure planning.

---

## 🎯 Objectives

* Predict hourly EV charging demand.
* Capture spatial relationships between charging stations.
* Learn temporal demand patterns using deep learning.
* Recommend optimal locations for future charging stations.
* Support smart city infrastructure planning.

---

## ✨ Features

* Hybrid GNN–LSTM architecture
* EV charging demand prediction
* Graph-based spatial learning
* Time-series forecasting
* Charging station recommendation
* Interactive recommendation map
* Data preprocessing pipeline
* Performance evaluation using standard metrics

---

## 🛠️ Technologies Used

* Python
* PyTorch
* PyTorch Geometric
* Graph Neural Networks (GNN)
* Long Short-Term Memory (LSTM)
* Pandas
* NumPy
* NetworkX
* Matplotlib
* Scikit-learn
* CBC Optimization Solver

---

## 🏗️ System Architecture

```text
Historical Charging Data
          │
          ▼
 Data Preprocessing
          │
          ▼
 Graph Construction
          │
          ▼
 Graph Neural Network
          │
          ▼
         LSTM
          │
          ▼
 Demand Prediction
          │
          ▼
Optimization Module
          │
          ▼
Charging Station Recommendation
```

---

## 📂 Project Structure

```text
EV-Charging-Demand-Prediction/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│
├── scripts/
│   ├── preprocess.py
│   ├── train.py
│   ├── predict.py
│   └── recommend.py
│
├── results/
│   ├── predictions/
│   ├── recommendations/
│   └── recommendation_map.html
│
├── requirements.txt
├── README.md
└── LICENSE
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/EV-Charging-Demand-Prediction.git
```

Move into the project directory:

```bash
cd EV-Charging-Demand-Prediction
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

### Step 1: Preprocess the Dataset

```bash
python preprocess.py
```

### Step 2: Train the Model

```bash
python train.py
```

### Step 3: Generate Demand Predictions

```bash
python predict.py
```

### Step 4: Recommend Charging Stations

```bash
python recommend.py
```

---

## 📊 Output

The project generates:

* Predicted EV charging demand
* Evaluation metrics (MAE and RMSE)
* Recommended charging station locations
* Interactive recommendation map
* Prediction and recommendation result files

---

## 📈 Model Evaluation

The forecasting model is evaluated using:

* Mean Absolute Error (MAE)
* Root Mean Square Error (RMSE)

These metrics measure the prediction accuracy of the proposed model.

---

## 🌍 Applications

* Smart City Planning
* EV Infrastructure Development
* Urban Transportation
* Energy Management
* Sustainable Mobility
* Data-Driven Decision Making

---

## 🚀 Future Enhancements

* Multi-step demand forecasting
* Weather-aware demand prediction
* Traffic-aware charging demand analysis
* Real-time data integration
* Web dashboard using Streamlit
* Cloud deployment
* Mobile application support

---

## 👨‍💻 Author

**Mahesh Babu Edluri**

M.Tech – Computer Science Engineering

**Areas of Interest:**

* Artificial Intelligence
* Machine Learning
* Deep Learning
* Data Science
* Smart City Solutions

---

## 📄 License

This project is released for educational and research purposes. Feel free to use and modify it with proper attribution.

---

## ⭐ Support

If you found this project useful, consider giving it a **⭐ Star** on GitHub. Your support is appreciated!
