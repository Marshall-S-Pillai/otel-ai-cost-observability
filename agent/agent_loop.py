from opentelemetry import metrics
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
from opentelemetry.exporter.otlp.proto.grpc.metric_exporter import OTLPMetricExporter
import time
import random

metric_reader = PeriodicExportingMetricReader(OTLPMetricExporter(endpoint="http://localhost:4317", insecure=True))
metrics.set_meter_provider(MeterProvider(metric_readers=[metric_reader]))
meter = metrics.get_meter("ai_agent")

token_counter = meter.create_counter("ai_tokens_total")
cost_counter = meter.create_counter("ai_cost_usd")

def simulate_llm_call():
    # Mock token usage
    input_tokens = random.randint(100, 800)
    output_tokens = random.randint(50, 400)
    total = input_tokens + output_tokens
    # Rough cost estimate (example rates)
    cost = (input_tokens * 0.000003) + (output_tokens * 0.000015)
    token_counter.add(total, {"model": "gpt-4o-mini", "type": "total"})
    cost_counter.add(cost, {"model": "gpt-4o-mini"})
    print(f"Tokens: {total}, Cost: ${cost:.6f}")

if __name__ == "__main__":
    print("Agent loop running...")
    while True:
        simulate_llm_call()
        time.sleep(2)
