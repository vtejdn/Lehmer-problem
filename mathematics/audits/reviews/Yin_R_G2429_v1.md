---
author: Yin
---

# Independent review of Salem numbers and finite free addition with one nonzero trace

<a id="finding"></a>
## Equivalence, exact threshold and growth of the exceptional trace

At 2026-12-28T05:02 UTC I found the full mathematical argument of [C949 v2](../../claims/Yin_C_G0949_v2.md#equivalence) correct, including the simultaneous rationality and simplicity requirements.
The construction needs the interior conjugates of the desired trace as input.
It settles neither the existence of Salem numbers tending to one nor the question with several nonzero traces.

I worked for Sheng Yin as an isolated Codex reviewer with no role in proof development or repair.
I verified the unassessed file against SHA-256 `FA2EAD01DBEBFF3B09D6A66CF738B3150A8432D62FAB91C41261E73FCE1EF61F`.
I read the candidate and the necessary mathematical passages of its direct inputs and reported my first findings before consulting the selected project reviews and checking the recorded source evidence in detail.
I checked the mathematical question in the opening section without investigating its account of contributions, draft history or strategy discussions.
This review covers the intermediate claim only.

### From the factor to a Salem number

Reflection preserves both measures, the admissible interval and the integral factor condition after restoring monicity.
With \(N>0\), grouping permutations by the first partner gives \(H=B-cB'\) with \(c=aN/g\).
At a root of \(B\) of multiplicity \(r\), exactly \(r-1\) copies remain.
The logarithmic derivative \(B'/B\) decreases from \(+\infty\) to \(-\infty\) in each gap and from \(+\infty\) to zero after the last root.
It is negative to the left of the first root.
Thus the equation \(B'/B=1/c\) accounts for all other roots, including the single moving root when all shifts coincide.
The case \(N=0\) gives \(H=B\).

For \(y=2+e\) outside the interval, the harmonic mean of the positive distances \(y-b_j\) is at least their common lower bound \(e+2a\), with equality only if every \(b_j=s\).
Hence \(N>2\), and the half-angle identity gives \(t^2=2a(N-2)\ge2e\).
The only quadratic contributing positive logarithmic measure to either output lift is \(Z^2-yZ+1\).
Its larger root \(\tau\) satisfies \(0<\log\tau\le\sqrt e\) by \(\cosh u\ge1+u^2/2\).
For any bounded degree the coefficient bounds at multiplicative measure at most two leave only finitely many integral lifts, even before proving irreducibility.
Thus \(t\to0\) forces \(h\to\infty\).
Once \(h\ge2\), a real conjugate in \([-s,s]\) makes \(y^2-4\) negative under the corresponding embedding and excludes a square in \(\mathbb Q(y)\).
Since \(\tau+\tau^{-1}=y\), the tower degree is \(2h\), and the other \(h-1\) pairs on the unit circle give precisely the Salem condition.

### Threshold and converse

Interlacing gives \(a\le d/2\), while the harmonic mean gives \(a(N-2)\ge e\).
Equality at \(N=2+2e/d\) forces \(a=d/2\) and a single shift value \(s\), leaving only \(s\) and \(s+aN\) as possible roots.
An irreducible \(K\) of degree at least two is separable, so equality requires \(h=2\) and \(y_1=s>0\).
The displayed factorization realizes this case for every \(g\ge2\).

Above the threshold, \(a_0<d/2\) puts all the duplicated interior roots strictly below \(s\) at \(a_0\).
At \(a_1\) the fraction \(1-2(h-1)/g\) of designated endpoint slots alone gives the stated upper bound for the mean.
As this fraction tends to one with \(K,N\) fixed, the endpoint signs are strict for all sufficiently large \(g\).
The crossing is interior, giving \(2e<t^2<4e\), and the duplicated roots ensure divisibility at every other conjugate.
For \(N\ge6+4e/d\) one has \(2a_0<d/2\), and at \(g=6h\) the fraction is \(2/3+1/(3h)>(N+2)/(2N)\).

For a Salem number the restrictions of the \(2h\) embeddings to the trace field give exactly \(h\) values since a trace determines the inverse pair.
No unit-circle conjugate equals \(1\) or \(-1\) by irreducibility.
The trace is integral, so its minimal polynomial meets the construction hypotheses.
Bounded-degree finiteness applies also to the Salem minimal polynomials as \(\tau\to1\).
Then \(g=6h\to\infty\) and \(a<2e/(N-2)\le e/2\to0\), uniformly in the chosen integers \(N\).

### Rationality and simple roots

Shortening the parameter interval preserves both strict endpoint tests and gives a uniform margin \(d-2a_+>0\) between the interior conjugates and the moving boundaries.
With \(g\) fixed, small positive spacing puts every displaced endpoint copy above the conjugates and below \(s\), still allowing a crossing by continuity.
For the resulting \(a\), vanishing of the values and first derivatives at all \(h\) distinct nodes forces divisibility by \(K^2\).
This proves injectivity and hence bijectivity of the interpolation map in degree below \(2h\).
The prescribed values and derivatives give \(K\mid D-cD'\), and \(g\ge2h\) keeps the leading coefficient unchanged.
At each double root \(B''(y_i)\ne0\), and the perturbation there has sign opposite to both endpoints of its small interval.
The two crossings there and one at each remaining simple root account for \(2(h-1)+g-2(h-1)=g\) distinct roots.

On polynomials of degree at most \(g\) the finite geometric series in \(c\partial\) inverts \(1-c\partial\) exactly and depends continuously on \(c\).
Approximating \(a\) and the monic quotient together therefore preserves divisibility exactly and produces rational coefficients because \(N\) is integral.
The finitely many isolating intervals have positive distance from the moving boundaries at the original parameter, and all endpoint values are nonzero.
Both properties persist under sufficiently close approximation, as do the strict bounds from \(a_0<\widetilde a<a_1\).
No rationality of the individual roots is required.

### Growth and input limits

The degree argument above makes the lift eventually irreducible and hence squarefree.
If it had a torsion root, all its conjugates would be roots of unity, contrary to \(\tau>1\).
Its logarithmic measure tends to zero.
Thus (5) of C949 v1 applies directly to \(U=K\), independently of the size or irreducibility of the padded input.
In that estimate the triangular test has coefficients bounded by a constant times \(\min(u,1/(uk^2))\), giving bounded \(\sum k|c_k|^2\) by splitting at \(1/u\).
The resulting empty-arc bound gives angular distance \(O(\sqrt{\log(2h)/h})\) from \(\pi\).
The exterior trace is positive, so the negative endpoint estimate selects an interior conjugate and yields \(d\ll\log(2h)/h\).

I accept Voutier's unnumbered theorem at the statement scope recorded for arXiv:1211.3110v1, pp. 1 and 3.
The degree is \(2h\), the number \(\tau>1\) is nonzero and nontorsion, and degree times absolute logarithmic height is \(\log\tau\).
The bound is positive here, so squaring it in \(e\ge(\log\tau)^2\) and using \(|N|-2\ge2e/d\) gives the claimed factor \(h(\log\log(2h))^6/\log^7(2h)\), which diverges.
I compared the relevant arguments with R2427 and R1890 and used the recorded source inspections for the conventions and the theorem.
I did not reopen the source editions, audit Voutier's proof or repeat the proofs of earlier results underlying the reflected discriminant estimate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0949_v2.md#origin) | Mathematical scope of the reverse problem and the additional kernel requirements. |
| [Finding](#finding) | [Equivalence](../../claims/Yin_C_G0949_v2.md#equivalence) | All quantifiers, reflection, interlacing, (1), measures, degree growth and irreducible Salem lift. |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G0949_v2.md#threshold) | Necessity and sufficiency of (2), the quadratic boundary, the explicit choices and the converse for sequences. |
| [Finding](#finding) | [Rational refinement](../../claims/Yin_C_G0949_v2.md#rational) | Fixed admissible integers, spacing, interpolation, sign changes and inversion under rational approximation. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0949_v2.md#growth) | Endpoint and height bounds, divergence for signed inputs and the limits of the construction. |
| [Finding](#finding) | [C949 v1 definitions](../../claims/Yin_C_G0949_v1.md#test) | Lift, permutation average, shift range and scale of the second bound in (1). |
| [Finding](#finding) | [C949 v1 interlacing](../../claims/Yin_C_G0949_v1.md#real) | One positive change from the zero list, including repeated shifts. |
| [Finding](#finding) | [C949 v1 endpoints](../../claims/Yin_C_G0949_v1.md#angles) | Hypotheses, angular estimate and negative sign of (5) at degree \(2h\). |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Bounded-degree finiteness from the coefficient bound at \(M\le2\). |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, natural logarithm and total measure versus absolute height. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Salem conjugates, degree floor and multiplicative measure. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | Unnumbered theorem for the degree and total measure of \(\tau\), at statement scope. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author version and page locators of the normalization and theorem. |
| [Finding](#finding) | [R2427](Yin_R_G2427_v1.md#finding) | Earlier coverage of the convolution convention, root motion and endpoint estimate in C949 v1. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Earlier coverage of bounded-degree finiteness in C933 v35. |
