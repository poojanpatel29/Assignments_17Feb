from pydantic import BaseModel, EmailStr
from typing import List, Optional


class RequestAuthor(BaseModel):
    name: str
    email: EmailStr


class RequestProfile(BaseModel):
    bio: str
    author_id: int


class RequestBlog(BaseModel):
    title: str
    content: str
    author_id: Optional[int] = None


class RequestCategory(BaseModel):
    name: str


class RequestBlogCategory(BaseModel):
    blog_id: int
    category_id: int


class ResponseAuthor(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        from_attributes = True


class ResponseProfile(BaseModel):
    id: int
    bio: str
    author_id: int

    class Config:
        from_attributes = True


class ResponseBlog(BaseModel):
    id: int
    title: str
    content: str
    author_id: Optional[int] = None

    class Config:
        from_attributes = True


class ResponseCategory(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


class ResponseBlogCategory(BaseModel):
    id: int
    blog_id: int
    category_id: int

    class Config:
        from_attributes = True


class ResponseSeed(BaseModel):
    message: str
    author_id: int


class BlogNested(BaseModel):
    title: str
    categories: List[str]


class ResponseAuthorEager(BaseModel):
    name: str
    profile: Optional[str] = None
    blogs: List[BlogNested]

class ResponseBlogEager(BaseModel):
    title: str
    author: Optional[str] = None
    categories: List[str]