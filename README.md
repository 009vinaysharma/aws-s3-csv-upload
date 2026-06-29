# AWS S3 CSV Upload using Python (Boto3)

## 📌 Project Overview

This project demonstrates how to upload a CSV file to an Amazon S3 bucket using Python and the Boto3 library. AWS CLI is used to configure IAM credentials, and the uploaded file is verified using AWS CLI commands.

---

## 🚀 Technologies Used

- Python 3
- Boto3
- AWS CLI
- Amazon S3
- IAM

---

## 📁 Project Structure

```
S3_PROJECT/
│── upload_csv.py
│── student_test_data_with_names.csv
│── requirements.txt
│── README.md
│── .gitignore
```

---

## ⚙️ Setup

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure AWS CLI

```bash
aws configure
```

Enter:

- AWS Access Key ID
- AWS Secret Access Key
- Region: ap-south-1
- Output: json

---

## ▶️ Run the Project

```bash
python upload_csv.py
```

---

## ✅ Verify Upload

```bash
aws s3 ls s3://amzn-s3-task-by-vinay-sharma-arya/uploads/
```

---

## 📂 Upload Location

```
uploads/student_test_data_with_names.csv
```

---

## 📖 Features

- Upload CSV file to Amazon S3
- AWS CLI Authentication
- IAM User Access
- Error Handling using Boto3
- Upload Verification using AWS CLI

---

## 👨‍💻 Author

**Vinay Sharma**