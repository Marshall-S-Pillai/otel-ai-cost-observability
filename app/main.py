from opentelemetry import trace, metrics
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.exporter.otlp.proto.grpc.metric_exporter import OTLPMetricExporter
from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
import time
import random

# Setup tracing
trace.set_tracer_provider(TracerProvider())
tracer = trace.get_tracer(__name__)
span_processor = BatchSpanProcessor(OTLPSpanExporter(endpoint="http://localhost:4317", insecure=True))
trace.get_tracer_provider().add_span_processor(span_processor)

# Setup metrics
metric_reader = PeriodicExportingMetricReader(OTLPMetricExporter(endpoint="http://localhost:4317", insecure=True))
metrics.set_meter_provider(MeterProvider(metric_readers=[metric_reader]))
meter = metrics.get_meter(__name__)

request_counter = meter.create_counter("app_requests_total")
latency_histogram = meter.create_histogram("app_request_duration_ms")

def handle_request():
    with tracer.start_as_current_span("handle_request"):
        start = time.time()
        # Simulate work
        time.sleep(random.uniform(0.05, 0.3))
        duration = (time.time() - start) * 1000
        request_counter.add(1)
        latency_histogram.record(duration)
        return "ok"

if __name__ == "__main__":
    print("Sample app running. Generating traffic...")
    while True:
        handle_request()
        time.sleep(1)
