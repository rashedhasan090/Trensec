# Trensec 🛡️

**AI-Powered Vulnerability Scanner for Modern CVEs**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![AI](https://img.shields.io/badge/AI-Powered-purple)
![License](https://img.shields.io/badge/License-MIT-green)

Trensec is a novel security tool that bridges the gap between traditional signature-based scanning and modern AI analysis. It targets recent, high-impact CVEs and uses an LLM (Large Language Model) engine to verify potential matches, significantly reducing false positives.

## 🚀 Features

- **Hybrid Scanning**: Combines fast signature matching with deep AI verification.
- **AI Verification**: Uses OpenAI (or a built-in mock engine) to analyze response context.
- **Recent CVEs**: Targeted database of modern vulnerabilities (e.g., 2024/2025 hypothetical exploits).
- **Rich UI**: Beautiful, interactive command-line interface.

## 📦 Installation

```bash
git clone https://github.com/rashedhasan090/Trensec.git
cd Trensec
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## ⚙️ Configuration

Create a `.env` file to enable the real AI engine (optional):
```bash
OPENAI_API_KEY=sk-your-key-here
```
*Note: If no key is provided, Trensec runs in **Mock Mode**, simulating AI responses for demonstration.*

## 🛠️ Usage

### Basic Scan
```bash
python -m Trensec.main -t "http://target.com"
```

### How it Works
1.  **Signature Match**: Trensec checks for specific headers, cookies, or params.
2.  **Context Extraction**: If a match is found, the response is captured.
3.  **AI Analysis**: The response is sent to the AI Engine to determine if it's a true positive (e.g., checking for RCE output, SQL errors).

## ⚠️ Disclaimer
This tool is for **educational purposes and authorized testing only**. Do not use it on systems you do not own.

## 🤝 Contributing
Pull requests are welcome!
