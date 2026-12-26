# OpenTelemetry + AI Cost Observability Demo

Instrument a sample application and a simple AI agent loop with OpenTelemetry so you can see latency, errors, and **token / cost spend** in one place.

Aligned with 2027 expectations that LLM/agent cost becomes a first-class observability concern.

## What this repo demonstrates
- Basic OpenTelemetry instrumentation (traces + metrics)
- Token usage and estimated cost as custom metrics
- Docker Compose stack with Grafana + Tempo + Prometheus (optional)
- Example dashboard queries
- Clear steps to run locally and extend

## Repository structure
```
app/                  # Sample instrumented application
agent/                # Simple agent loop that tracks tokens
docker-compose.yml    # Observability stack
dashboards/           # Grafana dashboard JSON
README.md
```

## Step-by-step setup

### 1. Clone the repository
```bash
git clone https://github.com/Marshall-S-Pillai/otel-ai-cost-observability.git
cd otel-ai-cost-observability
```

### 2. Start the observability stack
```bash
docker compose up -d
```
This brings up:
- Grafana (http://localhost:3000, admin/admin)
- Tempo (traces)
- Prometheus (metrics)

### 3. Run the sample app
```bash
cd app
pip install -r requirements.txt   # or use the provided Dockerfile
python main.py
```
Generate some traffic (the app exposes a simple endpoint).

### 4. Run the agent loop
```bash
cd ../agent
python agent_loop.py
```
It simulates LLM calls and records token counts + estimated cost as OpenTelemetry metrics.

### 5. Explore in Grafana
- Open http://localhost:3000
- Import the dashboard from `dashboards/ai-cost.json` (or create panels yourself)
- Look for traces of the app and metrics such as `ai_tokens_total` and `ai_cost_usd`

### 6. Customize
- Replace the mock LLM calls with real API calls (OpenAI, Anthropic, etc.) and record actual token usage from the response.
- Add span attributes for model name, prompt hash, feature name, etc.
- Set up alerts on cost burn rate or error budget for agents.
- Export to your production observability backend (Grafana Cloud, Datadog, etc.).

## Key concepts shown
- Treating AI systems like any other distributed system
- Cost as a metric, not just a finance report
- OpenTelemetry semantic conventions for generative AI (emerging)

## License
MIT
