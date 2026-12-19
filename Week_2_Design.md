# Week 2 — Design Document

## Data Structures & Memory Model

### 1. Objective

The objective of this experiment is to understand how Python handles object references and copying, and to build a reliable customer snapshot that remains unchanged when the original customer record is edited.

### 2. Registry Design

The registry will contain three fictional customer records, identified by unique IDs.

Each customer record will contain:

- Customer ID
- Customer name
- A list of tags

A dictionary will be used to store customers because it allows efficient lookup by ID.

A separate list will maintain the required customer order.

### 3. Data Structure Decisions

| Data Structure | Purpose                                           |
| -------------- | ------------------------------------------------- |
| Dictionary     | Store and retrieve customer records by ID         |
| List           | Maintain customer order and store tags            |
| Set            | Track previously seen tags and prevent duplicates |
| Tuple          | Store a fixed pair of customer IDs                |

### 4. Snapshot Design

The `snapshot(record)` function will create an independent copy of a customer record using Python's `copy.deepcopy()`.

This is necessary because customer records contain nested mutable objects, such as lists of tags.

A shallow copy is not sufficient because nested lists may remain shared between the original record and its snapshot.

### 5. Validation Rules

- Missing customer IDs will be handled without changing the registry.
- Empty tag lists will be accepted.
- Blank tags will be rejected or ignored according to the validation policy.
- Duplicate tags will be removed while preserving their first-seen order.
- Invalid edits will be rejected without modifying the original record.

### 6. Planned Experiments

The experiment will compare:

1. Direct assignment.
2. Shallow copying.
3. Deep copying.

Each approach will be tested by modifying nested data and checking object identity and equality.

### 7. Expected Result

The final snapshot should remain independent of the original customer record.

Changes to nested values in the original record should not affect the snapshot.
