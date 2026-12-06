# 🐍 Day 1 – Python AI Training | Groq API & LLM Fundamentals

Welcome to Day 1 of Python AI Training!

This folder contains practical Python exercises focused on connecting Python applications with Large Language Models (LLMs) using the Groq API.

The objective is to understand how Python communicates with AI models, sends prompts, receives responses, uses system instructions, and maintains multi-turn conversations.

## 📌 Topics Covered

- Python environment setup
- Introduction to Large Language Models (LLMs)
- Groq API and model integration
- LLM Python library
- Groq plugin configuration
- System and user messages
- Prompt construction
- LLM responses
- Independent API calls
- Multi-turn AI conversations
- Conversation history and context retention
- Direct REST API requests
- HTTP POST requests
- JSON request and response handling
- API authentication

## 📂 Project Structure

```text
day1/
│
├── README.md
├── groq_demo.py
├── groq_messages.py
├── groq_chat.py
└── api_calling.py
```

**Security:** Never upload API keys, passwords, `.env` files, or virtual environment folders to GitHub.

---

## 1. Python Environment Setup

The exercises were developed using Python on Ubuntu Linux.

### Navigate to the project directory

```bash
cd ~/Documents/llm-project
```

### Create a virtual environment

```bash
python3 -m venv .venv
```

### Activate the virtual environment

```bash
source .venv/bin/activate
```

### Upgrade pip

```bash
python -m pip install --upgrade pip
```

### Install required dependencies

```bash
python -m pip install llm llm-groq requests
```

### Verify installed packages

```bash
python -m pip list
```

### Deactivate the virtual environment

```bash
deactivate
```

---

## 2. Groq API Configuration

Groq provides hosted inference for supported Large Language Models.

Website: https://console.groq.com/

### API key setup

1. Sign in to the Groq Console.
2. Navigate to the API Keys section.
3. Create an API key.
4. Copy and store it securely.

### Configure the LLM Groq plugin

The first three Python exercises use the `llm` library and its Groq plugin.

Configure the Groq API key using the LLM command-line tool:

```bash
llm keys set groq
```

Enter the API key when prompted.

### Configure the environment variable for direct API requests

The `api_calling.py` program reads the API key from an environment variable.

```bash
export GROQ_API_KEY="your_groq_api_key"
```

Verify that the variable is available:

```bash
echo ${GROQ_API_KEY:+API key loaded}
```

Expected output:

```text
API key loaded
```

Never print or upload the actual API key.

---

## 3. First LLM Program

**File:** `groq_demo.py`

This is the introductory exercise for communicating with an AI model through Python.

### Code

```python
import llm

model = llm.get_model("groq/openai/gpt-oss-120b")

response = model.prompt(
    "Explain artificial intelligence in simple words"
)

print(response.text())
```

### Explanation

- `import llm` imports the LLM library.
- `llm.get_model()` selects the Groq model.
- `model.prompt()` sends the user prompt to the model.
- `response.text()` extracts the generated text.
- `print()` displays the response in the terminal.

### Concepts learned

- Connecting Python to an LLM.
- Sending a prompt.
- Receiving an AI-generated response.
- Displaying model output.

---

## 4. System Instructions and Independent API Calls

**File:** `groq_messages.py`

This exercise demonstrates how to provide system-level instructions to an AI model and send multiple independent requests.

### System instruction

```python
tutor_rule = (
    "You are a Python tutor for beginners. "
    "Explain in 2 short sentences and give one simple example."
)
```

The system instruction defines how the AI should respond.

### First API call

```python
response_1 = model.prompt(
    "What is a Python list?",
    system=tutor_rule,
)

print(response_1.text())
```

### Second independent API call

```python
response_2 = model.prompt(
    "What is a Python dictionary?",
    system=tutor_rule,
)

print(response_2.text())
```

### Concepts learned

- System instructions.
- User prompts.
- Message formatting.
- Multiple independent API calls.
- Reusing instructions across requests.

**Important:** These are independent calls. The second request does not automatically receive the first request's conversation history.

---

## 5. Multi-turn AI Conversation

**File:** `groq_chat.py`

A multi-turn conversation allows users to send multiple prompts while retaining previous conversation context.

This exercise uses a Conversation object.

### Create a conversation

```python
chat = model.conversation()
```

### First conversation turn

```python
turn_1 = chat.prompt(
    "How do I loop through ['apple', 'milk', 'rice']?",
    system=tutor_rule,
)

print(turn_1.text())
```

### Second conversation turn

```python
turn_2 = chat.prompt(
    "How do I print only items starting with 'm'?",
    system=tutor_rule,
)

print(turn_2.text())
```

### How it works

1. The user sends the first question.
2. The model generates a response.
3. The conversation retains the earlier messages.
4. The user sends a follow-up question.
5. The model can use the previous conversation as context.

### Concepts learned

- Conversation objects.
- Multi-turn interactions.
- Context retention.
- System, user and assistant roles.
- Follow-up questions.

**Difference between independent calls and multi-turn conversations:**

| Independent API calls | Multi-turn conversation |
|---|---|
| Each request is separate | Conversation history is retained |
| Previous messages are not automatically included | Previous turns are included |
| No automatic context continuity | Supports follow-up questions |

---

## 6. Direct Groq REST API Request

**File:** `api_calling.py`

This exercise communicates directly with the Groq API using Python's `requests` library instead of using the LLM library.

### API endpoint

```text
https://api.groq.com/openai/v1/chat/completions
```

### Libraries used

| Library | Purpose |
|---|---|
| os | Reads environment variables |
| requests | Sends HTTP requests |
| json | Handles JSON data |

### API authentication

```python
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY environment variable is missing")
```

The program reads the API key from the environment instead of writing the secret directly into the Python file.

### Request headers

```python
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}
```

- Authorization: Sends the API key.
- Content-Type: Specifies JSON request data.

### Request payload

```python
payload = {
    "model": "openai/gpt-oss-20b",
    "messages": [
        {
            "role": "system",
            "content": "You are a helpful Python teacher."
        },
        {
            "role": "user",
            "content": "Explain what is a Python function with an example."
        }
    ],
    "temperature": 0.7,
    "max_tokens": 500
}
```

### Send the POST request

```python
response = requests.post(
    url,
    headers=headers,
    json=payload,
    timeout=60
)
```

### Check the response

```python
if response.status_code == 200:
    result = response.json()

    print("AI RESPONSE:")
    print(result["choices"][0]["message"]["content"])

else:
    print("Error:", response.status_code)
    print(response.text)
```

### Main API components

| Component | Purpose |
|---|---|
| URL | API endpoint |
| Headers | Authentication and content type |
| Payload | Model and conversation messages |
| POST request | Sends data to the API |
| JSON response | Contains the generated answer |
| Status code | Indicates request success or failure |

### Common HTTP status codes

| Status code | Meaning |
|---|---|
| 200 | Request successful |
| 400 | Bad request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Resource or endpoint not found |
| 429 | Rate limit exceeded |
| 500 | Server error |

**Note:** The model identifiers in these exercises reflect the code used when the programs were created. Model availability may change, so check Groq's current model documentation if a model is unavailable.

---


---

## 7. Running an LLM Locally with Ollama (Ubuntu Linux)

In addition to using Groq's cloud-hosted models, I installed **Ollama** and ran the `llama3.2:1b` model locally on my Ubuntu laptop. This practical introduced local model execution and the difference between cloud-based and local inference.

### Install Ollama

Ollama was installed on Ubuntu using the official installation script:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

This command downloads and runs Ollama's Linux installer. An internet connection is required for installation and for downloading model files.

### Verify the installation

Check the installed Ollama version:

```bash
ollama --version
```

**Version recorded during this exercise:** `0.40.21`

### Download the local model

Download the lightweight `llama3.2:1b` model:

```bash
ollama pull llama3.2:1b
```

Ollama downloads the model files to the laptop. The model needs to be downloaded before it can be run for the first time.

### Run the model locally

Start an interactive chat session:

```bash
ollama run llama3.2:1b
```

After the model loads, enter a prompt in the Ollama chat interface. For example:

```text
Explain what an API is in simple words.
```

You can enter other prompts in the same session. To leave the interactive session, use:

```/bye
```

### Useful Ollama commands

| Command | Purpose |
|---|---|
| `ollama --version` | Display the installed Ollama version |
| `ollama list` | List models downloaded on the laptop |
| `ollama pull llama3.2:1b` | Download the model |
| `ollama run llama3.2:1b` | Start an interactive session with the model |
| `ollama ps` | Show models currently loaded in memory |

### Cloud API model vs. local model

| Cloud API (Groq) | Local model (Ollama) |
|---|---|
| The prompt is sent to a hosted service over the internet. | The model runs on the local computer after it has been downloaded. |
| Requires network access for API requests. | Internet is needed to install Ollama and download models; a downloaded model can then run locally. |
| Uses a provider-hosted model and infrastructure. | Uses the laptop's available hardware and memory. |
| API access may depend on provider limits and credentials. | No Groq API key is needed to run the downloaded model locally. |

### Practical observations and evidence

- Ollama was installed on Ubuntu.
- The installed version was recorded as `0.40.21`.
- The `llama3.2:1b` model download completed successfully.
- The model was started locally with `ollama run llama3.2:1b`.


## 8. How to Run the Python Programs

Navigate to the main project directory:

```bash
cd ~/Documents/llm-project
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Navigate to Day 1:

```bash
cd day1
```

Run the programs individually:

```bash
python groq_demo.py
```

```bash
python groq_messages.py
```

```bash
python groq_chat.py
```

```bash
python api_calling.py
```

Run one command at a time.

---

## 9. Troubleshooting

| Problem | What to check |
|---|---|
| Module not found | Activate `.venv` and install missing packages |
| API key missing | Check `GROQ_API_KEY` |
| HTTP 401 | Verify the API key |
| HTTP 403 | Check API access and permissions |
| HTTP 404 | Verify the endpoint and model ID |
| HTTP 429 | Check API rate limits |
| Model unavailable | Check Groq's supported model list |
| No conversation context | Check whether a Conversation object is being used |
| Network error | Check internet and DNS connectivity |

---

## 10. Learning Outcomes

After completing Day 1, I learned how to:

- Set up a Python virtual environment on Ubuntu.
- Install Python libraries using pip.
- Connect Python applications to Groq-hosted LLMs.
- Send prompts and receive AI responses.
- Use system instructions to guide model responses.
- Perform independent API calls.
- Build multi-turn AI conversations.
- Understand conversation history and context retention.
- Make direct HTTP POST requests.
- Use API authentication headers.
- Handle JSON requests and responses.
- Inspect HTTP status codes and API errors.
- Install and verify Ollama on Ubuntu Linux.
- Download and run a local model with Ollama.
- Compare cloud API-based inference with local model execution.

---

## 11. Tools and Technologies

| Tool / Technology | Usage |
|---|---|
| Python | Programming language |
| Ubuntu Linux | Development environment |
| Groq API | Hosted AI inference |
| Ollama | Local model runtime |
| Llama 3.2 1B | Local model used for the Ollama practical |
| LLM Python library | LLM integration |
| llm-groq | Groq plugin |
| Requests | HTTP communication |
| JSON | API data format |
| Git | Version control |
| GitHub | Source code hosting |

## 🎯 Day 1 Completion

**Training:** Python AI Training  
**Day:** 01  
**Focus:** Python Fundamentals + Groq API + LLM Basics + Local Model Execution with Ollama  
**Environment:** Ubuntu Linux + Python Virtual Environment  
**Practical exercises:** First LLM Program, Independent Message Calls, Multi-turn AI Chat, Direct REST API Request, and Local Model Execution with Ollama.

**Next Goal:** Explore model foundations, prompting techniques, zero-shot and few-shot prompting, model training concepts, and JSON-based prompt outputs.

⭐ Learn by building. Practice by coding. Grow with AI.
