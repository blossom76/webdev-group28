from typing import Generic, TypeVar, List, Optional
from pydantic import BaseModel, ConfigDict

T = TypeVar("T")

class PaginatedResponse(BaseModel, Generic[T]):
    items: List[T]
    total_count: int
    page: int
    page_size: int
    total_pages: int

class DeleteResponse(BaseModel):
    message: str
    deleted_id: Optional[int] = None
    deleted_count: Optional[int] = None

class MessageResponse(BaseModel):
    message: str
