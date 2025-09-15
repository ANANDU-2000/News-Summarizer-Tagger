from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import config

Base = declarative_base()

class Article(Base):
    __tablename__ = "articles"
    id = Column(Integer, primary_key=True)
    title = Column(String(500), nullable=False)
    content = Column(Text, nullable=False) 
    summary = Column(Text)  # this is summary from ai or my code, just short text
    categories = Column(String(200))  # this is what type news, like sport, tech, etc. i change from category to categories
    processed_at = Column(DateTime, default=datetime.now)
    source = Column(String(50), default='json')

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'summary': self.summary,
            'categories': self.categories.split(',') if getattr(self, 'categories', None) else ['general'],  # i make string to list, so easy to use
            'processed_at': self.processed_at.isoformat() if getattr(self, 'processed_at', None) else None,
            'source': self.source
        }

def init_database():
    engine = create_engine(config.DATABASE_URL, echo=True)
    Base.metadata.create_all(engine)
    return engine

def get_session():
    engine = create_engine(config.DATABASE_URL)
    Session = sessionmaker(bind=engine)
    return Session()




 



