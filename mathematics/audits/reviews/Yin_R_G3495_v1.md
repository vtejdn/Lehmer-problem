---
author: Yin
---

# Repeated gaps and positive weights on a torsion grid in C1039 v15

## Finding

At 2027-01-01T22:54 UTC I found **no mathematical gap** in the full intermediate statement and proof of [C1039 v15](../../claims/Yin_C_G1039_v15.md#statement), including both estimates in (2) and the construction in (3).
I checked the working file with SHA-256 `C86B6045DFB4A725A21B8CDED3BC69EE4721F4F3E0EBAA54A1B958BEF000E1AB`.
The hash covers the entire file and the mathematical finding covers the statement and all seven argument sections.
I reviewed it for Sheng Yin as a separate agent in a fresh context with no role in developing the proof.
The assignment identified the adopted versions v10, v12 and v13 and the attribution in v13.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories excluded.
Only then did I compare the selected input decisions, relevant passages of their reviews and local source inspections.
I used no proposer discussion or defense.

### Counting the terms

Irreducibility, positive measure and characteristic zero give simple nontorsion roots, and reciprocity gives $D(1/x)=0$ for every original root.
The smallest observation index in (4) is $N-L-d\ge1$.
Thus the negative indices vanish, $h_0=1$, $h_1=D_1+c$, and the prescribed window suffices for $Bh_j\in\mathbb Z$ throughout.
Each remaining summand has multiplier $p_y y^N D(y^{-1})$, giving the bound $A$ even for complex weights.

With $z_y=y^{-1}$ the translates are $\mathcal F_{J+1}(z/z_y)$, since their coefficients at $j$ contain $z_y^{-j}$ and all negative terms cancel in the sum.
Their unit masses give $\|U\|_1\le A$.
Ordering the frequencies with nonzero coefficients increasingly puts exactly the members of $\mathcal S$ first, including frequency zero.
These $M$ coefficients have modulus at least $1/(2B)$ because their tapers are at least $1/2$.
Applying JKS24 to the full ordered list and dropping the remaining nonnegative summands on its right gives
$$
 A\ge\frac{1}{52B}\sum_{r=1}^M\frac{1}{r+1}\ge\frac{\log(M+1)}{104B}.
$$
This proves the first bound of (5) with no restriction on the magnitudes of the later coefficients.

For $b$ expanding roots the system at $N,N-1,\ldots,N-b+1$ has columns $(x^{-r})_{0\le r<b}$ and bounded data of modulus at most $1+V_0$.
Its fixed inverse bounds $p_x x^N$ using only bounded variation.
At $0\le j\le J\le N/2$ the omitted exterior contribution is exponentially small.
For the remaining nodes the positive Poisson measures have moments $x^j$, including the point masses on the boundary.
Cauchy–Schwarz bounds the change from replacing weights by absolute values by $\sqrt{2V(V-1)}$ since $\sum\Re p_x=1$.
Reflection places the torsion atoms at $z_y$, so the positive Fejér convolution multiplied by $\max_{\mathbb T}|D|$ dominates $|U|$ pointwise.
Its mass is at most $V_0$ before multiplication, and each of its $2J$ other coefficients is $O(\sqrt{V-1}+e^{-\eta_P N})$ by the zero prefix.
Orthogonality gives $M/(4B^2)\le\|U\|_2^2\ll1+L(V-1)$, including $V=1$.

### Isolated intervals and successive partitions

When $D\nmid H$, rationality of the coefficients and irreducibility of $D$ give nonvanishing at every root.
The determinant of multiplication by $BH$ in the integral monomial basis modulo $D$ gives
$$
 1\le B^d\prod_{D(x)=0}|H(x)|
 \le B^d[A(w+1)]^{d-s}e^{\mu w}
       \left(\max_{\lambda\in\mathbb T,\ D(\lambda)=0}|H(\lambda)|\right)^s.
$$
This implies (6) also for a singleton.
For each chosen $m$ the coefficient of $z^{-(a+r)}$ in $z^{-a}\mathcal F_m(z/\lambda)$ is $(1-|r|/m)\lambda^r$ for $|r|<m$.
The support stays inside the tested interval and isolation leaves precisely $0\le r\le w$ in the pairing.
The translation therefore recovers $H(\lambda)$ with total taper error at most $Aw(w+1)\sum_m m^{-1}/2=O(1)$.
For $u=|z-\lambda|>0$ the two dyadic sums of $\min(mu,1/(mu))$ on either side of $mu=1$ are bounded, and $D$ vanishes at the center.
The condition $R_0\ge16(w+2)^4$ leaves at least a constant times $\log R_0$ powers above $(w+1)^2$, proving (7).

Write $K=\lfloor J/2\rfloor$ and use $D_j$ for the scales in the tree argument.
The bound $(M+1)\log 10+\log\log T_j\le T_j^3$ gives $D_j<T_{j+1}$.
Only $M-1$ gaps are available for the $M+1$ disjoint intervals at each scale, and $T_j\le u_j<u_j^{10}\le D_j$ forces the partitions to be nested regardless of the choices.
Each span is at most $Mu_j\le u_j^2$ and each intervening gap exceeds $u_j^{10}$.
When $j_*$ exists the initial group begins at zero.
For positive span $w$ the gap through $R=\lfloor u_{j_*}^{10}/2\rfloor\le K$ would force $R\ll(w+1)^3$ under divisibility, by v13 (6).
Indeed the quotient would have initial coefficients $1,c$, giving the strict test margin from $W(c)-V_0$ in v13, including the monomial test at $|c|=2$.
The quotient has supremum $O((w+1)^3)$ by removing arcs of total length at most $1/(2(w+1))$ in probability arclength and bounding $|D|$ from below on the complement.
The Laurent cutoff in v13 thus has pairing error $O((w+1)^3/m)$ and fits as soon as $R$ exceeds a sufficiently large multiple of $(w+1)^3=O(u_{j_*}^6)$.
For sufficiently large $C_2$ the radius grows as $u_{j_*}^{10}$, contradicting the cubic bound, and at span zero the polynomial is one.

At each even scale $j\le j_*$ every group contained in the initial group at $j_*$ starts at $a\le D_{j_*}$.
Its radius $R_0=\lfloor u_j^{10}/2\rfloor$ satisfies $a+R_0\le3D_{j_*}/2\le K$, $a-R_0\ge-L$ and $R_0\ge16(w+2)^4$.
The gaps and the vanishing negative indices thus give the full two-sided isolation required by (7).
For a nondivisible parent at $j\ge2$ the expansion into monomial translates of its children at $j-2$ forces at least one child to be nondivisible.
With just one such child the two moduli would agree at every circle root because the translating monomial has modulus one there.
The child has span at most $D_{j-2}$, so (6) contradicts the parent bound $2C_1/\log T_j$ at a maximizing root.
Indeed $\log\log T_j=T_{j-1}^4$ dominates $C_0(B+D_{j-2}+1)+\log(2C_1)$ uniformly since $B,D_{j-2}<T_{j-1}$.

Disjoint descendants give $2^{j_*/2}\le M$, including the case $j_*=0$.
Maximality gives $K<4T_{j_*+3}$, with $K<4T_1$ when no scale qualifies.
Since $L\le4K+3$ and $T_j^4\le e^{T_j}$, each recursion adds at most three iterated logarithms.
The initial scale costs $O(1+\log^* B+\log^* M)$, giving (8).
Using the first and then the second estimate of (5) separately gives (2), since $\log^*B\ll\log(2B)$ and $M\ge1$.
Bounded $L$ is absorbed by the constants.
In particular $L(V-1)=O(1)$ forces $\log(2B)\gg\log^*L$ for large $L$.

### Strict margin and simultaneous returns

For $E=e^\mu$ and the real center $C$ of v10, $t=(c-C)/(E-E^{-1})$ has $|t|<1$.
The reflected factors have product of moduli $|D|/E$ on the circle, and the squared margin for the rational factor in v12 is $(E^2-1)(1-t^2)>0$.
Sufficiently long Taylor truncation preserves the first two coefficients and strictness, and the neutral factors cancel in $f$.
For the single expanding $\rho>1$ the reflected product is positive at $1/\rho$ and the untruncated factor there is $(1+t)/(1+t/\rho^2)>0$.
The extra truncation requirement is therefore compatible with strictness.
The Poisson series has lower bound $(1-\|f\|_\infty)/(1+\|f\|_\infty)$, allowing $m$ to be fixed in terms of $P,c$ before approximation of the higher bands over $\mathbb Z[1/p]$.

Each nontorsion circle root excludes at most one of the $s+1$ consecutive grid sizes when $2\delta_P<\min_{\lambda,\,1\le i\le s}|1-\lambda^i|$ over those roots.
Factoring $z^{M_N}-\lambda^{M_N}$ gives the distance bound in v15.
For each dyadic $v$, applying the box argument to the angles of **all** $\lambda^{k_0}$ with $Q=\lceil e^v\rceil$ gives one positive difference at most $Q^s$.
Multiplication by $k_0$ gives the required $k_v$, without any independence of the angles.
The product has degree $O_P((1+\log\log N)k_0 N^{s/(2(s+1))})=o(N)$ and is nonzero at every circle root.

There are at most $1+\log_2\log N$ factors before raising to $b_0$, so their trivial product bound after exponentiation is $O_P((\log N)^{b_0})$.
Near a simple circle root, $u=\log(1/|z-\lambda|)\le\log N+O_{P,c}(1)$ on the grid.
For $u>4(s+1)$ the least power of two at least $u/(4(s+1))$ or its predecessor lies in $[u/(8(s+1)),u/(2(s+1))]$.
In the exceptional case the predecessor is at least one and below $u/(4(s+1))\le\log N/(2(s+1))$ eventually.
Thus $k_v e^{-u}\ll_P k_0 e^{-(s+2)u/(2(s+1))}$ and the return error is at most $2\pi e^{-u/(8(s+1))}$.
Raising their sum to $b_0=8(s+1)$ supplies $O_P(k_0^{b_0}e^{-u})$.
This compensates for division by the distance to the simple root on the grid, and away from these neighborhoods the reciprocal of $D$ is bounded.
Consequently (13) permits $C=2b_0$ depending only on $P$.

### Rounding and recovery at every order

The fixed higher bands have bounded powers of $p$ in their denominators.
For large $N$ the least admissible $B_N=q p^{e_N}$ lies between $(\log N)^{C+4}$ and $p(\log N)^{C+4}$.
The Laurent approximation has geometric error $O(\theta^l)$ with $\theta<1$, eventually smaller than $B_N^{-1}$, and rounding costs $O((l+1)/B_N)$.
The interpolation below changes $H$ coefficientwise by $O_{P,c}(B_N^{-1})$ in bounded degree.
The integer polynomial $U_N$ has constant one and no further terms below degree $k_0$, so $(1-U_N)DT$ begins at degree at least $k_0-l=2$.
This proves the ordinary polynomial, degree, denominator and initial coefficient assertions of (10).
The identity for $F_N-H$ gives an error $O_{P,c,p}((\log N)^{C+1}/B_N)$ both on the circle and after division by $D$ on the grid, using (13) for $U_N/D$ in the latter estimate.
The fixed positive margin in (9) therefore survives at every grid point.

The node $z^{-1}$ gives the factor $z^{-n}$ in the grid average.
After the $d$ initial corrections, multiplying the grid expression by $D$ gives the two bands $z^N F_N(z)$ and $z^{d-N}F_N(1/z)$ by reciprocity, in addition to $D$ and the higher bands multiplied by $D$.
The original nodes contribute zero to $\sum_{i=0}^d D_i a_{n-i}$ for $n\ge d$.
The normalized grid sum selects the entire residue class of $n$ modulo $M_N$ in this Laurent polynomial over $B_N^{-1}\mathbb Z$.
Thus $D_0=1$ propagates $B_Na_n\in\mathbb Z$ at every order, even when several coefficients occur in the same class.
For $d\le n\le N+1$ the support lies in $[-(m+1)N,(m+1)N]$ eventually and no other representative can occur.
At $n=d$ the term $D_d a_0$ accounts for $D_d$, so $a_d=0$.
Induction continues the zero prefix through $N-1$, and the two initial coefficients of $F_N$ give $a_N=1$ and $a_{N+1}+D_1=c+D_1$.
The factor $B_N$ is a common clearing integer, with no assertion of minimality.

### Reciprocal corrections and signs

For $0\le j<d$ the Taylor coefficient of the polynomial part $Q$ is $-\sum_x v_x x^j$ since the original fraction vanishes to order at least $N$.
Its degree is below $M_N-d$ eventually.
On the grid each simple fraction contributes $v_x x^j/(1-x^{M_N})$ before adding this polynomial part, yielding $v_x x^{M_N+j}/(1-x^{M_N})$ in the sum.
For the conjugate fraction the contributing exponent is $M_N-j$ when $j>0$, and at zero the constant of $Q$ changes the numerator from $v_x$ to $v_x x^{M_N}$.
The higher bands have zero mean at these orders.
Negating the two errors, relabeling the second by inversion and using uniqueness on the distinct original nodes gives (11).
Replacing $x$ by $1/x$ leaves that value fixed, and the real coefficients also give equal weights at inverse grid points.

Uniform circle control bounds every coefficient of $F_N$.
For an expanding $x$ the two terms in (11) after division are $O_{P,c,p}(|x|^{-N})$ and $O_{P,c,p}(|x|^{N+o(N)-M_N})$.
Since $M_N\ge8N$, a positive exponential rate depends only on $P$.
For the single positive exterior root the first term is asymptotic to $\rho^{-N}H(1/\rho)/D_\rho(1/\rho)>0$ by uniform convergence inside the disk and positivity of the remaining factors.
The second term is negligible, and equality of reciprocal weights then gives positivity at both nodes.

At $\lambda=1/x$ on the circle, conjugation gives (12) and $F_N(\lambda)=U_N(\lambda)H_0(\lambda)$.
The factors $E_\lambda$ there are nonzero and respect conjugation by grid separation, nontorsion and simplicity.
After division by $\lambda^2$ the interpolation matrix is the fixed invertible Vandermonde matrix on the $s$ roots, so uniqueness gives real coefficients bounded in terms of $P,K$.
Here $K>2+\max(s+1,\deg H)$ is the fixed interpolation amplitude in the rounding argument.
The perturbation leaves the constant and linear coefficients exact since $q$ clears $c$.
Writing $h=\max(s+1,\deg H)$, the rounded value differs from $K\overline{E_\lambda}/(B_N|E_\lambda|)$ by at most $(h+1)/(2B_N)$ since $H(\lambda)=0$.
Hence $p_x\ge 2|E_\lambda|(K-(h+1)/2)/B_N>0$ simultaneously, even for arbitrarily small $|E_\lambda|$.

The identity $V-1=\sum_x(|p_x|-\Re p_x)$ now leaves only the exponentially small off-circle terms.
With $V\to1$ established independently of nonvanishing, v12's growth argument applies.
Indeed vanishing of every exterior weight along a subsequence would force $\sum_{|y|\le1}|p_y||1-y^N|^2\to0$ from $a_N=1$ and the variation bound, contradicting $a_{N+1}-a_1=c\ne0$ by Cauchy–Schwarz.
Rational moments and the full Vandermonde system on the disjoint sets of nodes put the weights in the splitting field and give equivariance.
Transitivity on the roots of $P$ propagates nonvanishing to every original root.
When there is one positive expanding root, positivity at all nodes therefore gives total positivity of every weight and $V=1$.

### Source evidence and limits

I found the source evidence adequate for these uses.
I accepted the statement of Jaming, Kellay and Saba in JKS24 arXiv v2, Theorem 1.1(i), p. 3, as recorded in the local inspection.
It allows arbitrary complex coefficients and strictly increasing real frequencies, and the integer frequencies here give probability arclength by the period observation on p. 4.
I used the recorded centered Jensen formula including circle zeros and the finite splitting field orbit statement at their indicated editions.
Den09 supplies the normalized integral, and the local deduction from Hay59 retains the logarithm of the absolute leading coefficient and all multiplicities.
The selected v13 decision and Fou14 v2 resolve the earlier attribution question for its lacunary square sum.
The use of v13's kernel expansion in (5) needs only its elementary identity and unit mass.
I checked the local evidence and applicability without a fresh inspection of the original source proofs.

Both estimates concern fixed $P,c$, with a strict variation ceiling for (2) and a strict interior condition for (3).
The optimal order and a uniform bound on the denominator of $c$ over $P$ remain outside the conclusion.
I give no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1039 v15 statement](../../claims/Yin_C_G1039_v15.md#statement) | I checked (1) through (3), the two strict hypotheses, the parameter dependence and the positivity assertions. |
| [Finding](#finding) | [C1039 v15 counts](../../claims/Yin_C_G1039_v15.md#size) | I checked the removed sequence, ordered coefficients, reflection and both bounds in (5). |
| [Finding](#finding) | [C1039 v15 intervals](../../claims/Yin_C_G1039_v15.md#separation) | I checked the integral determinant, shifted pairing and uniform bounds (6) and (7). |
| [Finding](#finding) | [C1039 v15 partitions](../../claims/Yin_C_G1039_v15.md#tree) | I checked nesting, both test endpoints, the initial group, branching, the absent scale case and (8). |
| [Finding](#finding) | [C1039 v15 grid](../../claims/Yin_C_G1039_v15.md#grid) | I checked the positive margin, grid separation, (10) and the transfer to all moments. |
| [Finding](#finding) | [C1039 v15 corrections](../../claims/Yin_C_G1039_v15.md#weights) | I checked both grid averages including order zero, (11), (12) and exponential decay. |
| [Finding](#finding) | [C1039 v15 returns](../../claims/Yin_C_G1039_v15.md#uniform) | I checked the common multiples, degree, endpoint choice and uniform bound (13). |
| [Finding](#finding) | [C1039 v15 rounding](../../claims/Yin_C_G1039_v15.md#round) | I checked the lattice, error after division, interpolation, strict signs and total positivity. |
| [Finding](#finding) | [C1039 v15 context](../../claims/Yin_C_G1039_v15.md#origin) | I compared the prior separated count and mean approximation with the two present estimates. |
| [Finding](#finding) | [C1036 v9](../../claims/Yin_C_G1036_v9.md#statement) | I used the one-variable total logarithmic root formula with leading scalar and multiplicities. |
| [Finding](#finding) | [C917 v224](../../claims/Yin_C_G0917_v224.md#kernel) | I checked the probability representation of nonnegative powers in the disk and on its boundary. |
| [Finding](#finding) | [C1039 v10 disk statement](../../claims/Yin_C_G1039_v10.md#statement) | I checked the center and radius for the fixed set of roots and real interior value. |
| [Finding](#finding) | [C1039 v10 exterior system](../../claims/Yin_C_G1039_v10.md#necessary) | I used the bounded-data part of the Vandermonde argument and the absolute-weight error. |
| [Finding](#finding) | [C1039 v10 disk function](../../claims/Yin_C_G1039_v10.md#disk) | I checked the scaling of the real rational factor used by v12. |
| [Finding](#finding) | [C1039 v12 hypotheses](../../claims/Yin_C_G1039_v12.md#statement) | I checked the normalization, irreducibility, open interval and denominator convention. |
| [Finding](#finding) | [C1039 v12 growth](../../claims/Yin_C_G1039_v12.md#growth) | I checked the concentration contradiction proving eventual exterior nonvanishing. |
| [Finding](#finding) | [C1039 v12 target](../../claims/Yin_C_G1039_v12.md#target) | I checked reflection, strict truncation, geometric approximation and positive higher bands. |
| [Finding](#finding) | [C1039 v12 grid](../../claims/Yin_C_G1039_v12.md#grid) | I checked (16) through (19), recurrence, extraction of coefficients and Galois equivariance. |
| [Finding](#finding) | [C1039 v12 returns](../../claims/Yin_C_G1039_v12.md#returns) | I checked the box argument for each new subdivision and the initial coefficient constraint. |
| [Finding](#finding) | [C1039 v13 threshold](../../claims/Yin_C_G1039_v13.md#statement) | I checked the window, the piecewise threshold and the strict variation ceiling. |
| [Finding](#finding) | [C1039 v13 sequence](../../claims/Yin_C_G1039_v13.md#sequence) | I checked removal of the original roots and the Laurent pairing over the full window. |
| [Finding](#finding) | [C1039 v13 translates](../../claims/Yin_C_G1039_v13.md#sparse) | I used the normalized Fejér expansion and its integral bound on the shorter window. |
| [Finding](#finding) | [C1039 v13 divisibility](../../claims/Yin_C_G1039_v13.md#divisible) | I checked the uniform cubic bound in (6) for the initial group at the coarsest scale. |
| [Finding](#finding) | [C1039 v13 determinant](../../claims/Yin_C_G1039_v13.md#resultant) | I checked the monic quotient determinant and the dyadic estimate at a circle root. |
| [Finding](#finding) | [C917 v80](../../claims/Yin_C_G0917_v80.md#determinant) | I checked the square Vandermonde identity on the distinct nodes used for recovery and interpolation. |
| [Finding](#finding) | [C904 v148](../../claims/Yin_C_G0904_v148.md#dispersion) | I used only the simultaneous box argument cited by v12. |
| [Finding](#finding) | [JKS24 U001](../literature/JKS24/Yin_U001.md#jks24-u001) | I checked arXiv v2, Theorem 1.1(i), pp. 3–4, for ordered frequencies and the period normalization. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention of arXiv v1, Section 1, pp. 1–2. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local derivation of the root sum from the centered formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the TIFR electronic edition, Part I, (1.2), pp. 3–4, including boundary zeros. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I used the Kea Books edition, Theorem 3.10 and Remark 3.14, pp. 44–46, for conjugate orbits in characteristic zero. |
| [Finding](#finding) | [Tao09](../literature/Tao09/readme.md#fejer) | I checked the normalization in Exercise 26 for the finite Fejér kernels of v13. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | I checked the stated disk probability convention as attribution for the elementary moment integral. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic resultant product convention as context for the determinant calculation. |
| [Finding](#finding) | [C1039 v13 attribution](../../claims/Yin_C_G1039_v13.md#decision-finite-window-and-variation-threshold) | I checked the selected decision recording the source identification after the two reviews. |
| [Finding](#finding) | [Fou14](../literature/Fou14/readme.md#paley) | I checked the attribution of the separated estimate in v13 to Theorem 1.1 and the constant after (2.7) in v2. |
