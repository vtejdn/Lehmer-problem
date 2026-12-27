# Luke Sernau with Claude, abc, Riemann, Vojta and related theorems in Lean 4

<a id="overview"></a>
## Unaudited discovery overview

The [release description](../../../literature/pdf/Ser26/README.md) presents a rewriting of proofs by Alpöge and collaborators, with attribution of the Lean text and comments to Claude.
This overview uses the opening, the table of steps and selected declarations from the [18 December 2026 edition](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16).
The relevant part concerns height inequalities, charts with local multipliers, Witt vectors, weighted polynomial degree and decay of polynomial values at nonarchimedean seminorms.
The main declaration in step 8 uses a gluing construction and then projects a chain to the original coordinates.
Its output is a chain at an arbitrarily large prime, under the size, height and multiplier conditions on an atlas.
The [range lemma](../../../literature/pdf/Ser26/src--New--WittVanishing--Range.lean) treats the ring of integers and gives explicit sufficient powers of the size and field parameters.

<a id="edition"></a>
## Yin's edition and selected files

I used commit <code>6b1a33c1a32933e35fb9584b09ac00f74f4eea16</code> with the [toolchain](../../../literature/pdf/Ser26/lean-toolchain) and [manifest](../../../literature/pdf/Ser26/lake-manifest.json) of that commit.
The [main declaration](../../../literature/pdf/Ser26/src--New--WittVanishing--Main.lean) is <code>WittVanishing.Atlas.exists_vanishingChain</code>, lines 166–169 of <code>src/New/WittVanishing/Main.lean</code>.
The second one is <code>WittVanishing.inVanishingRange_of_pow_mul_le</code>, lines 324–327 of <code>src/New/WittVanishing/Range.lean</code>.
Here a double hyphen in a retained filename represents a directory separator in the selected original paths.
The [attribution](../../../literature/pdf/Ser26/ATTRIBUTION.md), [notice](../../../literature/pdf/Ser26/NOTICE) and [license](../../../literature/pdf/Ser26/LICENSE) accompany the files.
Only the selected text and its inspection inputs are retained.
The [external check](../Sut26b/readme.md#edition) has its own source and limitations.
The [two-step specialization](Yin_U001.md#ser26-u001) gives the checked mathematical interpretation and states the limits of the verification evidence.
[The independent review](../../reviews/Yin_R_G2334_v1.md#finding) checks the specialization and selected declarations in the matching export.
The kernel checks are externally reported.
