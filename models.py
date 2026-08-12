"""
create models which means tables

import things from sqlalchemy like column,integar,string
import base from database file

class table_name();
   blah = blahh


"""

from sqlalchemy import Column,Integer,String,Boolean
from database import Base

class Todo(Base):

    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    completed = Column(Boolean, default=False)
