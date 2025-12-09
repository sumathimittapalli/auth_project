from fastapi import FastAPI
from database import Base, engine
from routers import auth, user  # make sure these are in a folder called routers

# -------------------------------
# Create tables
# -------------------------------
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Authentication API")

# Include routers
app.include_router(auth.router)
app.include_router(user.router)
