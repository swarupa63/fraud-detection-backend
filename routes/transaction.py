from fastapi import APIRouter
from schemas.transaction import TransactionCreate

router = APIRouter()

@router.post("/transaction")
def create_transaction(transaction: TransactionCreate):

    # validation
    if transaction.amount <= 0:
        return {"error": "Invalid amount"}

    # fraud check
    if transaction.amount > 10000:
        return {
            "status": "fraud",
            "data": transaction
        }

    return {
        "status": "success",
        "data": transaction
    }