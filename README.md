# 🤖 Nemotron AI

**An AI-powered chatbot built with Python, Django, and NVIDIA Nemotron 3 Ultra.**

Nemotron AI is a web-based chatbot project focused on integrating Large Language Models (LLMs) into a Django application. It aims to provide an interactive AI assistant experience through a modern web interface powered by NVIDIA Nemotron.

---

## 🚀 Project Overview

The project explores practical AI integration and backend web development using Python and Django.

It combines Django's backend capabilities with NVIDIA Nemotron's language model technology to build a conversational AI application.

## 🛠️ Tech Stack

| Technology              | Purpose                                 |
| ----------------------- | --------------------------------------- |
| Python                  | Core programming language               |
| Django                  | Backend web framework                   |
| NVIDIA Nemotron 3 Ultra | AI language model                       |
| NVIDIA API              | AI model integration                    |
| OpenAI Python SDK       | API communication                       |
| HTML                    | Web page structure                      |
| CSS                     | Frontend styling                        |
| JavaScript              | Frontend interactions                   |
| SQLite                  | Database (default Django configuration) |

## 📁 Project Structure

```text
Nemotron-AI/
│
└── Nemotron/
    │
    ├── chat/
    │   ├── migrations/
    │   ├── __init__.py
    │   ├── admin.py
    │   ├── apps.py
    │   ├── models.py
    │   ├── tests.py
    │   ├── urls.py
    │   └── views.py
    │
    ├── Nemotron/
    │   ├── __init__.py
    │   ├── asgi.py
    │   ├── settings.py
    │   ├── urls.py
    │   └── wsgi.py
    │
    ├── static/
    │
    ├── templates/
    │
    ├── manage.py
    └── README.md
```

### Folder Description

- **chat/** – Django application responsible for chatbot-related functionality.
- **Nemotron/** – Main Django project configuration, including settings and URL routing.
- **static/** – Stores CSS, JavaScript, and other static assets.
- **templates/** – Stores HTML templates.
- **manage.py** – Django command-line utility.
- **README.md** – Project documentation.

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Himanshu-Prajapati-25/Nemotron-AI.git
```

### 2. Navigate to the Django Project

```bash
cd Nemotron-AI/Nemotron
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install django openai python-dotenv
```

### 5. Configure Environment Variables

Create a `.env` file in the `Nemotron/` project directory.

```env
NVIDIA_API_KEY=your_nvidia_api_key_here
```

Get your API key from:

[https://build.nvidia.com/](https://build.nvidia.com/)

**Security:** Never upload your `.env` file or expose your API key in frontend JavaScript.

### 6. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

Open the application:

[http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## 🧠 AI Model Configuration

Nemotron AI is designed to use NVIDIA's hosted Nemotron model through an OpenAI-compatible API interface.

**Model:**

```text
nvidia/nemotron-3-ultra-550b-a55b
```

**API Base URL:**

```text
https://integrate.api.nvidia.com/v1
```

The NVIDIA API key should be securely managed through environment variables and accessed only by the backend.

## 🔮 Future Development

- [ ] Complete chatbot interface.
- [ ] Integrate NVIDIA Nemotron API with Django.
- [ ] Implement user authentication and login.
- [ ] Build an interactive chat interface.
- [ ] Add real-time response streaming.
- [ ] Implement conversation history.
- [ ] Improve responsive UI for mobile devices.
- [ ] Deploy the application.

## 🎯 Project Objective

The objective of Nemotron AI is to gain practical experience in backend engineering, AI integration, and Large Language Model application development by building a functional web-based AI assistant.

## 👨‍💻 Developer

**Himanshu Prajapati**

Aspiring Backend & AI Engineer

- GitHub: [https://github.com/Himanshu-Prajapati-25](https://github.com/Himanshu-Prajapati-25)

---

⭐ If you find this project interesting, consider giving the repository a star!

**Built with Python, Django & NVIDIA Nemotron AI.**
