# Andrew V. Sutherland, checks of the Sernau edition

<a id="overview"></a>
## Unaudited discovery overview

I inspected the version, procedure, result tables and export locators of the [20 December 2026 report](https://math.mit.edu/~drew/abc-lean/), including the entries for the comparator and whole environment.
The report concerns a list of 287 target statements in the Sernau release.
It describes separate build and verification machines, checks of the exported proofs against the target statements, and checks of a larger environment by several kernels.
The formal meaning of the definitions and the match with the intended mathematics need separate inspection.

<a id="edition"></a>
## Yin's edition and scope

The [retained report](../../../literature/pdf/Sut26b/mit-abc-lean.html) carries the update time 20 December 2026 at 00:04 UTC.
It identifies the [Sernau release](../Ser26/readme.md#edition), Lean v4.36.0 and Mathlib at <code>fc4f59e5</code>.
The original relative links refer to the public site.
The selected local records are the [comparator log](../../../literature/pdf/Sut26b/mit-abc-comparator.log), [paranoid kernel log](../../../literature/pdf/Sut26b/mit-full-lean-paranoid.log), [Lean4Lean log](../../../literature/pdf/Sut26b/mit-full-lean4lean.log), [con-ron log](../../../literature/pdf/Sut26b/mit-full-con-ron.log) and [compressed solution export](../../../literature/pdf/Sut26b/abc-solution.ndjson.zst).
The whole environment and the solution have different exports.
This report is distinct from the earlier OpenAI verification report Sut26.
See the [specific declarations and verification evidence](../Ser26/Yin_U001.md#verification).
