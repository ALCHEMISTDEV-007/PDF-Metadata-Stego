# 🕵️‍♂️ PDF Metadata Steganography Tool

A Python-based CLI utility designed for **Red Teaming**, **Cybersecurity Learning**, and **CTF Challenges**.
This tool allows users to **conceal and extract secret messages** within the **metadata dictionary of PDF files**, making hidden communication stealthy and difficult to detect.

---

# 🚀 Overview

Unlike traditional encryption, this tool focuses on **Steganography** — hiding the **existence** of the message rather than just encrypting it.

This utility injects **custom key-value pairs** into a PDF's internal metadata structure. These values remain **invisible to normal users** and standard PDF viewers, while still being **retrievable using forensic tools or this CLI utility**.

This makes it highly useful for:

* 🔴 Red Team Operations
* 🧪 Security Research
* 🎯 Capture The Flag (CTF) Challenges
* 🕵️ Digital Forensics Practice
* 🔐 Covert Data Transmission Experiments

---

# 🛠️ Features

### 🔒 Concealment

* Inject secret strings into custom metadata keys
* Example keys: `/LicenseID`, `/Internal`, `/SecretKey`
* Maintains original PDF functionality

### 🔍 Extraction

* Scan all metadata fields in a target PDF
* Identify hidden or suspicious entries
* Useful for forensic analysis

### 🕶️ Stealth

* Modified PDF opens normally in all viewers
* No visual indication of hidden content
* Minimal file size change

### ⚡ CLI-Ready

* Built using `argparse`
* Easy integration into automation workflows
* Red-team friendly interface

---

# 📋 Prerequisites

Ensure Python 3.x is installed.

Install dependencies:

```bash
pip install PyPDF2
```

---

# 💻 Usage

## 🔐 Hide a Secret Message

```bash
python file_metadata.py -e -f input.pdf -o hidden.pdf -mk /SecretKey -m "Your secret message here"
```

### Parameters

| Argument | Description                     |
| -------- | ------------------------------- |
| `-e`     | Enable encryption / hiding mode |
| `-f`     | Input PDF file                  |
| `-o`     | Output PDF file                 |
| `-mk`    | Metadata key name               |
| `-m`     | Secret message                  |

---

## 🔓 Extract Hidden Messages

```bash
python file_metadata.py -d -f hidden.pdf
```

### Parameters

| Argument | Description                  |
| -------- | ---------------------------- |
| `-d`     | Decryption / extraction mode |
| `-f`     | Target PDF file              |

---

# 📂 Example

### Hide Message

```bash
python file_metadata.py -e -f report.pdf -o covert.pdf -mk /Internal -m "RedTeam Access Token"
```

### Extract Message

```bash
python file_metadata.py -d -f covert.pdf
```

Output:

```
[+] Metadata Found:
---------------------
/Producer : PyPDF2
/Internal : RedTeam Access Token
```

---

# 🧠 Learning Objectives

This project was developed as part of a **Steganography and Red Team Learning Path**:

* Understand PDF object structures
* Explore metadata dictionaries
* Practice covert data exfiltration techniques
* Learn stealth techniques used in Red Team engagements
* Build Python automation tools for security workflows

---

# 🎯 Use Cases

* Red Team covert communication
* CTF hidden challenge creation
* Malware simulation (safe lab environments)
* Digital forensics training
* Insider threat simulation

---

# 🏗️ Project Structure

```
PDF-Metadata-Steganography/
│
├── file_metadata.py
├── README.md
└── samples/
    ├── input.pdf
    └── hidden.pdf
```

---

# 🔮 Future Plans

This project is actively evolving. Planned enhancements include:

### 🚀 Upcoming Features

* 📎 Hide files (images, text, binaries) inside metadata
* 🔐 Optional encryption before hiding
* 📦 Base64 encoded payload injection
* 🧪 Detection mode for suspicious metadata
* 🎯 Multi-key stealth injection
* ⚡ Batch processing for multiple PDFs
* 🔍 Forensic scanning mode
* 🛠️ GUI Version (Optional)

---

# 🔬 Advanced Future Vision

* Embed payload loaders
* Combine with phishing PDFs
* Red Team automation workflows
* Metadata persistence techniques
* Anti-forensic obfuscation

---

# ⚠️ Disclaimer

This tool is intended **for educational purposes**, **security research**, and **authorized Red Team engagements only**.

Do **NOT** use this tool for unauthorized or malicious activities.

---

# 👨‍💻 Developed By

**ALCHEMISTDEV-007**
Cybersecurity Enthusiast | Aspiring Red Teamer | CTF Player

---

# ⭐ Support

If you found this project useful:

* ⭐ Star the repository
* 🍴 Fork and improve
* 🧠 Suggest new features

---

# 🔐 "Hide in Plain Sight"
