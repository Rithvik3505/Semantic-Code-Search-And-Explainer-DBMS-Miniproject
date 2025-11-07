# Semantic-Code-Search-And-Explainer-DBMS-Miniproject

### A Developer-Assistant Tool for Intelligent Code Retrieval and Explanation

---

## 🧠 Project Overview

**Semantic Code Search & Explainer (SCSE)** is an AI-assisted developer tool that enables **natural language code search** and **automatic explanation** of code snippets.  
Instead of manually scanning a large codebase using `grep` or `Ctrl + F`, developers can simply type queries like:

> *“Where is the function that authenticates a user?”*  
> *“Show me the database connection logic.”*

The system retrieves semantically related code snippets from the codebase, displays their context, and even generates human-readable explanations for each.

---

## 🏗️ Architecture

The system combines **Database Management**, **Machine Learning**, and **Natural Language Processing** techniques.

**Core Components:**

1. **Vector Database (Semantic Layer):**  
   - Code is parsed into logical chunks (functions, classes, etc.)  
   - Each chunk is converted into an *embedding vector* using a pretrained model (e.g., CodeBERT).  
   - Stored in a vector database for similarity-based retrieval.

2. **Relational Database (Metadata Layer):**  
   - SQL schema maintains structured relationships:
     - `user`, `project`, `codefile`, `codesnippet`, `feedback`, etc.
   - Foreign keys maintain data integrity.

3. **Retrieval-Augmented Generation (RAG) Pipeline:**  
   - Natural-language query → Embedded → Semantic search → Snippet retrieval.  
   - Retrieved code is passed to an LLM for explanation.

4. **Frontend GUI (Tkinter):**  
   - Rich interface for uploading files, searching code, giving feedback, and viewing analytics.

---

## 🧩 Tech Stack

| Layer | Technology |
|-------|-------------|
| **Frontend / GUI** | Python `Tkinter`, `ttk`, `scrolledtext` |
| **Backend (DBMS)** | MySQL 8+ |
| **Embedding Model** | CodeBERT / Sentence-Transformers (Hugging Face) *(optional extension)* |
| **Language** | Python 3.10+ |
| **Libraries** | `mysql.connector`, `datetime`, `os`, `tkinter` |
| **IDE / Tools** | VS Code, MySQL Workbench, Draw.io (for ER diagrams) |

---

## ⚙️ Database Design

The database `scse` includes the following main tables:

| Table | Description |
|--------|-------------|
| **user** | Stores user credentials and creation timestamps |
| **project** | Project details and repository metadata |
| **projectcontributer** | Maps users to projects with roles |
| **codefile** | Represents individual code files linked to projects |
| **codesnippet** | Stores extracted or manually defined snippets |
| **feedback** | User feedback on snippet helpfulness |
| **snippetdependancy** | Self-referential relationships between snippets |

📄 *Triggers, Procedures & Functions maintain timestamps, contributor roles, and helpfulness statistics.*

---

## 🧱 Key SQL Features Implemented

| Type | Name | Purpose |
|------|------|----------|
| **Trigger** | `trg_project_file_insert` | Updates project’s last activity timestamp after file insert |
| **Trigger** | `trg_codefile_update_ts` | Updates file’s last modified timestamp on change |
| **Trigger** | `trg_project_file_update` | Updates project timestamp after file metadata change |
| **Function** | `GetContributorRole` | Returns a user’s role within a project |
| **Procedure** | `AddProjectContributor` | Adds or updates a project contributor |
| **Function** | *(Optional)* `GetSnippetFeedbackStats` | Summarizes feedback for a given snippet |
| **Procedure** | *(Optional)* `UpdateSnippetVectorRef` | Updates snippet vector embeddings (for RAG integration) |

---

## 💻 Application Features

### ✅ Core Features
- **Natural-Language Code Search**
- **Code Explanation (LLM Integration)**
- **Project and File Management**
- **Automatic Feedback & Rating System**
- **Semantic Similarity Search using Embeddings**

### 📈 Extended Features
- **Context-Aware Code Explanation**
- **Git Repository Sync (Planned)**
- **Hybrid Search (Metadata + Semantic)**
- **User Feedback Analytics**

---

## 🧮 GUI Functionalities

| Tab | Purpose |
|-----|----------|
| **🔎 Search Code** | Search for snippets via natural language queries |
| **📤 Upload / Edit File** | Upload or modify code files directly |
| **📁 My Projects** | View and manage projects, contributors, and repositories |
| **📚 Browse Snippets** | View all available code snippets and metadata |
| **💬 Feedback** | Submit and view feedback for retrieved snippets |
| **📊 Analytics** | View statistics such as total snippets, helpfulness %, and top-rated snippets |

---

## ⚙️ How to Run

### **1. Clone the Repository**
```bash
git clone https://github.com/<your-username>/semantic-code-search-explainer.git
cd semantic-code-search-explainer
