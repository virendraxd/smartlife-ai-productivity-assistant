# KnightGOST AI Productivity Assistant
### Track: Concierge Agents

## 📌 Overview
The **KnightGOST AI Productivity Assistant** is a multi-agent system designed to help students stay organized.  
It intelligently manages reminders, goals, study notes, and MCQs through natural language commands.

A **Root Agent** decides which specialized agent should handle the user request:
- **Reminder Agent** → Add, view, delete goals & reminders  
- **Study Agent** → Generate notes, summaries, and MCQs  

This project was built as part of the **Concierge Agents Track** for the Capstone Project.

---

## ✨ Problem Statement
Students struggle to stay organized with their goals, reminders, and study material.  
Switching between multiple apps for notes, reminders, and learning consumes time and reduces focus.

---

## ✨ Solution Pitch
This project provides a unified **AI Productivity Assistant** that automates:
- Setting reminders  
- Managing study goals  
- Creating study notes  
- Generating MCQs  
- Routing queries to the correct agent  

Using a multi-agent architecture improves accuracy, reduces confusion, and allows complex workflows.

---

## 🧠 Architecture
```
User → Root Agent → (Reminder Agent / Study Agent)
```

### **Root Agent**
- Analyzes user input  
- Decides whether the request is related to goals or studying  
- Sends the task to the appropriate sub-agent  

### **Reminder Agent**
- Add goals  
- View goals  
- Delete goals  
- Manages reminders and productivity tasks  

### **Study Agent**
- Generates notes  
- Creates MCQs  
- Summarizes content  

---

## 📁 Project Structure

```
my_agent/
│
├── __init__.py
├── agent.py               # Root/Router Agent
├── reminder_agent.py      # Goal & Reminder Agent
├── study_agent.py         # Notes & MCQ Agent
├── .env                   # API keys & environment variables
│
├── __pycache__/           # Auto-generated cache
│
tasks.json                 # Stores goals/tasks added by Reminder Agent
requirements.txt
README.md                  # technical instructions, install, usage
WRITEUP.md                 # your submission writeup for the competition
```

---

## 🛠️ Installation

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage Example

Run the project:

```bash
adk run my_agent
```

### Example Conversation:

```
[root_agent]: Hello! I'm your student assistant. How can I help you today?
Here are some options:
- Study Help
- Set Goals

[user]: set goals
[root_agent]: I can help you with that! What is the goal you would like to set?

[user]: set goal book reading for 120mins
[root_agent]: OK. I've added "book reading for 120mins" to your goals.
```

---

## 🗂️ Goal Storage & Reminder Workflow

The Reminder Agent stores the user’s goals inside `tasks.json`.

### ✔ JSON Example (`tasks.json`)

```json
[
    "add maths homework",
    "book reading for 120mins"
]
```

The Reminder Agent can:
- Add new tasks  
- View all tasks  
- Delete a task  
- Persist them in JSON format  

---

## 🔮 Future Improvements
- Add long-term progress tracking  
- Add voice commands  
- Calendar integration  
- UI dashboard for tasks  

---

## 📜 License
MIT License
