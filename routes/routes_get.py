from fastapi import APIRouter, Depends, HTTPException
from helper import filter_by_category
from helper import blog_not_found, author_not_found, paginate
from sqlalchemy.orm import Session, joinedload
from database import get_db
from models import Author, Blog, BlogCategory
from schemas import ResponseAuthorEager, ResponseBlogEager, BlogNested

router = APIRouter()


@router.get("/eager/author/{id}", response_model=ResponseAuthorEager)
def get_author_eager(id: int, db: Session = Depends(get_db)):

    author_not_found(db, id)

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

    blog_not_found(db, id)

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

    return {
        "title": blog.title,
        "author": blog.author.name if blog.author else None,
        "categories": [
            bc.category.name for bc in blog.blogcategory
        ]
    }


@router.get("/blogs")
def get_blogs(page: int|None = None, limit: int|None = None, category:str|None=None, db: Session = Depends(get_db)):
    if page and limit:
        return paginate(db,page,limit)

    if category:
        return filter_by_category(db,category)
    
    return db.query(Blog).all()
