from fastapi import APIRouter,HTTPException
from app.schemas.iris import IrisInput
from app.services.predict import predict_species

router = APIRouter()
# data.model_dump()


@router.post("/")
def predict(data: IrisInput):
    try:
        # Validate input values manually (optional, example below)
        if any(value < 0 for value in data.dict().values()):
            raise HTTPException(status_code=400, detail="Input values must be non-negative.")
        
        # Make prediction
        return predict_species(data)

    except ValueError as ve:
        raise HTTPException(status_code=422, detail=f"Value error: {str(ve)}")
    
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")





