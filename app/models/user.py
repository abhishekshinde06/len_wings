
import uuid
from datetime import datetime,timezone
from app.core.database import Base
from sqlalchemy import String,Integer,Column
from app.core.enums import UserRole
class User(Base) : 
    "__tablename__" = "users"
    id = Column(String,primary_key = True,default=lambda : str(uuid.uuid4()))
    username  = Column(String,unique=True,nullable = False)
    role = Column(String,nullable = False,default = UserRole.LEARNER.values)
    full_name = Column(String,nullable=False)
    created_at = Column(datetime,default= lambda : datetime.now(timezone.utc))
