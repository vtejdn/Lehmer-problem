---
author: Yin
---

# Which Witt declarations occur in the checked solution export?

<a id="statement"></a>
## Question and scope

The [two-step specialization](../../../audits/literature/ND26/readme.md#edition) requires two intermediate theorems from the [Sernau edition](../../../audits/literature/Ser26/readme.md#edition).
I checked whether their names and proofs occur in the solution export used in [Sutherland's comparison](../../../audits/literature/Sut26b/readme.md#edition), whether the configured roots reach them and which declared axioms are reachable from each.
This is an exact traversal of references in the published data.
It does not evaluate Lean terms or run a kernel.

<a id="inputs"></a>
## Comparator configuration and solution export

* The [comparator configuration](../../../literature/pdf/Ser26/comparator.json) at commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` supplies all 287 distinct target names and the permitted axioms.
  Its SHA-256 is `b51028490c60e92238301b43f4ac57f46147183576b3e1a5f6b7371fa2b65417`.
* The [compressed solution](../../../literature/pdf/Sut26b/abc-solution.ndjson.zst) is the [MIT solution export](https://math.mit.edu/~drew/abc-lean/exports/abc-solution.ndjson.zst) of 504,955,923 bytes.
  Its SHA-256 is `68aeffbba2e54153c1ec980676dec6111e507f605adfb2fcc8906409796b8642`.
  The uncompressed file is the one identified by the report in the row for `abc-solution.ndjson`.
  The larger whole-environment export has a separate role and was not needed here.

<a id="method"></a>
## Reproduction

Run from the repository root with Python 3.14 and its standard library.

```powershell
py -3.14 -X utf8 -B mathematics/computations/programs/Yin_J_G0218/trace_export.py
```

The [program](trace_export.py) reads only the two named local source inputs and checks both digests before tracing.
It checks the decompressed byte count and hash during parsing.
The graph holds three integer reference slots per expression, name parts and declaration records in memory.
No uncompressed export file is needed.
The program prints the report and replaces `trace.json` in the corresponding ignored computation output group after the traversal.
It accepts the observed export format 3.1.0 and Lean release 4.36.0.

A declaration leads to its type, body when present, and the constants in the corresponding expression trees.
The parser includes structure names in projections and groups types, constructors, recursors and all rule bodies of a mutual inductive block.
This gives a conservative reference relation on that block.
Binder names, universe parameters, bound variables and literal payloads give no explicit constant references.
The program traverses the graph from the comparator targets, keeping one predecessor for each newly reached name, then traverses separately from each of the three designated theorem names if present.
It records the axiom names, quotient primitives and any reached records explicitly marked unsafe or with non-safe declaration status.
Paths refer to this graph and do not count mathematically necessary premises.
Counts by name include the individual members of inductive blocks and quotient primitives.

<a id="results"></a>
## Findings on 27 December 2026 UTC

The solution had 3,905,842,393 uncompressed bytes with SHA-256 `fb00ea29eb203478d20426f1186a111804c7858e67c73b8dc361f705be690d91`, matching the MIT report.
The 71,450,488 records included 69,573,010 expressions.
I counted 241,011 named declarations with the grouping above, of which 238,567 were reachable from the configured targets.
All nine queried names were reached.
The following theorem rows give the export's integer IDs and the sizes of the respective closures.

| Name in WittVanishing | Name ID | Type | Proof | Closure |
| --- | ---: | ---: | ---: | ---: |
| Atlas.exists_vanishingChain | 714334 | 20033885 | 20040405 | 107491 |
| inVanishingRange_of_pow_mul_le | 731302 | 20826861 | 20827891 | 58036 |
| inVanishingRange_top | 731336 | 20826344 | 20826821 | 57978 |

The first two were reached from `Statements.abc_numberField_all_degrees_two.proof` and `Statements.abc_numberField_relative.proof` respectively.
The third was reached from `Statements.roth.proof`.
In the combined traversal and in each of the three individual traversals the axiom list was exactly `Classical.choice`, `Quot.sound` and `propext`.
All four quotient primitives were present and no reached declaration carried an unsafe or non-safe flag.
The whole solution contained just three axiom records.
In particular the placeholder axiom `sorryAx` was absent.
These are checks of declarations and references in this particular export.
The mathematical interpretation, correspondence with the source and status of external proof checking require separate evidence.
