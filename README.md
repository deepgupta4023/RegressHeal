# RegressHeal 📈🛡️

RegressHeal is a self-healing machine learning project designed to automate the lifecycle of regression models. By utilizing **DVC** for data versioning and **MLflow** for experiment tracking, the system detects performance degradation (data/concept drift) in production and triggers automatic remediation and self-healing pipelines.

## 🚀 Built With
*   **Python 3** - Core programming language.
*   **DVC (Data Version Control)** - For tracking large datasets and models without bloating Git.
*   **MLflow** - For experiment tracking, model registry, and monitoring.
*   **Bike Sharing Demand Dataset** - The baseline regression dataset used to test time-based data drift and healing triggers.

---

## 🛠️ Project Setup & Progress Log

Here is a summary of the implementation steps completed so far.

### 1. Project Initialization
The Git repository and Data Version Control (DVC) environment have been initialized at the root level.
```bash
git init
dvc init
git commit -m "Initialize Git and DVC"
```

### 2. Dataset Selection
We chose the **Bike Sharing Demand Dataset** (hourly/daily rental counts with seasonal weather features). This dataset is ideal for a self-healing pipeline because it includes distinct temporal patterns, allowing us to easily simulate environmental drift.

### 3. Data Tracking with DVC
The baseline dataset (`dataset.csv`) was moved into the local workspace and placed under DVC tracking. DVC safely cached the file, modified the `.gitignore`, and generated a lightweight metadata pointer.
```bash
# Add the dataset to DVC tracking
dvc add data/dataset.csv

# Commit the tracking metadata pointer to Git
git add data/dataset.csv.dvc data/.gitignore
git commit -m "Track dataset.csv with DVC"
```

### 4. Remote Storage Configuration
To ensure data reproducibility across environments, a default remote storage alias named `myremote` was configured. This acts as the centralized backup location for all DVC-tracked assets.

Depending on your environment setup, one of the following remote backends was established:
```bash
# For Local/Network Testing
dvc remote add -d myremote /tmp/dvc_remote

# For AWS S3 Cloud Integration
dvc remote add -d myremote s3://your-bucket-name/path

# For Google Drive Integration
dvc remote add -d myremote gdrive://your-google-drive-folder-id
```

Changes to the pointer configurations were committed to the code repository, and the heavy data assets were pushed to the remote storage backend:
```bash
git add .dvc/config
git commit -m "Configure DVC remote storage"
dvc push
```

---

## 🔮 Next Steps
*   [ ] Write a script to simulate **data drift** using the date features of the Bike Sharing dataset.
*   [ ] Set up the **MLflow tracking server** to log baseline metrics ($R^2$, RMSE).
*   [ ] Build the core **self-healing monitoring script** to automatically trigger retraining via DVC when performance degrades.
