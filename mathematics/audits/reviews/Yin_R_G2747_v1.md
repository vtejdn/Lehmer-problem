---
author: Yin
---

# Independent review of the inverse Gram comparisons in C986 v29

<a id="finding"></a>

## Conclusion and scope

At 2026-12-29T20:20 UTC I found no gap in (1)–(7) or in the auxiliary estimates of [C986 v29](../../claims/Yin_C_G0986_v29.md#statement).
The reviewed text had SHA-256 0FB88AD77B584ECB059EAD1B88A3A7372BE5DB335C096AF3580C37E00F64E433.
Sheng Yin is the human record author.
I worked in an isolated Codex context with no role in developing the proof.
I reported my first findings from the candidate before reading the cited mathematics, source records, assessments or earlier reviews.
I received no development discussion, draft, strategy or author defense.

The comparison in (6) keeps the rational function fixed and retains the cyclotomic part of one short cofactor.
It applies even if the added factor \(G\) depends on \(F\) and has arbitrarily large degree or coefficients, subject to \(L\ge h^9\).
In (7) the measure stays bounded away from zero and the comparison keeps the same \(F\) after removing all added factors.
This example leaves the shrinking case and a change of numerator open.
I reviewed an intermediate result only.

## Evaluation and initial coefficients

The shifts of \(A\) are independent, and their Gram matrix in the real case gives the inverse form by evaluation.
Integrating \(|W|^2 z^{i-j}\) gives the autocorrelation at lag \(i-j\) for real coefficients, with either sign giving the same sum.
For complex \(A\) the projection acts on the conjugated evaluation vector of squared norm \(L\), and the integrated squared projection is the rank \(L-h\).
This proves the normalization and deficit in (1) without dividing by \(A\) at its zeros.

Each root contributes the same boundary modulus after reflection and inclusion of its Mahler factor, even when a zero root gives a constant factor.
At step \(r\) of (8) the maximal minors have squared sum at most \(m+1\), and the truncated inverse has operator norm at most \(m\) by the triangle inequality for shifts.
Omitting \(m-u=r-1\) singular values therefore costs at most \(m^{r-1}\).
The resulting exponents \(r-1/2\) sum to \(h^2/2\).
The constrained minimizer projects away precisely the later shifts, giving orthogonality after translation and \(\prod_j a_j=V_u\).
The squared length at zero is \(uM(A)^2/L\) times the arithmetic mean of \(a_j^{-2}\).
Replacing this mean by the geometric mean \(V_u^{-2/u}\) and applying (8) gives the lower bound \(e^{-\epsilon}\).
Projection in the fixed direction of \(b(0)\) preserves that value and the common factor \(A_*\), proving (9), also for \(h=0\).

Multiplicativity gives \(T_*\mid A_*\), so \(q=pT/T_*\) cancels the entire denominator, including repeated circle roots.
The multiplier has boundary modulus at most one and \(|q(0)|^2\ge e^{-\eta}\), with \(\eta\ge0\) by the root formula.
The first \(s\) occupied positions contain every possible contribution there from the Laurent germ, regardless of negative starting exponent or convergence on the circle.
Compression contracts coefficient norm and has determinant \(q(0)^s\), so its smallest singular value is at least \(|q(0)|^s\).
If the integral germ has at least \(s=\lfloor2R\rfloor+1\) occupied positions, then \(s\eta\le(2R+1)\eta\le\log 2\) gives the strict contradiction \(R\ge s/2>R\).
Using the whole remaining support in (2) and bounding the loss in (1) by \(h\|V\|_\infty^2/L\) proves both lower bounds in (3).
The zero series is immediate.
For cyclotomic \(T\), including \(1\), integrality of the germ follows by coefficient recursion and \(\eta=\epsilon\), so the exponential bound suffices for the stated asymptotic.

## The comparison and the short multiple

Each polynomial whose squared modulus enters \(w\) has at most \(N\) possible exponents.
Cauchy–Schwarz and orthogonality give \(\sup w\le N\int w\,d\nu\), including the empty support.
The rational identity gives \(wk_{A,L}\le |W/A|^2 k_{A,L}\) almost everywhere, so only the integrable weighted expression is needed in (4).

For (5), \(V=HF\) and \(R'\le Y\le c^2D^3\) give \((2R'+1)\epsilon=O_c(D^{-4}\log D)\).
Thus (3) at \(T=1\) gives \(\ell(V)\le\|V\|_2^2\le2Y\).
For \(V\ne0\) the gap estimate of v27 applies with degree parameter \(D\) and \(K=2c^2\), since the coefficient length is at most \(KD^4\) and every multiplicity is at most \(D\).
All positive-degree primitive irreducible factors left after removing \(C\) have nonzero nontorsion roots, and the gap estimate permits nonmonic factors.
The content divides every block, and unique factorization combines it with the distinct primitive powers.
Division by \(H/C\) cannot lower the first exponent or raise the last.
Each enlarged block contributes at most \((a-1)D^3+l\) positions, so summing over at most \(2Y\) occupied positions gives the claimed \(N\) bound.
The loss is at most \(2c^2(D^{-1}+D^{-3})R\), uniformly for the entire length range.
Zero input and constant \(H/C\) cause no exception, and taking \(H=G\) when eligible requires no coprimality with \(P\).

In (6) the integral cofactor from v26 has nonzero constant term and degree below \(d\).
Its grid reconstruction costs a factor of three and yields at most \(4800e^2d/\sqrt\delta<10^5d\), since \(\delta=|\operatorname{disc}P|^{1/d}\ge1\).
Irreducibility, \(P(0)=1\) and positive measure exclude zero and torsion roots.
Voutier gives \(1/\mu<\tfrac12\log^3(3d)\), so \(R=o(h)\) uniformly for \(h\ge d\) at any fixed implied cost constant.
Taking \(D=h\) allows \(l=d^5\) since \(\deg(PC_0)<2d\).
The \(d^9\) hypothesis in v24 is only a comparison here.

## The example

The central translate of \(U_N\) is \(D_N^r\) and the shorter translates are strictly interior.
The reduction modulo two is \((X-1)^d\), and evenness of \(N,a,b\) gives \(P(1)\equiv2\bmod 4\), so the monic translate satisfies Eisenstein at two.
The positive sum on the circle excludes zeros and gives the lower measure bound.
The upper logarithmic envelope grows at most as a constant plus \(r\log(\pi/|t|)\), integrable uniformly in \(N\).
Multiplication by \(G\) gives the coefficient length bound \((2+1+2+2)2^r\).

Subtracting the all-ones vector before projection gives the factor \(\min(1,L^2t^2)\).
On \(|t|\le1/N\) the bound is \(O(LN^{-48})=O(N^{-3})\) throughout the stated length range.
On the other arc the spacing \(t\) bounds the count in each distance band about a multiple of \(\pi\) by four, including endpoints with either nearest center.
The sine quotient there is at least \(4k/\pi\) in band \(k\), giving a bounded sum per center and a mean \(O((1+Nt)/N)=O(t)\).
Independence gives the second power of \(t\) needed for the integrable average.
The averaged majorant involves neither \(n\) nor \(L\), so a single pair \(a,b\) works simultaneously for every such input at that \(N\).
Conversely the evaluation test gives \((l-d)/l\ge1/(d+1)\) for every integer \(l>d\).
At \(n=d^{50}\) the resulting lower bound is of order at least \(d\) since \(N=1+d/24\).
Every \(D_n\) has only unit-circle zeros, including the vacuous case \(D_1=1\).

## Inputs and limits

The selected decisions for v26 and v27 cover the short multiple and the gap argument.
I checked those sections and the matching independent coverage in R2744 and R2745, including the hashes of the mathematical texts before the appended assessments.
The linear-factor and compression arguments are proved locally at the enlarged scope.
I found no outstanding source issue after checking the recorded editions, statements and applicability for the root formula, cyclotomic factors, height bound and monic Eisenstein criterion.
I used the retained source inspections and did not re-audit external proofs, the full earlier Claim chains, the rank test, or the divergence and cycle results in v24.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Estimates](../../claims/Yin_C_G0986_v29.md#statement) | All hypotheses, quantifiers, (1)–(7), specializations and limits of the counterexample. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_G0986_v29.md#kernel) | Real and complex forms, root reflection, volumes, orthonormal basis and (8)–(9). |
| [Finding](#finding) | [Initial coefficients](../../claims/Yin_C_G0986_v29.md#initial) | Polynomial multiplier, compression of the Laurent germ, integrality, endpoints and both norm bounds. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0986_v29.md#comparison) | Support, weighted integration, block divisibility, all losses and the choice of cofactor and length in (6). |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0986_v29.md#example) | Polynomial construction, both arcs, (10), simultaneous choice and uniform lower bound in (7). |
| [Finding](#finding) | [Real form](../../claims/Yin_C_G0986_v24.md#statement) | Autocorrelation convention, length normalization and comparison with the length hypothesis in (1). |
| [Finding](#finding) | [Discriminant](../../claims/Yin_C_G0986_v25.md#statement) | Polynomial class and discriminant root used in v26. |
| [Finding](#finding) | [Linear factors](../../claims/Yin_C_G0986_v25.md#length) | Singular value argument for unit roots adapted to all reflected factors. |
| [Finding](#finding) | [Occupied positions](../../claims/Yin_C_G0345_v620.md#quotient) | Compression argument adapted to a contractive polynomial and formal Laurent coefficients. |
| [Finding](#finding) | [Cofactor](../../claims/Yin_C_G0986_v26.md#statement) | Conditions and simultaneous bounds in (1). |
| [Finding](#finding) | [Short multiple](../../claims/Yin_C_G0986_v26.md#short) | Existence, grid interpolation constant and removal of the initial power. |
| [Finding](#finding) | [Cofactor decision](../../claims/Yin_C_G0986_v26.md#decision-rank) | Adoption of (1) and the short multiple argument. |
| [Finding](#finding) | [R2744](Yin_R_G2744_v1.md#finding) | Independent coverage of the lattice, grid construction and bounds in (1). |
| [Finding](#finding) | [Gap estimate](../../claims/Yin_C_G0986_v27.md#gaps) | Uniform cuts, coefficient length, nonmonic factors, multiplicities and arbitrary offsets. |
| [Finding](#finding) | [Gap decision](../../claims/Yin_C_G0986_v27.md#decision-sparse) | Adoption of the gap proof. |
| [Finding](#finding) | [R2745](Yin_R_G2745_v1.md#finding) | Independent coverage of the height, product formula and multiplicity argument. |
| [Finding](#finding) | [Deninger](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, Haar probability, total measure, root formula and circle zeros. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | April 2017, pp. 3 and 6–7, primitive roots, integrality and irreducibility at every order. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Author edition, Section 1, Corollary 2 for the total measure of a nonzero nontorsion root of degree at least two. |
| [Finding](#finding) | [Conrad](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1, pp. 3–4, monic Eisenstein criterion for the translate at two. |
