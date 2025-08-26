
# practifi-entities-service - API Documentation

## 📋 Table of Contents
1. [Overview](#overview)
2. [Authentication](#authentication)
3. [Base URLs](#base-urls)
4. [Common Response Formats](#common-response-formats)
5. [API Endpoints](#api-endpoints)
6. [Health & Stats Endpoints](#health--stats-endpoints)
7. [Error Handling](#error-handling)
8. [Examples](#examples)
9. [Rate Limiting](#rate-limiting)
10. [Changelog](#changelog)

## 🔍 Overview

The **practifi-entities-service** is a specialized microservice designed to scan and extract data for business structures from the Practifi platform. Its primary function is to process and retrieve data for `Entity`, `Trust`, and `Company` objects[21][31].

### API Version
- **Version**: 1.0.0
- **Base Path**: Not applicable (service root)
- **Content Type**: `application/json`
- **Documentation**: Available at `/docs` (Swagger UI)

### Key Features
- **Standardized Object Scanning**: Extracts data from Practifi for specified object types.
- **Asynchronous Processing**: Initiates scan jobs that run in the background, allowing clients to poll for status.
- **Complete Scan Lifecycle**: Provides full control over the extraction process with endpoints to start, monitor, cancel, and remove scans.
- **Paginated & Downloadable Results**: Delivers large datasets through paginated responses and offers direct download options in multiple formats.
- **Language-Agnostic Examples**: Includes `curl`, `PowerShell`, and `Python` examples for broad usability.

## 🔐 Authentication

Authentication is handled via the Practifi API, which uses a Salesforce-based OAuth 2.0 flow[22]. The `config.auth` object in the request body must contain the necessary credentials to obtain a valid access token.

### Required Credentials
- **`clientId`**: The public identifier for your Practifi connected app.
- **`clientSecret`**: The secret key for your Practifi connected app.
- **`refreshToken`**: The refresh token used to obtain new access tokens.
- **`instanceUrl`**: The base URL of the specific Practifi Salesforce instance (e.g., `https://practifi-example-ed.my.salesforce.com`).

### Required Permissions
- `API Access` - General permission to access the Practifi API.
- `Read: Account` - Permission to read `Account` object records, which correspond to Practifi Entities[31].
- `Read: practifi__Trust__c` - Permission to read `Trust` object records.
- `Read: practifi__Company__c` - Permission to read `Company` object records.

### Authentication Headers
```
Authorization: Bearer <token>
Content-Type: application/json
```

## 🌐 Base URLs

### Development
```
http://localhost:4315
```

### Staging
```
https://staging-api.your-domain.com
```

### Production
```
https://api.your-domain.com
```

### Swagger Documentation
```
http://localhost:4315/docs
```

## 📊 Common Response Formats

### Success Response
```json
{
  "status": "success",
  "data": {},
  "message": "Operation completed successfully",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

### Error Response (Validation)
```json
{
  "status": "error",
  "message": "Input validation failed",
  "errors": {
    "config.scanId": "Field is required and cannot be empty."
  },
  "timestamp": "2024-01-15T10:30:00Z"
}
```

### Error Response (Application Logic)
```json
{
  "status": "error",
  "error_code": "RESOURCE_NOT_FOUND",
  "message": "The requested resource was not found",
  "details": {},
  "timestamp": "2024-01-15T10:30:00Z"
}
```

### Pagination Response
```json
{
  "pagination": {
    "current_page": 1,
    "page_size": 50,
    "total_items": 233,
    "total_pages": 5,
    "has_next": true,
    "has_previous": false,
    "next_page": 2,
    "previous_page": null
  }
}
```

## 🔩 API Endpoints

### 1. Start Extraction

**POST** `/scan/start`

Initiates a new data extraction process for the specified environment.

#### Request Body
```json
{
  "config": {
    "scanId": "weekly-entity-sync-001",
    "type": ["Entity"],
    "auth": {
      "clientId": "YOUR_CLIENT_ID",
      "clientSecret": "YOUR_CLIENT_SECRET",
      "refreshToken": "YOUR_REFRESH_TOKEN",
      "instanceUrl": "https://practifi-example-ed.my.salesforce.com"
    },
    "dateRange": {
      "startDate": "2024-01-01",
      "endDate": "2024-12-31"
    },
    "user_upns": [
      "user1@company.com",
      "user2@company.com"
    ]
  }
}
```

#### Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `config.scanId` | string | Yes | Unique identifier for the scan. |
| `config.type` | array | Yes | Service types to scan (e.g., `["Entity"]`). |
| `config.auth` | object | Yes | Authentication credentials for the Practifi API. |
| `config.dateRange`| object | Yes | The start and end date for the extraction. |
| `config.user_upns`| array | No | List of user principal names (emails) to extract data for (optional). |

#### Response
```json
{
  "message": "Extraction started",
  "scanId": "weekly-entity-sync-001",
  "status": "started"
}
```

#### Status Codes
- **202**: Extraction started successfully
- **400**: Invalid request data
- **409**: Extraction already in progress
- **500**: Internal server error

---

### 2. Get Extraction Status

**GET** `/scan/status/{scan_id}`

Retrieves the current status of an extraction process.

#### Path Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `scan_id` | string | Yes | Unique scan identifier. |

#### Response (Existing Extraction)
```json
{
  "id": "internal-job-id-123",
  "scanId": "weekly-entity-sync-001",
  "status": "running",
  "started_at": "2024-01-15T10:30:00Z",
  "completed_at": null,
  "error_message": null,
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T10:35:00Z",
  "progress": {
    "total_users": 10,
    "completed_users": 6,
    "total_events_extracted": 141,
    "failed_users": 1,
    "successful_users": 5
  }
}
```

#### Status Values
- `pending`, `running`, `completed`, `failed`, `cancelled`, `not_found`

#### Status Codes
- **200**: Always returns 200 (check `status` field for actual state)
- **400**: Invalid scan ID format

---

### 3. Cancel Extraction

**POST** `/scan/cancel/{scan_id}`

Cancels an ongoing extraction process.

#### Path Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `scan_id` | string | Yes | Unique scan identifier. |

#### Response
```json
{
  "message": "Extraction cancelled successfully",
  "scanId": "weekly-entity-sync-001",
  "status": "cancelled"
}
```

#### Status Codes
- **200**: Extraction cancelled successfully
- **400**: Invalid scan ID format or extraction cannot be cancelled
- **404**: Extraction not found

---

### 4. Remove Extraction

**DELETE** `/scan/remove/{scan_id}`

Removes an extraction and all associated data from the system.

#### Path Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `scan_id` | string | Yes | Unique scan identifier. |

#### Response
```json
{
  "message": "Extraction and 141 records removed successfully",
  "scanId": "weekly-entity-sync-001",
  "status": "removed"
}
```

#### Status Codes
- **200**: Extraction removed successfully
- **404**: Extraction not found

---

### 5. Get Extraction Results

**GET** `/scan/result/{scan_id}`

Retrieves paginated extraction results.

#### Path Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `scan_id` | string | Yes | Unique scan identifier. |

#### Query Parameters
| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `page` | integer | No | 1 | Page number (minimum: 1). |
| `page_size` | integer | No | 100 | Records per page (1-1000). |

#### Response
```json
{
  "scanId": "weekly-entity-sync-001",
  "status": "completed",
  "data": [
      {
          "id": "001900000193AcjAAE",
          "name": "Montgomery Family Trust",
          "type": "Trust"
      }
  ],
  "pagination": {
    "current_page": 1,
    "page_size": 100,
    "total_items": 141,
    "total_pages": 2,
    "has_next": true,
    "has_previous": false,
    "next_page": 2,
    "previous_page": null
  },
  "count": 100,
  "total_count": 141,
  "started_at": "2024-01-15T10:30:00Z",
  "completed_at": "2024-01-15T10:45:00Z",
  "error_message": null
}
```

#### Status Codes
- **200**: Results retrieved successfully
- **404**: Extraction not found

---

### 6. Download Extraction Results

**GET** `/scan/download/{scan_id}/{format}`

Downloads extraction results in the specified format.

#### Path Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `scan_id` | string | Yes | Unique scan identifier. |
| `format` | string | Yes | Download format (`json`, `csv`, `excel`). |

#### Supported Formats
- **json**: JSON format
- **csv**: Comma-separated values
- **excel**: Microsoft Excel (.xlsx)

#### Response
- File download with appropriate content-type headers.

#### Status Codes
- **200**: File download initiated
- **404**: Extraction not found

---

## 🏥 Health & Stats Endpoints

### 1. Health Check

**GET** `/health`

Returns the overall health status of the service.

#### Response (Healthy)
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:00Z",
  "service": "practifi-entities-service",
  "version": "1.0.0",
  "checks": {
    "database": "healthy",
    "cache": "healthy",
    "external_api": "healthy"
  }
}
```

#### Status Codes
- **200**: Service is healthy
- **503**: Service is unhealthy

---

### 2. Service Statistics

**GET** `/stats`

Returns service statistics and performance metrics.

#### Response
```json
{
  "total_requests": 15000,
  "active_connections": 23,
  "success_rate": 99.5,
  "average_response_time": 125.5,
  "errors_last_hour": 5,
  "uptime": "7d 3h 24m 15s",
  "memory_usage": "512MB",
  "cpu_usage": "15%",
  "last_restart": "2024-01-08T10:30:00Z"
}
```

#### Status Codes
- **200**: Statistics retrieved successfully

---

## ⚠️ Error Handling

The service uses standard HTTP status codes. `2xx` codes indicate success, `4xx` codes indicate a client-side error, and `5xx` codes indicate a server-side error.

### Error Response Formats

#### Validation Errors (400)
```json
{
  "status": "error",
  "error_code": "VALIDATION_ERROR",
  "message": "Input validation failed",
  "errors": { "[field_name]": "[error_message]" },
  "timestamp": "2024-01-15T10:30:00Z"
}
```
#### Authentication Errors (401)
```json
{
  "status": "error",
  "error_code": "UNAUTHORIZED",
  "message": "Authentication required",
  "timestamp": "2024-01-15T10:30:00Z"
}
```
#### Rate Limit Errors (429)
```json
{
  "status": "error",
  "error_code": "RATE_LIMIT_EXCEEDED",
  "message": "Too many requests",
  "retry_after": 60,
  "timestamp": "2024-01-15T10:30:00Z"
}
```

### Common Error Codes
| Code | Description |
|------|-------------|
| `VALIDATION_ERROR` | Input validation failed |
| `UNAUTHORIZED` | Authentication required |
| `FORBIDDEN` | Insufficient permissions |
| `NOT_FOUND` | Resource not found |
| `CONFLICT` | Resource already exists |
| `RATE_LIMIT_EXCEEDED`| Too many requests |
| `INTERNAL_ERROR` | Server error |

---

## 📚 Examples

### Complete Extraction Workflow

#### 1. Start Extraction
```bash
curl -X POST "http://localhost:4315/scan/start"   -H "Content-Type: application/json"   -d '{
    "config": {
      "scanId": "weekly-entity-sync-001",
      "type": ["Entity"],
      "auth": { "...": "..." },
      "dateRange": { "startDate": "2024-01-01", "endDate": "2024-01-31" },
      "user_upns": [ "user1@company.com" ]
    }
  }'
```

#### 2. Monitor Progress
```bash
curl "http://localhost:4315/scan/status/weekly-entity-sync-001"
```

#### 3. Get Results
```bash
curl "http://localhost:4315/scan/result/weekly-entity-sync-001?page=1&page_size=50"
```

#### 4. Download Results
```bash
curl "http://localhost:4315/scan/download/weekly-entity-sync-001/json" -o "results.json"
```

#### 5. Cancel Extraction (if needed)
```bash
curl -X POST "http://localhost:4315/scan/cancel/weekly-entity-sync-001"
```

#### 6. Remove Extraction (cleanup)
```bash
curl -X DELETE "http://localhost:4315/scan/remove/weekly-entity-sync-001"
```

### PowerShell Examples
```powershell
# Start Extraction
$body = @{ config = @{ scanId = "ps-sync-001"; type = @("Entity"); #...
} } | ConvertTo-Json -Depth 10
Invoke-RestMethod -Uri "http://localhost:4315/scan/start" -Method Post -Body $body -ContentType "application/json"

# Download Results
Invoke-WebRequest -Uri "http://localhost:4315/scan/download/ps-sync-001/excel" -OutFile "results.xlsx"
```

### Python Examples
```python
# Start Extraction
import requests
payload = { "config": { "scanId": "py-sync-001", "type": ["Entity"], #...
} }
response = requests.post("http://localhost:4315/scan/start", json=payload)
print(response.json())

# Get Paginated Results
response = requests.get("http://localhost:4315/scan/result/py-sync-001", params={"page": 1})
print(response.json())
```

---

## 📈 Rate Limiting
This service is subject to the API request limits of the underlying Salesforce organization that powers Practifi[22]. All API calls made by this service count against the shared daily and concurrent API limits. Exceeding these limits will result in `429 RATE_LIMIT_EXCEEDED` errors.

## 🔄 Changelog
- **v1.0.0**: Initial release of the `practifi-entities-service`. Provides standardized endpoints for managing the lifecycle of data extraction jobs for Practifi objects.
