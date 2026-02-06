# 🚀 DevFlow — AI-Powered Developer Productivity & Burnout Analytics

DevFlow is an end-to-end analytics platform that analyzes developer activity data and transforms it into **actionable productivity insights**, **behavioral profiles**, and **burnout risk signals**.

It bridges **data science, machine learning, and modern web development** to demonstrate how raw behavioral data can be converted into real product intelligence.

> Built from scratch as a full-stack + ML project.

---

## ✨ Key Features

### 🧠 AI-Driven Productivity Insights

* Detects **peak productivity windows** from commit time patterns
* Identifies when developers do their best deep work
* Designed to be **interpretable**, not black-box

---

### 🚨 Burnout Risk Detection

* Models burnout using **behavioral proxy signals** such as:

  * Late-night work
  * Weekend activity
  * Workload variance
* Outputs a **burnout risk score** with confidence
* Includes trend-based early warnings

---

### 🧬 Developer DNA (Signature Feature)

Converts behavioral patterns into memorable, human-readable traits:

* *Night Owl 🦉 / Early Bird 🌅*
* *Consistent 🧘 / Bursty ⚡*
* *Deep Focus 🧠*

This abstraction makes analytics intuitive and recruiter-friendly.

---

### 📈 Weekly Trend & Alert System

* Compares **last 7 days vs previous 7 days**
* Detects behavioral shifts
* Generates alert-style insights such as:

  > “Late-night work increased by 42% compared to last week.”

---

### 🎨 Product-Grade Dashboard UI

* Modern **Next.js** dashboard
* Dark-mode, analytics-first design
* Insight-driven cards instead of noisy charts
* Built to feel like a real internal SaaS tool

---

## 🧠 Machine Learning Approach (Transparent & Honest)

DevFlow focuses on **explainable, applied ML**, not overfitted models.

### Feature Engineering

Behavioral features derived from GitHub activity:

* Commit timing distribution
* Commit frequency variance
* Late-night & weekend ratios
* Average commit size

### Burnout Modeling

* Burnout is **not directly observable**
* Synthetic labels are generated using heuristic burnout scores
* A logistic regression classifier is trained on proxy-labeled data

> This mirrors how early-stage ML systems are built in real products.

---

## 🏗️ System Architecture

```
Frontend (Next.js + Tailwind)
        |
        | REST APIs
        v
Backend (FastAPI)
        |
        | Feature Engineering
        v
ML Layer (scikit-learn)
        |
        v
GitHub API (Developer Activity Data)
```

---

## 🛠️ Tech Stack

**Frontend**

* Next.js (App Router)
* Tailwind CSS

**Backend**

* FastAPI
* Python

**Machine Learning**

* pandas, NumPy
* scikit-learn

**Data Source**

* GitHub REST API

---

## 📸 Screenshots

> *(Add screenshots of the dashboard here — especially the overview page and Dev DNA section)*

---

## 🎯 Why This Project Stands Out

* Goes beyond static dashboards → **behavioral intelligence**
* Combines ML + UX + product thinking
* Fully built from scratch
* Clear explanations and defensible modeling choices

This project is designed to be **talked about in interviews**, not just listed.

---

## 🚀 Getting Started (Run Instructions)

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/devflow.git
cd devflow
```

---

### 2️⃣ Backend Setup

```bash
cd backend
python -m venv venv
```

Activate virtual environment:

**Windows**

```powershell
.\venv\Scripts\Activate
```

**macOS / Linux**

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file inside `backend`:

```env
GITHUB_TOKEN=your_github_personal_access_token
```

Run backend:

```bash
uvicorn main:app --reload
```

Backend will be available at:

```
http://127.0.0.1:8000
```

API Docs (recommended):

```
http://127.0.0.1:8000/docs
```

---

### 3️⃣ Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Open dashboard:

```
http://localhost:3000/dashboard
```

---

## 🧪 Recommended API Testing

Use Swagger UI:

```
http://127.0.0.1:8000/docs
```

This provides formatted JSON and is the recommended way to explore DevFlow’s APIs.

---

## 🔮 Future Improvements

* OAuth-based user authentication
* Multi-developer / team analytics
* Persistent database storage
* What-if productivity simulations
* Slack / Jira integrations

---

## 👋 Author

Built with care to demonstrate **real-world ML + full-stack engineering skills**.

---

### ⭐ If you’re a recruiter or engineer reviewing this:

This project was intentionally designed to show **how I think**, not just what I can code.

---
