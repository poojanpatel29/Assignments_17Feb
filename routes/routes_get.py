from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from database import get_db
from models import Author, Blog, BlogCategory
from schemas import ResponseAuthorEager, ResponseBlogEager, BlogNested

router = APIRouter()


@router.get("/eager/author/{id}", response_model=ResponseAuthorEager)
def get_author_eager(id: int, db: Session = Depends(get_db)):

    author = (
        db.query(Author)
        .options(
            joinedload(Author.profile),
            joinedload(Author.blog)
            .joinedload(Blog.blogcategory)
            .joinedload(BlogCategory.category),
        )
        .filter(Author.id == id)
        .first()
    )

    if not author:
        raise HTTPException(status_code=404, detail="Author not found")

    return {
        "name": author.name,
        "profile": author.profile.bio if author.profile else None,
        "blogs": [
            {
                "title": blog.title,
                "categories": [bc.category.name for bc in blog.blogcategory],
            }
            for blog in author.blog
        ],
    }


@router.get("/eager/blog/{id}", response_model=ResponseBlogEager)
def get_blog_eager(id: int, db: Session = Depends(get_db)):

    blog = (
        db.query(Blog)
        .options(
            joinedload(Blog.author),
            joinedload(Blog.blogcategory)
                .joinedload(BlogCategory.category)
        )
        .filter(Blog.id == id)
        .first()
    )

    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")

    return {
        "title": blog.title,
        "author": blog.author.name if blog.author else None,
        "categories": [
            bc.category.name for bc in blog.blogcategory
        ]
    }
