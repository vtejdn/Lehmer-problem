---
author: Yin
---

# Independent review of the next term in the power comparison in C147 v283

## Finding

At 2026-12-20T23:04 UTC I found (1)–(3) and the three score variants supported under the stated hypotheses, with no mathematical gap or unresolved direct input.
I reviewed the entire working [C147 v283](../../claims/Yin_C_G0147_v283.md#statement) before any appended decision, SHA-256 `A6A61C1F95B675C1C1B6F858D71D4352F2DAE54A5381E7E7099A17821B030E30`.
I worked for Sheng Yin as a separate Codex agent in a fresh isolated context with no role in development or repair.
I formed my initial findings from the Task requirements, candidate and necessary mathematical bodies before reading assessments or prior findings, without proposer discussion or defenses.
I then checked the source records, selected decisions and independent bindings of R2101 and R2103.
The bodies of v277 and v279 through their final line endings before the assessment separators match the respective reviewed hashes.

### Uniform comparison

The support and coordinate bounds of v277 hold for all sufficiently small real \(\mu>0\) throughout \(0\le r\le1/2\).
They give \(O(\beta^{-2})\) primes of weight \(O(\beta)\), hence total weight \(O(\beta^{-1})\) and first moment \(O(L/\mu)\) even after adding one at the base.
The base costs \(O(L)/M=O(\beta)\), and its edges have valuation factor one, so this lower example works for the weakest score.
Nonnegativity orders all four scores between that variant and the full score.

For the full score at unit squared norm, \(B_r(n,m)\ge n\) pays for the \(O(a_n\log^2 n)\) incoming and diagonal terms above \(\beta^{-6}\) in distinct ordered rows.
Below that cutoff the diagonal and small primes cost \(O(\beta+\beta^{1/2}L)\) after scaling, and the remaining incoming sums are \(O(L)\) per endpoint before multiplying by \(a_n\).
A fixed positive score therefore forces \(\sum a_n\gg1/\beta\), so \(\mu RZ\sum a_n\gg RL\) permits the second cutoff without spending any cost inside it.
Scores below the chosen threshold cannot compete by uniform convergence and \(\min K(r)>0\).

In v279 (5) the bound \(\psi(X)\ll X\) and \(RZ\log(RZ)=O(M^2)\) leave a constant independent of \(J\).
For \(J=\lceil L^{2b+6}\rceil\) the error from \(m>J\) is \(O_b((\log L)L^{-b-3})\), while summing the separate Cauchy–Schwarz bounds for proper powers gives \(O_R(J\beta^{1/2}L^{3/4})\), both \(o(L^{-b})\) for each fixed \(b>0\).
Every remaining prime exceeds \(J\), so unique factorization separates the groups and removes the valuation enhancement.
For \(a_m>0\) division by \(a_m\) gives the prime quotient times the group's squared mass and \(M_{m\mu}/M=m^{-1/3}(1-\log m/L)\), retaining all ordered costs between prime multiples in that group, including the diagonal.
A zero base gives a nonpositive contribution.
Since \(J\mu\to0\), v277 (3) gives a common \(o(1)\) error at every \(m\mu\) in range, and \(2^{-1/3}<1\) separates all \(m\ge2\) uniformly from \(K_\mu(r)\).
The group masses sum to at most one, so no accumulated convergence error or rate assumption enters (1).

### Expansion at zero

Ked07 Theorem 4 with \(q=a=1\) and exponent four gives the required \(\psi\) remainder, and higher powers cost \(O(\sqrt X\log^2 X)\).
For \(z\ge Z^{-1/2}\) one has \(\log(Zz)\ge(\log Z)/2\), so the cumulative error for \(l\,d\nu\) is \(O_R(L^{-4})\) after division by \(Z\).
Below the cutoff it is \(O(Z^{-1/2})\).
Summation by parts preserves the order of the cumulative error for tests with uniformly bounded supremum and total variation, since the same discrepancy bound holds for open and closed initial intervals.
On the retained interval \(1/l\) is bounded and monotone, with exact remainder \(g^2h^2/(L^2l)\) after its linear term.
The discarded mass is at most \(\beta^2\sqrt Z\), and \(\int_0^R h^2=O_R((\log L)^2)\), confirming both errors in (4).

For sufficiently small \(\mu>0\), v277 (7) applies even at zero coordinates, and integrating against the maximizer cancels the quadratic cost to give \(K=\int lf\,d\nu\).
For \(r=0\) the kernel integral is \(H+Cz\), so (5) gives a bounded unimodal extension vanishing near zero and, for sufficiently large fixed \(R\), near \(R\) since \(C\to gc>0\).
Its bounded variation and that of \(zf,f^2\) justify (4) uniformly.
The positive part is Lipschitz and \(C/K=g+O(\log L/L)\), which gives (6) with an integrable logarithm at zero.
The triangular moments are \(a_+^2/(2g)\) and \(a_+^3/(6g)\) for \(K,H\) up to \(O(\log L/L)\).
Thus \(K\to c>0\) forces \(a>0\), and \(aK+H=1/g\) yields \(a^3=3/2+O(\log L/L)\).
Since \((gT)^3=3/2\), integration of (6) gives both stated errors against \(1\) and \(|h|\).

In (7) the cost is \(2CH\) and the denominator correction is \(-g^2Q_h/L\), giving the positive sign of the \(\mathcal F Q_h\) term.
The moment errors bound \(\mathcal G(f)-\mathcal G(f_0)\) by \(O((\log L)^2/L)\), also for squares by boundedness.
The continuous optimum bounds \(\mathcal F(f)\) for each extended profile separately, and sampling \(f_0\) gives the matching lower bound.
Direct integration gives \(A=c,\ B=1/9,\ Q=1/3\), hence \(g^2(B+zA)=1-gcf_0(z)\) on the support.
The normalized logarithmic moments of \(1-u\) and \((1-u)^2\) are \(-3/2\) and \(-11/6\).
Consequently \(\mathcal G(f_0)/(gc)=[2(\log(LT)-3/2)-(\log(LT)-11/6)/2]/(3/2)=\log(LT)-25/18\), giving (2) by (1).

### Arithmetic and limits

For the specified nontorsion units all powered lists have full degree, \(0\le D\), and \(nv=O(\beta/(dL))\) on the support.
In v279 (4) at \(r=0\) the squared norm is at least one, so the two costs are \(L+\log(2L^2)\) and \(O(1/(\beta L))\).
After multiplication by \(\beta\) these and the base loss vanish, as does \(O((\log L)^2/L)\) from (2).
The nonzero integral polynomial discriminant gives \(\delta\le\log d\), yielding (8) with \(g(25/18)=25/12\) and forcing \(d\to\infty\).
For \(q>Y\) the correction to \(Y\) is eventually negative.
For \(q\le Y\), \(L\ge3Y-O(\log Y)\) in (8) implies \(q/Y\to1\), justifying \(\log q=\log Y+o(1)\) and \(\log L=\log(3Y)+o(1)\).
Using \((3c)^3=9/4\) and \(3cT=1\) gives the constant \(\tfrac12\log(4/3)-25/36\) in (3).

The recorded sources suffice for these uses at the depths below.
I did not re-audit the original literature proofs or rely on any effective prime threshold.
The strategy reference is contextual and outside this review.
This key step bounds a specified score and gives a degree-dependent estimate for the stated units, leaving the arithmetic surplus and both unrestricted alternatives open.
I make no Claim adoption or Task completion decision and give no full-chain completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure and separate key-step and completion obligations. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the resumed question on powers. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted polynomial domain and both alternatives for comparison only. |
| [Finding](#finding) | [v283 origin](../../claims/Yin_C_G0147_v283.md#origin) | Opening assertions and scope of the comparison with v279. |
| [Finding](#finding) | [v283 statement](../../claims/Yin_C_G0147_v283.md#statement) | All definitions, quantifiers, variants, unit hypotheses and conclusions (1)–(3). |
| [Finding](#finding) | [v283 removal](../../claims/Yin_C_G0147_v283.md#proof) | Both bounds, growing cutoff, proper powers, groups and uniformity. |
| [Finding](#finding) | [v283 prime sums](../../claims/Yin_C_G0147_v283.md#measure) | Weighted and unweighted errors in (4), including the origin. |
| [Finding](#finding) | [v283 profile](../../claims/Yin_C_G0147_v283.md#profile) | Finite stationarity, variation, moments and errors in (5)–(6). |
| [Finding](#finding) | [v283 evaluation](../../claims/Yin_C_G0147_v283.md#expansion) | Quotient (7), upper and lower tests, errors and constants. |
| [Finding](#finding) | [v283 degree](../../claims/Yin_C_G0147_v283.md#degree) | Damping, deficit, (8), both regimes for \(q\) and final scope. |
| [Finding](#finding) | [v279 score](../../claims/Yin_C_G0147_v279.md#statement) | Ordered cost, edge multiplicities and weakened scores in (1). |
| [Finding](#finding) | [v279 cutoff](../../claims/Yin_C_G0147_v279.md#proof) | Uniform row charges, small primes, diagonal and total weight. |
| [Finding](#finding) | [v279 groups](../../claims/Yin_C_G0147_v279.md#parents) | Explicit bound (5) and group scaling before the fixed-\(J\) limit. |
| [Finding](#finding) | [v279 arithmetic](../../claims/Yin_C_G0147_v279.md#arithmetic) | Exact (4) for admissible depths, full degree and \(r=0\). |
| [Finding](#finding) | [v279 transfer](../../claims/Yin_C_G0147_v279.md#transfer) | Signs, ordered sums and normalization used for base and prime weights. |
| [Finding](#finding) | [v279 decision](../../claims/Yin_C_G0147_v279.md#decision-all-exponents-and-stability) | Selection of these inputs and R2103. |
| [Finding](#finding) | [v277 coefficient](../../claims/Yin_C_G0147_v277.md#statement) | Continuity, positive minimum and \(K(0)\). |
| [Finding](#finding) | [v277 optimization](../../claims/Yin_C_G0147_v277.md#score) | Exact (2), uniform (3) for real parameters and linear profile (4). |
| [Finding](#finding) | [v277 compactness](../../claims/Yin_C_G0147_v277.md#proof) | Rescaling, common support and attainment for small positive parameters. |
| [Finding](#finding) | [v277 variation](../../claims/Yin_C_G0147_v277.md#variation) | Coordinate bounds, exact (7) and integrated identity before the limit. |
| [Finding](#finding) | [v277 profile](../../claims/Yin_C_G0147_v277.md#profile) | Continuous compactly supported nonnegative tests in (11) at zero. |
| [Finding](#finding) | [v277 application](../../claims/Yin_C_G0147_v277.md#application) | Weight and first moment estimates from uniform analytic bounds only. |
| [Finding](#finding) | [v277 decision](../../claims/Yin_C_G0147_v277.md#decision-optimal-radial-prime-weights) | Selection of the prime optimization and R2101. |
| [Finding](#finding) | [v272 dispersion](../../claims/Yin_C_G0147_v272.md#statement) | Positivity of the unit measure and admissibility of zero in v279. |
| [Finding](#finding) | [Ked07 theorem](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one, statement depth with exponent four and ineffective constants. |
| [Finding](#finding) | [Ked07 edition](../literature/Ked07/readme.md#edition) | Spring 2007 lecture, page 3, via the retained inspection. |
| [Finding](#finding) | [Vau77 weight](../literature/Vau77/Yin_U001.md#prime-exponential-sum) | Von Mangoldt weight at prime powers only. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total natural logarithm from the root formula without division by degree. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Preprint v2, Section 9, polynomial discriminant convention only. |
| [Finding](#finding) | [R2101](Yin_R_G2101_v1.md#finding) | Independent coverage of v277 support, finite variation, uniform convergence and continuous optimum. |
| [Finding](#finding) | [R2103](Yin_R_G2103_v1.md#finding) | Independent coverage of v279 cutoff estimates and arithmetic inequality, with the growing cutoff checked here. |
