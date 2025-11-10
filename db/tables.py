from db.db import engine

from sqlalchemy import Column, BIGINT, TEXT, TIMESTAMP, ForeignKeyConstraint, func
from sqlalchemy.ext.declarative import declarative_base


Base = declarative_base()

class Incidents(Base):

    __tablename__ = 'incidents'

    id = Column(BIGINT, primary_key=True)
    description = Column(TEXT, nullable=False)
    status = Column(BIGINT, nullable=False)
    source = Column(BIGINT, nullable=False)
    date = Column(TIMESTAMP, nullable=False, server_default=func.now())

    __table_args__ = (
        ForeignKeyConstraint(['status'], ['incident_statuses.id']),
        ForeignKeyConstraint(['source'], ['incident_source.id'])
    )

class IncidentStatuses(Base):

    __tablename__ = 'incident_statuses'

    id = Column(BIGINT, primary_key=True)
    name = Column(TEXT, nullable=False)

class IncidentSource(Base):

    __tablename__ = 'incident_source'

    id = Column(BIGINT, primary_key=True)
    name = Column(TEXT, nullable=False)


#Base.metadata.create_all(engine)