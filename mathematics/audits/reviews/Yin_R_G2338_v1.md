---
author: Yin
---
# ND26 Theorem 4.1 and its use in the descent to a line

## Finding

I found the full argument of §4 sufficient for (4.3) and the relative discriminant inequality (4.4).
The substitutions into (7.1) and the small common divisor argument of Lemma 7.4 are justified given the inputs specified below.
I found no proof gap or material misstatement in the corresponding mathematical account in Yin_U003.
No correction or alternative argument is needed for these steps.

I conducted this independent source review for Sheng Yin (Yin) at 2026-12-27T17:06 UTC as a delegated agent in a fresh context with no role in proof development.
I formed my findings from the original argument and its direct mathematical inputs before reading Yin_U003 or any earlier conclusions.
I then compared the rolling unit and checked its cited AAS25 account of the fixed common-zero input.
I used no proposer discussion, prior review verdict or assessment history.

The original is Khai-Hoan Nguyen-Dang, *Schinzel's factorization conjecture*, ND26, Hexagon 2612.05226v1, SHA-256 `9712d0fcc9d569c512357e4f819a7bf4f7b240ad8be50bbd30ab02fab02d78c7`.
Printed and PDF page numbers agree in this copy.
I read the natural-language proof on pp. 20–31 and checked the formulas against page images, including the parentheses in (7.1) on p. 38.
The inspected Yin_U003 has SHA-256 `d30840213c61e2078425049479d1732cf9cd4bc0376cf952069b02a2294985cd`.
My comparison covers its account of (4.1)–(4.24), the conclusion on p. 31 and the two uses on pp. 38 and 41–42 at this revision.

### Hypotheses and local discriminants

Fix the number field $K$ and $0<\sigma<1$.
For positive integers $B,L$ and $G_0\mid G$ in $K[x,y]$ use $1\le n=\deg_yG_0\le m=\deg_yG$, $N=nB\to\infty$, $\deg_x G\le L$, $1\le L\le BN^{-\sigma}$ and $h_1(G)=O(1)$.
Here $G_0$ has neither variable as a factor.
Use the coefficient sum in modulus at infinite places and the Gauss norm at finite places for $A_v(G)$.
With the absolute values and weights of pp. 5 and 21 and natural logarithms the relevant quantities are

$$
h_1(G)=\sum_v n_v\log A_v(G),\qquad
D_K(H)=\sum_{v\nmid\infty} n_v\log\frac{\|H\|_v^{2d-2}}{|\operatorname{disc} H|_v}.
$$

For $\delta=\sigma/1000$, $Q=\lfloor N^\delta\rfloor$ and $B=qB_q+a_q$ with $0\le a_q<q$, (4.2) requires Laurent irreducibility over $K$ of $G_0(x,x^{a_q}z^q)$ for every $1\le q\le Q$.
For a squarefree divisor $H$ of $G_0(T,T^B)$ over $K$ of degree $d\ge1$ with $H(0)\ne0$, the conclusion is $d/N\to1$ if $D_K(H)\ge(1-o(1))d\log N$.
The quantifier over covers matters even for $n=1$.
In the even $B$ example in Yin_U003, $H=T^{B/2}-1$ has $D_{\mathbb Q}(H)=d\log d$ and $G_0=y-1$ fails (4.2) at $q=2$.

For (4.4) take $H$ irreducible with root $\alpha$ and put $E_0=K(\alpha)$.
At each finite $v$ scale $H$ to Gauss norm one, writing $H_v$ for the result and $c$ for its leading coefficient.
In each field component of $E_0\otimes_K K_v$, the high terms divided by $T^{d-l}$ at $\alpha$ give an integral $R_l$ if $|\alpha|_v\le1$.
For $|\alpha|_v>1$ use the negative of the complementary terms with strictly negative powers.
The lattice with basis $1,R_1,\ldots,R_{d-1}$ has determinant $c^{d-1}$ in the power basis, including determinant one for $d=1$.
Its trace discriminant is therefore $c^{2d-2}$ times the squared Vandermonde, exactly $\operatorname{disc} H_v$.
Containment in the maximal order adds a nonnegative index contribution to its valuation.
With $n_v=[K_v:\mathbb Q_v]/[K:\mathbb Q]$, a uniformizer contributes $\log\#k_v/[K:\mathbb Q]$ to the weighted negative logarithm, where $k_v$ is the residue field.
Since $|\operatorname{disc} H_v|_v=|\operatorname{disc} H|_v/\|H\|_v^{2d-2}$, summing gives (4.4) with the indicated norm and denominator.

For (4.5) all $d$ distinct roots appear once, including every orbit when $H$ is reducible.
Galois permutations of the columns fix $(\det V)^2$.
At a finite place divide each row by a coefficient of $G$ of maximal modulus.
Expand along the columns for roots in the closed unit disc, using the polynomial expression there and the inverse expression on the remaining columns.
The minors are alternating integral polynomials in the first arguments and in the inverses of the second, respectively.
The two Vandermonde factors give the normalized root differences since every cross difference has modulus equal to the larger modulus.
The leading coefficient cancels by $\|H\|_v=|\operatorname{lc}H|_v\prod_i\max(1,|\alpha_i|_v)$.
Thus the finite part of the weighted sum of $2\log(|\det V|_v/A_v(G)^d)$ is at most $-D_K(H)$, and the total is $-2dh_1(G)$ by the product formula.

Since $L<B$, specialization separates exponent pairs and $d\le N+L$.
The first $d$ truncations of $P=G(T,T^B)$ have degrees $0,\ldots,d-1$ and give a basis on these roots.
At infinity their two expressions give entry bounds $A_v(G)$, so Hadamard gives (4.6) and $d\ge N^{1-o(1)}$.
The case $d>N$ follows from $L=o(N)$.
For $N^{1-\delta}\le d\le N$ write $E=N^{1-30\delta}$ and $\Delta=d+(d\log N-D_K(H))_+$, so $E\log N=o(d)$ and $d\le\Delta=o(d\log N)$.

### Independent rows and one set of indices

On pp. 23–24 put $a=a_q$ and $h_q=\lfloor d/(nq)\rfloor-4(L+q+1)$.
The bounds $B\ge N^{1000\delta}$ and $d/(nq)\ge BN^{-2\delta}$ give $h_q\sim d/(nq)$ uniformly.
The rows $x^lz^bF_\lambda$ use $0\le l<h_q$, $0\le b<q$ and $0\le\lambda<n$, with $F_\lambda$ the terms of $y^{\lambda-m}G$ having nonnegative powers of $y$.
At $(x,y,z)=(\alpha,\alpha^B,\alpha^{B_q})$ the complementary exponents are at most $h_q-1+L-B_q-a<0$ since $\lfloor d/(nq)\rfloor\le B_q$.
A dependence descends to $K$ by taking remainders modulo $H$ and extending scalars to split the squarefree algebra.
After $y=x^az^q$ the largest participating $q\lambda+b$ has nonzero coefficient, the product of $x^{a\lambda}$, the leading coefficient in $y$ of $G$ and the nonzero combination of powers $x^l$.
This degree is below $nq$.
Condition (4.2) gives field degrees $nq$ and $n$ over $K(x)$ for the cover and its subfield generated by $x,y$, using $q=1$ for the latter.
Consequently the product over $z^q=x^{-a}y$ represents a nonzero norm.
Before substituting, invariance under the $q$th roots of unity and the degree bound $q(q-1)$ ensure that only $z^{qj}$ with $0\le j\le q-1$ occur, so $x^{a(q-1)}$ clears denominators.
The resulting $y$-degree is at most $nq-1$ and the nonzero resultant with $G_0$ has degree at most

$$
nq(h_q-1+2L)+na(q-1)-L
\le d-nq(2L+4q+5)+na(q-1)-L<d.
$$

Every root of $H$ forces a zero through $z=\alpha^{B_q}$, a contradiction.

Completion over $K$ uses $O(nq(L+q+1))=O(N^{1-998\delta})$ supplementary rows.
For each $q$ the nonnegative archimedean deficits from $d\log N$ have weighted mean $O(\Delta)$ by (4.5).
Fixed $K$ bounds each deficit by $O(\Delta)$ at the same chosen place $v$ for all $q$.
Normalize there by $A_v(G)$.
Each nonzero normalized coefficient has modulus at least $\exp(-h_1(G)/n_v)$ by the product formula.

At most $L$ roots have $G(\alpha,Y)\equiv0$.
For every other root use the actual leading coefficient after specialization in the local root bound for $\alpha^B$.
Evaluation bounds the projective height of the coefficient vector by $Lh(\alpha)+h_1(G)$.
The finite maximum and the infinite bound twice the maximum, each divided by the leading modulus, give $(B-L)h(\alpha)\le h_1(G)+\log 2$ by the product formula.
This is uniform in $m$ even at a degree drop.
For an orbit of size $r$ the $r$ extensions of a fixed embedding of $K$ count the conjugates once each.
The mean of $\rho_\alpha=|\log|\alpha|_v|$ equals $n_v^{-1}\sum_{w\mid v}n_w|\log|\alpha|_w|$ using the weights in $K(\alpha)$, hence is at most $2h(\alpha)/n_v$.
The exceptional fibres form whole orbits, so every retained subset has total $\rho_\alpha$ of order at most $d/B$.

For (4.10) the case $q=1$ gives primitivity and separability in $y$.
At a specialized fibre $f$ with degree loss $b$ and $g=\deg\gcd(f,f')$, the Sylvester image consists of multiples of the gcd of degree at most $2n-2-b$.
Its rank is at most $2n-1-b-g$, giving resultant order at least $b+g$ by constant row operations.
This includes constant $f$.
Along paths for generators around the exceptional fibres, at most $b+2g+\mathbf1_{f(0)=0}$ germs per fibre reach infinity, multiple roots or zero.
Unmarked germs extend by simplicity and are fixed by every generator.
Bounded overlap, the resultant degree bound $(2n-1)L$ and $\deg_x G_0(x,0)\le L$ give total loss $O(nL)$.

For (4.11) use $w=N^{-40\delta}/L$, $u=wN^{-80\delta}$ and $\eta=wN^{-120\delta}$.
For almost every $t$ in the strip, Jensen applied to the ambient polynomial and its reversal after removal of zero roots bounds the sum of absolute root logarithms by $16Lw-\log|C_+|-\log|C_-|$.
The two extreme coefficients have horizontal logarithmic means bounded below by the normalized coefficient estimate and the cost $8Lw$ of the initial monomial.
The strip integral per period is $O(w)$, so submean on the discs and bounded overlap give $\sum A_{I,i}=O(1/w)$.
Discarding $A_{I,i}>N^{40\delta}$ costs $O(L)$ branches.

Fix the labels separately on each patch before choosing any cover.
The harmonic gradient bound gives $|g_i'|\ll N^{40\delta}/w$ for $g_i=\log y_i$, hence the midpoint choice gives $|\operatorname{Im} g_i|\le\pi+1$ throughout the required neighbourhood.
In (4.12) the contraction constant is $O(N^{-920\delta})$ and the solution radius divided by $\eta$ is $O(N^{-800\delta})$.
For $t_k=2\pi k/B$ at least $4\eta$ from the endpoints, the solution satisfies $\mathrm i Bt=g_i(t)+2\pi\mathrm i k$ and $|\operatorname{Re}t-t_k|\le(\pi+1)/B$.
Real parts stay in their patches inside $(0,2\pi)$, distinct branches have distinct values and a fixed branch recovers $k$ uniquely.
The loss $O(nL(Bw+1)+(n/u)(B\eta+1)+L)=O(E)$ and degree bound $N+L$ leave at most $O(E)$ unindexed roots of $H$.
Thus (4.13) holds for a single family $I_i$ with $0\le k<B$, even when $q\nmid B$.

### Approximation and completed determinants

For Lemma 4.2 the $s+2$ boxes have total radius $\eta/4$ with $s=\lceil N^{70\delta}\rceil$.
Differentiating separate boxes through order $s$ and using Cauchy's estimate on the patch functions bounds the product's derivative of order $s$ by $C(Cs/\eta)^s$.
The product vanishes near every cut.
Integration by parts gives tail $O(P_*(Cs/(\eta P_*))^s)\le e^{-3N^{60\delta}}$ since $P_*=\lceil LN^{300\delta}\rceil\le B$ and $\eta P_*/s\gg N^{70\delta}$.
The truncation has circle bound three and grows by at most a factor $e$ within imaginary distance $1/P_*$ by reversal.
On the upper unit semicircle the harmonic barrier equals $1+2y(1-y)\ge1$ for $y=\operatorname{Im}z$, and it is nonnegative on the diameter.
Subharmonic comparison for the logarithmic error and reflection give (4.14) because $P_*N^{40\delta}/B=O(N^{-660\delta})$.

With $e(t)=\exp(2\pi\mathrm i t)$ and $h=k\bmod q$, (4.12) gives $\alpha^{B_q}=e(h/q)\exp((g_i(t)-\mathrm i at)/q)$.
The two expressions for $F_\lambda$ give total powers of $|y_i|$ at least $b/q$ inside the unit disc and at most $-1+b/q$ outside.
The remaining factor is bounded by $e^{(L+q)\eta}\le2$.
Thus (4.15) has error at most $e^{-N^{60\delta}/2}$ even after the factor $|\alpha|^l\le e^{O(N^{40\delta})}$.

Prescribe supplementary rows first and remaining unindexed columns second, choosing the opposite deletions by Laplace expansion each time at log cost $O(E\log N)$.
Multilinearity and Hadamard bound the terms with more than $E$ error columns in total by $\exp(O(d\log N)-EN^{60\delta}/2)$, negligible since $EN^{60\delta}=N^{1+30\delta}$.
Selecting one of at most $2^d$ remaining terms and expanding in its error columns costs $O(d+E\log N)$.
The resulting approximation minor of size $d'=d-O(E)$ has log modulus at least $d\log N/2-O(\Delta)$.

In the factorization $UW$, Parseval bounds each squared row norm of $U$ by $9nq$.
Cauchy–Binet and Cauchy–Schwarz bound $|\det(UW)|^2$ by $\det(UU^*)\det(W^*W)$, giving (4.16) with $M=B/q$ since $N/(nq)=M$.
Full rank limits each sheet to $m_q=h_q+2P_*$ columns, with $nqm_q=d+O(E)$ since $nqP_*\ll N^{1-699\delta}$.
Shifting the exponents costs at most $2P_*\sum\rho_\alpha=O(d)$.
For $r$ additions on a sheet, distinct alternating minors in the new variables have disjoint Fourier supports and each has squared norm $r!$.
The average squared determinant is therefore $r!$ times the old Gram determinant, valid also for an empty block.
At a maximizing choice the derivative in one added variable is bounded on the circle by $em_q$ times the maximum modulus by reversal and Cauchy's estimate.
Zeros at the other additions give angular separation at least $1/(em_q)$.
The average bound gives $\sum_{i,h}\log|\det V_{i,h}|^2\ge nqm_q\log M-O(\Delta)$ in (4.17) since $(nqm_q-d')\log M=O(E\log N)$.
With only $O(E)$ omissions and additions, the completed counts $qm_q$ per label and $|nqm_q-d|=O(E)$ give (4.18), namely $\sum_i|d_i-d/n|=O(E)$ for the original $d_i=|I_i|$.

### Energy and summation over covers

For (4.19) take $u_\alpha=e^{-\rho_\alpha}$ and $s=e^{-1/M}$.
Absolute convergence permits summing $s^{2j}|Z_{i,h,j}|^2/j$ over $j>0$ as the negative logarithmic kernel on ordered pairs.
The diagonal contributes at most $m_q\log M+O(m_q)$ per sheet.
For $z=u_\alpha u_\beta e^{\mathrm i(\theta_\alpha-\theta_\beta)}$ the difference $|1-s^2z|^2-s^2|1-z|^2$ is $(1-s^2)(1-s^2|z|^2)\ge0$.
The square of $|\alpha-\beta|/(\max(1,|\alpha|)\max(1,|\beta|))$ is at most $|1-z|^2$, with deficit zero for opposite sides of the circle and $(1-u_\alpha^2)(1-u_\beta^2)$ otherwise.
The ordered off-diagonal sum is thus bounded above by $-\sum_{i,h}\log|\det V_{i,h}|^2$ plus $O(nqm_q^2/M+m_q\sum\rho_\alpha)=O(d)$ in total.
Equation (4.17) cancels the diagonal main term, and $s^{2j}\ge e^{-6}$ up to $3M$.

On one sheet the grid has spacing at least $2\pi/M$ apart from one possible gap at the cut.
The grid, the displaced angles and the additions each have bounded occupancy on arcs of length $1/M$.
Averaging on such arcs and integrating the derivative of $|f|^2$ gives (4.20) by bounded overlap and $\|f'\|_2\le3M\|f\|_2$ for trigonometric polynomials of degree at most $3M$.
For $f(z)=\sum_{1\le j\le3M}a_jz^j$ the circular paths cost $O(\sum j^2|a_j|^2)$ in integrated squared derivative.
On the radii, (4.20) followed by integration gives $O(M\sum j^2|a_j|^2/(2j-1))$.
Both are $O(M\sum j|a_j|^2)$.
The total path length is $O(d/B)$ by (4.13) and $1-u_\alpha\le\rho_\alpha$.
Cauchy–Schwarz on each sheet and duality with $a_j=\overline{Z_j-Z'_j}/j$ therefore give total squared error with weights $1/j$ of order $O(Md/B)$.
Conjugation supplies negative frequencies.

Orthogonality over $h$ multiplies squared norms by $q$, giving the weight $1/(q|j|)$ in (4.21).
The adjoint of the sampling operator in (4.20) on omitted and added points separately gives total squared error $O(qME)=O(BE)$ in (4.22), including zero.
The phase needed for $S_i(bB_q+j)$ is $\exp(-\mathrm i ba_qt_k/q)$, bounded in modulus by $e^{q\eta}$ on the patch neighbourhoods.
In (4.23) its approximation acts by the shift $j+l$ with multiplier bounded by three.
Truncation to $|j'|\le3M$ suffices for $|j|\le M$ since $P_*=o(M)$, and the exponential error is negligible over $O(nqM)$ outputs.
For $J_0=BN^{-6\delta}$ the weighted replacement error on $J_0\le j\le M/2$ is $O(N^{6\delta}E)=o(d)$.
As $P_*=o(J_0)$, dyadic output intervals $[J,2J)$ use inputs in $[J/2,3J]$ with comparable weights and bounded overlap, proving (4.24).

When $\|q\ell/B\|_{\mathbb R/\mathbb Z}\le1/Q$ and $0<\ell<B$, rounding to the nearest integer gives $|j|\le B/(qQ)+q$, using $b=0$ and $j=\ell-B$ near the upper end.
Here $q+P_*=o(B/(qQ))$.
Equal completed counts give $T'_{i,b,0}=0$ for $b\ne0$, while $b=0$ uses the identity with $j\ne0$.
Thus only inputs with $0<q|j'|\le2B/Q$ matter in (4.21).
Distinct $\ell$ give distinct output pairs at fixed $q$, so the sum of squared grid coefficients for $q\le Q^{1/4}$ on these sets is $O(BEQ^{1/4}+B\Delta/Q^{3/4})=o(dB/\log N)$.

For every remaining $\ell$, Dirichlet approximation and reduction give $Q^{1/4}<q_0\le Q$ and $|\ell/B-b_0/q_0|\le1/(q_0Q)$.
Each full block of $q_0$ denominators visits every residue $v=qb_0\bmod q_0$ once.
For $4\le v\le q_0/4$ the error at most $1/q_0$ in $q\ell/B$ cannot cross an integer.
Taking $b=\lfloor q\ell/B\rfloor$ gives

$$
\frac{B(v-1)}{qq_0}\le j=\ell-bB_q
\le\frac{B(v+1)}{qq_0}+q.
$$

Since $3B/Q^2\ge J_0$ and $Q^3=o(B)$, these $j$ occur in (4.24) with weight at least a constant times $q_0/(Bv)$.
At least $Q/(2q_0)$ blocks supply total weight $\gg Q\log Q/B$ per $\ell$, and each triple $(q,b,j)$ determines just one residue.
Summing (4.24), restoring the small denominators and applying finite Parseval gives

$$
dB(1-d/N)+O(BE)=\sum_i d_i(B-d_i)
=\sum_{i,\ 1\le\ell<B}|S_i(\ell)|^2
\ll B\Delta/\log Q=o(dB).
$$

The first equality uses (4.18) and the $B$-Lipschitz bound for $t(B-t)$ on $[0,B]$.
As $\log Q\sim\delta\log N$ and $E=o(d)$, the claimed limit follows.

### Substitutions in §7 and limits of the finding

Use the conventions on pp. 2 and 5, with $F$ fixed, irreducible over $K$ and of full affine rank in at least two variables.
On p. 38 the geometric factors of $F$ form one orbit over $K$.
Taking all embeddings of $K$ and removing duplicates gives one orbit over $\mathbb Q$, so the squarefree rational product $R$ is irreducible and contains $F$ by separability.
Widths add, giving full rank of $R$.
For $\mathbf a=g\mathbf a_*$ and a nontorsion root $\alpha$ of $F_{\mathbf a}$, Theorem 3.1 applies to $R,\mathbf a_*,\alpha^g$ because $\mathbf a_*$ is primitive and $\nu(\mathbf a_*)=\nu(\mathbf a)\to\infty$.
Simplicity passes through the power map at $\alpha\ne0$, and switching norms costs $O_F(1)$ in the logarithm.
Write $N_*=\|\mathbf a_*\|_\infty$, $K'=K(\alpha)$ and $d=[K':K]$.
The tower formula and integrality of the relative discriminant norm give $\operatorname{rd}(K')\ge\operatorname{rd}(\mathbb Q(\alpha^g))$.
Applying (4.4) to the minimal polynomial over $K$ and using the tower over $K$ gives

$$
D_K(H)\ge d\big(\log\operatorname{rd}(K')-\log\operatorname{rd}(K)\big)
\ge d\log N_*-O_{K,F}(d\log\log N_*).
$$

Both terms in parentheses carry $d$.
For $g\le(\log N_*)^4$, replacing $N_*$ by $X=\|\mathbf a\|_\infty$ costs at most $4d\log\log N_*$.

In Lemma 7.4 on pp. 41–42 the columns of $V$ form a basis of a saturated rank-$s$ lattice with $s\ge2$, $\|V\|_\infty\le N_*^{o(1)}$ and $\nu(\mathbf w)\ge N_*^\rho$ for fixed $\rho>0$.
Then $\nu(V)\ge\nu(\mathbf a)$ and Lemma 7.2 give full rank of $G=F_V^\circ$.
Coordinate widths bound its exponent differences by $X^{o(1)}$.
An invertible maximal minor of $V$ has determinant of modulus at least one and cofactors of size $X^{o(1)}$.
Thus $\mathbf a=V\mathbf w$ gives $\|\mathbf w\|_\infty=X^{1+o(1)}$ and the hypothesis on $\nu(\mathbf w)$ gives $\nu(\mathbf w)\ge X^{\rho/2}$ eventually.
With the stipulated irreducibility on all full-rank lattices containing $\mathbf w$, Theorem 6.1 applies with $\rho/2$.
Write $\delta_6=\gamma/(4s)$ for its fixed exponent and take the same $\mathbf r,\mathbf c,B$ for all $q\le X^{\delta_6}$.

For $J=F(x^{V\mathbf r}y^{V\mathbf c})$ and the primitive part $J_0$ of $G(x^{\mathbf r}y^{\mathbf c})$ in $y$, removing monomials gives $J_0\mid J$ by additivity of least exponents.
Substitution multiplies coefficients by Laurent units at distinct powers of $z$, preserving primitivity over $K[x^{\pm1}]$.
Equation (6.2) with $\mathbf r_q=\mathbf r+a_q\mathbf c$ then gives (4.2) by Gauss's lemma.
Distinct terms remain distinct on the line for large $\nu(\mathbf a)$, so no factor becomes zero and the removed torsion factors specialize to torsion factors or units.
A nontorsion zero of the removed content would give vanishing proper subsums grouped by $V\mathbf c$ weights, since $V\mathbf c\ne0$ and $F$ has full rank.
Each such subsum is coprime to $F$ by width additivity and the smaller number of terms.
Only finitely many fixed pairs occur.
The common-zero statement on p. 38 therefore gives $J_0(T,T^B)^\circ=F_{\mathbf a}^\circ$ up to units.
The cited AAS25 unit supports this substitution by descent of the union of conjugate common loci of codimension at least two to fixed integral equations.
Its bounded orthogonal character contradicts $\nu(\mathbf a)\to\infty$ even for nonprimitive directions.

The coefficients of $J$ come from the fixed $F$ and $h_1(J)=O_{K,F}(1)$.
Equation (6.1) gives $B\ge X^{1-\gamma-o(1)}$ and $\|\mathbf r\|_\infty\le BX^{-2\delta_6}$.
Since $\deg_xJ\ll_F\|V\|_\infty\|\mathbf r\|_\infty$, $L=\max(1,\deg_x J)\le BX^{-\delta_6}=o(X)$ eventually.
For $n_0=\deg_y J_0$ put $N_4=n_0B$.
The extreme $y$-terms give $N_4\le B\deg_y J\le\operatorname{width}(F_{\mathbf a})+L=O_F(X)$.
Lemma 7.2 gives $X\ll_{K,F}\operatorname{width}(F_{\mathbf a}^\circ)\le N_4+L$, hence $n_0\ge1$ and $N_4\asymp X$.
With $\sigma=\delta_6/2$ one has $L\le BN_4^{-\sigma}$ and $N_4^{\sigma/1000}\le X^{\delta_6}$ eventually.
A splitting supplies a squarefree irreducible nontorsion factor with nonzero constant term and $1\le d\le(N_4+L)/2$.
Equation (7.1) supplies the premise of (4.3) since $\log N_4=\log X+O(1)$.
The limit $d/N_4\to1$ contradicts this degree bound.
For arbitrary $g$, saturation makes $\mathbf w_*=\mathbf w/g$ integral.
For every $t\mid g$ with $t\le(\log N_*)^4$, a lattice containing $t\mathbf w_*$ contains $\mathbf w$, and $\nu(t\mathbf w_*)=\nu(\mathbf w)$.
This justifies reusing the argument along any sequence of these divisors.

Theorem 4.1 itself requires no discriminant theorem from §3 or construction from §6.
For §7 this finding checks the statements and substitutions of Theorems 3.1 and 6.1, Lemma 7.2 and the fixed common-zero input, leaving their proofs outside the review.
I used the AAS25 record at statement and applicability depth only, with SHA-256 `2902e7be7f2e09d330bfca001ba8ceb824d635ef17ce0178d21f3c24a3b31b70`.
The remaining binomial and height arguments for arbitrary $g$, contextual comparisons and bibliographic attributions, separate errata, other editions and formal verification are outside this finding.
This review makes no project acceptance or Task decision.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [ND26 edition](../../literature/pdf/ND26--hexagon-v1.pdf#page=1) | The title and Hexagon 2612.05226v1 identify the inspected PDF. |
| [Finding](#finding) | [Conventions](../../literature/pdf/ND26--hexagon-v1.pdf#page=2) | Page 2 defines monomial units, matrix substitution, torsion removal, full rank and the shortest relation. |
| [Finding](#finding) | [Heights](../../literature/pdf/ND26--hexagon-v1.pdf#page=5) | Page 5 fixes absolute values, weights and logarithmic height. |
| [Finding](#finding) | [Theorem 3.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=11) | The primitive direction, simplicity, height and root discriminant statement enter (7.1) on p. 38. |
| [Finding](#finding) | [ND26 §4](../../literature/pdf/ND26--hexagon-v1.pdf#page=20) | Pages 20–31 cover Theorem 4.1 and the full proof including Lemma 4.2, (4.1)–(4.24) and the final Parseval argument. |
| [Finding](#finding) | [Relative discriminant](../../literature/pdf/ND26--hexagon-v1.pdf#page=22) | Page 22 proves (4.4) for a nonzero root of irreducible $H$ and (4.5)–(4.6) for squarefree $H$. |
| [Finding](#finding) | [Theorem 6.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=37) | Page 37 supplies the hypotheses, exponent choice and simultaneous (6.1)–(6.2) used on pp. 41–42. |
| [Finding](#finding) | [ND26 §7.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=38) | Page 38 gives the fixed common-zero input and the use of (4.4) in (7.1). |
| [Finding](#finding) | [Lemma 7.2](../../literature/pdf/ND26--hexagon-v1.pdf#page=40) | The full rank and width conclusions on p. 40 enter the size comparison. |
| [Finding](#finding) | [Lemma 7.4](../../literature/pdf/ND26--hexagon-v1.pdf#page=41) | Pages 41–42 give the plane section, application of (4.3) and transfer to the indicated divisors of the coordinate gcd. |
| [Finding](#finding) | [Yin_U003 scope](../literature/ND26/Yin_U003.md#nd26-u003) | The claim, edition and limits apply to the inspected Yin_U003 revision. |
| [Finding](#finding) | [Yin_U003 statement](../literature/ND26/Yin_U003.md#nd26-u003-statement) | The hypotheses, discriminant normalization and implication (4.3) agree with p. 21. |
| [Finding](#finding) | [Yin_U003 truncations](../literature/ND26/Yin_U003.md#nd26-u003-local) | The comparison covers (4.4)–(4.6) and the range of $d$. |
| [Finding](#finding) | [Yin_U003 rows](../literature/ND26/Yin_U003.md#nd26-u003-rows) | The comparison covers (4.7)–(4.9), the norm, resultant and prescribed deletions. |
| [Finding](#finding) | [Yin_U003 indices](../literature/ND26/Yin_U003.md#nd26-u003-index) | The orbit average, branching and fixed labels give (4.10)–(4.13). |
| [Finding](#finding) | [Yin_U003 approximation](../literature/ND26/Yin_U003.md#nd26-u003-approximation) | Lemma 4.2 and (4.14)–(4.15) control the selected approximation minor. |
| [Finding](#finding) | [Yin_U003 Gram determinants](../literature/ND26/Yin_U003.md#nd26-u003-gram) | The factorization, completion, separation and counts give (4.16)–(4.18). |
| [Finding](#finding) | [Yin_U003 energy](../literature/ND26/Yin_U003.md#nd26-u003-energy) | The comparison covers (4.19)–(4.20) and the displacement estimate. |
| [Finding](#finding) | [Yin_U003 frequencies](../literature/ND26/Yin_U003.md#nd26-u003-frequencies) | The comparison covers (4.21)–(4.24), the zero mode, both denominator ranges and the final limit. |
| [Finding](#finding) | [Yin_U003 arithmetic use](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | The comparison covers the rational product and both towers in (7.1). |
| [Finding](#finding) | [Yin_U003 plane section](../literature/ND26/Yin_U003.md#nd26-u003-plane) | The comparison covers the hypotheses and contradiction in Lemma 7.4 through reuse for small divisors. |
| [Finding](#finding) | [Yin_U003 dependencies](../literature/ND26/Yin_U003.md#nd26-u003-inputs) | The comparison covers the proof inputs and application limits for §§4 and 7. |
| [Finding](#finding) | [AAS25 fixed systems](../literature/AAS25/Yin_U001.md#aas25-u001) | The recorded consequence of Théorème 1.2 bounds an orthogonal character for fixed equations and nonzero directions. |
| [Finding](#finding) | [AAS25 number fields](../literature/AAS25/Yin_U001.md#number-field) | The descent covers the finitely many coprime pairs arising from proper subsums. |
| [Finding](#finding) | [AAS25 limits](../literature/AAS25/Yin_U001.md#scope) | Only the recorded statement and applicability enter the comparison. |
