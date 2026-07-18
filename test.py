import logging
import time
import os
from dotenv import load_dotenv
import autosre_sdk

# Load .env from parent directory
load_dotenv("../.env")

# 1. Initialize SDK
autosre_sdk.init(
    api_key=os.getenv("AUTOSRE_API_KEY"),
    backend_url="http://localhost:8000",
    service_name="autosre-test-service"
)

# 2. Setup Logger
logger = logging.getLogger("TestLogger")
logger.setLevel(logging.INFO)
logger.addHandler(logging.StreamHandler())
logger.addHandler(autosre_sdk.AutoSRELogHandler())

# Send Log
logger.info("AutoSRE Local Test Initialized!")

# Send Trace
print("Sending test trace...")
autosre_sdk.capture_trace(
    trace_name="test_login_flow",
    duration_ms=200,
    spans_json='[{"span_name": "auth_call", "duration_ms": 120}]'
)

# Send Exception to trigger Auto-PR
print("Triggering exception...")
try:
    # Trigger a simple error
    raise ValueError("AutoSRE testing error: Missing required config parameter")
except Exception as e:
    autosre_sdk.capture_exception(e)

time.sleep(2)
print("SDK Transmission Done!")
