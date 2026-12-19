# Reference Diagram — Python Copying

## 1. Shallow Copy

```mermaid
flowchart TB
    A[customer variable] --> B[Dictionary A]
    C[snapshot variable] --> D[Dictionary B]
    B --> E[Shared Tags List]
    D --> E
```

Both dictionaries are different objects, but they
reference the same nested tags list.

If the original tags list changes, the snapshot
will also reflect that change.

## 2. Deep Copy

```mermaid
flowchart TB
    A[customer variable] --> B[Dictionary A]
    C[snapshot variable] --> D[Dictionary B]
    B --> E[Tags List A]
    D --> F[Tags List B]
```

The original dictionary and snapshot have
independent nested lists.

Changes to the original tags list do not affect
the snapshot.
