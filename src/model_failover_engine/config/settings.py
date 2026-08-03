import os
from pydantic import BaseModel

class ModelFailoverSettings(BaseModel):
    app_name: str = "Enterprise Model Failover & Degradation Cascade Engine"
    environment: str = os.getenv("ENVIRONMENT", "production")
    port: int = int(os.getenv("PORT", "8080"))
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    max_cascade_depth: int = int(os.getenv("MAX_CASCADE_DEPTH", "3"))
