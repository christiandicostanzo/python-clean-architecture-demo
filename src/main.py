import os
from fastapi import FastAPI
from loguru import logger
from dotenv import load_dotenv
from application.config.containers import Container
from api.health_controller import router as health_router
from api.student_controller import router as student_router
from api.school_controller import router as school_router
from api.invoice_controller import router as invoice_router
from infrastructure.migrations import run_migrations

load_dotenv()

container = Container()
container.wire(
    modules=[
        "api.student_controller",
        "api.school_controller",
        "api.invoice_controller",
    ]
)

API_PORT = int(os.getenv("API_PORT"))
LOG_LEVEL = os.getenv("LOG_LEVEL")
LOG_ROTATION = os.getenv("LOG_ROTATION")
LOG_RETENTION = os.getenv("LOG_RETENTION")

logger.add(
    "../app.log", rotation=LOG_ROTATION, retention=LOG_RETENTION, level=LOG_LEVEL
)

app = FastAPI(title="Mattilda Schools API", docs_url="/swagger")


@app.on_event("startup")
def on_startup():
    try:
        logger.info("Running database migrations...")
        run_migrations()
        logger.success("Database initialized.")
    except Exception as e:
        logger.error(f"Database initialization failed: {e}")
        raise e


app.include_router(health_router)
app.include_router(school_router)
app.include_router(student_router)
app.include_router(invoice_router)


if __name__ == "__main__":
    import uvicorn

    logger.info("Starting Mattilda Schools API server...")
    uvicorn.run("main:app", host="0.0.0.0", port=API_PORT, reload=True)
