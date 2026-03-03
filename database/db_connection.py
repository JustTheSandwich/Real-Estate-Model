
# REPLACE WITH ACCOUNT/PASSWORD

from sqlalchemy import create_engine

def get_engine():
    engine = create_engine(
        "postgresql://postgres:password@localhost:5432/dfw_real_estate"
    )
    return engine
