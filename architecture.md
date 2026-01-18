# System Architecture

This diagram illustrates the flow of data through the Prior Authorization Agent system.

```mermaid
graph TD
    subgraph "Frontend Layer"
        User[("👤 Doctor/User")]
        UI["💻 React Frontend<br/>(Vite App)"]
    end

    subgraph "API Layer"
        API["🔌 FastAPI Backend<br/>(Uvicorn Server)"]
    end

    subgraph "Agentic Logic (LangGraph)"
        Agent["🤖 Agent Graph"]
        Node1["📥 Extract Node<br/>(Structured Data)"]
        Node2["🔍 Retrieve Node<br/>(Policy Lookup)"]
        Node3["🧠 Reason Node<br/>(Final Decision)"]
    end

    subgraph "Data & External"
        LLM["☁️ LLM Service<br/>(Groq/OpenAI)"]
        DB[("📄 Policies.json<br/>(Rules Engine)")]
    end

    %% Flow
    User -->|Enters Clinical Note| UI
    UI -->|POST /analyze| API
    API -->|Invoke| Agent
    
    Agent -->|Start| Node1
    Node1 -->|Raw Text| LLM
    LLM -->|Extracted JSON| Node1
    Node1 -->|Patient Data| Node2
    
    Node2 -->|Query| DB
    DB -->|Relevant Rules| Node2
    Node2 -->|Data + Rules| Node3
    
    Node3 -->|Compare| LLM
    LLM -->|Decision & Reason| Node3
    Node3 -->|Final Result| API
    
    API -->|JSON Response| UI
    UI -->|Display Result| User

    %% Styling
    style User fill:#f9f,stroke:#333
    style UI fill:#bbf,stroke:#333
    style API fill:#dfd,stroke:#333
    style Agent fill:#fdd,stroke:#333
    style LLM fill:#ff9,stroke:#333
    style DB fill:#ff9,stroke:#333
```
