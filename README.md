# Smart Agriculture Analytics and Crop Prediction System

## Project Description
The Smart Agriculture Analytics Platform utilizes **Apache Spark** to process large volumes of data from IoT sensors, weather stations, and soil testing laboratories. This Big Data solution extracts, transforms, and analyzes patterns like rainfall, temperature, and region-wise agricultural conditions. Using **PySpark Machine Learning (MLlib)**, the platform accurately predicts crop yields based on input metrics. This repository demonstrates modern Big Data and DevOps practices by integrating Docker containerization and Kubernetes orchestration.

## Features Developed
- **Data Ingestion and RDDs**: Loaded data and used RDDs to query specific conditions (e.g., rice farming).
- **DataFrames and Spark SQL**: Performed complex analytical querying and Exploratory Data Analysis (EDA) on agricultural indicators.
- **ETL Pipeline**: Automated the extraction, feature engineering, and saving of filtered data to a Parquet-based centralized repository.
- **Machine Learning**: Implemented a Random Forest Classifier using PySpark MLlib that evaluates crops with over 90% test accuracy.
- **Containerization**: Packaged the Spark application with Docker.
- **Orchestration & CI/CD**: Ready for deployment with Kubernetes YAML manifests and GitHub Actions automated pipeline.

## Folder Structure
```
.
├── .github/workflows/
│   └── ci-cd.yaml          # GitHub Actions CI/CD pipeline configuration
├── k8s/
│   ├── deployment.yaml     # Kubernetes Deployment manifest
│   └── service.yaml        # Kubernetes Service manifest
├── AI_Trends.ipynb         # Original PySpark Notebook with EDA and outputs
├── app.py                  # Standalone PySpark application script
├── Crop_recommendation.csv # Agricultural Dataset
├── Dockerfile              # Containerization definition
├── requirements.txt        # Python dependencies
└── README.md               # Project Documentation
```

## Installation and Execution Steps

### 1. Local Execution (Python / PySpark)
1. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the standalone script:
   ```bash
   python app.py
   ```

### 2. Containerization (Docker)
1. Build the Docker Image:
   ```bash
   docker build -t smart-agriculture-spark:latest .
   ```
2. Run the Docker Container:
   ```bash
   docker run --rm smart-agriculture-spark:latest
   ```

### 3. Kubernetes Deployment (Minikube / Local)
1. Start Minikube and load the image:
   ```bash
   minikube start
   minikube image load smart-agriculture-spark:latest
   ```
2. Apply the Kubernetes manifests:
   ```bash
   kubectl apply -f k8s/deployment.yaml
   kubectl apply -f k8s/service.yaml
   ```
3. Check the pod status and logs:
   ```bash
   kubectl get pods
   kubectl logs -f deployment/spark-agri-app
   ```

## Output Screenshots
*(Note for Student/Submitter: Please attach the execution screenshots of your local output, Docker execution, Kubernetes pods running, and Model Evaluation Report here before final submission!)*
