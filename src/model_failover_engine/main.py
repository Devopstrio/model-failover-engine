from fastapi import FastAPI
from .api.routes import router

app = FastAPI(
    title="model-failover-engine",
    description="Enterprise Model Failover, Degradation Cascade & Inference Resilience Engine",
    version="1.0.0"
)

app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.model_failover_engine.main:app", host="0.0.0.0", port=8080, reload=True)
