# API Documentation

## Base URL
```
http://localhost:8000
```

## Authentication
All requests (except `/health`) require an API key in the `X-API-Key` header.

```bash
curl -H "X-API-Key: your-api-key" http://localhost:8000/predict
```

## Endpoints

### Health Check
Check if the API is running and healthy.

**Request:**
```
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "version": "0.1.0"
}
```

### Make Prediction
Make a demand forecast prediction.

**Request:**
```
POST /predict
Content-Type: application/json

{
  "features": {
    "feature_1": 1.0,
    "feature_2": 2.0,
    "feature_3": 3.0
  },
  "model_name": "demand_forecaster"
}
```

**Response:**
```json
{
  "prediction": 47.5,
  "confidence": 0.95,
  "model_name": "demand_forecaster",
  "timestamp": "2024-01-25T10:30:00Z"
}
```

### Batch Predictions
Make multiple predictions in a single request.

**Request:**
```
POST /batch-predict
Content-Type: application/json

[
  {
    "features": {"feature_1": 1.0, "feature_2": 2.0},
    "model_name": "demand_forecaster"
  },
  {
    "features": {"feature_1": 1.5, "feature_2": 2.5},
    "model_name": "demand_forecaster"
  }
]
```

**Response:**
```json
[
  {
    "prediction": 47.5,
    "confidence": 0.95,
    "model_name": "demand_forecaster",
    "timestamp": "2024-01-25T10:30:00Z"
  },
  {
    "prediction": 52.3,
    "confidence": 0.93,
    "model_name": "demand_forecaster",
    "timestamp": "2024-01-25T10:30:00Z"
  }
]
```

### List Available Models
Get information about available models.

**Request:**
```
GET /models
```

**Response:**
```json
{
  "models": [
    {
      "name": "demand_forecaster",
      "version": "1.0.0",
      "status": "active",
      "accuracy": 0.92
    },
    {
      "name": "inventory_optimizer",
      "version": "1.0.0",
      "status": "active",
      "accuracy": 0.88
    }
  ]
}
```

## Error Handling

All errors return appropriate HTTP status codes with detailed error messages.

```json
{
  "detail": "Invalid input: missing required field 'features'"
}
```

Common error codes:
- `400`: Bad Request
- `401`: Unauthorized
- `404`: Not Found
- `500`: Internal Server Error

## Rate Limiting

API requests are rate-limited to 1000 requests per hour per API key.

## Metrics

Prometheus metrics are exposed at `/metrics` endpoint for monitoring.
