# Foundry Research Agent

An intelligent, stateful AI research agent built using Microsoft
Foundry, Azure OpenAI, LangChain, and LangGraph.

The agent transforms complex research questions into structured,
evidence-grounded research reports through autonomous planning,
multi-source information retrieval, semantic search, and
deterministic evidence validation.

Unlike a conventional LLM chatbot, the system follows a modular
research workflow that retrieves external information, identifies
relevant evidence, and generates reports with source citations.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Microsoft Foundry](https://img.shields.io/badge/Microsoft-Foundry-0078D4)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic_AI-blue)
![Azure OpenAI](https://img.shields.io/badge/Azure-OpenAI-0078D4)
![Status](https://img.shields.io/badge/Status-In_Development-orange)

---

## Overview

Large language models can generate convincing answers, but they
may lack access to current information and produce unsupported
claims or hallucinated citations.

Foundry Research Agent addresses these challenges through a
structured agentic research pipeline that combines:

- LLM-driven research planning
- Autonomous tool selection and execution
- Multi-source information retrieval
- Embedding-based semantic search
- Structured evidence extraction
- Deterministic quotation validation
- Source-grounded report generation

The project explores how agentic AI systems can combine
probabilistic LLM reasoning with deterministic software
engineering safeguards to improve research reliability.

---

## Key Features

### Research Planning

Decomposes complex research questions into focused sub-questions
using GPT-5-mini and Pydantic-based structured output.

### Autonomous Tool Calling

Dynamically selects and executes research tools based on the
research objective.

Supported research sources:

| Source | Purpose |
|---|---|
| arXiv | Academic papers and scientific research |
| Wikipedia | Background knowledge and conceptual understanding |
| Hacker News | Technology discussions and industry perspectives |

### Stateful Agent Orchestration

Uses LangGraph to manage research execution through dedicated
nodes, shared state, conditional edges, and state reducers.

### Source Deduplication

Tracks retrieved source URLs and prevents duplicate sources
from being added to the research state.

### Agentic RAG

Retrieves readable source content, splits documents into
overlapping chunks, generates embeddings, and ranks passages
using cosine similarity.

Only the most relevant passages are forwarded to the
evidence extraction stage.

### Structured Evidence Extraction

Transforms retrieved passages into structured research notes
containing:

- Factual claim
- Supporting quotation
- Original source URL

### Deterministic Quote Validation

Verifies that generated quotations exist in the retrieved
source passages.

Rejects notes containing fabricated or modified quotations
that do not match the available text.

### Evidence-Grounded Report Generation

Generates structured Markdown reports using accepted research
notes while preserving uncertainty and identifying limitations
in the available evidence.

---

## System Architecture

```mermaid
flowchart TD
    U[User Research Question] --> P[Research Planning]
    P --> S[Search Query Generation]

    S --> T[LangGraph ToolNode]

    T --> A[arXiv]
    T --> W[Wikipedia]
    T --> H[Hacker News]

    A --> C[Source Collection]
    W --> C
    H --> C

    C --> D[Source Deduplication]
    D --> R[Source Reading]

    R --> CH[Text Chunking]

    CH --> E[Azure OpenAI Embeddings]
    U --> QE[Question Embedding]

    E --> CS[Cosine Similarity]
    QE --> CS

    CS --> K[Top-K Relevant Passages]

    K --> N[Structured Evidence Extraction]

    N --> V{Exact Quote Validation}

    V -->|Valid| VN[Accepted Research Notes]
    V -->|Invalid| X[Reject Note]

    VN --> WR[Report Generation]

    WR --> F[Evidence-Grounded Research Report]

    M[GPT-5-mini - Microsoft Foundry] -.-> P
    M -.-> S
    M -.-> N
    M -.-> WR
```

---

## Research Workflow

| Stage | Description |
|---|---|
| Plan | Decompose the original question into focused research objectives |
| Search | Generate targeted queries and select appropriate research tools |
| Execute | Retrieve information from external research APIs |
| Collect | Normalize and deduplicate retrieved sources |
| Read | Retrieve available source content and clean HTML |
| Retrieve | Rank document passages through embedding similarity |
| Take Notes | Extract structured claims and supporting quotations |
| Validate | Reject quotations that do not match retrieved passages |
| Write | Generate a structured, evidence-grounded report |

---

## Technology Stack

| Technology | Responsibility |
|---|---|
| Python | Core application development |
| Microsoft Foundry | Cloud AI development platform |
| Azure OpenAI | LLM inference and embedding generation |
| GPT-5-mini | Planning, reasoning, tool calling and report generation |
| text-embedding-3-small | Semantic text embeddings |
| LangChain | Model abstraction, tools and structured output |
| LangGraph | Stateful agent workflow orchestration |
| Pydantic | Runtime schema validation |
| NumPy | Vector operations and cosine similarity |
| Beautiful Soup | HTML parsing and text extraction |
| Requests | External HTTP API integration |
| arXiv API | Academic research retrieval |
| Wikipedia API | General knowledge retrieval |
| Hacker News API | Technology discussion retrieval |

---

## Project Structure

```text
foundry-research-agent/
│
├── agent/
│   ├── __init__.py
│   ├── graph.py             # LangGraph workflow orchestration
│   ├── state.py             # Shared research state and data models
│   ├── nodes.py             # Research workflow nodes
│   ├── tools.py             # External research tools
│   ├── reader.py            # Source reading and HTML extraction
│   ├── retrieval.py         # Chunking, embeddings and similarity search
│   └── validation.py        # Deterministic evidence validation
│
├── llm.py                   # Azure OpenAI model configuration
├── main.py                  # Application entry point
├── draw_graph.py            # Workflow visualization
│
├── try_tools.py             # Research tool testing
├── try_tool_calling.py      # Tool calling experiments
├── try_plan.py              # Research planning testing
├── try_retrieval.py         # Semantic retrieval testing
├── try_validation.py        # Quotation validation testing
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Getting Started

### Prerequisites

- Python 3.11 or later
- Git
- Microsoft Foundry project
- Azure OpenAI model deployments
- Azure OpenAI API key, if key authentication is enabled

Required model deployments:

| Model | Purpose |
|---|---|
| GPT-5-mini | Research reasoning and generation |
| text-embedding-3-small | Semantic retrieval |

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd foundry-research-agent
```

### 2. Create a Virtual Environment

```powershell
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

For Linux or macOS:

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file using `.env.example` as a template.

```env
AZURE_OPENAI_ENDPOINT=https://YOUR-RESOURCE.openai.azure.com/openai/v1
AZURE_OPENAI_API_KEY=YOUR_API_KEY
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
AZURE_OPENAI_EMBEDDING_DEPLOYMENT=text-embedding-3-small
```

Use the actual deployment names configured in Microsoft Foundry.

Never commit API keys, credentials, or `.env` files to source
control.

### 5. Run the Research Agent

```bash
python main.py
```

Enter a research question when prompted.

```text
Enter your research question:

How are AI agents transforming healthcare?
```

The agent generates a research plan, retrieves relevant sources,
extractsealthcare AI

```text
How are AI agents being used to automate clinical documentation?
```

### LLM Evaluation

```text
What techniques are used to evaluate the reliability of
large language model applications?
```

### Agentic AI

```text
What are the architectural approaches for building reliable
multi-agent AI systems?
```

### Software Engineering

```text
How are autonomous coding agents transforming software
development workflows?
```

### Retrieval-Augmented Generation

```text
What are the trade-offs between traditional RAG and Agentic RAG?
```

---

## Key Engineering Concepts

### 1. Stateful Agent Orchestration

The agent uses a custom LangGraph ResearchState to maintain:

- Original research question
- Research sub-questions
- Conversation history
- Retrieved sources
- Relevant passages
- Research notes
- Knowledge gaps
- Research iteration count
- Final research report

Dedicated nodes operate on this shared state, enabling a modular
and extensible research workflow.

### 2. Structured LLM Outputs

Pydantic schemas define the expected structure of LLM-generated
research plans and extracted evidence.

This enables programmatic consumption and runtime validation
without relying on manual text parsing.

### 3. Semantic Retrieval

Both the research question and document passages are converted
into vector representations using Azure OpenAI embeddings.

Cosine similarity is used to identify the most relevant
passages.

The selected passages are passed to the reasoning model for
evidence extraction.

### 4. Deterministic Validation

LLMs perform semantic reasoning and evidence extraction, while
Python implements deterministic verification rules.

For example, quotation validation checks whether a generated
quotation actually exists within a retrieved passage.

This separation reduces reliance on unverified LLM outputs.

### 5. Modular Architecture

Research planning, retrieval, validation, and report generation
are implemented as independent components.

This improves maintainability, extensibility, debugging, and
testability.

---

## Testing

Individual research components can be tested independently.

### Test Research Tools

```bash
python try_tools.py
```

### Test LLM Tool Calling

```bash
python try_tool_calling.py
```

### Test Research Planning

```bash
python try_plan.py
```

### Test Embeddings and Semantic Retrieval

```bash
python try_retrieval.py
```

### Test Quotation Validation

```bash
python try_validation.py
```

### Visualize the LangGraph Workflow

```bash
python draw_graph.py
```

---

## Security and Reliability

The project incorporates initial safeguards for reliable agent
execution:

- Environment-based credential management
- Source URL allowlisting
- HTTP request timeouts
- Restricted URL redirects
- Source deduplication
- Bounded graph execution
- Input context size limits
- Structured output validation
- Deterministic quotation verification
- Instructions to treat retrieved content as untrusted data

These safeguards provide a foundation for further security and
reliability improvements.

---

## Current Limitations

- arXiv retrieval primarily uses abstracts and readable web
  content rather than complete PDF extraction.
- External source reading is restricted to supported domains.
- Exact-quote validation confirms quotation existence but does
  not guarantee that a claim is logically supported by the quote.
- Semantic similarity does not guarantee factual relevance.
- Research quality depends on the availability and quality of
  external sources.
- Persistent memory, automated evaluation, and cloud agent
  deployment are planned enhancements.

---

## Development Roadmap

### Phase 1 — Core Agentic Research Pipeline

- [x] Microsoft Foundry integration
- [x] Azure OpenAI model integration
- [x] LangChain tool calling
- [x] LangGraph orchestration
- [x] Custom research state
- [x] Structured research planning
- [x] Multi-source retrieval
- [x] Source deduplication

### Phase 2 — Evidence-Grounded Generation

- [x] Source reading and HTML extraction
- [x] Text chunking
- [x] Azure OpenAI embeddings
- [x] Cosine similarity ranking
- [x] Top-K passage retrieval
- [x] Structured evidence extraction
- [x] Exact-quote validation
- [x] Evidence-grounded report generation

### Phase 3 — Advanced Agentic Capabilities

- [ ] Reflection and self-correction
- [ ] Knowledge-gap identification
- [ ] Iterative research loops
- [ ] Persistent long-term memory
- [ ] Memory retrieval across research sessions
- [ ] Sentence-level citation verification
- [ ] Claim-to-evidence entailment validation

### Phase 4 — AI Evaluation and Observability

- [ ] Automated agent evaluation pipeline
- [ ] Citation accuracy metrics
- [ ] Research coverage evaluation
- [ ] Groundedness evaluation
- [ ] LLM-as-a-judge evaluation
- [ ] Token consumption and cost tracking
- [ ] Latency benchmarking
- [ ] Foundry tracing and Application Insights

### Phase 5 — Cloud Deployment

- [ ] FastAPI backend
- [ ] Interactive web frontend
- [ ] Streaming research progress
- [ ] Docker containerization
- [ ] GitHub Actions CI/CD
- [ ] Microsoft Entra ID authentication
- [ ] Microsoft Foundry Hosted Agent deployment

---

## Planned Evaluation Metrics

| Metric | Description |
|---|---|
| Citation Validity | Percentage of citations referencing retrieved sources |
| Quote Accuracy | Percentage of quotations matching source content |
| Groundedness | Degree to which claims are supported by evidence |
| Research Coverage | Percentage of research sub-questions addressed |
| Tool Reliability | Percentage of successful tool executions |
| Latency | Average research completion time |
| Token Usage | Input and output tokens consumed per research task |
| Cost per Report | Estimated AI inference cost per completed research report |

The evaluation pipeline will compare different research
strategies and measure the impact of iterative reflection,
semantic retrieval, and evidence validation.

---

## Acknowledgements

This project is inspired by the open-source
[LangGraph Research Agent](https://github.com/alexriderspy/langgraph-research-agent)
and extends the research-agent concept through integration with
Microsoft Foundry and Azure OpenAI.

Additional resources:

- [Microsoft Foundry](https://ai.azure.com/)
- [LangChain](https://docs.langchain.com/)
- https://docs.langchain.com/oss/python/langgraph/overview
- [Pydantic](https://docs.pydantic.dev/)

---

## Author

**Tista Kundu**

Software Engineer | AI Engineering Enthusiast

Interests:
- Agentic AI Systems
- Generative AI
- LLM Evaluation
- Retrieval-Augmented Generation
- Cloud-Native AI Applications
- Production-Oriented AI Engineering

---

*An ongoing exploration of reliable, evidence-grounded,
and cloud-native agentic AI systems.*