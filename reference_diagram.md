# Reference Diagram — Python Copying

## 1. Direct Assignment

```mermaid
flowchart TB
    A[customer variable] --> B[Dictionary A]
    C[snapshot variable] --> B
```

Both variables reference the exact same dictionary object.

Changing the dictionary through either variable
will affect the same object.

## 2. Shallow Copy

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

## 3. Deep Copy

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
