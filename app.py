ALLOWED_PRIORITIES = {"low", "medium", "high", "critical"}
ALLOWED_STATUSES = {"open", "in_progress", "closed"}
PRIORITY_ORDER = {"critical": 1, "high": 2, "medium": 3, "low": 4}


class Issue:
    def __init__(self, issue_id: str, title: str, priority: str, status: str = "open"):
        self.issue_id = issue_id.strip()
        self.title = title.strip()
        self.priority = priority.strip().lower()
        self.status = status.strip().lower()

    def info(self) -> dict:
        return {
            "id": self.issue_id,
            "title": self.title,
            "priority": self.priority,
            "status": self.status,
        }


def validate_records(records: list) -> tuple[list[Issue], list[str]]:
    if not records:
        return [], ["Empty list: no records found."]

    valid_issues = []
    errors = []
    seen_ids = set()

    for i, rec in enumerate(records, start=1):
        try:
            issue_id = str(rec.get("id", "")).strip()
            title = str(rec.get("title", "")).strip()
            priority = str(rec.get("priority", "")).strip().lower()
            status = str(rec.get("status", "open")).strip().lower()

            if not issue_id:
                raise ValueError("Missing ID.")
            if issue_id in seen_ids:
                raise ValueError(f"Duplicate ID: {issue_id}")
            if not title:
                raise ValueError(f"Missing title for {issue_id}")
            if priority not in ALLOWED_PRIORITIES:
                raise ValueError(f"Invalid priority '{priority}' for {issue_id}")
            if status not in ALLOWED_STATUSES:
                raise ValueError(f"Invalid status '{status}' for {issue_id}")

            seen_ids.add(issue_id)
            valid_issues.append(Issue(issue_id, title, priority, status))
        except Exception as e:
            errors.append(f"Row {i}: {e}")

    return valid_issues, errors


def search_issues(issues: list[Issue], keyword: str) -> list[Issue]:
    term = keyword.strip().lower()
    if not term:
        return list(issues)
    return [
        item for item in issues
        if term in item.issue_id.lower() or term in item.title.lower()
    ]


def sort_issues(issues: list[Issue], by: str = "priority") -> list[Issue]:
    if by == "id":
        return sorted(issues, key=lambda item: item.issue_id.lower())
    return sorted(issues, key=lambda item: PRIORITY_ORDER.get(item.priority, 99))


def build_summary(issues: list[Issue]) -> dict:
    by_status = {st: 0 for st in ALLOWED_STATUSES}
    by_priority = {pr: 0 for pr in ALLOWED_PRIORITIES}

    for item in issues:
        by_status[item.status] += 1
        by_priority[item.priority] += 1

    return {
        "total_valid": len(issues),
        "by_status": by_status,
        "by_priority": by_priority,
    }


def print_output(summary: dict, errors: list[str], search_res: list[Issue], sorted_res: list[Issue]) -> None:
    print("=== Summary ===")
    print("Total valid:", summary["total_valid"])
    print("By status:", summary["by_status"])
    print("By priority:", summary["by_priority"])

    print("\n=== Search ('login') ===")
    for item in search_res:
        print(" -", item.info())

    print("\n=== Sorted by Priority ===")
    for item in sorted_res:
        print(" -", item.info())

    print("\n=== Validation Errors ===")
    for err in errors:
        print(" -", err)


if __name__ == "__main__":
    sample_data = [
        {"id": "1", "title": "Fix login bug", "priority": "high", "status": "open"},
        {"id": "2", "title": "Update README", "priority": "low", "status": "closed"},
        {"id": "5", "title": "Crash on login API", "priority": "critical", "status": "in_progress"},
        {"id": "1", "title": "Duplicate ID", "priority": "low", "status": "open"},
        {"id": "3", "title": "", "priority": "medium", "status": "open"},
        {"id": "4", "title": "Bad priority", "priority": "urgent", "status": "open"},
    ]

    valid, errs = validate_records(sample_data)
    summary = build_summary(valid)
    found = search_issues(valid, "login")
    ordered = sort_issues(valid, by="priority")
    print_output(summary, errs, found, ordered)
    empty_valid, empty_errs = validate_records([])
print("\n=== Empty List Test ===")
print("Valid count:", len(empty_valid), "| Errors:", empty_errs)