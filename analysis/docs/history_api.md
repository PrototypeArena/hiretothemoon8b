# Analysis History API Documentation

This document provides detailed information about the Analysis History API endpoint.

## Overview

The Analysis History API allows users to retrieve, filter, sort, and paginate their past analyses. It provides comprehensive information about each analysis, including its status, scores, timing, and summaries.

## Endpoint

```
GET /api/v1/analysis/history/
```

## Authentication

Authentication is required for this endpoint. The user must be logged in and provide a valid authentication token.

## Query Parameters

The endpoint supports the following query parameters for filtering, sorting, and pagination:

### Filtering Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `analysis_level` | string | Filter by analysis level ('essential' or 'deep') |
| `perspective` | string | Filter by perspective ('candidate', 'employer', or 'both') |
| `status` | string | Filter by status ('pending', 'processing', 'completed', 'failed', 'cancelled') |
| `date_from` | date | Filter by creation date greater than or equal to (format: YYYY-MM-DD) |
| `date_to` | date | Filter by creation date less than or equal to (format: YYYY-MM-DD) |
| `completed_from` | date | Filter by completion date greater than or equal to (format: YYYY-MM-DD) |
| `completed_to` | date | Filter by completion date less than or equal to (format: YYYY-MM-DD) |
| `min_score` | float | Filter by minimum overall score (0-100) |
| `max_score` | float | Filter by maximum overall score (0-100) |
| `component` | string | Filter by analysis component type (e.g., 'profile', 'skills', 'experience', etc.) |
| `search` | string | Text search in job description |

### Sorting Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `sort` | string | Field to sort by (default: '-created_at') |

Available sort fields:
- `created_at`: Sort by creation date
- `completed_at`: Sort by completion date
- `status`: Sort by status
- `analysis_level`: Sort by analysis level
- `overall_score`: Sort by overall score

Prefix with `-` for descending order (e.g., `-created_at` for newest first).

### Pagination Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `limit` | integer | Number of results per page (default: 10, max: 100) |
| `offset` | integer | Offset for pagination (default: 0) |

## Response Format

```json
{
  "count": 42,            // Total number of matching analyses
  "next": "http://example.com/api/v1/analysis/history/?limit=10&offset=10",  // URL for next page
  "previous": null,       // URL for previous page
  "results": [            // Array of analysis requests
    {
      "id": "uuid-string",
      "analysis_level": "deep",
      "perspective": "candidate",
      "status": "completed",
      "created_at": "2025-05-15T14:30:00Z",
      "started_at": "2025-05-15T14:30:05Z",
      "completed_at": "2025-05-15T14:35:00Z",
      "overall_score": 85.5,
      "duration": 295,    // Duration in seconds
      "completed_components": 9,
      "total_components": 9,
      "progress_percentage": 100,
      "summary": "This analysis shows a strong match between the candidate and the job description...",
      "job_description_preview": "Software Engineer position requiring 5+ years of experience...",
      "resume_preview": "Software Engineer with 7 years of experience in full-stack development...",
      "top_components": [
        {
          "component": "skills",
          "name": "Skills Analysis",
          "score": 92.5
        },
        {
          "component": "experience",
          "name": "Experience Analysis",
          "score": 89.0
        },
        {
          "component": "profile",
          "name": "Profile Analysis",
          "score": 87.5
        }
      ],
      "credit_cost": 5
    },
    // More analysis results...
  ]
}
```

## Response Fields

Each analysis result in the `results` array contains the following fields:

| Field | Type | Description |
|-------|------|-------------|
| `id` | string | UUID of the analysis request |
| `analysis_level` | string | Level of analysis ('essential' or 'deep') |
| `perspective` | string | Perspective used for analysis ('candidate', 'employer', or 'both') |
| `status` | string | Status of the analysis ('pending', 'processing', 'completed', 'failed', 'cancelled') |
| `created_at` | datetime | When the analysis was created |
| `started_at` | datetime | When the analysis processing started |
| `completed_at` | datetime | When the analysis was completed |
| `overall_score` | float | Overall match score (0-100) |
| `duration` | integer | Duration of the analysis in seconds |
| `completed_components` | integer | Number of completed analysis components |
| `total_components` | integer | Total number of analysis components |
| `progress_percentage` | integer | Percentage of completed components (0-100) |
| `summary` | string | Summary of the analysis results |
| `job_description_preview` | string | Preview of the job description (first 100 characters) |
| `resume_preview` | string | Preview of the resume (first 100 characters) |
| `top_components` | array | Top 3 scoring components (only for deep analyses) |
| `credit_cost` | integer | Number of credits used for the analysis |

## Error Responses

| Status Code | Description |
|-------------|-------------|
| 401 | Unauthorized - Authentication token is missing or invalid |
| 403 | Forbidden - User doesn't have permission to access the resource |
| 500 | Internal Server Error - An unexpected error occurred |

## Examples

### Basic Request (Latest Analyses)

```http
GET /api/v1/analysis/history/
```

### Filtering by Analysis Level and Status

```http
GET /api/v1/analysis/history/?analysis_level=deep&status=completed
```

### Filtering by Date Range

```http
GET /api/v1/analysis/history/?date_from=2025-01-01&date_to=2025-05-31
```

### Sorting by Score (Highest First)

```http
GET /api/v1/analysis/history/?sort=-overall_score
```

### Pagination

```http
GET /api/v1/analysis/history/?limit=20&offset=40
```

## Limits and Restrictions

- The user can only access their own analyses.
- Candidate users can only see analyses with candidate perspective.
- Employer users can only see analyses with employer perspective.
- Premium users can see analyses with any perspective.
- Maximum 100 results per page.
- Rate limiting may apply to prevent abuse.

## Performance Considerations

- For optimal performance, use the filtering parameters to narrow down the results.
- Avoid requesting large page sizes (high `limit` values) when possible.
- Consider caching results client-side when appropriate.

## Further Information

For additional support or to report issues with this API, please contact support@hiretothemoon.com.