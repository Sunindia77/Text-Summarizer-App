# 📝 Text Summarizer App

An interactive AI-powered application that converts long text into **concise summaries, bullet points, and key insights** using Large Language Models (LLMs).

This project demonstrates **prompt engineering techniques (zero-shot vs few-shot)** and how they impact the quality and structure of AI-generated outputs.

---

## 🚀 Demo

*(Add your deployed app link here — Streamlit Cloud / AWS / Render)*
https://text-summarizer-app-suraj.streamlit.app/
---

## 📌 Features

* ✍️ Input long text
* 📄 Generate:

  * Short summary
  * Bullet points
  * Key insights
* 🔄 Compare:

  * Zero-shot prompting
  * Few-shot prompting
* ⚡ Real-time AI responses
* 🧪 Learn prompt engineering behavior

---

## 🛠️ Tech Stack

* **Python**
* **Streamlit** (UI)
* **OpenAI API** (LLM)
* **python-dotenv** (secure API key handling)

---

## 🧱 Project Structure

```id="t2hxq3"
text-summarizer/
│
├── app.py              # Streamlit UI
├── llm.py              # LLM API integration
├── prompts.py          # Prompt engineering logic
├── .env                # API key (not committed)
├── requirements.txt    # Dependencies
├── README.md           # Documentation
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash id="0db1ns"
git clone https://github.com/your-username/text-summarizer.git
cd text-summarizer
```

### 2️⃣ Create virtual environment

```bash id="3p39ol"
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install dependencies

```bash id="b2jl57"
pip install -r requirements.txt
```

### 4️⃣ Add API Key

Create a `.env` file:

```id="6t4hs5"
OPENAI_API_KEY=your_api_key_here
```

---

## ▶️ Run the Application

```bash id="84m0p7"
streamlit run app.py
```

---

## 🧠 How It Works

1. User inputs a long text
2. Selects prompting technique (Zero-shot / Few-shot)
3. App constructs prompt using `prompts.py`
4. Request is sent to LLM via API (`llm.py`)
5. AI generates structured output
6. Output is displayed in UI

---

## 🎯 Learning Outcomes

* Understanding **Zero-shot vs Few-shot prompting**
* Designing structured prompts for better outputs
* Controlling AI response behavior
* Building interactive AI apps using Streamlit
* Integrating LLM APIs securely

---

## 🔍 Zero-Shot vs Few-Shot

| Type      | Description          | Output Behavior               |
| --------- | -------------------- | ----------------------------- |
| Zero-shot | No examples provided | Flexible but less structured  |
| Few-shot  | Includes examples    | More consistent and formatted |

---

## 📊 Example Use Cases

* Article summarization
* Meeting notes extraction
* Blog content simplification
* Study notes generation
* Key insights extraction

---

## ⚡ Future Improvements

* 🔁 Side-by-side comparison view
* 📊 Token usage tracking
* 💾 Save summary history
* 📥 Download output as PDF
* 🌐 Deploy with authentication

---

## 📸 Screenshots

*(Add screenshots of your app UI here)*
<img width="959" height="475" alt="image" src="https://github.com/user-attachments/assets/da337cfe-cba8-46f3-b139-861d5e1f0521" />

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repo and submit a pull request.

---

## 📜 License

This project is licensed under the MIT License.

---

## 💡 Author

**Suraj Satav**
Generative AI Engineer 🚀
