---
author: Yin
---

# Root orders, interval maxima and cyclotomic multiples in C1020 v5

## Finding

At 2027-01-01T02:41 UTC I found no mathematical gap in (1)–(6) or their supporting arguments in C1020 v5.
The exponential upper bound in (3) rules out the uniform lower bound in v4 when $m=o(N)$.
For the trace construction the stated count of distinct compact roots suffices for the common cyclotomic multiplier, including for varying $B$ and bounded $a$.

I conducted this isolated independent review as a separate Codex agent for Sheng Yin and had no role in proof development.
I reviewed the entire working file `mathematics/claims/Yin_C_G1020_v5.md` at SHA-256 `2E05FEB217DE434F98A542C3EA73780BFF7A206B4BDC9087F9D7B93E0EE8F79B`.
I received the objective, fixed input, scope, startup facts and requested checks.
I formed my initial findings from the candidate and the mathematical portions of its cited Claims, including the working proof of C1020 v4, with assessment histories withheld.
I then checked the applicable decisions, the proof placed after the history in C262 v2, prior findings including R3132 and the cited local source evidence.
I used no development dialogue, drafts or author defenses.
This review concerns an intermediate Claim and gives no Task verdict.

### The random path and the discriminant

A monic integral polynomial with all roots on the circle has total logarithmic measure zero and nonzero constant term.
Kronecker's criterion and cyclotomic irreducibility give whole primitive orbits with constant integral multiplicities, including the missing orbits with multiplicity zero.
The choice of $M$ requires only $m(M)>0$.

For a prime divisor $p$ of $M$ with $p^h$ exactly dividing $M$, the probabilities $\varphi(p^i)/p^h$ sum to one and give mass $1-1/p$ at $h$.
Independence gives final mass $\varphi(e)/M$ at $e$.
At a step changing the divisor from $f$ to $e$, the exponents above $p$ are already fixed by $e$, the exponent at $p$ is drawn now and those below $p$ are still maximal.
Thus the probability of this transition is
$$
 \frac{\varphi(e)}{M}
 \prod_{\substack{q\mid M\\q<p\\q\ {\rm prime}}}(1-1/q)^{-1}.
$$
Each such pair occurs at a single step because $f/e$ determines $p$.
If its multiplicity changes, the squared difference is at least one.
The resultant weight is $\varphi(e)\log p$ also at $e=1$ by the value at one in Lou97.
The sign for orders one and two disappears in absolute value.

The dyadic binomial estimate bounds $\sum_{p\le n}\log p$ by $O(n)$, so replacing $\lfloor n/p\rfloor$ by $n/p$ in the factorial bound costs $O(n)$.
After division by $n$, partial summation gives $\sum_{p\le n}1/p\le\log\log n+O(1)$ with coefficient one, since the error integrates against $1/(t\log^2t)$.
The sum of the quadratic remainders in the logarithm of the product is bounded.
Consequently $\log p$ times the product of the smaller maximal probabilities is bounded below absolutely, including $p=2$, since adjoining missing smaller primes can only decrease the product.
The final multiplicity vanishes with probability at least $1-d/M$ and this event requires a change.
Summing the distinct contributions proves (7) by the union bound.
For $M=1$ the path and loss are empty and $1-d\le0$.

For an unordered pair of distinct points of $\mu_M$ the derivative of $z^M-1$ gives the weight $m_\alpha^2+m_\beta^2$ in the sum of the logarithms weighted by the squares.
The internal part of $S_M$ counts the same log distance with weight $2m_\alpha m_\beta$.
Their difference is the squared multiplicity difference, zero within each order, and summing between two orders gives precisely the log resultant times that square.
The outside contribution enters $S_M$ once with positive sign.
Both $W_i$ are integral by the orbit decomposition.
The complementary factor of $W_0$ in $(z^M-1)^k$ has nonzero integral resultant with $W_1$, so multiplicativity gives the upper bound in (8).
One can take $\lfloor k\rfloor$ for this divisibility if a real upper bound is given.
The sum of the outside logarithms for $z^M-1$ is nonnegative, and each positive part is at most $\log 2$, giving (9) with multiplicity.
These identities allow $W_1=1$ and the singleton group.

In the squarefree case the internal contribution is $\log|\operatorname{disc}W_0|$ and the full discriminant counts the cross resultant twice.
The ordinary Vandermonde determinant at $r$ circle roots has squared modulus at most $r^r$ by column lengths, with empty determinant one.
Thus the deficit $\Delta=\log d-d^{-1}\log|\operatorname{disc}W|$ is nonnegative, and the second block contributes at most $d_1\log d$ to the log discriminant.
For $y=M/d\ge1$ the cost $d_0\log y$ is at most $d\log y$.
The resulting $\Delta\ge c_0(y-1)-\log y-2\log 2$ gives $y\ll1+\Delta$ by absorbing $\log y$ for large $y$.
The bound for bounded $y$ follows from $\Delta\ge0$, covering $y<1$ and also $d=1$, where $M$ is one or two.

### Local values, arc lengths and the grid

After removal of the $k_I$ factors, the endpoint log moduli are at least $\log\delta-k_I\log\ell_I$.
Each remaining log chord has second derivative $-1/(4\sin^2((t-t_\beta)/2))$ on the lifted arc, so the endpoint bound persists.
For one sample all factors are removed and the interval has length $2\pi$.
The shortest angular distance $u\le\pi$ gives chord at least $2u/\pi$, so the set with chord below $\ell_I e^{-t}$ has angular length at most $\pi\ell_I e^{-t}$ even on a long arc.
Integration in $t\ge0$ costs $O(\ell_I)$ per restored factor.
Since $\sum_I k_I\ell_I\le2\pi k$, division by $2\pi$ gives the first bound of (2).
The singularities at the finitely many roots are integrable.

At a retained root exactly $k_I-m_\alpha$ factors must be restored.
The chord between distinct members of $\mu_M$ is at least $1/M$ whenever such a pair exists.
For an outside root the geometric sum gives $|1-\beta^M|\le M|\alpha-\beta|$.
The length and separation terms therefore combine to $m_\alpha\log M-k_I\log(M\ell_I)$ before weighting.
Put $h_I=\sum_{\alpha\in I\cap\mu_M}m_\alpha$.
Each outside loss in its arc has total weight $h_I\le k$, giving at most $k d_1\log 2$ by (9).
Replacing $\log(M\ell_I)$ by $\log(1+M\ell_I)$ is safe even on short arcs.
Since $\sum_I k_I=d$, Jensen's inequality with weights $k_I/d$ gives
$$
 \sum_I h_I k_I\log(1+M\ell_I)
 \le k d\log(1+2\pi k M/d).
$$
The sample term is bounded below by $-d\log^-\delta$.
The squared terms now cancel against (8), and the two outside costs together are at most $2kd\log 2$.
Splitting the remaining logarithm using $(1+2\pi k^2)(1+y/k)$ costs $O(k\log(2k))+c_0 y/2$ after multiplication by $k$.
This proves (2) uniformly in all other orders.

The recurrence for $V_N$ gives its stated degree and simple interior zeros.
The lift of $Q$ gives two simple roots per trace and the endpoint factor adds one at each of $1,-1$.
The degree is $2m+2$ and the retained order is $2N$.
Every interval has a positive interior maximum of the absolute value, and reflection puts one simple root in each sample gap, including the two gaps through the endpoints.
For the minimum $L$ of the maxima, (2) gives $N/(m+1)\ll 1+\log^-(2L)$.
Keeping the signed $\log(2L)$ in the integrated endpoint estimate gives $0\ge\log(2L)-O(1)$ by the monic circle root formula.
Thus $\log^+(2L)$ is bounded, so $\log(2L)\le O(1)-cN/(m+1)$ for some absolute $c>0$.
This covers $N=2$, complete grids and the full range of intermediate degrees.

### The trace intervals and the common multiplier

Each positive component of $F$ in $(-2,2)$ has two incident ends and at most two level-one crossings by strict logarithmic concavity.
There are at most $b+2$ incidences because each zero in $[-2,2]$ contributes at most its multiplicity.
The distinct compact roots force equality in both counts.
Both endpoints touch positive components and every interior zero is simple or double.
Each double zero touches two positive components.
Between consecutive positive components there is a double zero or a negative interval with just its two simple ends.
Choosing one crossing per positive component and lifting both ways therefore gives exactly two roots of $W$ per sample gap with multiplicity.
Across each endpoint the only root is the double endpoint root, also for $B=1$.

At each sample $|W|=(4-x^2)|B(x)|=1/(a-x)\ge1/(a+2)$.
With $d=2b+4$ and $k=2$, (2) gives the claimed order bound.
The log mean is zero, so the positive and negative means coincide and (5) follows.

For $(W,1)$ over $\mathbb Q$ all finite coefficient maxima are one and the archimedean term in C904 v284 is exactly $\int\log^+|W|\,d\nu$.
I checked the one-variable argument for the bounded number of terms.
Division by the common analytic denominator bounds the two squared coefficient sums by one each.
On the first independent rows the change is triangular with diagonal $e^{-T(W,1)}$.
Under full column rank $p=2|S|$, the nonzero integer determinant would therefore have transformed modulus at least $e^{-pH}$.
The translate argument captures disjoint masses greater than $\epsilon$ at each enlargement, so the total mass bound gives a bounded set of shifts with at most $3p/4$ exceptional rows.
The product of row norms is at most $2^{p/2}\epsilon^{p/8}<e^{-pH}$ for the stated $\epsilon$.
The resulting rational dependence gives nonzero $U_0,V_0$ with $W V_0=U_0$, since translates of either polynomial alone are independent.
A common monomial shift preserves every torsion multiplicity.
The equality of multiplicities at every torsion point and monicity give $W=C_{U_0}/C_{V_0}$.

In C262 v2, normalizing a minimal rational relation by one root gives a ratio group of order $n$.
For $p^2\mid n$ the extension over $\mathbb Q(\zeta_{n/p})$ has degree $p$, forcing separate vanishing in each residue class and hence only the zero class by minimality.
This contradicts the order $n$.
For squarefree $n$ and $p\mid n$ the degree is $p-1$, so all $p$ sums agree and must be nonzero by the same minimality argument.
This bounds $p$ by the block size, including at $p=2$.

Thus in C345 v330 each consistent system satisfying the block coefficient equations gives a full coset of torsion zeros, and the number of choices depends only on the term bound $s$.
Bézout's identity for the signed exponents puts the right side of the gcd equation in $\mu_{p_s}$, also for nonempty intersections.
The Euler derivative conditions are triangular at nonzero points and the Vandermonde matrix on distinct exponents bounds the multiplicity by $s-1$.
Monomials give no torsion zeros.
Inclusion and exclusion on each layer gives a bounded signed sum for the entire multiplicity function.

A common cyclotomic field contains all the cosets and $\mu_{p_s}$.
Each unit modulo $p_s$ lifts to a unit modulo the common order by prescribing one modulo the additional primes.
Rationality fixes the multiplicity function under these automorphisms.
For $\xi$ of order $h\mid p_s$, the average of the indicator of $z^g=\xi$ is the indicator of exact order $h$ for $z^g$ divided by $\varphi(h)$.
Expanding the latter order condition over divisors of $h$ costs at most $2^{\omega(h)}$ terms, where $\omega(h)$ counts its prime divisors.
This includes $h=1$.
After collecting the indicators of $z^m=1$, the sum of absolute coefficients is bounded in terms of $s$.
Evaluation at a primitive $m$-th root gives the sum of coefficients at multiples of $m$.
Descending through the finite index set therefore gives integer coefficients.
The corresponding signed powers of $z^m-1$ have precisely the prescribed divisor at every finite point and leading ratio one.
Collecting powers for the two complete torsion parts gives (11) exactly, with each coefficient length at most two to the power of the total absolute exponent sum.

### The two Salem estimates

The identities $4-x^2=-(z^2-1)^2/z^2$ and $a-x=-(z^2-az+1)/z$ give
$$
 WV=U,\qquad SV=(z^2-az+1)U-z^{b+3}V.
$$
Thus the same monic cyclotomic product $V$ works for both, and the second length is at most $(a+2)\|U\|_1+\|V\|_1$ in coefficient norm.
Integrality bounds the term counts by these lengths.
Since $F(a)=0$ and $F(a+1)=((a+1)^2-4)B(a+1)>1$, the compact roots leave precisely one trace root in $(a,a+1)$.
For a Salem lift it is $\lambda+\lambda^{-1}$, so $a<\Lambda+\Lambda^{-1}$ by monotonicity.
The degree of $S$ is $2b+6$ and v4 (1) holds with exponent one and term bound depending only on $\Lambda$.

I checked the proof of v4 (2) on the working file with SHA-256 `2025E2837E539ECDAE9D967AD565F23AED858EA166363BA1EE87637A4EB633FA`, which matches R3132.
For the interior estimate the ordered coefficient bound controls the centered positive logarithm of the multiple.
For the full cyclotomic part $C$, the zero mean of $\log|C|$ and the norm bound in C345 v330 give $\int\log^-|C|\,d\nu\le K_s/2$.
Subtracting $\log|C|$ from the centered logarithm of the multiple and dividing by the Salem exponent gives the centered logarithm of $S$.
Adding $m(S)=\log\lambda\le\log\Lambda$ gives (5) of v4.
The linear factor mean for $S(z)-w$ permits passage to smaller radii because the positive part is bounded on the compact products and the mean in $w$ is nonnegative.
On $x_0<r_0<1/\Lambda$ the disk is zero-free and the center log modulus is zero.
The Poisson kernel bound $(r_0+x_0)/(r_0-x_0)$ gives a positive lower bound independent of degree.

For the angle bound the sparse coefficient and multiplicity bounds fix an integral coefficient list along a subsequence.
The eventual kernel of the exponent evaluations is saturated and finitely generated, and the coordinate evaluating to one is primitive in the free quotient.
This gives the divergence in v4 (6) and eventual separation of the monomials of each fixed Laurent factor.
The unit end coefficients and unique factorization allow selection of a primitive irreducible factor carrying $S_j^f$ for fixed $f$.
A positive proportion of cyclotomic degree in that factor would give an entire torsion coset of size comparable to its degree $D_j$.
Averaging over the coset eliminates singleton residue classes.
The bounded integer ratios of differences to the coset size can be fixed along a subsequence.
Cross multiplication and divergence then put all within-class differences on one primitive line.
The common torsion zero of the block polynomials gives a nonunit cyclotomic divisor along this line, contradicting the Salem factor by irreducibility.
Hence $D_j\sim f d_j$.

The two extreme coefficient polynomials have log measure $f\log\lambda_*$ by disk comparison for the forward and reversed limits, including escape of the interior roots when $\lambda_*=1$.
Lawton's specialization theorem gives the same measure for the Laurent polynomial since every bounded nonzero relation is eventually excluded.
Both nonnegative root contributions to the section means consequently vanish almost everywhere.
Continuity of the coefficient bounds and irreducibility exclude a common extreme zero, and disk comparison excludes exceptional roots off the circle.
On the annulus the holomorphic power sums for roots and reciprocals satisfy the stated boundary bounds.
Interpolation and the uncancelled poles of their generating functions give (11) of v4 even at multiple roots.
The two disk homotopies start at nonzero constants and keep the boundary free of zeros, giving (12) there.

The diverging gaps place $n_j-L_0v$ and $J_jv-n_j$ in the cone and $J_j=O(d_j)$.
The substitutions in (12) give the bounds $r^{c-L_0}\le |u|\le r^{-c-J_j}$.
The squarefree product over $\mathbb C(x)$ leaves finitely many exceptional parameters, and disjoint root disks allow a continuous root to be followed backwards through each exceptional parameter from the prescribed final root.
Division by the negative radial variable yields $-c-J_j\le\phi'\le c-L_0<0$ on regular arcs.
Summing by continuity forces a strictly positive initial argument tending to zero if $d_j\theta_j\to0$, impossible for a fixed finite root set.
This verifies the use of the degree after cyclotomic division in (6).

### Source evidence and limits

I accept the statements at the editions and locators in the source records bound below for the indicated uses.
I used Kronecker's criterion with the clarification in the Smy08 audit that the wording on page 322 of v2 must allow products with repetitions.
Only the ordinary determinant case of Mat96, Lemma 4, enters (1).
Mil22, Lemma 5.9 and Theorem 5.10, supply the primitive conjugacy and degree facts.
Lou97, pages 75–77, gives the exponent $\varphi(e)$ with the counting correction recorded in the source unit.
For23, Section 1.7.1, identifies the product estimate by taking $x=p^2$, and the local argument proves the needed lower bound.
Den09 v1 supplies Haar normalization, and Hay59, Part I, Section 1.2, gives the centered calculation with the leading coefficient and integrable boundary zeros.

In the GM02 author copy dated 1 January 2002, Theorem 7.3 uses a fixed separable factor and a sufficiently large parameter depending on it.
The remark on printed page 21 allows certain double roots.
The displayed formula gives $R=-1$ at a zero of $B$ and corrects the sign printed on page 20.
The compact root hypothesis and the proof in v5 supply the uniform conclusions here.

I checked the selected decisions and applicable findings for C904 v284 and C345 v330.
The former's mathematical body through its final prose newline matches the digest in R2221.
R562 covers the exact cosets and multiplicity layers.
The averaging and integer descent in v5 require the additional checks above.
C262 v2 records its Mann attribution at metadata level only, and I verified the local proof without relying on that attribution.
I used the local source inspections and the corresponding parts of R3132 for the supporting statements in v4.
I did not re-audit the original external proofs or verify priority.

For the direct cycle test in v3 the angle bound implies $|\cot(\theta/2)|\ll_\Lambda d$ and the constant interior lower bound implies the required $d^{-2}$ bound.
The comparison concerns these two necessary conditions only.
It gives no bound on spatial entries, no representation of general Salem polynomials by (4) and no unrestricted conclusion on positive total logarithmic Mahler measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1020_v5.md#origin) | I checked the proposed deletion test against the hypotheses in v4. |
| [Finding](#finding) | [Order estimates](../../claims/Yin_C_G1020_v5.md#statement) | I checked (1) and (2) for every chosen order, all stated multiplicities and probability arclength. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G1020_v5.md#applications) | I checked all quantifiers and dependencies of the constants in (3)–(6). |
| [Finding](#finding) | [Prime path](../../claims/Yin_C_G1020_v5.md#primes) | I verified the transition probabilities, unique pairs and absolute lower bound in (7). |
| [Finding](#finding) | [Root contributions](../../claims/Yin_C_G1020_v5.md#local) | I checked the squared differences, both resultant bounds, (9) and the discriminant deficit. |
| [Finding](#finding) | [Sample arcs](../../claims/Yin_C_G1020_v5.md#arcs) | I checked the level sets, root restoration, weighted lengths and absorption for (2). |
| [Finding](#finding) | [Grid minimum](../../claims/Yin_C_G1020_v5.md#grid) | I checked the primitive orbit, reflected maxima and signed integral estimate for (3). |
| [Finding](#finding) | [Trace intervals](../../claims/Yin_C_G1020_v5.md#trace) | I checked incidence equality, all sample gaps and (5), including degree zero for the trace factor. |
| [Finding](#finding) | [Cyclotomic completion](../../claims/Yin_C_G1020_v5.md#completion) | I checked the exact quotient (11), integer powers, common multiplier and application to (6). |
| [Finding](#finding) | [C1020 v4](../../claims/Yin_C_G1020_v4.md#statement) | I matched (1) and (2) with exponent one and compared the proposed hypothesis (4). |
| [Finding](#finding) | [Interior estimate](../../claims/Yin_C_G1020_v4.md#values) | I checked the centered mean and the zero-free disk for the fixed interior point. |
| [Finding](#finding) | [Laurent factor](../../claims/Yin_C_G1020_v4.md#factor) | I checked the coefficient bound, free quotient and factor carrying the Salem power. |
| [Finding](#finding) | [Degree after division](../../claims/Yin_C_G1020_v4.md#degree) | I checked the large coset contradiction and the comparison of the two degrees. |
| [Finding](#finding) | [Sections](../../claims/Yin_C_G1020_v4.md#cone) | I checked the extreme limits, specialization, equality of the means and all sections. |
| [Finding](#finding) | [Modulus bounds](../../claims/Yin_C_G1020_v4.md#annulus) | I checked both power sums and the two boundary homotopies. |
| [Finding](#finding) | [Root arguments](../../claims/Yin_C_G1020_v4.md#motion) | I checked cone membership, continuation, derivative signs and the finite root obstruction. |
| [Finding](#finding) | [Trace lift](../../claims/Yin_C_G1020_v4.md#trace) | I checked the formula, degree and location of the exterior trace. |
| [Finding](#finding) | [Positive components](../../claims/Yin_C_G1020_v4.md#intervals) | I checked which incidence arguments use only the real root hypotheses. |
| [Finding](#finding) | [Conditional deletion](../../claims/Yin_C_G1020_v4.md#deletion) | I checked the retained order and the uniform interval condition excluded by (3). |
| [Finding](#finding) | [C1020 v3](../../claims/Yin_C_G1020_v3.md#statement) | I compared the Salem convention and the two necessary conditions in (4). |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked (1) and (2) for the rational pair consisting of the circle polynomial and one. |
| [Finding](#finding) | [First independent rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked the analytic scaling of the integer determinant. |
| [Finding](#finding) | [Common translates](../../claims/Yin_C_G0904_v284.md#translates) | I checked the rank contradiction and bounded rational relation. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | I checked the disk domination and the squared coefficient sums. |
| [Finding](#finding) | [C147 v203](../../claims/Yin_C_G0147_v203.md#shifts) | I checked the disjoint masses, size ratio and termination of the translate construction. |
| [Finding](#finding) | [C345 v330](../../claims/Yin_C_G0345_v330.md#statement) | I checked the complete torsion convention and the log norm used in v4. |
| [Finding](#finding) | [Torsion cosets](../../claims/Yin_C_G0345_v330.md#cosets) | I checked the exact finite union, bounded right sides in (6) and intersections. |
| [Finding](#finding) | [Multiplicity layers](../../claims/Yin_C_G0345_v330.md#multiplicity) | I checked Euler derivatives, inclusion and exclusion and the Vandermonde bound. |
| [Finding](#finding) | [C262 v2](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | I checked the relative degrees and both residue arguments for rational relations. |
| [Finding](#finding) | [C912 v2](../../claims/Yin_C_G0912_v2.md#centered-logs) | I checked the centered positive part in (4) from the ordered coefficient estimate. |
| [Finding](#finding) | [C914 v3](../../claims/Yin_C_G0914_v3.md#torsion-nodes) | I checked the deduction for a given complete multiple in the last paragraph. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the measure-one characterization with repeated factors and no root at zero. |
| [Finding](#finding) | [Mat96 U001](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked Lemma 4 at multiplicity one for the absolute discriminant. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked irreducibility over the rationals, degrees and the automorphisms used in averaging. |
| [Finding](#finding) | [Lou97 U001](../literature/Lou97/Yin_U001.md#lou97-u001) | I checked the absolute resultant including index one and the corrected exponent count. |
| [Finding](#finding) | [For23](../literature/For23/readme.md#primes) | I checked the attribution of the product bound and the cutoff convention. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the root formula with total logarithmic measure and circle zeros. |
| [Finding](#finding) | [GM02](../literature/GM02/readme.md#trace) | I checked the formula, printed sign, fixed input and dependence of the large parameter. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen and zero-free Poisson formulas at the indicated radii. |
| [Finding](#finding) | [AV19 U001](../literature/AV19/Yin_U001.md#av19-u001) | I checked the ordered coefficient estimate of Theorem 1.1 used in v4. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | I checked Theorem 14 for the relation norm and possible torus zeros in v4. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict boundary comparison and continuity of the count with multiplicity. |
| [Finding](#finding) | [Hun74 U005](../literature/Hun74/Yin_U005.md#main-proof-chain) | I checked IV.6.1 and IV.6.5 for the finite rank kernel and free quotient. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content argument for the primitive factors in v4. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the cyclotomic minimal polynomial used in the Laurent factor argument. |
| [Finding](#finding) | [MRV07](../literature/MRV07/readme.md#circles) | I checked the attribution for logarithmic interpolation in the annulus. |
| [Finding](#finding) | [R3132](Yin_R_G3132_v1.md#finding) | I compared the v4 digest and coverage of the Salem estimates, trace count and deletion hypothesis. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I matched the reviewed body and the checks of the rational sparse presentation. |
| [Finding](#finding) | [R562 v330](Yin_R_G0562_v330.md#bounded-energy-band-dips-review) | I checked the coverage of the cosets and full multiplicities. |
| [Finding](#finding) | [R532](Yin_R_G0532_v1.md#current-complete-unit-root-block-finding) | I checked the self-review disclosure and its limit on the Mann attribution. |
