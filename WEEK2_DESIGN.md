# DevInsight AI Lite - Week 02

## 1. Users and Workflow

### Who uses the system
- **User / Reporter:** Adds a new issue with an id, title, priority, and status.
- **Reviewer:** Checks if the issue data is okay or has mistakes.
- **Maintainer:** Changes the issue status (`open`, `in_progress`, `closed`), searches for issues, and sorts them.

### How an issue moves (and what happens if something goes wrong)
1. A user enters an issue (`id`, `title`, `priority`, `status`).
2. The program checks the data (`validate_records`):
   - If the list is empty, or `id` is missing/repeated, or `title` is missing, or `priority`/`status` is not allowed: the program does not crash; it skips that item and writes an error message.
3. Good issues are saved as `Issue` objects and counted in the summary.
4. We can search for a word in `id` or `title`, and sort issues by priority (`critical`, `high`, `medium`, `low`) or by `id`.
5. Later, the status can be updated until the issue is `closed`.

---

## 2. Requirements (SRS)

### Functional Requirements
- **FR-1:** The program should create an `Issue` with cleaned text (`id`, `title`, `priority`, `status`) and default status `"open"`.
- **FR-2:** The program should check records and skip bad ones (empty `id`, duplicate `id`, empty `title`, wrong `priority` or `status`) while saving error messages.
- **FR-3:** When given an empty list, the program should return an empty list and an error message saying no records were found.
- **FR-4:** The program should search issues by a keyword in `id` or `title` without caring about capital/small letters or extra spaces.
- **FR-5:** The program should sort issues by priority order or by `id`.
- **FR-6:** The program should show a summary with total valid issues, count by status, and count by priority.

### Non-Functional Requirements
- **NFR-1:** For a small or medium list (up to 500 items), running the script should take less than 1 second on a normal laptop.
- **NFR-2:** One bad row in the input list should not stop the rest of the valid rows from working.
- **NFR-3:** Each task (validation, search, sorting, summary) should stay in its own simple function so it is easy to read.
- **NFR-4:** The code should work with Python 3 without needing paid tools or complicated setup.
---

## 3. User Stories & Acceptance Criteria

- **US-1 (Add & Clean Issue):** As a user, I want to add a new issue with an id, title, priority, and status so that my issues are stored cleanly.
  - *Acceptance criteria:* A valid issue is created with trimmed text, lowercase priority/status, and default status `"open"`, and appears in the valid issues list.

- **US-2 (Check Bad Data):** As a reviewer, I want the system to skip invalid or duplicate issue records so that bad input does not break the run.
  - *Acceptance criteria:* Missing id, duplicate id, missing title, invalid priority/status, or an empty list produces a clear error message in the errors list while keeping valid items working.

- **US-3 (Search Issues):** As a maintainer, I want to search issues by a word so that I can quickly find related items.
  - *Acceptance criteria:* Searching a keyword (even with extra spaces or different letter cases) returns matching issues from `id` or `title`, or all valid issues if the search word is empty.

- **US-4 (Sort Issues):** As a maintainer, I want to sort issues by priority or id so that I can see important issues first.
  - *Acceptance criteria:* Sorting by priority orders items from `critical` to `low`, and sorting by id orders them alphabetically by `issue_id`.

- **US-5 (View Summary):** As a maintainer, I want to see a summary of issues so that I know the total count and counts by status and priority.
  - *Acceptance criteria:* The summary output displays `total_valid`, counts per status (`open`, `in_progress`, `closed`), and counts per priority (`low`, `medium`, `high`, `critical`).

---

## 4. Prioritized Backlog

1. **High Priority — Core Validation & Issue Model (`US-1`, `US-2`):** Clean inputs, validate fields/duplicates/empty lists, and return clear error messages.
2. **High Priority — Search & Priority Sorting (`US-3`, `US-4`):** Filter issues by keyword and sort by priority order or id.
3. **Medium Priority — Summary Report (`US-5`):** Build counts for total valid issues, statuses, and priorities.
4. **Future Weeks — File Saving & Next Features:** Save/load issues from a file (like JSON/CSV), update issue status easily, and add simple AI/helper features planned for later weeks.

---

## 5. Requirements to Planned Features Mapping

| Req ID | What It Covers | Planned Feature / Next Weeks |
| --- | --- | --- |
| `FR-1`, `FR-2`, `FR-3` | Issue creation, input/duplicate/empty checks | Core Issue Intake & Validation (Week 1 + file input in later weeks) |
| `FR-4` | Keyword search on id and title | Search & Filter Issues |
| `FR-5` | Sorting by priority or id | Issue Queue & Priority Ordering |
| `FR-6` | Summary counts by status and priority | Dashboard / Summary Report |
| `NFR-1`, `NFR-2` | Speed on normal lists & safe handling of bad rows | Batch Processing Stability |
| `NFR-3`, `NFR-4` | Simple separate functions & free Python 3 setup | Clean Code Structure & Easy Local Run |
---

## 6. Diagrams

### 6.1 Use-Case & Issue Workflow
This diagram shows who uses the system and how an issue moves from submission to resolution, including invalid input cases.

```mermaid
flowchart TD
    Rep["Reporter (User)"] -->|Submit issue data| Sys["Issue Processing System"]
    Rev["Reviewer"] -->|Check valid / invalid records| Sys
    Maint["Maintainer"] -->|Search, sort, view summary, update status| Sys

    Sys --> Check{"Is data valid?"}
    Check -->|No: empty, duplicate, bad field| Err["Skip item & save error message"]
    Check -->|Yes| Save["Create Issue & add to valid list"]
    Save --> Actions["Search by keyword / Sort by priority or ID / Build summary"]
    Actions --> Status["Update status: open -> in_progress -> closed"]
    ### 6.2 Entity-Relationship Diagram (ERD)
Simple data view showing the main entities and how they connect.

```mermaid
erDiagram
    ISSUE {
        string issue_id PK
        string title
        string priority
        string status
    }
    VALIDATION_ERROR {
        int error_id PK
        string issue_id FK
        int row_number
        string reason
    }
    SUMMARY_REPORT {
        int report_id PK
        int total_valid
        string counts_by_status
        string counts_by_priority
    }

    ISSUE ||--o{ VALIDATION_ERROR : "may trigger check/error on"
    ISSUE }o--o{ SUMMARY_REPORT : "counted in"
    flowchart LR
    UI["Client / Browser / CLI Input"] -->|"Send issue & search/sort requests"| BE["Backend (Python Issue Logic)"]
    BE -->|"Read / write structured records"| DB["Database / Storage (Planned JSON/SQLite)"]
    BE -.->|"Optional text analysis / triage (Later weeks)"| AI["Model / AI Service"]
    AI -.->|"Return suggested label / summary"| BE
    BE -->|"Return results, errors, summary"| UI
    