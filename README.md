
# 🔐 FileSentinel
### File Integrity Monitoring & Change Detection System

FileSentinel is a Python-based defensive cybersecurity application
that monitors files and detects unexpected changes using SHA-256
cryptographic hashing.

## 🚀 Features

- SHA-256 file fingerprint generation
- File and folder scanning
- Modified file detection
- New file detection
- Deleted file detection
- Baseline creation and management
- Manual approval before updating the baseline
- Interactive Streamlit dashboard
- Downloadable CSV scan reports

## 🛠️ Technologies Used

- Python
- SHA-256 (hashlib)
- Streamlit
- JSON
- CSV

## ⚙️ Installation

1. Clone the repository:

   git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to the project directory:

   cd FileSentinel

3. Create a virtual environment:

   python -m venv venv

4. Activate the environment on Windows:

   venv\Scripts\activate

5. Install dependencies:

   pip install -r requirements.txt

## ▶️ Run the Application

streamlit run app.py

The application will open in your browser.

## 🔍 How It Works

1. Select a folder to monitor.
2. Create an initial baseline of file hashes.
3. Scan the folder to calculate current SHA-256 hashes.
4. Compare current hashes with the saved baseline.
5. Identify unchanged, modified, added and deleted files.
6. Review detected changes and approve baseline updates.
7. Export scan results as a CSV report.

## 🔒 Security Notes

FileSentinel is an educational cybersecurity project.

SHA-256 hashing is used to identify file-content changes.
The baseline is stored locally in JSON format and is not
protected against deliberate tampering.

This project is intended for local file-integrity monitoring,
not as a replacement for enterprise security monitoring systems.

## 👨‍💻 Author

Raed Husayn

Computer Science and Data Science Engineering Student
