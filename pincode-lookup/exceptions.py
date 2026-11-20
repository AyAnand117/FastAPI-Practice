from fastapi.responses import JSONResponse
from fastapi import Request

# Creating custom class : takes inheritance from exception
class PincodeNotFoundError(Exception):
    def __init__(self,pincode: str):
        self.pincode = pincode

class InvalidPincodeError(Exception):
    def __init__(self, pincode: str, reason:str = "Invalid pincode format"):
        self.pincode = pincode
        self.reason = reason

# Creating custom handlers
async def pincode_not_found_handler(request: Request, exc:PincodeNotFoundError):
    return JSONResponse(
        status_code=404,
        content={
            'error': 'Pincode Not Found',
            "message": f"Pincode '{exc.pincode}' not found."
        }
    )


async def invalid_pincode_handler(request: Request, exc: InvalidPincodeError):
    return JSONResponse(
        status_code=422,
        content={
            'error': 'Invalid Pincode',
            'message': f'Pincode "{exc.pincode}" is invalid. Reason: {exc.reason}'
        }
    )