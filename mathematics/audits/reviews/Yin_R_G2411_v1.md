---
author: Yin
---

# Independent review of the scaled derivative bound for clustered inverse pairs

## Finding

I found no mathematical gap in [C944 v25](../../claims/Yin_C_G0944_v25.md#statement) at the input scopes below.
Both choices of $W$ give (2) for each fixed positive odd $k$, and each stated sufficient condition gives the indexed independence in (1).
The estimate retains the loss $\log C$.

I completed this intermediate review at 2026-12-27T22:37 UTC for Sheng Yin (Yin) as a delegated Codex reviewer in a fresh isolated context.
I had no role in developing the proof.
I checked the entire 12,380-byte working candidate `mathematics/claims/Yin_C_G0944_v25.md` with SHA-256 `D7D4A23BB175304C0610A8F41AC6A51944D834B846C7F47ED8232B0222A096C2`.
I first read the candidate and the mathematical passages of its inputs with assessment histories and selectors withheld.
I formed my initial findings before checking the fixed decisions, earlier findings, bindings and source evidence.
I used no development dialogue or author defense.

### The two numerators

The linear polynomial $A$ has nonzero constant term and stays irreducible on inverting the variables, also over $\overline{\mathbb Q}$.
Inversion gives the same conclusion for $B$.
Matching the coordinate minima would translate the support of $B$ by the all-ones vector, placing that vector in the support of $A$, which is impossible in dimension at least two.
Since $A$ is prime and divides no monomial, divisibility of $P_n$ in the Laurent ring would force ordinary divisibility and hence equality of all $n_i$.
Modulo $A$ the residue of $Q$ is $P_n B$, and modulo $B$ it is $P_n^* A$.
Both are nonzero, proving (4).

Only the diagonal contributes to the constant coefficient $2\sum_i n_i a_i^2$.
It is at least $N\exp(2L)$ eventually by taking an index with largest coefficient.
Every coefficient of $Q$ has modulus at most $2r^2N\exp(2L)$, with the corresponding bound using $\lVert v\rVert_\infty$ for $Q_v$.
This proves (5) and the asserted content bound.
The supports of $A,B,Q,Q_v$ lie in a fixed box, so (1) excludes a zero evaluation of any of these nonzero polynomials even for moving coefficients.

At the given point the root equation yields $-\epsilon/y=yA/B$, whence $U=2Ay$, $D_v=yQ_v/B$ and $R=yQ/B$.
In particular the two allowed numerators are nonzero on the required tail.
Write $m=(k-1)/2$.
For the first quotient the factor $y^{k-1}$ in $2^k A^k B y^{k-1}/Q$ equals $(-\epsilon B/A)^m$.
For the second quotient we have
$$
\frac{(U^2D_v)^k}{R}
=(-4\epsilon AB)^k\,(-\epsilon B/A)^m
       \frac{Q_v^k}{B^{2m}Q}.
$$
Thus the powers of both $A$ and $B$ are $m+1$ in each case.
The respective scalar factors are $2^k(-\epsilon)^m$ and $(-4\epsilon)^k(-\epsilon)^m$, including when $k=1$.
As a check, $v=\mathbf 1$ gives $Q_v=2AB$ and the second formula becomes the first at exponent $3k$.
Equation (4) and the additional coprimality in the second case exclude every nonunit common Laurent factor with $Q$.

### Integer scales and coefficient recovery

The positive contents of $M$ in (6) are exactly $2^k$ and $4^k(C')^k$ respectively.
Indeed $A$ and $B$ are primitive by the joint gcd assumption.
For each prime the reductions of primitive Laurent polynomials have nonzero product in the Laurent domain over the residue field.
This verifies the multivariate content calculation directly, extending the single-variable formulation of Hun74, Lemma III.6.11, pp. 162–163.

Translation by one monomial preserves the coefficient lists and leaves at least one exponent zero in each base variable across the two lists together.
The lists occupy different $Z$-degrees, so they cannot cancel even at equal base exponents.
A polynomial common factor of the translated coefficients would be a unit in the Laurent ring and hence a scalar times a monomial.
The zero minima exclude every nonconstant such factor.
Primitivity in $Z$ over $\mathbb Q[\boldsymbol X]$ and degree one over its fraction field now give irreducibility.
Every partial degree remains bounded since translation preserves widths and $r,k$ are fixed.

The exact integer content is $\gcd(qC,J\operatorname{cont}M)$.
At $p\mid q$, coprimality of $J,q$ and $2C'\mid J$ make the second entry a $p$-unit.
At $p\nmid q$ the first entry has valuation $v_p(C)$.
Hence the content divides $C$, with equality if $C\mid J$.
That additional choice is feasible, for example with $J=\operatorname{lcm}(2C',C)$ and $q=1$.
The $Z$-coefficient retains norm $q\lVert Q\rVert_\infty$, so removing the common integer content gives
$$
h_{\rm pr}(G)\ge \log q+\log N+2L-\log C.
$$

I used the normalization $h(\alpha)=m(P_\alpha)/[\mathbb Q(\alpha):\mathbb Q]$ of Smy08 U001, including finite places.
Clustering gives $h(x_i)=o(N)h(\beta)=o(L)$.
Each nonzero term of $D_v$ has height at most $L+\log\max(2,\lVert v\rVert_\infty)+Nh(\beta)$ before summation over the two signs and the indices.
The same estimate applies with $v=n,\mathbf 1$.
The fixed sum and product bounds, invariance under inversion and $\log(Jq)=O(L)$ thus give $h(z)=O(L)$ for $z=JW^k/(qR)$.

The point $(\boldsymbol x,z)$ survives translation since all base coordinates are nonzero.
Every fixed nonnegative box lies in a fixed box of (1), exactly the required condition over $\mathbb Q$ in C944 v8, (2).
If a polynomial of bounded degrees vanished there without being divisible by $G$, its nonzero resultant with $G$ in $Z$ would give a forbidden base relation of bounded partial degrees.
In the fixed-box estimate of v8, for last degree one and last box limit $D\ge1$, the ratio of evaluation rank to kernel dimension tends to $1/D$ as the base box grows.
The base costs disappear after division by $L$ for each fixed box before taking that limit.
Thus the coefficient on $h(z)$ is one, with only finitely many degree patterns, giving $h_{\rm pr}(G)\le h(z)+o(L)$ and proving (2).

### Proper sections under (3)

The order of $-\epsilon B/A$ along $A$ is $-1$ over $\overline{\mathbb Q}$.
The quadratic in $Y$ is therefore irreducible over the rational function field, primitive over the Laurent base and prime after inverting $Y$.
The coordinate change has inverse $Z_i=X_iY$ for $i<r$ and $Z_r=Y$.
It takes the equation to $Y$ times (7).
A nonzero relation in the ratios has $Y$-width zero in the original coordinates, while any nonzero multiple of the quadratic has width at least two by additivity.
Consequently the relation gives a proper cut on the irreducible torus hypersurface whenever they meet.

On a failing subsequence take a fixed integer box radius $b$ and rational coefficients for a nonzero relation at each input.
The exponents in the $Z$ variables are $(u,-\sum_i u_i)$.
Multiplying by $(Z_1\cdots Z_{r-1})^b Z_r^{(r-1)b}$ gives degree $2(r-1)b$, and multiplying (7) by $\prod_i Z_i$ gives degree $r+1$.
Extra coordinate factors have no torus zeros.
Rationality places every conjugate on both equations, and a row pairing to one with $n$ recovers $\gamma$ from $\gamma^n$.
This gives $d$ distinct points.

For an integral component of dimension $s>0$ take its closure in the stated projective embedding.
A form of positive degree $a$ whose restriction to the dense torus part is not identically zero acts injectively on the homogeneous coordinate ring.
The Hilbert polynomial difference $P(t)-P(t-a)$ has leading coefficient $a\deg(V)/(s-1)!$.
Minimal primes of this nonzero principal ideal have height one, and their multiplicities are positive.
Thus the surviving reduced components have dimension $s-1$ and sum of degrees at most $a\deg(V)$, including after discarding boundary components.
The first two equations therefore leave total degree at most $2(r-1)(r+1)b$ in dimension $r-2$.

Primitivity gives the perpendicular lattice covolume $\lVert n\rVert_2$ by completion with the pairing row.
In the induction of C901 v622 a shortest vector is primitive, and the projected covolume is divided by its length.
The reduced lifts have parallel part at most half the shortest length, so their lengths are at most $2/\sqrt3$ times their projected lengths.
This gives an integral basis with product of lengths $O_r(N)$.
Unimodular completion makes the common character locus exactly $T^n$.
Its intersection with (7) is finite since the $2r$ exponents of $f$ are distinct.

On each positive-dimensional descendant some character equation therefore cuts properly and preserves every designated point there.
Its cleared degree is at most $\lVert t_i\rVert_1\le B_i$, and its index cannot recur on that branch.
Dividing degrees by the product of bounds already used makes the sum over children at most the parent weight, even for different choices on different components.
Each terminal point uses at most $r-2$ indices, omitting a factor at least $d^\rho$ by (3).
The number of points counted with repetitions is thus $O_{r,b}(N/d^\rho)=o(d)$, contradicting the orbit size.

### Three pairs and source limits

For fixed integer $b$ multiply a putative relation by $x_1^b x_2^b$ to place its indices in $[0,2b]^2$.
Equality of two weights for the steps $g(n_1-n_3),g(n_2-n_3)$ lets us cancel $g>0$.
The nonzero index difference $w$ then gives the perpendicular row $(w_1,w_2,-w_1-w_2)$ of maximum norm at most $4b$.
Eventually $\nu(n)>4b$, so each occupied weight has exactly one index.
C901 v628, (2) applies with $E=\mathbb Q$, $e=1$, both phases one and bound $2b$, since the total measure of $P_\alpha$ eventually falls below $\kappa_{2b,1}$.
Its coefficient sum at each weight is therefore a single coefficient and must vanish.
This proves indexed independence even with varying $g$, signed steps and unrestricted rational coefficients.
The threshold is nonexplicit and the small measure assumption is on $\alpha$.

I matched the mathematical bodies of C944 v8, C901 v622, C345 v1000 and C901 v628 through the last text line with one final LF to the digests in R2374, R2375, R2343 and R2402 respectively.
I checked the selected decisions and used the findings only for the indicated interfaces.
The section calculation above is direct.
For attribution I used the Vak25 edition note and the statement check recorded in the C345 v1000 decision for Exercise 18.6.J on p. 520 of the 21 October 2025 draft.
R2343 checked the degree argument and edition note, and the statement check comes from the subsequent decision.

I accept the two-direction input at the scope of R2402, which checked the needed local formulas of C345 v965 directly after identifying an earlier digest discrepancy.
The arithmetic Jacobian inequality (J) in Ope26u is used at statement and applicability depth without a separate challenge comparison for (J).
For Nguyen-Dang, Hexagon 2612.05226v1, Theorem 2.1, R2337 uses a sufficient direct covering bound and the Witt specialization checked in R2334.
The latter relies on the reported external build and kernel checks, their trusted foundations and faithful correspondence of the export to the Ser26 release.
The intermediate declarations lie outside the direct challenge targets, and reference traversal alone supplies no type check.
I used the cited local source evidence without reopening private originals, rechecking the transitive proofs or running a proof assistant.

The choice of a suitable $v$, contact upper bounds and the discriminant comparison at primes dividing $C$ remain separate questions.
This finding makes no Task or adoption decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C944 v25 statement](../../claims/Yin_C_G0944_v25.md#statement) | I checked both alternatives, the sequence quantifiers, the scales in (2) and the two sufficient conditions for (1). |
| [Finding](#finding) | [C944 v25 motivation](../../claims/Yin_C_G0944_v25.md#origin) | I distinguished the two numerator choices and the two ranges for the independence tests. |
| [Finding](#finding) | [C944 v25 Laurent identities](../../claims/Yin_C_G0944_v25.md#algebra) | I checked (4)–(6), both signs, nonvanishing and both numerator gcds. |
| [Finding](#finding) | [C944 v25 height estimate](../../claims/Yin_C_G0944_v25.md#height) | I checked translation, primitivity, exact content, coefficient norms and the use of degree one. |
| [Finding](#finding) | [C944 v25 proper sections](../../claims/Yin_C_G0944_v25.md#independence) | I checked geometric irreducibility, degree bounds, conjugate survival and the product on each branch. |
| [Finding](#finding) | [C944 v25 three pairs](../../claims/Yin_C_G0944_v25.md#three) | I checked the translation, absence of index collisions and the specialization of the two-direction criterion. |
| [Finding](#finding) | [C944 v25 scope](../../claims/Yin_C_G0944_v25.md#limits) | I checked the retained source qualifications and the limits of the lower estimate. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I used the primitive minimal polynomial, total measure and absolute height conventions of the recorded arXiv v2 edition. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | I checked the recorded single-variable lemma against the reduction modulo primes for the Laurent products. |
| [Finding](#finding) | [C944 v8 (2)](../../claims/Yin_C_G0944_v8.md#statement) | I matched the field, degrees, base hypothesis and heights with the coefficient estimate. |
| [Finding](#finding) | [C944 v8 evaluation](../../claims/Yin_C_G0944_v8.md#evaluation) | I checked the box rank and the comparison of complementary minors. |
| [Finding](#finding) | [C944 v8 local bounds](../../claims/Yin_C_G0944_v8.md#volume) | I checked the local shift bounds and the bounded coefficient extraction cost. |
| [Finding](#finding) | [C944 v8 specialization](../../claims/Yin_C_G0944_v8.md#kernel) | I checked the fixed-degree resultant and the order of limits at last degree one. |
| [Finding](#finding) | [C901 v622 lattice basis](../../claims/Yin_C_G0901_v622.md#basis) | I checked projection, reduced lifts, covolume and the exact common character locus. |
| [Finding](#finding) | [C901 v622 component count](../../claims/Yin_C_G0901_v622.md#cuts) | I checked the proper cuts, branch weights and unused factor with the present orbit and degree bounds. |
| [Finding](#finding) | [C345 v1000 projective sections](../../claims/Yin_C_G0345_v1000.md#cuts) | I checked the Hilbert polynomial difference and the degree bound on the torus. |
| [Finding](#finding) | [Vak25 draft](../literature/Vak25/readme.md#edition) | I checked the edition identification and correspondence of printed and PDF page 520. |
| [Finding](#finding) | [C345 v1000 attribution](../../claims/Yin_C_G0345_v1000.md#decision-width-and-prescribed-residue) | I checked the recorded inspection of the statement of Exercise 18.6.J. |
| [Finding](#finding) | [C901 v628 (2)](../../claims/Yin_C_G0901_v628.md#statement) | I checked the uniform threshold for a rational relation on the translated box with trivial phases. |
| [Finding](#finding) | [C901 v628 weights](../../claims/Yin_C_G0901_v628.md#coefficients) | I checked the coefficient grouping and invariance under a common shift. |
| [Finding](#finding) | [C901 v628 source limits](../../claims/Yin_C_G0901_v628.md#scope) | I retained the nonexplicit threshold and the verification limits on the three cited inputs. |
| [Finding](#finding) | [C944 v8 decision](../../claims/Yin_C_G0944_v8.md#decision-height-at-a-dependent-coordinate) | I matched the selection of (2) to the reviewed specialization. |
| [Finding](#finding) | [C901 v622 decision](../../claims/Yin_C_G0901_v622.md#decision-shape-on-five-powers) | I matched the selected basis and proper intersection arguments to the reused steps. |
| [Finding](#finding) | [C901 v628 decision](../../claims/Yin_C_G0901_v628.md#decision-two-arithmetic-directions) | I matched the selected criterion to its review and qualifications. |
| [Finding](#finding) | [R2374](Yin_R_G2374_v1.md#finding) | I matched the reviewed input and the check of the coefficient bound through (2). |
| [Finding](#finding) | [R2375](Yin_R_G2375_v1.md#finding) | I matched the reviewed input and the lattice and section checks. |
| [Finding](#finding) | [R2343](Yin_R_G2343_v1.md#finding) | I matched the reviewed input, section proof and boundary of the source inspection. |
| [Finding](#finding) | [R2402](Yin_R_G2402_v1.md#finding) | I checked coverage of the specialization criterion, the digest qualification and the scope of external evidence. |
| [Finding](#finding) | [Ope26u U001](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the recorded evidence level for the intermediate Jacobian inequality. |
| [Finding](#finding) | [ND26 inspections](../literature/ND26/readme.md#independent) | I checked which findings cover the asymmetric height estimate and its Witt input. |
| [Finding](#finding) | [R2337](Yin_R_G2337_v1.md#finding) | I checked the scope of Theorem 2.1, the independent covering calculation and the reliance on R2334. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the recorded release, solution export and limits of the reference traversal. |
| [Finding](#finding) | [R2334](Yin_R_G2334_v1.md#finding) | I checked the recorded scope of the Witt specialization and the limits of the external checks. |
