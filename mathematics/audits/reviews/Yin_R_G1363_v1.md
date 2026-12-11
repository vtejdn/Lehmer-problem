---
author: Yin
---

# Independent review of moving compression costs for Boyd's Salem traces

At 2026-12-11T03:24 UTC a reviewer for Yin checked the three sections of the fixed G0147 v110 claim and the J0200 computational supplement and program.
The reviewer previously contributed to the v99 conductor sieve and reviewed v105 and v109.
This review used the fixed submission and its direct dependencies independently of the development of the present census.

<a id="finding"></a>
## The three cost ranges and their endpoint certificates

The three ranges in each of the 45 rows hold for delay-one matching with the given trace polynomial as full reduced denominator.
The attained optima cover 40 rows for either seed sign, 40 for negative constant, and 37 for the strict projective inequality.
In dimension one the corresponding success counts are 25, 24 and 9.

Absorbing the exceptional eigendirections into the plane preserves the cyclic vector, the rank bound and its endpoint values.
The first deletion has cofactor \(BR_e/\|e\|^2\) and a simple zero in each open gap.
Its last zero is at most two because the transform decreases there and \(R_e(2)\le 1-n\).
The compression to any smaller complementary space inherits the spectral bound.
On deleting the coupling direction the two diagonal blocks give a weakly interlacing product.
A repeated complementary root would give an eigenline of \(X\) orthogonal to the coupling, and an integral complementary factor of degree less than \(d\) is coprime to the irreducible \(B\).
Thus every complementary root uses a distinct open gap, including a possible root at two.
The empty-last-gap construction gives the claimed upper bound with a cyclic rationally realizable direction and negative seed constant.

Write \(P=z^dB(z+z^{-1})\) and \(D_h=zh+\sigma h^*\), with \(\sigma\) the sign of the seed constant.
The transform gives \((z^2-1)hP=HD_h\).
Since \(h\) is coprime to \(D_h\) and \(H\) is coprime to \(P\), the monic quotient \(H/h\) divides \(z^2-1\).
For a positive constant its constant is \(-1\), requiring the factor \(z-1\).
The endpoint values of \(z-n-gF/B\) in the lifted variable are \(1-n+g\alpha\) and \(-1-n+g\beta\).
The first must vanish and the second must be nonpositive.
These conditions suffice by exterior monotonicity and the imaginary-part test, with derivative one at an endpoint zero.
Removing \(z-1\) and any \(z+1\) gives the positive-constant minimum, since every other integral factor would have all roots strictly inside the circle and nonzero constant.
Reversal after removal recovers \(D_h\) and the original reduced transform.
The least integer content allowing \(g\alpha\in\mathbb Z\) is \(\operatorname{den}(\alpha)\), which settles the weak inequality even at \(\alpha=0\).
For row 34 the conductors \(1,4,5,8,10\) give \((\alpha,\beta)=(0,80/41)\) and \(g=n=1\).

For arbitrary dimension the same quotient argument with \(C=BR_e\) rules out a factor \(z-1\) for negative constant.
When \(F(2)=0\), equality in the first compression's Rayleigh bound forces \((X-2)v\) to be a nonzero multiple of \(e\) for a complementary two-eigenvector \(v\).
The rank bound then splits the first deletion into the given complement and the remaining \(r-1\) directions.
Integrality of the Laurent coefficients at infinity gives \(C\in\mathbb Z[y]\), so the monic factor \(F\) leaves an integral \(G\) with leading coefficient \(g\).
Its roots fill the missing gaps.
Here \(R_e(2)=0\) forces \(n=1\) and \(g\le 2(2+p)<9\).

I reconstructed the trace inputs from the stored half-polynomials, applying the prescribed change of sign in row 39.5.
Using the recurrence for \(z^j+z^{-j}\), I formed the conductor polynomials, isolated the roots over the rationals, and enumerated disjoint subsets retaining all products with a given mask.
This reproduced both coverage maxima, the full-cover tests and the three cost intervals for every row.
For rows 28, 30, 31, 32 and 39.5 there were respectively \(2,3,3,1,1\) candidate products at the indicated ranks, all containing \(y-2\).
I bounded the signed coefficients of the unshifted \(G\) by products of the missing-gap endpoints, tested \(0<-F(-2)G(-2)/B(-2)\le2\), and certified the signs at the nodes by rational midpoint evaluation with a derivative bound.
Across integer masses one through eight this left zero admissible cofactors in each row.
Their three optima are therefore respectively \(3,3,5,3,4\).

For the interior certificates let \(L\) interpolate \(-B/F\) at \(-2,2\).
At rank two, \((B+LF)/(4-y^2)+F\) has degree below \(\deg F\) and represents \(A_F\).
This gives \(1+(B(s)/F(s)+L(s))/(4-s^2)\) as an independent evaluation of the convex objective, since the simple-pole coefficients agree with the squared arrow connections divided by \(4-f^2\).
The points \(1/2\) and \(9/5\) are in the seventh and ninth open gaps, respectively, counted from the left.
The values \(4336/4495\) and \(146942510/151013539\) are strictly below one, yielding actual negative-constant minima in dimension two at every sufficiently large norm.
The full-cover test excludes dimension one for either sign in both rows.

I also ran the submitted program and compared its first seven columns against every row of the supplement.
The five common unresolved rows are 23, 27, 29, 42 with interval \([2,3]\) and 41.5 with interval \([3,4]\).
Rows 4, 15 and 41 also retain \([2,3]\) for strict scalability.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Three minima](../../claims/Yin_C_G0147_v110.md#costs) | Absorption with fixed vector, spectral bounds, gap masks and empty-last-gap upper bound. |
| [Finding](#finding) | [Endpoint exclusions](../../claims/Yin_C_G0147_v110.md#endpoints) | Positive sign including both equalities, integral quotient, bounded mass and exhaustion of five endpoint rows. |
| [Finding](#finding) | [Two interior certificates](../../claims/Yin_C_G0147_v110.md#certificates) | Modular representative, exact objective and gap placement, realized dimensions and remaining intervals. |
| [Finding](#finding) | [Moving census](../../computations/programs/Yin_J_G0200/moving.md#moving) | Every coverage maximum and cost column for all 45 fixed inputs. |
| [Finding](#finding) | [Reproduction](../../computations/programs/Yin_J_G0200/moving.md#run) | Complete execution and comparison with the retained table. |
| [Finding](#finding) | [Partial search program](../../computations/programs/Yin_J_G0200/partial_search.py) | Disjoint mask maxima, exhaustive products at a tested degree, all endpoint cases, strict certificates and interval propagation. |
| [Finding](#finding) | [Source inputs](../../computations/programs/Yin_J_G0164/readme.md#inputs) | Half-polynomial reconstruction and positive-root orientation of row 39.5. |
| [Finding](#finding) | [Full-cover census](../../computations/programs/Yin_J_G0200/readme.md#census) | Complete input panel and full products through exact gap comparisons. |
| [Finding](#finding) | [Two-sign trace transform](../../claims/Yin_C_G0147_v78.md#positive) | Reversal identity, positive residues, integral mass and moments. |
| [Finding](#finding) | [First deletion](../../claims/Yin_C_G0147_v94.md#plane) | Resolvent cofactor with the original trace mass. |
| [Finding](#finding) | [Unscaled endpoints](../../claims/Yin_C_G0147_v105.md#residue) | Both signed endpoint bounds for the given seed. |
| [Finding](#finding) | [Specified integral interlacer](../../claims/Yin_C_G0147_v105.md#interlacer) | Realizable upper bound with the last gap empty. |
| [Finding](#finding) | [Full-cover endpoint criterion](../../claims/Yin_C_G0147_v108.md#criterion) | Negative sign at fixed content and norm, exterior zero count and endpoint removal. |
| [Finding](#finding) | [Conductor enumeration](../../claims/Yin_C_G0147_v108.md#enumeration) | Finite order bound and assignment to distinct open gaps. |
| [Finding](#finding) | [Absorption](../../claims/Yin_C_G0147_v109.md#complement) | Enlarging the plane by exceptional eigendirections with multiplicities. |
| [Finding](#finding) | [Convex arrow criterion](../../claims/Yin_C_G0147_v109.md#arrow) | Weak interlacing under deletion, squared connections, strict rational realization at all sufficiently large integer norms. |
