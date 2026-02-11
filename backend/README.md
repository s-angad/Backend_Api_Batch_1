# Profile Enricher API

A Flask-based REST API that enriches student profile data by scraping information from GitHub, LeetCode, Codeforces, and LinkedIn using official APIs.

## Features

- **GitHub**: Public repos count + commits in last 12 months (via GitHub REST API)
- **LeetCode**: Global contest ranking (via GraphQL API)
- **Codeforces**: Current rating (via official API)
- **LinkedIn**: Profile photo URL (web scraping)
- Rate limiting with token bucket algorithm
- Automatic retry logic with exponential backoff
- Detailed logs with success/error tracking

## Installation

### Backend Setup

```bash
cd placement-profile-enricher
pip install -r requirements.txt
python app/main.py
```

Backend runs on `http://localhost:5001`

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on `http://localhost:5173`

## API Endpoints

### 1. Health Check

```bash
GET /health
```

**Response:**
```json
{"status": "ok"}
```

### 2. Enrich Profiles

```bash
POST /enrich
Content-Type: multipart/form-data
```

**Request:**
- Upload Excel file with columns: `Roll No`, `LeetCodeURL`, `CodeforcesURL`, `LinkedInURL`, `GitHubURL`

**Response:**
- ZIP file containing:
  - `enriched.xlsx` - Original data + enriched columns
  - `summary.json` - Processing summary with success/error rates

**Example:**
```bash
curl -X POST http://localhost:5001/enrich \
  -F "excel=@input.xlsx" \
  -o enriched_result.zip
```

## Excel Format

### Input Columns (case-insensitive)
| Column | Required | Example |
|--------|----------|---------|
| Roll No | Optional | CS21B001 |
| LeetCodeURL | Optional | https://leetcode.com/username |
| CodeforcesURL | Optional | https://codeforces.com/profile/username |
| LinkedInURL | Optional | https://linkedin.com/in/username |
| GitHubURL | Optional | https://github.com/username |

### Output Columns (added to original data)
| Column | Description |
|--------|-------------|
| LC_Global_Contest_Rank | LeetCode global ranking |
| CF_Rating | Codeforces rating |
| Photos_Path | LinkedIn profile photo URL |
| GH_Commits_12mo | GitHub commits in last 12 months |
| GH_Public_Repos | GitHub public repositories count |

## Rate Limits

| Platform | Delay | API Limit |
|----------|-------|-----------|
| GitHub | 1000ms | 60 req/hour (5000 with token) |
| LeetCode | 900ms | No official limit |
| Codeforces | 600ms | No official limit |
| LinkedIn | 5000ms | Often blocked (CAPTCHA) |

## Optional: GitHub Token

For higher rate limits (5000 req/hour), set environment variable:

```bash
export GITHUB_TOKEN=your_github_personal_access_token
```

## Error Handling

The API handles various error scenarios:
- `PROFILE_NOT_FOUND` - Invalid username or profile doesn't exist
- `BLOCKED` - LinkedIn blocking (CAPTCHA/rate limit)
- `REQUEST_TIMEOUT` - Request took too long
- `DATA_NOT_FOUND` - Unable to extract required data

Failed requests return `N/A` in the enriched Excel file.

## Summary JSON Format

```json
{
  "total_rows": 10,
  "total_duration_ms": 45000,
  "platforms": {
    "github": {
      "success_rate": 1.0,
      "error_count": 0,
      "sample_errors": []
    },
    "leetcode": {
      "success_rate": 0.8,
      "error_count": 2,
      "sample_errors": ["PROFILE_NOT_FOUND"]
    }
  }
}
```

## Tech Stack

- **Backend**: Python, Flask, BeautifulSoup, Pandas, OpenPyXL
- **Frontend**: React, Vite
- **APIs**: GitHub REST API, LeetCode GraphQL, Codeforces API

### Preview

Visit this link to preview the project:  
👉 [https://ppe-frontend-neon.vercel.app/](https://ppe-frontend-neon.vercel.app/)

### Preview

Visit this link to use the API, send POST request along with file as mentioned above:  
👉 [https://placement-profile-enricher-api.vercel.app/enrich](https://placement-profile-enricher-api.vercel.app/enrich)


## License

MIT
