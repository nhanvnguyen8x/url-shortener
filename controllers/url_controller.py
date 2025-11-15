import aioredis
from fastapi import APIRouter

from configs.app_config import settings

router = APIRouter()
redis = aioredis.from_url(settings.REDIS_URL, decode_responses=True)

@router.post("/shorten", response_model=S)