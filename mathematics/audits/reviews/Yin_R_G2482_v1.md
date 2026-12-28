---
author: Yin
---

# Sharpness of the quadratic loss for both half-degree seeds

<a id="finding"></a>
## Independent review of the complete argument

At 2026-12-28T10:24 UTC I completed an isolated review for Sheng Yin of the nine sections of [the sharpness claim](../../claims/Yin_C_G0961_v3.md#origin) at SHA-256 `B605CCD9861BD1A32E0BB2EB18870CF8636E852B9E91EAC2AFA1BD19E8DE97FC`.
I took no part in developing or repairing the proof.
I formed and reported my first findings from the supplied undecided version and the mathematical passages on the earlier bound and encoding before consulting assessments or source records.
I then checked the cited comparisons against the editions below.
I used no earlier verdict to establish a step.

**Mathematical finding.**
The argument proves the stated rational examples and both integral constructions.
For every integer pair \(k\ge1,\ n\ge k+3\) and every \(0<\epsilon<1\), one irreducible reciprocal input works for both prescribed constant coefficients.
For \(k\to\infty\) with \(k=o(n)\), taking \(\epsilon=k/n\) gives loss asymptotic to \(K^2/n\) for each seed with \(K=k+1\), while \(k\log(2n^2/k^2)=o(n)\).
Thus even selecting the better seed cannot give a uniform error of smaller order in that range.
The integral targets have growing logarithmic measure.
This review establishes no bounded-measure example or Task completion.

### Rational constructions

For \(1\le k<n\), the two factorial blocks give the interpolation weights even when \(n=k+1\).
The first surviving exponential moment is \(W'(n+k)>0\).
The contact has order exactly \(2k+1\), and a common factor at one would contradict the moment equations for the at most \(2k\) remaining terms.
After cancelling unit factors of a real seed the winding is \(n+d-u-2K\).
The distinct levels count roots in the quotient, so any coinciding cancelled roots add their full multiplicities.
The extra \(2k\) copies at one force \(K\ge k\) when the winding is positive.
For \(q_k\) this gives equality, and the differential equation excludes multiple roots away from its two singular points.
The constant coefficient gives \(m(q_k)=\Lambda_k\), and the integral bounds in (1) follow termwise.
Clearing a common denominator adds the same logarithm to both measures.

For \(n\ge k+2\) the ratio of the two terms in \(Q(1)\), with the \(q_{k+1}\) term in the numerator, has modulus below \((2k+1)/(n+k+1)<1\).
The winding and the unit product leave exactly one interior root.
The sign change puts it at \(-x\) with \(0<x<1\).
Dividing the coefficient difference by \(b_{i-1}(k)\) gives \(1-2(k+1)/(n+i)\), including \(i=k+1\).
Its weighted average gives the stated interval for \(c(x)\), and substituting the endpoints in (2) bounds \(\delta\) by \(k(k+1)/(n(n+1))\).
Thus \(1-\delta\le 1/(xR)\le1\), justifying the logarithmic error as \(k/n\to0\).

For even \(n+k\) the squared frequencies of the free coefficients remain distinct and positive even at \(n=k+2\).
At fixed \(n,k\) the rescaled Taylor remainder tends uniformly to zero on compact intervals.
The sign changes account for the full multiplicity at one and all remaining simple roots persist, exhausting degree \(2M\).
The signs of \(g(1)\) and \(g'_0(1)\) give the asserted parity dependence of the exterior count.
The discriminant is nontrivial, and consecutive free indices would force any unavoidable root of unity to satisfy both \(\zeta^2=1\) and \(\zeta^{n-d+2}=-1\), impossible for even \(n-d\).
Avoiding the finitely many relevant minimal polynomials therefore allows rational approximation in the open set, with no uniform denominator bound.

### Uniform estimates and arithmetic

The phase derivative has numerator of degree at most \(2k\) with a zero of exact order \(2k\) at one.
Its sign elsewhere follows from the positive winding, and the upper bound \(n\) gives the spacing.
Each root of \(q^*\) within distance \(s\) contributes at least \(1/2\) to the unnormalized Poisson integral on the indicated interval of length \(2(\pi+1)s\).
This gives at most \(20ns\) such roots and hence (5).
The ordered chord product for the distinct roots loses at most \(2^k\) from the full product \(\sqrt n\).
The second product works also for \(l=1\), and overlaps contribute to both factors in (6).

The logarithmic integral in (7) is finite even at common zeros.
Summing the three bounds gives \(2ka+4\sqrt2\,n b_0<E/4\) already for \(k=1\).
For the opposite inequality the nonzero constant term makes the root \(\xi\) in the small disk nonzero.
Writing \(\Delta=G-F\), the divided difference \((\Delta(\xi)-\Delta(0))/\xi\) has modulus at most \(\eta\) by the coefficient norm.
This controls \(G(0)/\xi\) without dividing the error bound by a small radius and gives the required lower bound from the constant term.

The two central coefficients in the reciprocal sum yield the claimed affine bijection, valid also modulo two.
The proper subfields together contain fewer than \(2^{n+1}\) elements, so the irreducible residue can be chosen.
The simultaneous congruences survive the prescribed divisibility of \(A\), giving Eisenstein after translation for \(P\) and irreducibility modulo two for both seeds.
The identity for the reversed \(H\) gives \(\|P/A-F\|_1\le\eta/2+\eta/4\).
The choice \(u_n\ge3\) ensures \(V_e(-1)=2e-u_n<0\) for both signs.
Thus \(c_e/A<0\) places the extra linear zero strictly inside, and the residual term vanishes at \(-1\).
The relative error elsewhere is at most \(\sqrt2\,\epsilon/(32n)\), giving \(l+2=n-k\) interior roots and logarithmic error below \(E/4\).
Combining this with (7) proves (3).
The logarithms of all lower bounds and of the required step size for \(|A|\) are \(O(k\log(2n/(\epsilon k)))\), so rounding up preserves (4).
Since \(\log|A|\ge E+1\) and \(|A|\ge2\|U\|_1/\eta\), the lower estimate for \(m(P)\) also proves growth with \(n\).

For \(n=3^j\ge k+3\), the residues at \(-1\) are \(-3\) and \(6\) modulo nine and the translated reductions modulo three are pure powers.
Both polynomials are irreducible.
Removing the extra linear factor from the comparison leaves \(l+1\) interior roots in degree \(n\), again giving \(K=k+1\).
The same estimates keep the delayed measure positive and exclude cyclotomic factors.
Separability in characteristic zero and \(P(-1)\ne0\) justify the simplicity assertions.

### Source finding and limits

The cited comparisons and attribution agree with the inspected passages.
The earlier real-seed inequality permits varying seeds with nonzero constant term, and the earlier encoding gives the same two polynomials by coefficient comparison.
For monic integral seeds, either sign and \(n>K\), Yu's Theorem 1 bounds the absolute error by \(\pi^2 K^2/(2(n-K))\).
I checked the winding argument on page 2 and the page 3 example with delay 25 and \(K=1\).
Hironaka's Theorem 12 on printed page 506 takes the limit for a fixed monic integral seed.
In [Selesnick, Section 3, equation (5)](https://eeweb.engineering.nyu.edu/iselesni/EL713/zoom/allpass.pdf#page=4), setting \(L=k,\ \tau=n\) and inverting the variable gives exactly the normalized coefficients of \(q_k\).
The proof establishes the contact, root counts and estimates locally.
I did not audit the complete external proofs, the earlier claims beyond the indicated interfaces, filter stability, priority or the historical search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0961_v3.md#origin) | Loss, asymptotic range, comparisons and attribution. |
| [Finding](#finding) | [Padé model](../../claims/Yin_C_G0961_v3.md#pade) | Coefficients, heights, contact, winding, simplicity and (1) for every \(1\le k<n\). |
| [Finding](#finding) | [Unit normalization](../../claims/Yin_C_G0961_v3.md#rational-unit) | Two orders of contact, root product and (2) for \(n\ge k+2\). |
| [Finding](#finding) | [Splitting](../../claims/Yin_C_G0961_v3.md#splitting) | Fixed even \(n+k\), both parities of \(k\), simplicity, rational density and exclusion of roots of unity. |
| [Finding](#finding) | [Integral assertions](../../claims/Yin_C_G0961_v3.md#integer) | All quantifiers of (3) and (4), simultaneous signs, irreducibility and asymptotic consequence. |
| [Finding](#finding) | [Circle estimates](../../claims/Yin_C_G0961_v3.md#circle) | Phase, spacing and the uniform product bound (5). |
| [Finding](#finding) | [Perturbation](../../claims/Yin_C_G0961_v3.md#perturbation) | Chord products, integrated logarithmic upper bound and small-root lower bound in (6) and (7). |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0961_v3.md#construction) | Bijection, congruences, size of the multiplier, both root counts and both measures. |
| [Finding](#finding) | [No cyclotomic factor](../../claims/Yin_C_G0961_v3.md#no-cyclotomic) | Powers of three, both translated criteria, degree change and quantitative estimates. |
| [Finding](#finding) | [Earlier real-seed bound](../../claims/Yin_C_G0345_v3.md#statement) | Nonzero constant term, varying parameters and one-sided comparison only. |
| [Finding](#finding) | [Interior circle](../../claims/Yin_C_G0345_v3.md#circle) | Averaged bound, Jensen loss and the substitution giving the earlier one-sided estimate. |
| [Finding](#finding) | [Earlier encoding](../../claims/Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) | Equations (9) and (10) with delay \(n\) and the two fixed constants. |
| [Finding](#finding) | [Inverse](../../claims/Yin_C_G0345_v1.md#encoding-inverse-and-cyclic-cost) | Coefficient inverse only, before any irreducibility hypothesis. |
| [Finding](#finding) | [Yu](../literature/Yu26/readme.md#edition) | Theorem 1, winding argument and single-exterior-root example on pages 1–3. |
| [Finding](#finding) | [Hironaka](../literature/Hir06/Yin_U001.md#hir06-u001) | Section 3.1, Theorem 12, fixed-seed convergence comparison. |
| [Finding](#finding) | [Selesnick](../literature/Sel10/readme.md#edition) | Section 3, page 4, equation (5) and the inverse variable convention. |
