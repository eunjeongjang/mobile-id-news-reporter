## ADDED Requirements

### Requirement: Keyword-based news retrieval
The system SHALL fetch news articles from Naver Search Open API using a configurable keyword (default: "모바일신분증") and return a list of structured article objects containing title, description, URL, and published date.

#### Scenario: Successful fetch with results
- **WHEN** the fetcher is called with a valid keyword and API credentials are set
- **THEN** it returns a non-empty list of article dicts with keys: `title`, `description`, `link`, `pub_date`

#### Scenario: API returns no results
- **WHEN** the fetcher is called with a keyword that yields no articles
- **THEN** it returns an empty list without raising an error

#### Scenario: API credentials missing
- **WHEN** `NAVER_CLIENT_ID` or `NAVER_CLIENT_SECRET` environment variables are not set
- **THEN** the system raises a `EnvironmentError` with a message listing the missing variables

### Requirement: Configurable result count
The system SHALL support a configurable maximum number of articles to retrieve per request (default: 20, max: 100 per Naver API limit).

#### Scenario: Default result count
- **WHEN** no count parameter is specified
- **THEN** up to 20 articles are returned

#### Scenario: Custom result count
- **WHEN** count is set to a value between 1 and 100
- **THEN** at most that many articles are returned

### Requirement: HTTP error handling
The system SHALL handle HTTP errors from the Naver API gracefully and raise a descriptive exception.

#### Scenario: Non-200 HTTP response
- **WHEN** the Naver API returns a non-200 status code
- **THEN** the system raises an exception with the status code and response body included in the message
