# DevInsight Week 1 — Issue-Processing Utility

A lightweight Python utility for validating, searching, sorting, and summarizing software issue records.

## Features
- **Data Modeling (`Issue`)**: Represents an issue with `id`, `title`, `priority`, and `status`, normalizing whitespace and casing.
- **Validation & Deduplication (`validate_records`)**: Validates non-empty IDs and titles, enforces allowed `priority` (`low`, `medium`, `high`, `critical`) and `status` (`open`, `in_progress`, `closed`), and uses a `set` to detect duplicate IDs while collecting clear error messages.
- **Search (`search_issues`)**: Case-insensitive keyword search across issue IDs and titles.
- **Sorting (`sort_issues`)**: Orders issues by priority rank (`critical` to `low`) or by ID.
- **Summary & Separation of Concerns**: Computes counts by status and priority (`build_summary`), keeping data processing separate from console output (`print_output`).

## How to Run
python app.py

## Complexity Analysis (Big-O)
Let n be the number of issue records:
- **Validation & Deduplication (`validate_records`)**: O(n) time and O(n) space, since each record is checked once and unique IDs are stored in a set with O(1) average lookup/insertion.
- **Search (`search_issues`)**: O(n) time and O(k) space (where k is the number of matching items) for a linear scan over valid issues.
- **Sorting (`sort_issues`)**: O(n log n) time using Python's Timsort and O(n) space for the sorted list.
- **Summary (`build_summary`)**: O(n) time and O(1) auxiliary space (fixed number of statuses and priorities).