---
author: Yin
---

# Fixed points of compositions of integral polynomials

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Test the total measure of a reciprocal polynomial obtained from a complete fixed point equation and the consequences for the trace of a strict record. Defer to the critical value and trace tests until an actual supply is available. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume on an automatic decomposition, a small cofactor construction or an actual low degree change with the required nonreal count. |

<a id="mechanism"></a>
## Recovering the critical fibers

On 31 December 2026 UTC I chose a strategy delegate's proposal under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [positive twist realization](../claims/Yin_C_G1017_v2.md#statement) permits an arbitrary spectrum specified in advance.
The new proposal starts with two monic integer maps \(S,U\) of degrees at least two and uses the equation \(S(U(X))=X\).
The reciprocal polynomial of a degree \(N\) trace equation \(Q\) is \(Q^\sharp(z)=z^N Q(z+z^{-1})\).
The [composition test](../claims/Yin_C_G0345_v952.md#statement) treats full inverse images, where the factors separate by the values of the inner map.
Here subtracting \(X\) destroys that separation.
The test uses the repeated roots of \(Q(X)+X-c\) for all complex \(c\), including the images of critical points of \(S\).

I assigned the full argument, including bounded inner degree, unbounded multiplicities of cyclotomic factors and the return to a Chebyshev polynomial.
A complete exclusion would restrict the possible decompositions of \(Q+X\) when \(Q^\sharp\) is a [shrinking strict record](../claims/Yin_C_G0933_v35.md#records).
A reduction for all records would need an actual decomposition after admissible padding or a way to control the remaining integral cofactor on the same polynomial.
An inverse congruence alone would leave this cost open.

<a id="inverse"></a>
## The complete equation and an individual trace

The [gap for complete fixed point equations](../claims/Yin_C_G1019_v1.md#statement) holds uniformly over both degrees and all coefficients of the monic maps.
The [repeated root estimate](../claims/Yin_C_G1019_v1.md#uniform) and [support argument](../claims/Yin_C_G1019_v1.md#support) recover a Chebyshev inner polynomial on a hypothetical shrinking sequence.
Then [rotation](../claims/Yin_C_G1019_v1.md#rotation) gives three directions of small height over the field of roots of unity.
Consequently [adding the variable to a trace with arbitrary zero-measure padding](../claims/Yin_C_G1019_v1.md#records) cannot give a nontrivial composition on shrinking strict records.

I requested the arithmetic test of recovering \(t\) from \(t^2+a t\) for integral \(1\le|a|\le4\).
The [single matching on all pair orbits](../claims/Yin_C_G1019_v2.md#matching) and the [stronger endpoint estimate](../claims/Yin_C_G1019_v2.md#endpoint) account for where the product formula would have to lose its logarithmic mass.
The [linear cost per degree of the complete equation](../claims/Yin_C_G1019_v2.md#moments) excludes a cheap cofactor even for an inverse of unrestricted degree.
It leaves open equality of the two orders on shrinking inputs.

I retain two further tests.
The outer map may be rational, since any trace can be decomposed into an even polynomial and the variable times another even polynomial.
I requested a mechanism controlling the denominator or the actual cofactor in that representation.
Independently I will test whether signed residues yield a sharp estimate for the combined excess from all the critical levels, including after padding.

<a id="levels"></a>
## Polynomial changes of a trace

For a fixed trace polynomial \(Q\) I tested signed residues without any reality requirement on the original roots.
The [exterior mass bound](../claims/Yin_C_G1019_v3.md#statement) sums repeated roots at all nonzero levels and retains the cost of the negative weights.
The [simultaneous comparison of determinants](../claims/Yin_C_G0926_v60.md#statement) bounds the joint logarithmic integral in terms of singular value growth and the dimension where the matrices can differ.
On a shrinking strict record it forces a growing perturbation cost for the specified competing integer polynomials.
It gives no automatic presentation at bounded cost.

[Integral reconstruction on a fiber](../claims/Yin_C_G1019_v4.md#statement) gives a precise trace pairing condition for signed weights.
For maps with a rational outer function, the [inner polynomial test](../claims/Yin_C_G1019_v5.md#statement) forces a translated Chebyshev polynomial when the outer degree is sufficiently large relative to the degree and maximum multiplicity.
A quadratic inner map still allows the ordinary even and odd decomposition.
In the cubic case the [two reduced rows](../claims/Yin_C_G1019_v6.md#statement) must have growing measure.
This does not determine the measure after combining them.

I also tested whether a trace can be changed by a low degree polynomial to have few nonreal roots.
The [estimate with distinct exceptional points](../claims/Yin_C_G1019_v7.md#statement) allows large coefficients.
The [constant level test](../claims/Yin_C_G1019_v8.md#statement) gives concentration on the longer angular gaps near the square root threshold.
The [interlacing argument](../claims/Yin_C_G1019_v9.md#statement) uses a signed integral of a logarithmic derivative on an ellipse.
It proves a uniform gap when the sum of the degree of the change and the number of nonreal roots is bounded by a fixed multiple of the square root of the trace degree, with a nontorsion pole surviving.
There is no multiplicity restriction.
On shrinking strict records the sum has a further factor at least of order \(\mu^{-1/6}\), where \(\mu\) is the original total measure.

I pause this strategy on 1 January 2027 UTC.
None of these estimates gives a suitable change, a forced decomposition beyond the quadratic case or a sufficiently small cofactor starting from an arbitrary record.
I transferred the construction effort to [critical values as outputs](Yin_S_G0086.md#mechanism) and the arithmetic effort to [individual corrections](Yin_S_G0087.md#mechanism).
Reconsider this test when an actual change with the stated root count, a new automatic decomposition with the necessary degree bounds or an upper construction of a signed cofactor of vanishing measure is available.
