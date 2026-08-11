\# 🤖 DecodeLabs AI Guardrail System



A simple \*\*rule-based chatbot\*\* built with Python using a dictionary-based knowledge base, input sanitization, continuous interaction, and safe fallback responses.



This project demonstrates the basic logic behind a chatbot before moving into more advanced concepts such as \*\*vector embeddings, LLMs, and AI guardrails\*\*.



\## 📌 Project Overview



The \*\*DecodeLabs AI Guardrail System\*\* is a command-line chatbot that responds to predefined user inputs.



It uses a Python dictionary as a simple \*\*knowledge base\*\*, where each user intent is mapped to a corresponding response.



For example:



\* `"hello"` → Greeting response

\* `"projects"` → Information about projects

\* `"skills"` → Information about required skills

\* `"help"` → List of available capabilities

\* `"exit"` → Terminates the chatbot



The chatbot continuously accepts user input until the user chooses to exit.



\## ✨ Features



\* 🧠 \*\*Dictionary-Based Knowledge Base\*\*

\* 🔄 \*\*Continuous Conversation Loop\*\*

\* 🧹 \*\*Input Sanitization\*\*

\* 🔍 \*\*Fast Dictionary Lookup\*\*

\* 🛡️ \*\*Fallback Response for Unknown Inputs\*\*

\* 🚪 \*\*Explicit Exit Strategy\*\*

\* 💻 \*\*Command-Line Interface\*\*

\* ⚡ \*\*O(1) Average Dictionary Lookup\*\*



\## 🏗️ How It Works



The chatbot follows a simple pipeline:



```text

User Input

&#x20;   ↓

Convert to Lowercase

&#x20;   ↓

Remove Extra Spaces

&#x20;   ↓

Check for Exit Command

&#x20;   ↓

Dictionary Lookup

&#x20;   ↓

Response Found?

&#x20;  ↙      ↘

&#x20;Yes       No

&#x20;↓         ↓

Reply    Fallback

```



\### 1. Knowledge Base



The chatbot stores its responses in a Python dictionary:



```python

responses = {

&#x20;   "hello": "Hello there! Welcome to DecodeLabs.",

&#x20;   "projects": "Project 1 focuses on Rule-Based Chatbots.",

&#x20;   "skills": "Key skills include Control Flow and Hash Map Lookups."

}

```



This allows the chatbot to quickly find the appropriate response.



\### 2. Input Sanitization



User input is cleaned before processing:



```python

clean\_input = raw\_input\_str.lower().strip()

```



\* `.lower()` converts the input to lowercase.

\* `.strip()` removes unnecessary spaces from the beginning and end.



For example:



```text

"  HELLO  "

```



becomes:



```text

"hello"

```



This makes the chatbot more reliable when handling user input.



\### 3. Exit Strategy



The chatbot checks whether the user wants to terminate the conversation:



```python

if clean\_input == "exit" or clean\_input == "quit":

```



If the condition is true, the chatbot displays the goodbye message and stops the loop.



\### 4. Dictionary Lookup



The chatbot uses `.get()` to retrieve a response:



```python

reply = responses.get(

&#x20;   clean\_input,

&#x20;   "I do not understand. Try typing 'help' for options."

)

```



If the input exists in the dictionary, its response is returned.



If it doesn't exist, the chatbot provides a fallback response instead of producing an error.



\### 5. Continuous Loop



The chatbot runs inside a `while True` loop:



```python

while True:

```



This allows the user to continue asking questions until `"exit"` or `"quit"` is entered.



\## 🧠 Concepts Demonstrated



This project introduces several important programming and AI concepts:



| Concept         | Purpose                            |

| --------------- | ---------------------------------- |

| Dictionary      | Stores intents and responses       |

| `.get()`        | Safely retrieves dictionary values |

| `while` loop    | Maintains continuous interaction   |

| `if` statement  | Handles exit conditions            |

| `.lower()`      | Normalizes user input              |

| `.strip()`      | Removes unnecessary whitespace     |

| Functions       | Organizes chatbot logic            |

| Fallback logic  | Handles unknown inputs             |

| Hash Map Lookup | Enables fast average O(1) lookup   |



\## 🛠️ Technologies Used



\* \*\*Python 3\*\*

\* Python Dictionaries

\* Functions

\* Conditional Statements

\* Loops

\* String Processing



No external libraries are required.



\## 🚀 How to Run



\### 1. Clone the Repository



```bash

git clone https://github.com/your-username/decodelabs-ai-guardrail.git

```



\### 2. Navigate to the Project



```bash

cd decodelabs-ai-guardrail

```



\### 3. Run the Python Program



```bash

python chatbot.py

```



\## 💬 Example Interaction



```text

\--- DecodeLabs AI Guardrail System Online ---

Type 'exit' to terminate the session.



You: hello

Bot: Hello there! Welcome to DecodeLabs. How can I assist you today?



You: projects

Bot: Project 1 focuses on Rule-Based Chatbots, while upcoming modules cover vector embeddings and LLM guardrails.



You: skills

Bot: Key skills for this module include: Control Flow, Sanitization Logic, and Hash Map Lookups ($O(1)$).



You: something random

Bot: I do not understand. Try typing 'help' for options.



You: exit

Bot: Goodbye! Shutting down the logic engine.

```



\## 📂 Project Structure



```text

DecodeLabs-AI-Guardrail/

│

├── chatbot.py

└── README.md

```



\## 🔮 Future Improvements



This project can be extended into a more advanced AI chatbot by adding:



\* Multiple keywords for the same intent

\* Natural Language Processing (NLP)

\* Regular expressions

\* Intent classification

\* Context-aware conversations

\* Vector embeddings

\* Semantic search

\* LLM integration

\* AI safety and guardrail mechanisms

\* Conversation history



\## 🎯 Learning Objective



The main goal of this project is to understand the \*\*fundamental building blocks of conversational AI\*\* using simple Python concepts.



Although the chatbot is rule-based, it demonstrates important ideas used in larger AI systems:



\*\*Input → Processing → Intent/Lookup → Response → Safety/Fallback\*\*



\## 👨‍💻 Author



\*\*Supun Basnayaka\*\*



Data Science Student | AI \& Machine Learning Enthusiast



\---



⭐ If you found this project useful, consider giving the repository a star!



