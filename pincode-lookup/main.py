from fastapi import FastAPI

app = FastAPI(
    title="Pincode Lookup API",
    description="Autofill city and state based on pincode during checkout process."
)

@app.get("/")
def root():
    return {
        'message': 'Welcome to Pincode Lookup API!'
    }



