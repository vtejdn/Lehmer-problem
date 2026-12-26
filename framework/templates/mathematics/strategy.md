# Strategy

Apply the [content decision](../../rules/records.md#substantive-material-retention) and [Strategy rules](../../rules/strategies.md).
Replace example facts and links with actual values.

## Route Record Template

```markdown
---
author: Author
---
# Short route title

## Task associations
| Task | Scope |
| --- | --- |
| [Task contract](../tasks/Author_T_F0001_v1.md#contract) | State the authorized scope served. |

## Route
| Field | Value |
| --- | --- |
| disposition | proposed |
| priority | State the priority and allocation. |

## Feedback and lineage
| Relation | Source | Scope |
| --- | --- | --- |

## Breakthrough Target and Mechanism
State the advance sought and the mechanism that could achieve it.

## Central Obstruction and Key Open Points
Keep only the decisive barrier and unresolved premises whose resolution could move, bypass or test it, pruning settled or downstream-absorbed points and keeping useful routine follow-ups in C or L.

## Next Discriminating Step and Decision Conditions
Name a focused test that can move or test the central barrier, explain why its gain survives known downstream barriers and state how its outcomes change the route decision.

## Evidence Pointers
Link the exact L, C, J or R evidence that supports the current strategy.
```

### Substrategy parent row

Add this row to the `## Route` table only for a child route, using the actual parent and stable anchor.

```markdown
| parent | [Parent route](Author_S_F0001.md#route) |
```
