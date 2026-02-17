from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from database import get_db
from models import Author, Profile, Blog, Category, BlogCategory
from schemas import ResponseSeed

router = APIRouter()


@router.post("/seed", response_model=ResponseSeed)
def seed_data(db: Session = Depends(get_db)):

    author = Author(name="Poojan Patel", email="poojan@example.com")
    db.add(author)
    db.flush()

    profile = Profile(bio="Software Developer & Blogger", author_id=author.id)
    db.add(profile)

    category1 = Category(name="Technology")
    category2 = Category(name="Programming")

    db.add_all([category1, category2])
    db.flush()

    blog1 = Blog(
        title="FastAPI Guide", content="FastAPI is awesome", author_id=author.id
    )
    blog2 = Blog(
        title="SQLAlchemy ORM", content="ORM relationships", author_id=author.id
    )
    blog3 = Blog(
        title="Alembic Migrations", content="Database versioning", author_id=author.id
    )

    db.add_all([blog1, blog2, blog3])
    db.flush()

    blog1.blogcategory.append(BlogCategory(category=category1))
    blog1.blogcategory.append(BlogCategory(category=category2))

    blog2.blogcategory.append(BlogCategory(category=category2))

    blog3.blogcategory.append(BlogCategory(category=category1))

    db.commit()

    return {"message": "Seed data inserted successfully", "author_id": author.id}
