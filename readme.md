# 🎯 AI Interview Preparation App (Gemini-Powered)

An advanced AI-powered **Interview Preparation Platform** built using **Google Gemini**, **Python**, and **Streamlit**.
This app helps job seekers prepare for interviews by analyzing their **resume + job description** and generating:

✅ Tailored interview questions
✅ Model answers
✅ STAR behavioral responses
✅ MCQs for practice
✅ A mock interview interface with real-time scoring & feedback

Perfect for job aspirants, career assistants, recruiters, and portfolio projects.

---

## 🚀 Features

### 📄 1. Resume + Job Description Awareness

* Upload your resume (PDF)
* Paste the job description
* AI tailors everything based on your skills and the role

---

### 🎤 2. Interview Question Generation

AI generates:

* Technical questions
* Behavioral questions
* Difficulty levels
* What a strong answer should contain

---

### 💡 3. Model Answers + STAR Responses

For each question:

* A high-quality model answer
* STAR (Situation → Task → Action → Result) breakdown for behavioral questions
* Key points/keywords to include

---

### 🧠 4. MCQ Practice

* 5–30 role-specific MCQs
* Each with 4 options, correct answer, and explanation
* Based on resume + JD

---

### 🤖 5. Mock Interview Mode (Interactive)

You answer questions, the AI evaluates:

* Score (0–100)
* Strengths & weaknesses
* Mistakes/knowledge gaps
* Improved, more effective answer
* Missing keywords/metrics

Real-time feedback like a real interviewer!

---

### 🖥️ 6. Clean Streamlit UI

* Sidebar controls
* Question navigation
* Model answer preview
* Clear markdown output

---

## 🛠️ Tech Stack

* **Python 3.9+**
* **Streamlit** — UI Framework
* **Google Gemini 1.5 Pro / Flash models**
* **PyPDF2** — PDF extraction
* **dotenv** — API key security

---

## 📂 Project Structure

```
ai-interview-prep/
│── app.py                # Streamlit UI + mock interview logic
│── analyzer.py           # All Gemini prompts + evaluation functions
│── utils.py              # Resume text extraction
│── requirements.txt      # Dependencies
│── .env                  # Gemini API key
│── README.md             # Documentation
```

---

## 📦 Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/ai-interview-prep.git
cd ai-interview-prep
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Add Gemini API Key

Create `.env`:

```
GEMINI_API_KEY=your_key_here
```

Get your key from:
🔗 [https://aistudio.google.com](https://aistudio.google.com)

---

## ▶️ Run the App

```bash
streamlit run app.py
```

Open in browser:
👉 [http://localhost:8501](http://localhost:8501)

---

## 🧠 How It Works

### Step 1 — Upload resume

The app extracts text using PyPDF2.

### Step 2 — Paste job description

AI tailors questions to the role.

### Step 3 — AI Generates:

* Technical & Behavioral Questions
* STAR Answers
* Model Answers
* MCQs
* Summary insights

### Step 4 — Mock Interview

You answer → AI evaluates → Provides scoring + improved answer.

---

## 🧪 Example Outputs

### **Technical Question**

```
Q: How would you design a scalable API system?
Difficulty: Medium
Strong Answer Should Include:
- Load balancers
- Stateless servers
- Caching strategy
- Monitoring logs
```

### **Behavioral Question (STAR)**

```
Q: Tell me a time you handled conflict
S: …
T: …
A: …
R: …
```

### **Mock Interview Feedback**

```
Score: 78/100
Strengths:
- Good structure
Weaknesses:
- Missing metrics
- Lacked technical detail

Improved Answer:
<AI-generated improved version>
```

---

## 🎛️ Configuration Options

* Number of technical questions
* Number of behavioral questions
* Number of MCQs
* Role level selection

---

## 🚀 Future Enhancements (Optional)

I can help you add any of these:

* 🎙️ Voice-based mock interview (speech → text → evaluation)
* 📊 Progress tracking, scoring graphs
* 📄 Export dashboard as PDF
* 📁 Multiple interview modes: System Design, DSA, HR, Managerial
* 🌐 Deploy on Streamlit Cloud / Render / Railway

Just ask!

---

## 🤝 Contributing

Pull requests are welcome.
For major feature changes, please open an issue first.

---

## 📜 License

MIT License

---

## ⭐ Support

If you find this helpful, please give the repository a **star**!

