from __future__ import annotations

from collections.abc import Callable
from functools import lru_cache, wraps
from threading import RLock
from typing import TypeVar

from api.app.config import get_settings
from api.app.embeddings import get_embeddings
from api.app.rag import RagService
from api.app.retrieval import RetrievalService
from api.app.vectorstore import VectorStoreManager

T = TypeVar("T")

# FastAPI resolves these on several threads. lru_cache alone lets each of them
# start its own model load, and overlapping loads fail with "Cannot copy out of
# meta tensor". Reentrant, because the getters call each other.
_build_lock = RLock()


def _built_once(build: Callable[[], T]) -> Callable[[], T]:
    cached = lru_cache(maxsize=1)(build)

    @wraps(build)
    def get() -> T:
        with _build_lock:
            return cached()

    get.cache_clear = cached.cache_clear  # type: ignore[attr-defined]
    get.cache_info = cached.cache_info  # type: ignore[attr-defined]
    return get


@_built_once
def get_store_manager() -> VectorStoreManager:
    settings = get_settings()
    return VectorStoreManager(settings, get_embeddings(settings.embedding_model, settings.embedding_device))


@_built_once
def get_retrieval_service() -> RetrievalService:
    return RetrievalService(get_store_manager())


@_built_once
def get_rag_service() -> RagService:
    return RagService(get_settings(), get_retrieval_service())


def warm_up() -> None:
    """Load the model and open both collections before requests are served."""
    manager = get_store_manager()
    for scope in ("public", "internal"):
        manager.count(scope)
    manager.embeddings.embed_query("warm up")
    get_rag_service()


def clear_runtime_caches() -> None:
    get_rag_service.cache_clear()
    get_retrieval_service.cache_clear()
    get_store_manager.cache_clear()
