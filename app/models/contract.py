from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    Text,
    TIMESTAMP,
    text
)

from sqlalchemy.orm import relationship

from app.database.db import Base



class Contract(Base):

    __tablename__ = "contracts"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    file_name = Column(
        String(255),
        nullable=False
    )

    contract_type = Column(String(100))

    risk_level = Column(String(50))

    risk_score = Column(Integer)

    summary = Column(Text)

    extracted_text = Column(Text)

    created_at = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )



    user = relationship("User")