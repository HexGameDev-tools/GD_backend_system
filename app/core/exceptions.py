from fastapi import HTTPException

class InsufficientFunds(HTTPException):
    def __init__(self):
        super().__init__(status_code=400, detail="Insufficient funds")

class FeatureDisabled(HTTPException):
    def __init__(self):
        super().__init__(status_code=403, detail="Feature disabled")

class UnauthorizedAction(HTTPException):
    def __init__(self):
        super().__init__(status_code=403, detail="Unauthorized action")