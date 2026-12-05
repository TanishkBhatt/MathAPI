from fastapi import FastAPI, Request
from routes import (
    home
)
from routes.auth import (
    auth
)
from routes.api.v1 import (
    explanation,
    examples,
    questions,
    formulae,
    topics,
    sources,
    daily_challenge,
    random_question
)

from fastapi.middleware.cors import CORSMiddleware
from slowapi.middleware import SlowAPIMiddleware
from slowapi.errors import RateLimitExceeded
from fastapi.responses import JSONResponse
from fastapi.openapi.docs import get_swagger_ui_html

from utils.database import ensure_core_indexes, get_db

from utils.limiter import (
    limiter,
    limiting_response
)

from utils.logger import (
    RequestLoggingMiddleware
)

from contextlib import asynccontextmanager

# DOCS METADATA TAGS
tags_metadata: list[dict[str, str]] = [
    {
        "name": "Home",
        "description": "Health check and help route. No authentication required - confirms the service is running and points to the quick-start guide."
    },
    {
        "name": "Auth",
        "description": "Authentication endpoint for obtaining an API key. Register a unique username and email to receive a key valid for 6 months; registering again with the same username and email returns the existing key, while expired keys are rotated automatically."
    },
    {
        "name": "Get API",
        "description": "Core data retrieval endpoints for serving mathematical assets - topics, explanations, worked examples, practice questions, formulae, learning sources, daily challenge problems and random questions. Requires a valid API key via the X-API-Key header (or api_key query parameter) obtained from the /auth route. Limited to 100 requests per hour per API key across all Get API routes, with an additional 300 requests per hour per client IP."
    }
]

description: str = """

`MATHEMATICS REST API`

A comprehensive RESTFUL API designed to make mathematical knowledge structured, accessible, and interactive.

MathAPI provides programmatic access to Topic Explanations, concise Formula Sheets, meticulously Worked-Out Examples, Objective Practice Questions and Learning Sources across diverse branches of Mathematics.

Beyond static learning resources, it introduces interactive learning features such as Random Question Generation and Daily Challenge Problems, encouraging continuous practice and mathematical exploration.

Whether you are a Mathematics enthusiast, a student, or a developer looking to integrate mathematical resources into your applications, MathAPI offers a structured and extensible platform for mathematical learning.

GitHub : [TanishkBhatt/MathAPI](https://github.com/TanishkBhatt/MathAPI)

MathLabs : [Explore MathLabs](https://mathlabs-mathapi.vercel.app)

Developer Profile : [tanishkbhatt.vercel.app](https://tanishkbhatt.vercel.app)

"""

@asynccontextmanager
async def lifespan(app: FastAPI):
    await ensure_core_indexes(get_db())
    yield

# INITIALIZING THE APP
app = FastAPI(
    lifespan=lifespan,
    title="MathAPI",
    description=description,
    version="1.0.0",
    openapi_tags=tags_metadata,
    docs_url=None
)

# CUSTOMIZATIONS
@app.get("/docs", include_in_schema=False)
async def custom_docs():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,    # type: ignore
        title="MathAPI Docs"
    )

# INCLUDING ROUTERS
app.include_router(home.app)
app.include_router(auth.app)

app.include_router(topics.app)
app.include_router(explanation.app)
app.include_router(examples.app)
app.include_router(questions.app)
app.include_router(formulae.app)
app.include_router(sources.app)
app.include_router(daily_challenge.app)
app.include_router(random_question.app)

# CORS MIDDLEWARE
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# APPLYING LIMITING
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

# REQUEST LOGGING (OUTERMOST - CAPTURES EVERY RESPONSE CODE INCLUDING 429)
app.add_middleware(RequestLoggingMiddleware)

# CUSTOM LIMIT EXCEEDED HANDLER
@app.exception_handler(RateLimitExceeded)
async def custom_handler(request: Request, exc: RateLimitExceeded) -> JSONResponse:
    return limiting_response(request, exc)

# MathAPI - Version 1.0