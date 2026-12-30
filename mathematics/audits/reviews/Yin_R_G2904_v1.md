---
author: Yin
---

# Discriminant loss and absolute residues after adjoining cyclotomic factors

## Finding

At 2026-12-30T15:07 UTC I found no mathematical gap in the full [C933 v235 statement](../../claims/Yin_C_G0933_v235.md#statement) or its proof of (1) through (10).
I checked the entire working file with SHA-256 `DECBD197CB1001794E70ABD97AB35054109215E9D900C19264AC263FD5CF4F1A`.
Sheng Yin is the human record author.
I worked in a separate context as an independent Codex reviewer and took no part in developing the proof.
I received the fixed candidate, the assignment and its scope, including the record hypotheses.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld.
I then checked the input decisions, applicable review passages and retained source evidence.
I received no proof dialogue or defense.
This finding covers the intermediate Claim alone.

### Polynomials, weights and signs

For monic $P$ the positive measure forces $d>0$, and the unit constant term makes every root and its inverse integral.
No power of a nontorsion root is torsion, so $T$ is squarefree and all the comparisons with cyclotomic roots involve disjoint lists.
The powered lists are Galois invariant and have monic integral polynomials with unit constant term.
For each selected prime the ordered product of the divided differences $(x^p-y^p)/(x-y)$ over distinct roots of $P$ is a nonzero rational algebraic integer.
Its modulus is $\Delta(P_p)/\Delta(P)$, which gives (8) together with $\log^+|x^p|=p\log^+|x|$.
These steps allow reducible $P$ and common roots of $P$ and $P_p$.

In (5) the integral over the common half-line gives the kernel exactly, and the positive minimum depth on each finite list ensures absolute convergence of the series.
Concavity gives $1-\exp(-2t)\ge (1-\exp(-2))t\ge t/2$ for $0<t\le1$.
For distinct roots the difference of the two squared moduli is $(1-r)(1-r|\xi|^2)\ge0$, and $|1-\xi|=|z-y|\exp(-\max(x_z,x_y))$.
The resulting upper bound for the negative logarithm has the stated sign.
Extending the nonnegative depth and radial bounds to all ordered pairs costs at most $\sum_i w_i^2d_i$ and $2W\sum_i w_i m(F_i)$ respectively.
The diagonal and depth together contribute at most $\sum_i w_i^2d_i\log(2\exp(1)W/w_i)$.
Subtracting the internal log discriminants yields the exact $A(F_i)$ and logarithm in (5), with each cross term counted twice.
The squared Vandermonde volume is at most $r^r\exp(2(r-1)m(F))$, proving (6) also at $r=1$.
Only the cyclotomic deficits and the adjusted $A_+=A(P)+2d\mu$ need be nonnegative here.

### Powered cyclotomic layers

At order $m$ the order $pm$ contributes $p-1$ lifts per primitive image if $p\nmid m$ and $p$ otherwise.
This counts the reduced residues among the $p$ lifts, including $m=1$.
Only in the first case can order $m$ itself contribute another lift.
Thus $U'_p$ has degree at most $e/(p-1)$, and layers $2$ through $p-1$ have precisely its roots when it is nonempty.
An overlap or a full fiber can give a further layer at $p$.
For $e>0$ the input to v232 (1) is the squarefree monic unit polynomial $U$ with exponent $p$, including the case of zero measure.
The inverse Vandermonde matrices in the fibers give the triangular determinant with a nonzero integral remainder minor.
The radii here are one, and concavity of entropy bounds the average log fiber size by the entropy of the layer proportions.
Multiplication by $e$ gives $A(U)\ge\sum_h A(F_h)$.
Discarding the other nonnegative layer costs gives $(p-2)A(U'_p)\le A(U)$.

The first layer polynomial $W_p$ contains every powered image once.
Both $W_p(X^p)/U(X)$ and $UU'_p/W_p$ are monic integral polynomials with torsion roots, allowing the constant one.
Their absolute resultants with $P$ and $P_p$ respectively are positive integers.
Evaluation gives $R(P,W_p(X^p))=R(P_p,W_p)$, proving (7) even when $U$ and $U'_p$ overlap.
The same nonzero integer argument gives the lower bound in (1) and permits dropping the mutual terms for distinct selected powers.

### Uniformity in the two degrees

Thinning to $k=\lceil c\mu^{-2/3}\rceil$ preserves the hypotheses for sufficiently small $\mu$.
For $e>0$ the weights $1,\sqrt k$ and division by $k\sqrt k$ give the coefficient $1/\sqrt k$ on both deficits in (9) after using (8) and $A_+$.
The radial cost is at most $4(\sqrt k d+e)Y\mu$.
Factoring $k$ out of $k+\sqrt k e/d$ and bounding $1+\sqrt k d/e$ by $\sqrt k(1+d/e)$ leave logarithmic costs bounded by $d\log(1+e/d)+e\log(1+d/e)\le e+d$ beyond the terms of order $(d+e)\log(2k)$ before division by $\sqrt k$.

For $e_p>0$ we have $p e_p\le2e$ and $pA(U'_p)\le2A(U)$ once $p\ge5$.
With weights $1,\sqrt p$, division by $\sqrt p$ gives radial cost $2\mu(\sqrt p d+p e_p)$.
Before division the first logarithm costs $O(d+\sqrt p e_p)$.
For the second use $1+d/(\sqrt p e_p)\le\sqrt p(1+d/(p e_p))$, which leaves at most $d$ beyond $O(p e_p\log(2p))$.
This proves (10) uniformly even for unbounded or vanishing $e/d$.
When $U'_p=1$ the left side vanishes and the indicated upper bound can be taken nonnegative.

Averaging (7) uses (9) once and the average of (10).
The reciprocal square roots are $O_c(\mu^{1/3})$, both logarithms of twice the parameters are $O_c(L)$, and $\sqrt k Y\mu=O_c(L)$ while $\sqrt p\mu=O(\mu^{2/3}\sqrt L)$.
Thus a common positive constant depending only on $c$ bounds the loss by that constant times $\mu^{1/3}(A_++A(U)+eL)+dL$.
Replacing $A_+$ by $A(P)$ costs $2d\mu^{4/3}$ inside this expression.
The resulting expression without the adjustment is at least $d(L-2\mu^{4/3})$, so this cost is absorbed uniformly.
This also justifies fixed choices of the two loss constants in (2) when $A(P)<0$.
The identity follows from $\Delta(T)=\Delta(P)\Delta(U)\exp(2R(P,U))$ for $e>0$.
When $U=1$ the cross term and both mixing terms vanish, $A(1)=0$, and (1) and (2) follow from (6) without evaluating $E(1)$.

### Full power degrees and residues

In the irreducible case of (3), preservation of degree makes $P_p$ the full separable minimal polynomial, and the distinct positive measures $p\mu$ separate the powers.
At modulus one, subtracting the two prime counts in Ked07 with error exponent two gives $(1+o(1))Y/\log Y$ primes since the integral over $[Y,2Y]$ has this asymptotic.
As $\log Y=2L/3+\log L$, the count is $(3/2+o(1))\mu^{-2/3}$ and one can use $c=1$ eventually.

I checked the required case of v233 (1) directly in its weighted estimate (8) with $x=1/\mu$ and all relative degrees one.
For its integer $k=\lfloor\epsilon x^{1/3}\rfloor$ with small fixed $\epsilon$, one can select weight $k^2/2\le W\le k^2$.
The Frobenius congruence gives a factor at least $p^d$ in each base resultant, and the squared simultaneous minor gives $2kW\log Y$ after normalization by $d$.
Sampling $dk^2$ points in $dk$ consecutive groups leaves $O(k^3)$ after division by $d$, since the factorial cancels the group count logarithm and the total angular span is at most $2\pi$.
The evaluation row bound gives coefficient $k^2+W\le3W$ on $E(P)$.
In units of $kWL$ the logarithmic and sampling errors are $O(1/k+1/L)$ and the larger radial bound is $8(1+k)x^{-1/3}$, eventually below $1/4$ for $\epsilon\le1/100$.
This yields $A(P)\gg d\mu^{-1/3}L$ with an absolute constant.

Relative to $A(P)+A(U)$, (1) now costs $O(\mu^{1/3}+(e/d)\mu^{2/3})$, which tends to zero throughout the stated range.
Both mixing terms are nonnegative, so division by $N$ proves the lower bound in (3).
The smaller range gives $N/d=o(\mu^{-1/3}L)$ and hence divergence.
For strict records below $\log 2$, the bounds on the leading and constant coefficients and the exclusion of zero roots force both coefficients to have modulus one, and additivity excludes a proper factorization.
Positive measure then excludes torsion.
For any degree drop to $K=\mathbb Q(\alpha^n)$, the extensions of each embedding of $K$ have common modulus on $\alpha$.
The relative norm $\gamma$ therefore has measure $\mu/[K:\mathbb Q(\gamma)]>0$ and degree below $d$, contradicting strict decrease even at equality of measures.

For (4), coprimality makes every residue nonzero, and the product of the absolute derivatives is $\Delta(T)$.
The arithmetic–geometric mean inequality contributes $\log N-\log\Delta(T)/N=E(T)$ in addition to the normalized logarithm of the numerator product.
All Laurent evaluations are integral because the roots are units.
Their product is symmetric and lies in the coefficient field, so in the rational case its modulus is at least one.
For algebraic integer coefficients in a number field $H$, each embedding extends to the splitting field over $H$ and permutes the roots of the rational polynomial $T$.
Averaging the logarithms of the sums over all embeddings, counting both members of each complex pair, adds $\log|\mathrm N_{H/\mathbb Q}(\prod_x B(x))|/(N[H:\mathbb Q])\ge0$ to the lower bound.
This includes unit products, negative exponents and constant nonzero numerators.
The estimate concerns all poles together and leaves open cancellation in a signed sum, the size on the original roots alone and the case of repeated poles.

### Source evidence and scope

I found the cited sources sufficient at the indicated interfaces.
The mathematical bodies of v232 and v233 before assessment history, with one final newline, match the hashes in [R2816](Yin_R_G2816_v1.md#finding) and [R2817](Yin_R_G2817_v1.md#finding).
I checked the record argument against [R1890](Yin_R_G1890_v1.md#finding) and the [norm calculation](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent).
The latter's [earlier check](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) was a self-review.
The argument for (3) uses only primes preserving the degree and requires no reciprocity assumption.
The comparison with C904 v330 uses its bounded joint height and its bound on the combined finite and normalized residue cost for the degree consequence.
C933 v223 treats repeated factors at finite length under its own hypotheses.
Both comparisons supply context only.

I used the retained source inspections for the two polynomial conventions and accepted the cited rational cyclotomic theorem and modulus-one prime estimate at statement scope.
I did not inspect the original source proofs or infer an effective prime threshold.
This review makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and comparisons](../../claims/Yin_C_G0933_v235.md#origin) | I checked the roles of the evaluation, finite Gram and layer comparisons. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v235.md#statement) | I checked every hypothesis and conclusion in (1) through (4), the constant conventions and both ranges for the added degree. |
| [Finding](#finding) | [Weighted comparison](../../claims/Yin_C_G0933_v235.md#weights) | I checked positivity, convergence, all diagonal and ordered pair contributions in (5) and the sign bound (6). |
| [Finding](#finding) | [Powered roots](../../claims/Yin_C_G0933_v235.md#layers) | I checked all image multiplicities, the two monic divisibilities and the discriminant ratio in (7) and (8). |
| [Finding](#finding) | [Two choices of weights](../../claims/Yin_C_G0933_v235.md#comparison) | I checked (9) and (10) for arbitrary degree ratios, empty factors, the average and both loss estimates. |
| [Finding](#finding) | [Full orbits and residues](../../claims/Yin_C_G0933_v235.md#records) | I checked the prime count, relative errors, divergence, applicability to records and the two versions of (4). |
| [Finding](#finding) | [C904 v330](../../claims/Yin_C_G0904_v330.md#statement) | I checked the scope of the comparison with bounded joint height and normalized residue cost. |
| [Finding](#finding) | [C933 v223](../../claims/Yin_C_G0933_v223.md#statement) | I checked the finite Gram comparison allowing repeated cyclotomic factors under its stated power hypotheses. |
| [Finding](#finding) | [C147 v272](../../claims/Yin_C_G0147_v272.md#proof) | I checked the positive kernel in (7) and its use for the logarithmic distance bound. |
| [Finding](#finding) | [C933 v234](../../claims/Yin_C_G0933_v234.md#weights) | I checked the variable depths and the extension of the ordered sums to unequal degrees in v235. |
| [Finding](#finding) | [C933 v232 (1)](../../claims/Yin_C_G0933_v232.md#statement) | I checked applicability to a squarefree cyclotomic product of positive degree at exponent $p$. |
| [Finding](#finding) | [C933 v232 determinant](../../claims/Yin_C_G0933_v232.md#columns) | I checked the triangular factorization and the positive integral minor. |
| [Finding](#finding) | [C933 v232 entropy](../../claims/Yin_C_G0933_v232.md#entropy) | I checked the fiber bound and the sign of the entropy difference after multiplying by the degree. |
| [Finding](#finding) | [C933 v233 (1)](../../claims/Yin_C_G0933_v233.md#statement) | I checked the absolute lower bound for the irreducible units with all power degrees preserved. |
| [Finding](#finding) | [C933 v233 (7)](../../claims/Yin_C_G0933_v233.md#powers) | I checked the conversion from row Gram determinants to the discriminant deficit. |
| [Finding](#finding) | [C933 v233 (8)](../../claims/Yin_C_G0933_v233.md#weights) | I checked the prime weight and all error scales when the relative degrees are one. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strictness against all lower degrees, irreducibility, the unit condition and preservation under every positive power. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the multiplicity in (17) and (18) used in the strict record argument. |
| [Finding](#finding) | [C933 v197 powers](../../claims/Yin_C_G0933_v197.md#powers) | I checked the integer basis determinant and the selected columns for full power degrees. |
| [Finding](#finding) | [C933 v197 (4)](../../claims/Yin_C_G0933_v197.md#arithmetic) | I checked the Frobenius factors and the simultaneous determinant at relative degree one. |
| [Finding](#finding) | [C933 v197 (5)](../../claims/Yin_C_G0933_v197.md#lengths) | I checked the sampling bound at $u=k^2$ used in v233. |
| [Finding](#finding) | [C933 v178 determinants](../../claims/Yin_C_G0933_v178.md#inputs) | I checked the equality between the shift and remainder determinants used in sampling. |
| [Finding](#finding) | [C933 v178 (5)](../../claims/Yin_C_G0933_v178.md#powers) | I checked the monic product basis for the repeated first block and simple later blocks. |
| [Finding](#finding) | [C933 v178 (6) to (8)](../../claims/Yin_C_G0933_v178.md#sample) | I checked the Fourier expansion, group probabilities and factorial estimate before specializing lengths. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, leading coefficient, multiplicities and unit circle roots in the one-variable formula of arXiv v1. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked monic evaluation with multiplicities and the absolute resultant convention in Section 2 of arXiv v1. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Lemma 5.9 and Theorem 5.10 on pages 83–84 for all primitive roots over the rationals. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked Theorem 4 on page 3 of the spring 2007 edition at modulus one at both endpoints. |
