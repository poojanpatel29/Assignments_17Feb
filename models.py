from pydantic import BaseModel
from sqlalchemy import Column, Integer, String, create_engine, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from database import Base


class Author(Base):
    __tablename__ = "authors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True)

    profile = relationship(
        "Profile", back_populates="author", uselist=False, cascade="all, delete-orphan"
    )
    blog = relationship("Blog", back_populates="author")


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)
    bio = Column(String)
    author_id = Column(Integer, ForeignKey("authors.id", ondelete="CASCADE"))

    author = relationship("Author", back_populates="profile")


class Blog(Base):
    __tablename__ = "blogs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    content = Column(String)
    author_id = Column(
        Integer, ForeignKey("authors.id", ondelete="SET NULL"), nullable=True
    )

    author = relationship("Author", back_populates="blog")
    blogcategory = relationship(
        "BlogCategory", back_populates="blog", cascade="all, delete-orphan"
    )


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)

    blogcategory = relationship(
        "BlogCategory", back_populates="category", cascade="all, delete-orphan"
    )


class BlogCategory(Base):
    __tablename__ = "blog_categories"

    id = Column(Integer, primary_key=True, index=True)
    blog_id = Column(Integer, ForeignKey("blogs.id", ondelete="CASCADE"))
    category_id = Column(Integer, ForeignKey("categories.id", ondelete="CASCADE"))

    blog = relationship("Blog", back_populates="blogcategory")
    category = relationship("Category", back_populates="blogcategory")
