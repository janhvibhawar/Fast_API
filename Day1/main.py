from fastapi import FastAPI  #FastAPI is class here

app = FastAPI()   # app is object of FastAPi here

# Default (root) endpoint
@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI app!"}

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy"}
