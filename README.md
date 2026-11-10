# 🚀 AI Debugging Assistant

An AI-powered debugging assistant built with **Python, FastAPI, and Gemini AI** that helps developers quickly understand errors, identify root causes, receive optimized solutions, and improve code quality.

----

## 📌 Overview

Debugging can be time-consuming, especially for beginners and developers working with unfamiliar technologies. This project leverages Generative AI to analyze programming errors and provide concise, actionable solutions.

The assistant helps developers:

* 🔍 Understand error messages
* 🛠️ Identify root causes
* 💡 Get suggested fixes
* ⚡ Receive optimized code recommendations
* 📈 Improve performance and memory usage
* ✅ Follow coding best practices

---

## ✨ Features

### AI-Powered Error Analysis

Analyze programming errors using Gemini AI and receive structured explanations.

### Root Cause Detection

Understand why the error occurred rather than just fixing it.

### Optimized Code Suggestions

Receive cleaner, more readable, and efficient code alternatives.

### Performance Recommendations

Get suggestions for improving execution speed and reducing resource usage.

### Multi-Language Support

Works with various programming languages including:

* Python
* Java
* JavaScript
* TypeScript
* React
* SQL
* C++
* C#
* Go
* Rust
* PHP

### Simple and Clean UI

Easy-to-use interface built with FastAPI and Jinja templates.

---

## 🏗️ Project Architecture

```text
ai-debugger/
│
├── app/
│   ├── main.py
│   ├── ai_service.py
│   ├── templates/
│   │   └── index.html
│
├── static/
│
├── requirements.txt
├── .gitignore
├── README.md
└── .env
```

---

## 🛠️ Tech Stack

### Backend

* Python
* FastAPI

### AI

* Gemini AI API
* Prompt Engineering

### Frontend

* HTML
* CSS
* Jinja2 Templates

### Deployment

* GitHub
* Render

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-debugging-assistant.git

cd ai-debugging-assistant
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

---

## ▶️ Run Application

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

---

## 📸 Example Workflow

### Input

Language:

```text
Python
```

Error:

```text
IndexError: list index out of range
```

Code:

```python
numbers = [1, 2, 3]

for i in range(5):
    print(numbers[i])
```

### Output

* Error explanation
* Root cause
* Suggested fix
* Optimized code
* Improvement recommendations

---

## 🎯 Future Enhancements

* Syntax highlighting
* AI-powered code review
* File upload support
* Chat history
* Authentication
* Dark mode
* Export analysis reports
* GitHub integration
* Log file analysis

---

## 📚 Key Learnings

This project helped strengthen skills in:

* Generative AI
* Prompt Engineering
* FastAPI Development
* REST APIs
* Backend Architecture
* Debugging Workflows
* AI Response Optimization
* Production Deployment

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Open a Pull Request

---

## ⭐ Support

If you found this project useful, consider giving it a star ⭐ on GitHub.

---

## 👩‍💻 Author

Shreya Tiwari

Passionate about Generative AI, Backend Development, and building impactful developer tools.

Connect and collaborate to build innovative AI-powered applications.
