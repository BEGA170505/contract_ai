from sqlalchemy import (
    Column,
    Integer,
    ForeignKey,
    Text,
    TIMESTAMP,
    text
)

from sqlalchemy.orm import relationship

from app.database.db import Base



class ContractAnalysis(Base):

    __tablename__ = "contract_analysis"

    id = Column(Integer, primary_key=True, index=True)

    contract_id = Column(
        Integer,
        ForeignKey("contracts.id"),
        nullable=False
    )

    risks_detected = Column(Text)

    important_clauses = Column(Text)

    ai_response = Column(Text)

    created_at = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )



    contract = relationship("Contract")