from contextlib import asynccontextmanager
from typing import AsyncGenerator, Any
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from fastapi import FastAPI
from api.schedulers.profile_scheduler import ProfileScheduler

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, Any]:
    scheduler = AsyncIOScheduler()
    scheduler.add_job(ProfileScheduler.run, "interval", days=1)
    scheduler.start()

    try:
        yield
    finally:
        scheduler.shutdown()
