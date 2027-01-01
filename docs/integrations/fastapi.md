# FastAPI integration

A scientific computation library can be used behind a FastAPI endpoint. This example shows the general integration pattern; replace the illustrative computation call with a real NUMERSY public function.

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Scientific Computation API")

class ObservationsRequest(BaseModel):
    values: list[float]

@app.post("/analysis/descriptive")
def descriptive_analysis(request: ObservationsRequest):
    # Replace this placeholder with the confirmed NUMERSY API.
    # result = nsy.stats.descriptive.analyze(request.values)
    # return result.to_dict()
    return {
        "status": "example",
        "count": len(request.values),
        "message": "Connect this endpoint to the implemented NUMERSY operation."
    }
```

## Production considerations

- Validate request size and input values.
- Return a stable response schema.
- Map validation errors to appropriate HTTP status codes.
- Avoid exposing stack traces to API clients.
- Consider execution time and resource limits for expensive computations.
- Version endpoints when response schemas change.
