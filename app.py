ALLOWED_PRIORITIES = {"low", "medium", "high", "critical"}
ALLOWED_STATUSES = {"open", "in_progress", "closed"}
PRIORITY_ORDER = {"critical": 1, "high": 2, "medium": 3, "low": 4}


class Issue:
    def __init__(self, issue_id, title, priority, status="open"):
        # تنظيف النصوص من المسافات والاحرف الكبيرة
        self.issue_id = str(issue_id).strip()
        self.title = str(title).strip()
        self.priority = str(priority).strip().lower()
        self.status = str(status).strip().lower()

    def info(self):
        return {
            "id": self.issue_id,
            "title": self.title,
            "priority": self.priority,
            "status": self.status,
        }


def validate_records(records):
    # لو القائمة فاضية بنرجع فاضي مع رسالة
    if not records:
        return [], ["Empty list: no records found."]

    valid_list = []
    errors = []
    seen_ids = []

    row_number = 0
    for rec in records:
        row_number = row_number + 1

        issue_id = str(rec.get("id", "")).strip()
        title = str(rec.get("title", "")).strip()
        priority = str(rec.get("priority", "")).strip().lower()
        status = str(rec.get("status", "open")).strip().lower()

        # فحص البيانات خطوة خطوة
        if issue_id == "":
            errors.append("Row " + str(row_number) + ": Missing ID.")
            continue

        if issue_id in seen_ids:
            errors.append("Row " + str(row_number) + ": Duplicate ID: " + issue_id)
            continue

        if title == "":
            errors.append("Row " + str(row_number) + ": Missing title for " + issue_id)
            continue

        if priority not in ALLOWED_PRIORITIES:
            errors.append("Row " + str(row_number) + ": Invalid priority '" + priority + "' for " + issue_id)
            continue

        if status not in ALLOWED_STATUSES:
            errors.append("Row " + str(row_number) + ": Invalid status '" + status + "' for " + issue_id)
            continue

        seen_ids.append(issue_id)
        new_issue = Issue(issue_id, title, priority, status)
        valid_list.append(new_issue)

    return valid_list, errors


def search_issues(issues, keyword):
    word = keyword.strip().lower()
    if word == "":
        return issues

    results = []
    for item in issues:
        # ندور بالـ id أو بالعنوان
        if word in item.issue_id.lower() or word in item.title.lower():
            results.append(item)
    return results


def sort_issues(issues, by="priority"):
    if by == "id":
        return sorted(issues, key=lambda x: x.issue_id.lower())
    return sorted(issues, key=lambda x: PRIORITY_ORDER.get(x.priority, 99))


def build_summary(issues):
    by_status = {"open": 0, "in_progress": 0, "closed": 0}
    by_priority = {"low": 0, "medium": 0, "high": 0, "critical": 0}

    for item in issues:
        if item.status in by_status:
            by_status[item.status] = by_status[item.status] + 1
        if item.priority in by_priority:
            by_priority[item.priority] = by_priority[item.priority] + 1

    summary = {
        "total_valid": len(issues),
        "by_status": by_status,
        "by_priority": by_priority,
    }
    return summary


def print_output(summary, errors, search_res, sorted_res):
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