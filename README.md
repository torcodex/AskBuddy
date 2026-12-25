# 💻 AskBuddy | AI-Powered Coding Assistant

**AskBuddy** is an AI-powered coding assistant built using Python, Streamlit, LangChain, and Google's Gemini API. It helps developers and programming learners understand programming concepts, generate code, debug errors, and explore implementations across multiple programming languages.

AskBuddy provides an interactive chat interface with streaming AI responses and conversation management, making programming assistance more accessible and convenient.

---

## ✨ Features

- **AI-Powered Coding Assistance:** Get explanations, coding solutions, and programming guidance using Google Gemini.
- **Multi-Language Support:** Supports Python, Java, C, C++, JavaScript, TypeScript, C#, Go, PHP, Ruby, Kotlin, Swift, R, and SQL.
- **Code Explanation:** Understand programming concepts, functions, syntax, and implementation details.
- **Code Debugging:** Identify programming errors, understand their causes, and receive corrected code.
- **Cross-Language Comparisons:** Explore equivalent programming concepts and implementations across different languages.
- **Streaming Responses:** Receive AI-generated responses progressively instead of waiting for the complete answer.
- **Conversation History:** Maintain separate conversations during an active application session.
- **Recent Chats:** Switch between previously created conversations.
- **New Chat:** Start a fresh conversation without losing other conversations in the current session.
- **Clear Chat:** Clear the messages in the currently selected conversation.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application interface |
| LangChain | LLM integration and conversation handling |
| Google Gemini API | AI-powered response generation |
| UUID | Unique conversation identification |
| python-dotenv | Environment variable management |

### AI Model

- **Model:** Gemini 3.5 Flash Lite
- **Integration:** `langchain-google-genai`
- **Response Generation:** Streaming using LangChain

---

## 📂 Project Structure

```text
AskBuddy/
│
├── Coding_Assist.py       # Main Streamlit application
├── .env                   # API credentials
├── .gitignore             # Files excluded from Git
├── requirements.txt       # Project dependencies
└── README.md              # Project documentation
```

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AskBuddy.git
```

### 2. Navigate to the Project Directory

```bash
cd AskBuddy
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Google Gemini API

Obtain a Gemini API key from [Google AI Studio](https://aistudio.google.com/).

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

**Important:** Never commit your `.env` file or expose your API key publicly.

### 6. Run the Application

```bash
streamlit run Coding_Assist.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

---

## 📦 Dependencies

Your `requirements.txt` should include:

```text
streamlit
python-dotenv
langchain
langchain-google-genai
```

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

## 💡 How AskBuddy Works

1. The user enters a programming-related question through the Streamlit chat interface.
2. The application retrieves the active conversation's message history.
3. LangChain prepares the conversation using system, human, and AI messages.
4. The conversation is sent to Google's Gemini model.
5. Gemini generates a response, which is streamed progressively through the interface.
6. The completed response is saved in the active conversation's message history.

---

## 🔮 Future Improvements

The following features are potential enhancements planned for future versions:

- Persistent conversation storage using SQLite or another database.
- Individual conversation deletion and clear-all functionality.
- Code syntax highlighting and improved code presentation.
- Support for uploading source files for debugging and code analysis.
- Code execution and testing in a secure sandbox.
- More LLM provider integrations.
- User authentication and personalized chat history.
- Exporting conversations and generated code.

---

## 🔐 Security

- API credentials are managed through environment variables.
- API keys should never be hardcoded or committed to version control.
- Future code execution functionality should use an isolated and restricted execution environment.

---

## 🤝 Contributing

Contributions, suggestions, and feature requests are welcome!

1. Fork the repository.
2. Create a new feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

---

## 👨‍💻 Author

**Antony Thomas**

Computer Science Engineering Student | AI & Machine Learning Enthusiast

---

⭐ If you find AskBuddy useful, consider giving the repository a star!
