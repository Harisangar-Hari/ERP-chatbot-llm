from sqlalchemy import Column, Integer, String, Text
from app.database import Base

class ChatHistory(Base):
    __tablename__ = "chat_history"

    id = Column(Integer, primary_key=True)
    user_id = Column(String)
    role = Column(String)
    message = Column(Text)