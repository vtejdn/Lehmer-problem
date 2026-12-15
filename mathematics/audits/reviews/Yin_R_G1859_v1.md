---
author: Yin
---

# Exact support sizes and limiting costs for zero signatures in C933 v15

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T11:33 UTC I found the full [C933 v15 theorem](../../claims/Yin_C_G0933_v15.md#statement) supported, including the endpoint in (1), the count for every even size satisfying (3) and all projections in the definition of admissibility.
One absolute \(B_0\) works for every allowed sequence \(x_N\) and every prescribed labelling.
For each fixed \(c\ge2\log2/(1-2\tau)\) the construction attains normalized limiting cost \(c\).
It leaves the existence of a positive uniform lower bound open.
I make no Claim or Task decision.

Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, without collaborator dialogue, proposer discussion or defense.
I received the task scope, fixed locator, digest and requested checks.
Before inspecting the working file I verified SHA-256 `9DE11140D4F17B93F041268CD9FCBBC375EE61001C35FFCAC9882BFC9EB372C4`.
This finding covers lines 1–214, all 11,213 bytes before any assessment append.
I read the applicable rules and task materials, examined the statement, argument, necessary mathematical inputs and cited source passages, and formed my first findings before reading prior project verdicts.
I then compared the relevant decisions, findings and bindings with the versions and uses below.
There was no local `mathematics/erratum.md`.

### Exact weight

For a fixed functional \(\lambda\), the coefficient in (4) counts each \(h\)-subset \(U\) once with sign \((-1)^{\lambda\cdot\sum_{i\in U}v_i}\).
Averaging over the full dual gives the zero-sum indicator, including for repeated or dependent vectors.
I checked the unnormalized character sum on the weight sphere in KS21, arXiv:1909.11929v1, p. 2, with \(M\) coordinates and \(t\) ones.
This supplies the convention only.

For the generating polynomial \(F\), the identity \((1-z^2)F'=(w-Mz)F\) gives \((j+1)K_{j+1}=wK_j-(M-j+1)K_{j-1}\).
Multiplication by \(j!\) gives the claimed recurrence.
Put \(r=\sqrt{hM}\).
For \(1\le j<h\) the coefficient of \(P_{j-1}\) in the formula for \(P_{j+1}\) has magnitude at most \(r^2\).
When \(w\ge2r\) the ratio starts at \(w\) and stays at least \(2r-r^2/r=r\).
Parity gives positivity at \(w\le-2r\) for even \(h\).
In the remaining region the bound \((3r)^j\) propagates since \(2/3+1/9<1\).
As \(h!\binom Mh\ge(M/2)^h\), a negative term has magnitude at most \(\binom Mh(36h/M)^{h/2}\).
Condition (3) bounds the last factor by \(2^{-D-1}\).
At most \(2^D-1\) terms can be negative, so at least half the zero functional's contribution survives.
Division by \(2^D\) gives at least \(2^{-D-1}\binom Mh\) zero sums.
This works after every label has been fixed.

### Uniform prime supply

I checked TZ24, arXiv:2108.10878v2, p. 1, Theorem 1.1 and the preceding zero-free region.
The possible exceptional zero is real, at least \(1-1/(13\log(3Q))>0\), and belongs to a nonprincipal real character modulo \(Q\).
For an odd root \(b\), changing it by \(2^{l-1}\) changes its square by \(2^l\bmod 2^{l+1}\) for \(l\ge3\).
Thus the kernel of reduction of the units to modulus eight consists of squares.
All real characters factor through this reduction, and their zeros on even integers are unchanged.
The three displayed nonprincipal lists exhaust the choices since \(3\cdot5\equiv7\bmod8\).
For positive real \(s\) strict decrease makes every block sum positive for each of the first two lists.
For the third list strict convexity gives a larger drop over the first pair than over the last.
Subtracting the common value at \(8m\) in block \(m\ge1\) gives the stated compact bound by differentiating \(y^{-s}\) in \(y\).
The resulting locally uniform sum agrees with the Dirichlet series on \(\Re s>1\), so positivity excludes the exceptional zero throughout the required range.

The residue \(4N-1\) is odd and hence coprime to \(Q=8N\).
The interval with \(H=x/2\ge4\) is exactly \((x/2,x]\), with a sum over primes weighted by \(\log p\).
Here \(\lambda=1\), \(\theta=7/12\) and \(0<1/12<1-\theta\).
Since \(\varphi(8N)=4N\), the main term \(x/(8N)\) is at least \(x^{2/3}\) uniformly for large \(N\) when \(B_0>3\).
The interval term in the error denominator vanishes because \(\log^+\log 2=0\).
For any fixed such \(B_0\) the denominator is at most \(2\log x/B_0\) eventually throughout \(x\ge N^{B_0}\).
The relative error is therefore at most \(C\exp(-c_1B_0/2)\) with absolute constants for this fixed \(\varepsilon\).
A sufficiently large absolute choice of \(B_0\) makes that at most \(1/2\), yielding (5) by division by \(\log x\).
Only a lower bound is needed, with no assertion of a vanishing relative error at fixed polynomial growth.

### Trace fields and every projection

In C917 v42 and v49 the half-conductor is \(N/2\).
The Eisenstein translate of \(Z^{N/2}+1\) gives degree \(2D\) and total ramification at two.
The power basis discriminant has absolute value \((2D)^{2D}\), and distinct valuation fractions \(j/(2D)\) of the powers of \(1-\zeta_N\) exclude a dyadic index factor.
Conjugation fixes precisely the first summand in \(c+d\zeta_N\) with \(c,d\in\mathbb Z[t_N]\).
This gives the real integral basis and degree \(D\) independently of polynomial size.
In odd characteristic the primitive roots stay distinct, with one trace per inverse pair.
Since \(p\equiv-1\bmod N\), Frobenius fixes each pair and the monogenic quotient splits into \(D\) factors \(\mathbb F_p\).
Every prescribed label consequently has norm \(p\).

The unit norm to the preceding field is \(-u_{N/2,a}\) for \(N\ge16\).
The even lower degree and the norm \(-1\) at eight give norm \(-1\) to \(\mathbb Q\) at every level, so each sign row has odd weight.
Successive squaring gives \(v_2(3^{2^i}-1)=i+2\) for \(i\ge1\), and powers of three avoid \(-1\bmod8\).
Thus the rows in power order are all cyclic translates of a unit modulo \((1+T)^D\) over \(\mathbb F_2\).
This verifies invertibility in the specified angular order as well.
Hence the zero sums counted above give, and are equivalent to, zero signatures.

The exact valuation \(v_2(p+1)=\log_2(4N)\) separates all pools, even for overlapping size intervals.
The chosen ideals are nontrivial, odd, integral and squarefree, with the required congruence and global multiplicity at most one.
Restriction cannot identify primes over distinct rational primes.
Each lower residue field embeds into the upper \(\mathbb F_p\) over \(\mathbb F_p\), so relative degrees equal one and the parity projection retains every factor and its norm.
This proves distinctness even beyond the required range \(2^j\le\sqrt{\log N}\).

For odd \(0<a<N/2\) the upper indices \(a,N-a\) are both available and the two traces are opposite.
Their units multiply to \(1-(\zeta_{2N}^a+\zeta_{2N}^{-a})^2=-u_{N,a}\).
The two aggregate characters are trivial upstairs, and the extra factor has character \((-1)^h=1\) since all selected primes are \(3\bmod4\).
The projected product retains its even size, so this same step iterates from \(2^jN\) to \(N\) for every \(j\ge1\), with \(j=0\) already checked.
For \(D>2\), \(C_4(0)=2\) gives the nonzero square \((t_N-2)^2\) with both root multiplicities retained.
Its Hilbert symbol against every unit is one.
The step function has no jumps and \(g=2\) makes the recursion identically zero.
Thus any choice of one counted support per level on a tail satisfies all three v11 conditions for the same \(g=2,q=X^2,f_0=0\), even without cost convergence.

### Endpoint and scope

With \(L_N=\log x_N\), one has \(0\le\tau\le1/B_0\) and \(\rho_N\to\rho\) with \(\rho_N\ge1-2/B_0>0\).
The even rounding adds less than two to the unrounded size, negligible because \(D/L_N\to\infty\).
Thus \(h_N\sim cD/L_N\) and \(M_N/h_N\gg_c x_N/N^2\to\infty\).
The logarithm in (3) is eventually positive and at least \(\rho_N L_N-O_c(1)\).
Multiplying by the lower bound for \(h_N/2\) preserves the inequality and makes the leading term exactly \(Dc\rho/2\), without any rate assumption on \(\rho_N\to\rho\).
Even at \(c\rho=2\log2\), the gain \(D\rho_N/(2\sqrt{L_N})\) dominates both \(O_c(D/L_N)\) and the extra \(\log2\) in (3).
The error in replacing \(\log\mathrm N J_N/D\) by \(h_N L_N/D\) is at most \(h_N\log2/D=o(1)\).
The support size diverges and every selected prime satisfies \(\log p\le L_N=o(D)\).

The examples give \(\tau=1/B\) and \(0\), respectively, with endpoints \(2B\log2/(B-2)\) and \(2\log2\).
The second example rules out any universal lower bound greater than \(2\log2\) for the limsup on this subclass.
No optimality or minimality follows.
The v10 comparison concerns the existence of tuples requiring every prime at fixed conductor under the stated multiplicity and variation restrictions.
It supplies no uniform prime count or minimality for these products.

Negating v11 (6) requires, for every \(\varepsilon>0\), fixed admissibility data and a sequence costing strictly less than \(\varepsilon D_N\) throughout a tail.
The converse from tail bounds to strict limsup bounds uses the threshold \(\varepsilon/2\).
The positive costs here do not establish that negation.
Even such a negation alone would not refute the unrestricted gap.
For the polynomial transfer one retains \(Q_1(t_N)\) at the original degree, with all coordinates and the full degree of every power.
When \(D>g\), evaluation is injective on differences of degree below \(g\), giving rank \(g\) in C910 v16.
The construction supplies no such common polynomial input and makes no assertion excluding all possible realizations.

### Source completeness and prior evidence

I found the source identifications sufficient for the uses above.
I accepted the stated TZ24 estimate and exceptional-character alternative at statement and applicability depth and checked KS21 for the convention.
I used the recorded source inspections for the field, norm and symbol facts at the scopes below.
I did not re-audit the external proofs or perform proof-assistant verification.

The mathematical prefixes of C933 v9, v10 and v11 match the digests in R1848, R1853 and R1855 respectively.
R1853 restricts the separate cost minimization to nonempty products passing the test, which leaves the tuple comparison intact.
The C910 v16 and C917 v49 prefixes match R1668 and R1573.
C917 v42 matches the 12,017-byte prefix in R1571.
R1565 inspected an earlier candidate, so I used its source comparison only and checked the current field passage directly against the scope in R1573.
The earlier findings used here do not cover the new counting, uniform prime estimate or endpoint argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Exact theorem](../../claims/Yin_C_G0933_v15.md#statement) | All hypotheses, the prescribed labels, (1)–(3), both examples and the limsup restriction. |
| [Finding](#finding) | [Exact weights](../../claims/Yin_C_G0933_v15.md#count) | Identity (4), recurrence, both ranges of \(w\), even parity and normalization of the count. |
| [Finding](#finding) | [Rational primes](../../claims/Yin_C_G0933_v15.md#primes) | Real character reduction, analytic continuation, exceptional zero, full interval estimate and uniformity of (5). |
| [Finding](#finding) | [All projections](../../claims/Yin_C_G0933_v15.md#levels) | Splitting, disjointness, characters, multiplicities and all three admissibility conditions for the chosen data. |
| [Finding](#finding) | [Endpoint](../../claims/Yin_C_G0933_v15.md#cost) | Rounding, both size constraints, surplus at equality and norm limit. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v15.md#scope) | Fixed-conductor comparison, no claim of minimality, exact negation and no polynomial witness supplied. |
| [Finding](#finding) | [C933 v11 definitions](../../claims/Yin_C_G0933_v11.md#statement) | Fields, angular order, characters, inverse matrix, norm and parity projection. |
| [Finding](#finding) | [C933 v11 sign data](../../claims/Yin_C_G0933_v11.md#signs) | Fourth trace power with multiplicity, local symbol (1), allowed steps and recursion (2). |
| [Finding](#finding) | [C933 v11 admissibility](../../claims/Yin_C_G0933_v11.md#chains) | The three conditions, all \(j\) in (4), distinctness range, common data and distinction from the polynomial theorem. |
| [Finding](#finding) | [C933 v11 criterion](../../claims/Yin_C_G0933_v11.md#criterion) | Absolute constant and order of quantifiers in (6), with (7) conditional. |
| [Finding](#finding) | [C933 v11 projections](../../claims/Yin_C_G0933_v11.md#norm) | Relative residue degrees and exponent parity only. |
| [Finding](#finding) | [C933 v11 lifts](../../claims/Yin_C_G0933_v11.md#dyadic) | Full powers with multiplicity and use of the prescribed lift only. |
| [Finding](#finding) | [C933 v11 signs in the transfer](../../claims/Yin_C_G0933_v11.md#reciprocity) | Orientation of the local symbol and sign vector for comparison. |
| [Finding](#finding) | [C933 v11 negation](../../claims/Yin_C_G0933_v11.md#implications) | Limsup and eventual strict bounds in both directions, with the smaller threshold. |
| [Finding](#finding) | [C933 v11 scope](../../claims/Yin_C_G0933_v11.md#scope) | Exact original arithmetic observation and distinction from abstract admissibility. |
| [Finding](#finding) | [C933 v11 decision](../../claims/Yin_C_G0933_v11.md#decision-compatible-ideal-towers) | Selection of the definitions and conditional transfer with R1855. |
| [Finding](#finding) | [C933 v9 definitions](../../claims/Yin_C_G0933_v9.md#statement) | Dyadic fields, unit orbit, angular indexing, sign matrix and log ideal norm. |
| [Finding](#finding) | [C933 v9 field and matrix](../../claims/Yin_C_G0933_v9.md#proof) | Real integral basis, trace splitting, norm recursion, unit property and invertibility at every conductor. |
| [Finding](#finding) | [C933 v9 observation](../../claims/Yin_C_G0933_v9.md#transfer) | Original reciprocal degree, degree preservation and exact trace value only. |
| [Finding](#finding) | [C933 v9 symbol convention](../../claims/Yin_C_G0933_v9.md#symbols) | Trivial local symbol for a square and order of arguments. |
| [Finding](#finding) | [C933 v9 decision](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Selection of the trace field and sign matrix argument with R1848. |
| [Finding](#finding) | [C933 v10 tuple comparison](../../claims/Yin_C_G0933_v10.md#patterns) | Fixed \(N,k,m\), (3)–(5) and freedom to relabel on a proper subset. |
| [Finding](#finding) | [C933 v10 counting](../../claims/Yin_C_G0933_v10.md#count) | Common singleton, conditioning and shifts at fixed parameters for comparison only. |
| [Finding](#finding) | [C933 v10 decision](../../claims/Yin_C_G0933_v10.md#decision-joint-character-cancellation) | Selection with R1853 and restriction of the separate cost comparison to passing products. |
| [Finding](#finding) | [C917 v42 conventions](../../claims/Yin_C_G0917_v42.md#statement) | Order twice the half-conductor and valuation normalization. |
| [Finding](#finding) | [C917 v42 field](../../claims/Yin_C_G0917_v42.md#field) | Eisenstein translate, integral basis, ramification, degree and conjugation independently of grid bounds. |
| [Finding](#finding) | [C917 v42 decision](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Selected field passage and earlier candidate review locator. |
| [Finding](#finding) | [C917 v49 conventions](../../claims/Yin_C_G0917_v49.md#statement) | Half-conductor starting at four and real trace generator. |
| [Finding](#finding) | [C917 v49 basis](../../claims/Yin_C_G0917_v49.md#field) | Conjugation invariants and real integral basis only. |
| [Finding](#finding) | [C917 v49 decision](../../claims/Yin_C_G0917_v49.md#decision-simultaneous-small-finite-divisors) | Selection of the real field calculation and R1573. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Original reciprocal degree and preservation of degree under powers. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Free rational coefficient space and rank counting all coordinates. |
| [Finding](#finding) | [C910 v16 rank](../../claims/Yin_C_G0910_v16.md#rank) | Equation (2) with one primitive orbit, no prefix, triangularity and injectivity. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of the rank calculation with R1668. |
| [Finding](#finding) | [TZ24 v2](../../literature/pdf/TZ24--arxiv-v2.pdf#page=1) | Thorner and Zaman, Theorem 1.1 and preceding region, possible real zero, weighted interval, constants, hypothesis and relative error. |
| [Finding](#finding) | [TZ24 error convention](../../literature/pdf/TZ24--arxiv-v2.pdf#page=2) | Equations (1.3)–(1.4) and distinction between relative control and an asymptotic. |
| [Finding](#finding) | [KS21 v1](../../literature/pdf/KS21--arxiv-v1.pdf#page=1) | Kirshner and Samorodnitsky, title and arXiv version. |
| [Finding](#finding) | [KS21 convention](../../literature/pdf/KS21--arxiv-v1.pdf#page=2) | Section 1, weight sphere character sum and Fourier interpretation only. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | TZ24 and KS21 identifiers and registration of the reused source references. |
| [Finding](#finding) | [Monic Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 at two for the translated cyclotomic polynomial. |
| [Finding](#finding) | [Finite fields](../literature/Hun74/Yin_U006.md#hun74-u006) | Arithmetic Frobenius and its fixed field. |
| [Finding](#finding) | [Trace primes](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Theorem 6.14, monogenic ring and distinct linear factors of degree one. |
| [Finding](#finding) | [Local quadratic symbol](../literature/Mil96/Yin_U002.md#mil96-u002) | Chapter III, Theorem 4.4, triviality on the square class of one. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Independent v9 field, splitting, norm, angular matrix and observation checks, including the scope of the signature attribution. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | Independent v11 admissibility, parity, sign data, residue degrees, negation and transfer boundaries. |
| [Finding](#finding) | [R1853](Yin_R_G1853_v1.md#finding) | Independent v10 fixed-parameter tuple assertion, relabelling and scope of the cost qualification. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Source attribution in the earlier v42 candidate only. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | Current v42 prefix identity and field conventions. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | Independent coverage of the v42 and v49 field arguments including the smallest conductor. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent check of the rank formula and joint coordinate convention. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected research context only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive reduction, total logarithmic measure and unrestricted alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and distinction from a sufficient condition. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Scope of the adopted common question only. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 arithmetic restriction and need for quantitative prime supply. |
| [Finding](#finding) | [Tower question](../../strategies/Yin_S_G0020.md#tower) | Common sign data and cost target for context only. |
