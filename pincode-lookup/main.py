from fastapi import FastAPI
import uvicorn

from exceptions import (PincodeNotFoundError, pincode_not_found_handler, invalid_pincode_handler, InvalidPincodeError)
from models import (LocaltionResponse, BulkResponse, BulkRequest)
from data import pincode_db

app = FastAPI(
    title="Pincode Lookup API",
    description="Autofill city and state based on pincode during checkout process."
)

# Register the custome exception handler
app.add_exception_handler(PincodeNotFoundError, pincode_not_found_handler)
app.add_exception_handler(InvalidPincodeError, invalid_pincode_handler)

@app.get("/")
def root():
    return {
        'message': 'Welcome to Pincode Lookup API!'
    }

@app.get("/pincode/{code}", response_model=LocaltionResponse)
def lookup_pincode(code:str):
    if len(code) != 6 or not code.isdigit():
        raise InvalidPincodeError(code, "Must be exactly 6 digits")

    if code not in pincode_db:
        raise PincodeNotFoundError(code)
    return pincode_db[code]

@app.post("/pincode/bulk", response_model=BulkResponse)
def bulk_lookup(request: BulkRequest):
    results = []
    missing = []

    for code in request.pincode:
        if code in pincode_db:
            results.append(pincode_db[code])
        else:
            missing.append(code)

    return BulkResponse(
        found=len(results),
        not_found=len(missing),
        results=results,
        missing=missing
    )


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

