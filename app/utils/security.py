from fastapi import Header, Request, HTTPException
from app.core.config import settings

def validate_request(
    request: Request,
    x_api_key: str = Header(None)
):
    #  Validate API Key
    # if not x_api_key or x_api_key not in settings.ALLOWED_API_KEYS:
    #     raise HTTPException(
    #         status_code=401,
    #         detail="Unauthorized: Invalid API Key"
    #     )

    #  Validate Origin
    origin = request.headers.get("origin")
    if origin and origin not in settings.ALLOWED_ORIGINS:
        raise HTTPException(
            status_code=403,
            detail="Forbidden: Origin not allowed"
        )

    return True
