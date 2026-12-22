# 📊 Cashflow Manager (Google Colab Edition)

A lightweight Python-based Command Line Interface (CLI) application designed specifically to run within **Google Colab**. This tool allows you to manage your personal finances—tracking income, expenses, and balance—while ensuring your data is safely stored in your **Google Drive**.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/Project-Daspro/blob/main/cashflow-manager.py)

## ✨ Features

- **Google Drive Integration**: Automatically mounts your Google Drive to save transaction data (`cashflow.json`) persistently.
- **Income Tracking**: Easily record your incoming funds.
- **Expense Management**: Categorize and track your spending.
- **Real-time Balance**: Instant view of your current financial standing.
- **Transaction Logs**: View a complete history of all entries with timestamps.
- **Colab Optimized**: Designed to work seamlessly with Colab's cell execution and terminal-like input.

## 🚀 How to Use in Google Colab

Since this project is optimized for Colab, follow these steps to get started:

1. **Open in Colab**: Click the [Open in Colab](https://colab.research.google.com/) badge above or upload the `.py` file to a Colab notebook.
2. **Run the Script**: Execute the code cell containing the `cashflow-manager.py` logic.
3. **Mount Google Drive**: When prompted, authorize Google Colab to access your Google Drive. This is required to save your `cashflow.json` file.
4. **Manage Finances**: Follow the on-screen menu to add transactions or view your balance.

> **Note**: By default, your data will be stored in your Google Drive at: `/content/drive/MyDrive/cashflow.json`

## 🛠️ Requirements

To run this locally (outside of Colab), you would need to modify the file paths and remove the Google Colab specific commands. For the Colab environment, you only need:

- `pytz` (for timezone management)

You can install it in a Colab cell using:
```python
!pip install pytz
