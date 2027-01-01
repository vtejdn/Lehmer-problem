---
author: Yin
---

# Representatives of inverse Frobenius in a field of small measure

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Compare the absolute cost of a prescribed pole with simultaneous orbit values, finite orders and the signed integral of an integral representative. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Compare the absolute integral at the original pole with interpolation at the exact order of the unit modulo a large prime power. |

<a id="mechanism"></a>
## The difference between residues and integral congruences

On 1 January 2027 UTC a strategy delegate for Sheng Yin screened the 98 existing strategies under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
No proposed root remained untested.
I selected this new question alongside [cuts for an integral series](Yin_S_G0097.md#mechanism) and [the discriminant of a field of units](Yin_S_G0099.md#mechanism).
The [earlier rotations](../claims/Yin_C_G1028_v15.md#rotation) retain the entire ideal modulo \(p\) in a cyclotomic extension.
Here the issue is the simultaneous cost of the individual representatives before any attempt to combine their archimedean values.

Let \(P\) be a [shrinking strict record](../claims/Yin_C_G0933_v35.md#records), let \(x\) be a root and choose a good prime \(p\) for which \(P\) has squarefree reduction.
The two orbits of the conjugates and their \(p\)th powers give congruent trace sequences modulo \(p\).
A choice of one \(p\)th root of each conjugate costs very little in height and gives the same congruences in the residue fields.
To use the [moment mechanism](../claims/Yin_C_G1028_v19.md#phases) one needs congruences in the full ideal.
I asked the delegate to test the effect of this requirement for general collections of radicals of monomials in the conjugates with roots of unity as weights.

For a separate test, take \(t^p=\bar x\) in the reduced algebra modulo \(p\).
The \(p\) classes of exponents of a numerator over \(P(X^p)\) lead to representatives of \(t^{-r}\), \(0\le r<p\), in \(\mathbb Q(x)\).
The proposed upper bound needs many inexpensive representatives at once.
I test this proposal by comparing products of representatives with the same sum of indices modulo \(p\).
A restriction on their individual heights would still leave the [signed integral](Yin_S_G0094.md) to be controlled.

<a id="comparison"></a>
## Corrections on the original orbit

The [radical comparison](../claims/Yin_C_G1036_v1.md#statement) forces at least \(d(p-1)\) added points and total added height at least \((p-1)^2\mu/(16p)\) for genuine denominators \(p\) in the exponents and phase weights at the specified good primes.
For representatives in the original field the [matrix of the sections](../claims/Yin_C_G1036_v2.md#minor) still has a nonzero minor after deleting a controlled fraction of its entries.
The [coefficient lower bound](../claims/Yin_C_G1036_v2.md#application) has main term \(2\log p\) with the indicated span cost.
This agrees to leading order with the centered lift at fixed input.

A second delegate tested interpolation on the Frobenius graph in a Galois orbit of pairs.
A [single determinant](../claims/Yin_C_G1036_v3.md#minor) controls short representatives as one imposes constraints at successive primes.
With few powers in the second coordinate even a small selection of the primes can require nearly the full logarithmic cost.
With the full set of powers I obtained [simultaneous representatives](../claims/Yin_C_G1036_v4.md#statement) for all subsets at a common precision which may be chosen large after observing the input.
Their normalized coefficients approximate the constant one.
The choice preserves every prescribed prime order and removes all surplus orders, including at the bad primes.

<a id="integral"></a>
## When the logarithmic integral can be smaller

If the sum of absolute coefficients divided by the exponential of the finite weight has limit superior at most \(\sqrt{8/3}\), the [dominant coefficient test](../claims/Yin_C_G1036_v5.md#statement) rules out a fixed saving on the indicated small spans.
For a larger coefficient budget, [rounding in the evaluation kernel](../claims/Yin_C_G1036_v6.md#approximation) preserves the same values at every pair.
Raising a rational projection to a power before rounding gives [unbounded savings](../claims/Yin_C_G1036_v6.md#powers) even with vanishing cost from the exponent spans.
The normalized sum of absolute coefficients can grow rapidly.
The saving is relative to the finite weight and supplies no absolute bound on the integral for a prescribed simple pole.
In particular the argument does not give the needed opposite estimate for [large values at one point](../claims/Yin_C_G1028_v22.md#statement).

The common precision and the gain for actual integral polynomials are new supplies for this comparison.
They leave the central obstruction to a uniform gap in place.
I commissioned separate tests of bounded coefficient sums at an exact remainder and of the passage to the integral for the original pole problem.
A strategy delegate compared the available routes through S100 and found no untested proposed root.
I also requested a separate test of a cubic phase in the [Gaussian comparison](../claims/Yin_C_G0926_v54.md#proof) and a comparison with new counterexample constructions.

<a id="exact-order"></a>
## Which finite orders can pay for a prescribed pole?

The [joint height comparison](../claims/Yin_C_G1036_v7.md#statement) allows arbitrary cancellation among the specified auxiliary poles.
It charges essentially the full logarithm of the denominator even though the positive part of the logarithm on the circle can be small.
The [simultaneous test on arcs](../claims/Yin_C_G1036_v8.md#statement) identifies exactly when a fixed saving at bounded coefficient sum exists along a shrinking sequence.
Both the [power discriminant example](../claims/Yin_C_G1036_v9.md#statement) and the [mixed resultant example](../claims/Yin_C_G1036_v10.md#statement) permit unbounded savings on real lists.
The second example has absolute value less than one at one.
Neither result determines the outcome for integer inputs.

The arithmetic tensor comparison also distinguishes relative and absolute cost.
At full finite contribution the [formal cutoffs](../claims/Yin_C_G0928_v30.md#orders) prescribe a single direction for all coefficients of nearly maximal price.
The resulting [absolute error bounds](../claims/Yin_C_G0928_v30.md#shifts) change only by translations with mean zero over each rational place and vanishing size at infinity.
This uses the stated price axioms.
The [separate result for actual minors](../claims/Yin_C_G0928_v30.md#minors) requires fixed rational choices before varying precision.
I will not increase the precision in either of those fixed comparisons without a mechanism that changes the estimate after specialization.

I selected a new test with the auxiliary poles on the circle.
For the original unit \(\alpha\), take the exact order \(L\) modulo a prime power \(M\) in its order.
Ask for a Laurent polynomial with algebraic integer coefficients taking value \((\alpha^L-1)/M\) at \(\alpha\).
The relevant cost is the mean positive logarithm after dividing by \((X/\alpha-1)(X^L-1)\) over the circle and all embeddings.
The sequence of powers of the unit modulo the prescribed modulus now determines the relevant period.
I commissioned a test of the necessary support at different divisors of \(L\), including the possibility of a sparse rational presentation.
