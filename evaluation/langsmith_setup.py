"""LangSmith tracing - one env var and every LLM call is logged with cost and latency."""
import os

os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = "flicksage-production"
# os.environ["LANGCHAIN_API_KEY"] = "your-key"

# All LangChain/LangGraph calls are now automatically traced - no other changes needed.
# For non-LangChain apps, use the client directly:
from langsmith import Client

client = Client()
# client.create_run(name="review_hunk", inputs={"diff": "..."}, outputs={"issues": []}, run_type="chain")
