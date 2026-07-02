# Single-Agent AI Assistant

A Python-based Single-Agent AI Assistant capable of planning, reasoning, selecting tools, retrieving information, summarizing results, and generating reports.

## Features

* Planning and reasoning
* Calculator tool
* Document semantic search
* SQLite database querying
* API integration
* Content summarization
* Report generation
* Interactive command-line demonstration

---

## Architecture

User Query

↓

Agent

* Planning
* Reasoning
* Tool Selection

↓

Available Tools

* Calculator
* Document Search
* Database Query
* API Tool

↓

Summarization

↓

Report Generation

↓

Final Response

---

## Technologies Used

* Python 3.10
* Sentence Transformers
* FAISS
* SQLite
* Pandas
* Requests
* Hugging Face Embeddings

---

## Project Structure

```text
Single-Agent-AI-Assistant/

database/
│
├── company.db
├── init_db.py

documents/
│
├── employee_handbook.txt
├── leave_policy.txt
├── onboarding_sop.txt

reports/
│
├── report.csv

vectorstore/
│
├── index.faiss
├── chunks.pkl

agent.py
chunker.py
document_loader.py
document_search.py
embedding.py
report_generator.py
summarizer.py
tools.py
vectorstore.py

demo.py

test_agent.py
test_api.py
test_calculator.py
test_chunker.py
test_db.py
test_embedding.py
test_loader.py
test_report.py
test_search.py
test_tools.py
```

## Installation

Clone the repository.

```bash
git clone <repository-url>

cd Single-Agent-AI-Assistant
```

Create virtual environment.

```bash
python -m venv venv310
```

Activate environment.

Windows

```bash
venv310\Scripts\activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

---

## Running the Project

Build vector store.

```bash
python vectorstore.py
```

Run the interactive assistant.

```bash
python demo.py
```

---

## Example Queries

Calculator

```text
Calculate 250*40
```

Database Query

```text
Show employees
```

Document Search

```text
What is the leave policy?
```

Semantic Search

```text
How many annual leave days are allowed?
```

API Call

```text
Show GitHub API information
```

---

## Implemented Components

### Agent

* Planning
* Reasoning
* Tool Selection
* Tool Execution

### Tools

* Calculator Tool
* Document Search Tool
* Database Query Tool
* API Tool

### Capabilities

* Searching Documents
* Calling APIs
* Summarizing Content
* Creating Reports
* Semantic Search using FAISS

---

## Deliverables

* Working Single-Agent AI Assistant
* Planning Mechanism
* Reasoning Mechanism
* Tool Usage
* Calculator Tool
* Document Search Tool
* Database Query Tool
* API Calling
* Summarization
* Report Generation
* Interactive Demonstration
