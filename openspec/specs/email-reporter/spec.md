## ADDED Requirements

### Requirement: HTML email delivery
The system SHALL send a multipart HTML+plain-text email to one or more configured recipients via SMTP, using credentials and server settings from environment variables.

#### Scenario: Successful email delivery
- **WHEN** all required env vars are set and SMTP server is reachable
- **THEN** the email is sent without error and the function returns without raising

#### Scenario: Multiple recipients
- **WHEN** `EMAIL_TO` contains a comma-separated list of addresses
- **THEN** all listed recipients receive the email

#### Scenario: SMTP connection failure
- **WHEN** the SMTP server is unreachable or credentials are invalid
- **THEN** the system raises an exception with a descriptive error message and does not silently fail

### Requirement: Required environment variable validation
The system SHALL validate that all required email environment variables are present at startup and raise `EnvironmentError` listing any missing variables before attempting to connect.

Required variables: `EMAIL_FROM`, `EMAIL_PASSWORD`, `EMAIL_TO`, `SMTP_HOST` (default: `smtp.gmail.com`), `SMTP_PORT` (default: `587`).

#### Scenario: Missing EMAIL_FROM
- **WHEN** `EMAIL_FROM` is not set
- **THEN** `EnvironmentError` is raised before any SMTP connection is attempted, naming the missing variable

#### Scenario: All required variables present
- **WHEN** all required variables are set
- **THEN** no error is raised during initialization

### Requirement: Email subject with report date
The system SHALL set the email subject to include the report date in the format: "[모바일신분증 뉴스] YYYY년 M월 D일".

#### Scenario: Subject line format
- **WHEN** the emailer sends a report on 2026-05-18
- **THEN** the email subject is "[모바일신분증 뉴스] 2026년 5월 18일"
