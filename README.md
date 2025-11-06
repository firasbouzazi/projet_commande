# Federated RAG System

Natural language to SQL query system with multi-database federation using LangGraph agents and open-source LLMs (Ollama).

## What It Does

Ask questions in plain English, get SQL queries executed across multiple databases:
- "List all premium customers and their names"
- "Show total revenue by region in 2023"
- "What are the top selling products by category?"

The system uses:
- **Ollama** (local LLM) for natural language understanding
- **Vector search** to find relevant database schemas
- **LangGraph agents** to orchestrate the query pipeline
- **DuckDB** to federate results across databases

## Sample Data

**PostgreSQL** - Customer data:
- `customers` - 10 customers from different regions
- `customer_segments` - Customer tiers (premium, standard, basic)

**MySQL** - Sales data:
- `orders` - 12 order transactions
- `order_items` - 14 line items
- `products` - 10 products (Electronics, Accessories, Furniture)

## Quick Start

### 1. Install Ollama

```bash
# macOS
brew install ollama

# Linux
curl -fsSL https://ollama.com/install.sh | sh
```

### 2. Pull LLM Model

```bash
ollama pull llama3.1:8b
```

### 3. Setup Project

```bash
# Run the setup script (creates venv, installs dependencies)
./setup.sh
```

### 4. Start Databases & Load Data

```bash
# Start PostgreSQL and MySQL
docker-compose up -d

# Wait a few seconds, then load sample data
./scripts/setup_databases.sh

# Build vector index from schemas
source venv/bin/activate
python3 scripts/build_vector_index.py
```

### 5. Run the App

```bash
./run.sh
```

The Streamlit UI will open at http://localhost:8501

## Example Queries

Try these:
- "List all premium customers and their names"
- "Show total revenue by region"
- "What are the top 5 selling products?"
- "Count customers by segment type"
- "Show all orders over $1000"

## Architecture

```
User Query
    ↓
Intent Agent (parse query)
    ↓
Retriever Agent (find relevant schemas via vector search)
    ↓
SQL Agent (generate SQL per database)
    ↓
Validator Agent (check SQL safety)
    ↓
Query Runner (execute on databases)
    ↓
DuckDB (federate results if needed)
    ↓
Composer Agent (format output)
```

## Configuration

Edit `config/config.yaml` to change:
- LLM model (default: llama3.1:8b)
- Max rows returned (default: 1000)
- Vector store settings

Edit `config/db_sources.yaml` to add/modify databases.

## Testing

```bash
# Test a single query
source venv/bin/activate
python3 scripts/test_query.py "your query here"

# Run tests
pytest tests/
```

## Troubleshooting

### Model not found (404)
- Make sure Ollama is running: `ollama list`
- Check config uses `127.0.0.1` not `localhost`
- Pull model: `ollama pull llama3.1:8b`

### Database connection errors
- Check containers: `docker-compose ps`
- Restart: `docker-compose restart`

### Module not found
- Activate venv: `source venv/bin/activate`
- Or use: `./run.sh` (handles this automatically)

### Common Issues

**Slow responses**: Use a smaller model like `mistral:7b`

**Out of memory**: Close other apps or use a quantized model

**Import errors**: Make sure you activated venv: `source venv/bin/activate`

## Project Structure

```
federated_rag_system/
├── config/                 # Configuration files
│   ├── config.yaml        # Main config (LLM, vector store)
│   ├── db_sources.yaml    # Database connections
│   └── agent_prompts/     # Prompt templates
├── src/
│   ├── agents/            # LangGraph agents
│   ├── orchestrator/      # Workflow orchestration
│   ├── retriever/         # Vector search & embeddings
│   ├── executor/          # Database connectors & query execution
│   ├── utils/             # Helpers (config, logging, schema)
│   └── ui/                # Streamlit interface
├── data/
│   ├── sample_schemas/    # SQL schema files
│   ├── vector_index/      # Chroma vector store
│   └── example_queries/   # Sample queries
├── scripts/               # Setup & utility scripts
├── tests/                 # Test files
└── docker-compose.yml     # Database containers
```

## Development

```bash
# Rebuild vector index after schema changes
python3 scripts/build_vector_index.py

# View database data
docker exec -it $(docker-compose ps -q postgres) psql -U demo_user -d demo_db
docker exec -it $(docker-compose ps -q mysql) mysql -u demo_user -pdemo_pass demo_db

# Change LLM model
# Edit config/config.yaml, then restart
ollama pull mistral:7b  # or codellama:13b, mixtral:8x7b
```

## Alternative Models

The system works with any Ollama model:
- `llama3.1:8b` - Best balance (recommended)
- `mistral:7b` - Faster, good for simple queries
- `codellama:13b` - Better for complex SQL
- `mixtral:8x7b` - Highest quality (needs more RAM)

Change in `config/config.yaml`:
```yaml
llm:
  model: mistral:7b
```

## License

MIT
