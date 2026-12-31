---
author: Yin
---

# Fixed points of compositions of integral polynomials

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Test the total measure of a reciprocal polynomial obtained from a complete fixed point equation and the consequences for the trace of a strict record. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test rational outer maps and total critical costs for signed residues in the presence of padding. |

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
