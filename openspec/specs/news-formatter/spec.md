## ADDED Requirements

### Requirement: Article list normalization
The system SHALL normalize raw article dicts from the fetcher by stripping HTML tags from title and description fields, and parsing the published date into a human-readable Korean format (예: "2026년 5월 18일").

#### Scenario: HTML tags stripped from title
- **WHEN** a raw article contains `<b>모바일신분증</b>` in the title
- **THEN** the normalized title contains "모바일신분증" without any HTML tags

#### Scenario: Date parsed correctly
- **WHEN** a raw article has `pub_date` in RFC 822 format (e.g., "Mon, 18 May 2026 09:00:00 +0900")
- **THEN** the normalized article exposes `pub_date_display` as "2026년 5월 18일"

### Requirement: HTML report generation
The system SHALL generate a styled HTML email body from a list of normalized articles, including a report title, generation timestamp, and one section per article with title (linked to URL), description, and date.

#### Scenario: Report contains all articles
- **WHEN** formatter receives a list of 5 normalized articles
- **THEN** the returned HTML string contains 5 article sections each with a hyperlink, description, and date

#### Scenario: Empty article list
- **WHEN** formatter receives an empty list
- **THEN** the returned HTML includes a "수집된 뉴스가 없습니다." notice instead of article sections

### Requirement: Plain-text fallback
The system SHALL also produce a plain-text version of the report for email clients that do not render HTML.

#### Scenario: Plain-text output
- **WHEN** the plain-text formatter is called with a list of articles
- **THEN** it returns a string with each article on its own line formatted as "[날짜] 제목 - URL"
