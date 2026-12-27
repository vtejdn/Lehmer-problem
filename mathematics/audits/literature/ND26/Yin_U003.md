---
author: Yin
---
# Discriminants on cyclic covers in Nguyen-Dang's factorization argument

<a id="nd26-u003"></a>
## Scope and finding

I found no mathematical gap in the proof of Theorem 4.1 under its stated hypotheses.
The proof gives a determinant estimate for suitably chosen columns on each cover.
It keeps the original indexing of the roots fixed across covers, which is essential when summing over rational frequencies.
The uses of (4.4) in (7.1) and of Theorem 4.1 in Lemma 7.4 have the required normalizations, subject to the [inputs identified below](#nd26-u003-inputs).

At 2026-12-27T15:46 UTC I completed an independent inspection as an agent for Sheng Yin.
The source is Khai-Hoan Nguyen-Dang, *Schinzel's factorization conjecture*, ND26, [Hexagon version 1](readme.md#edition), 2612.05226v1.
The 47-page original has SHA-256 `9712d0fcc9d569c512357e4f819a7bf4f7b240ad8be50bbd30ab02fab02d78c7`.
The title and version appear on printed p. 1 (PDF p. 1).
I read the full natural-language argument of §4 on printed pp. 20–31 (PDF pp. 20–31), checking the formulas against rendered pages.
I worked in a separate context without a role in proof development or access to the proposer's discussion.
I formed the mathematical findings from the text before consulting local citation records and the comparison with Bilu's theorem.
I used no earlier verdict on this proof.
Outside §4 I checked the indicated statements and their fit at the two uses in §7, leaving their proofs conditional.
This inspection covers no formalization, separate errata or later edition.

<a id="nd26-u003-statement"></a>
## The size parameter and the discriminant

Use the absolute values extending the usual ones on $\mathbb Q$ and natural logarithms, as in §2 on printed p. 5 (PDF p. 5) and §4 on printed p. 21 (PDF p. 21).
For a number field $K$ take $n_v=[K_v:\mathbb Q_v]/[K:\mathbb Q]$ and $h(\alpha)=\sum_v n_v\log\max(1,|\alpha|_v)$ in any field containing $\alpha$, with weights for that field.
For a nonzero polynomial $G$ let $A_v(G)$ be the sum of the coefficient moduli at infinity and their maximum at finite places.
Write $\|H\|_v$ for the maximum coefficient modulus.
For squarefree $H\in K[T]$ of degree $d\ge1$ the quantities in use are

$$
h_1(G)=\sum_v n_v\log A_v(G),\qquad
D_K(H)=\sum_{v\nmid\infty} n_v
 \log\frac{\|H\|_v^{2d-2}}{|\operatorname{disc} H|_v}.
$$

The product formula gives scalar invariance of $h_1$.
Homogeneity of the discriminant gives scalar invariance of each finite summand of $D_K$, and local primitive scaling makes its nonnegativity immediate from integrality.
The weights over each place sum to the original weight under extension.
For primitive integral $H$ over $\mathbb Q$ this gives $D_{\mathbb Q}(H)=\log|\operatorname{disc}H|$.

In (4.1)–(4.3) on printed p. 21 (PDF p. 21), fix $K$ and $0<\sigma<1$.
Let $G=\sum_j c_j x^{r_j}y^{s_j}\in K[x,y]$ have distinct exponent pairs, $\deg_x G\le L$ and $\deg_y G=m$.
Take a polynomial divisor $G_0$ of $G$ over $K$ divisible by neither variable, with $1\le n=\deg_yG_0\le m$.
For positive integers $B,L$ assume

$$
N=nB\longrightarrow\infty,\qquad h_1(G)=O(1),\qquad 1\le L\le BN^{-\sigma}.
$$

Put $\delta=\sigma/1000$ and $Q=\lfloor N^\delta\rfloor$.
For **every** integer $1\le q\le Q$, write $B=qB_q+a_q$ with $0\le a_q<q$ and require $G_0(x,x^{a_q}z^q)$ irreducible in $K[x^{\pm1},z^{\pm1}]$.
For any squarefree $H\mid G_0(T,T^B)$ in $K[T]$ with $d=\deg H\ge1$ and $H(0)\ne0$, the implication is

$$
D_K(H)\ge (1-o(1))d\log N\quad\Longrightarrow\quad d/N\longrightarrow1.
$$

There is no height bound imposed on $G_0$ or upper growth restriction on $m$ beyond the stated data.
The estimate at issue concerns a single divisor, which may be reducible.
For example, the alternating vertices discussed on printed p. 21 (PDF p. 21) occur for even $B$, $G_0=G=y-1$, $L=1$ and $H=T^{B/2}-1$.
Here $D_{\mathbb Q}(H)=d\log d$ by multiplying the derivatives at the roots, and $d=N/2$.
The order-two cover fails (4.2) since $a_2=0$ and $z^2-1$ splits.

<a id="nd26-u003-local"></a>
## Local truncations and the full determinant

On printed p. 22 (PDF p. 22), $R_l(P,T)$ keeps terms of degrees at least $D-l$ in a degree-$D$ polynomial $P$ and divides them by $T^{D-l}$, for $0\le l<D$.
At a nonzero root this equals the negative of the discarded part divided by the same power.
The two expressions have respectively nonnegative and strictly negative exponents.

For (4.4) take $H$ irreducible with root $\alpha$, set $K'=K(\alpha)$ and scale at a finite $v$ to a primitive integral $H_v$ with leading coefficient $c$.
In each component of $K'\otimes_K K_v$ use the first expression for $|\alpha|_v\le1$ and the second for $|\alpha|_v>1$.
Thus $1,R_1(H_v,\alpha),\ldots,R_{d-1}(H_v,\alpha)$ are integral there.
The triangular change from the power basis has determinant $c^{d-1}$.
Its square multiplies the squared Vandermonde of the conjugates to give $\operatorname{disc} H_v$, also for $d=1$ with an empty product.
These elements generate a full lattice inside the maximal order.
Writing them in an integral basis multiplies the discriminant of the maximal order by the square of an integral determinant.
Since $|\operatorname{disc}H_v|_v=|\operatorname{disc}H|_v/\|H\|_v^{2d-2}$ and a local uniformizer contributes $\log\#k_v/[K:\mathbb Q]$ to the weighted negative logarithm for residue field $k_v$, this proves

$$
\frac{\log \mathrm N_{K/\mathbb Q}\mathfrak d_{K'/K}}{[K:\mathbb Q]}\le D_K(H).
$$

For (4.5) on printed p. 22 (PDF p. 22), return to squarefree $H$ and let $V$ be a nonsingular evaluation matrix on all $d$ roots $\alpha_i$ of $H$, one column per root.
Each row has a polynomial expression in $T$ and one in $T^{-1}$ over $K$, with both Gauss norms bounded by $A_v=A_v(G)$ at each finite $v$.
The square of the determinant is in $K$ since Galois acts by column permutations.
At a finite place divide each row by a coefficient of $G$ of maximal modulus.
Expand in minors on the columns with $|\alpha_i|_v\le1$ and on the complementary columns, using the two expressions respectively.
Each minor is alternating over the valuation ring in the corresponding integral arguments, hence divisible there by their Vandermonde.
In the second group inversion divides the modulus of a difference by the product of the two moduli.
For a cross pair the ultrametric inequality gives a normalized difference of modulus one.
Multiplicativity of the Gauss norm, obtained by reducing primitive factors modulo the maximal ideal, now gives

$$
\frac{|\det V|_v}{A_v^d}\le
\prod_{i<j}\frac{|\alpha_i-\alpha_j|_v}
{\max(1,|\alpha_i|_v)\max(1,|\alpha_j|_v)}
=\frac{|\operatorname{disc}H|_v^{1/2}}{\|H\|_v^{d-1}}.
$$

The sum over all places of $2n_v\log(|\det V|_v/A_v^d)$ is $-2dh_1(G)$, and its finite part is at most $-D_K(H)$.
Thus the infinite part is at least $D_K(H)-2dh_1(G)$.

For (4.6) on printed p. 22 (PDF p. 22), $L<B$ separates the exponents $r+Bs$ for distinct pairs with $0\le r\le L$.
Both specializations are nonzero and $d\le N+L$, since $\deg_xG_0\le L$.
For $P=G(T,T^B)$ the rows $R_l(P,T)$ with $0\le l<d$ have successive degrees $0,\ldots,d-1$, giving a basis on the distinct roots.
At infinity one expression or the other bounds each entry by $A_v$ according to the root modulus.
Hadamard's inequality and $\sum_{v\mid\infty} n_v=1$ give $D_K(H)\le d\log d+2dh_1(G)$.
Consequently $d\ge N^{1-o(1)}$.
Where $d>N$ the upper bound already gives $d/N\to1$ since $L=o(N)$.
In the remaining case use the parameters on printed p. 23 (PDF p. 23),

$$
N^{1-\delta}\le d\le N,\qquad
E=N^{1-30\delta},\qquad \Delta=d+(d\log N-D_K(H))_+.
$$

Then $E\log N=o(d)$ and $d\le\Delta=o(d\log N)$.
All subsequent estimates are uniform for $1\le q\le Q$.

<a id="nd26-u003-rows"></a>
## Independent rows on each cover

In (4.7)–(4.8) on printed p. 23 (PDF p. 23), write $a=a_q$ and set

$$
F_\lambda=\sum_{s_j\ge m-\lambda} c_jx^{r_j}y^{s_j-m+\lambda},
\qquad h_q=\left\lfloor\frac d{nq}\right\rfloor-4(L+q+1).
$$

Take $x^l z^b F_\lambda$ for $0\le\lambda<n$, $0\le b<q$, $0\le l<h_q$ at $(x,y,z)=(\alpha,\alpha^B,\alpha^{B_q})$.
Here $d/(nq)\ge BN^{-2\delta}$, $B\ge N^{1000\delta}$ and $L/B\le N^{-1000\delta}$, so $h_q\sim d/(nq)>0$ eventually.
Since $y^{\lambda-m}G$ vanishes at each evaluation, the negative sum over $s_j<m-\lambda$ gives a second expression for $F_\lambda$ there.
The first expression for the whole row has nonnegative exponents.
In the second expression the exponents are at most $l+bB_q+L-B\le h_q-1+L-B_q-a<0$, using $\lfloor d/(nq)\rfloor\le B_q$.
Collecting equal exponents can only decrease the archimedean coefficient sum or the finite maximum, so the bounds for the original truncations still hold.

Reduction modulo $H$ tests the rank over $K$ because evaluation on its distinct roots identifies the scalar extension of $K[T]/(H)$ with a product of fields over a splitting field.
Suppose a nontrivial $K$-linear combination $J(x,y,z)$ vanishes in every column.
After $y=x^az^q$ the pairs $(\lambda,b)$ have distinct top degrees $q\lambda+b$ in $z$.
For the largest participating pair its coefficient is the nonzero product of $x^{a\lambda}$, the leading $y$-coefficient of $G$ and the corresponding polynomial in $x$ from the $l$-sum.
The result has degree below $nq$.
Condition (4.2) gives irreducibility over $K(x)$ by localization, since the nonzero constant and top coefficients in $z$ prevent a Laurent unit there.
Thus $J$ gives a nonzero element of the cover field of degree $nq$ over $K(x)$.
The subfield generated by $x,y$ has degree $n$ by $q=1$, so adjoining $z$ with $z^q=x^{-a}y$ has relative degree $q$.

Multiply $J(x,y,z)$ over all $q$ choices of $z$ and clear denominators by $x^{a(q-1)}$.
Before replacing $z^q$ the product is invariant under the $q$th roots of unity and has $z$-degree at most $q(q-1)$.
Only powers $z^{qj}$ with $0\le j\le q-1$ occur.
The resulting polynomial $J_0$ represents a nonzero multiple of the field norm and has degrees at most $q(h_q-1+L)+a(q-1)$ in $x$ and $q(n-1)+q-1$ in $y$.
Its $y$-resultant with $G_0$ is nonzero and has $x$-degree at most

$$
nq(h_q-1+2L)+na(q-1)-L
\le d-nq(2L+4q+5)+na(q-1)-L<d.
$$

At every $\alpha$ the product includes $z=\alpha^{B_q}$, so $J_0$ and $G_0$ share the finite root $\alpha^B$ there.
The resultant would vanish at $d$ distinct points.
This proves independence including $q=1$.

Complete to $V_q$ over $K$ using $d-nqh_q=O(nq(L+q+1))=O(N^{1-998\delta})$ of the basis rows.
This choice works for all embeddings.
For each infinite place the deficit $d\log N-2\log(|\det V_q|_v/A_v^d)$ is nonnegative by Hadamard.
By (4.5) its weighted mean is at most $d\log N-D_K(H)+2dh_1(G)=O(\Delta)$.
Fixed $K$ bounds each positive weight away from zero.
At any one fixed infinite place, divide $G$ and all matrices by $A_v$ for the complex estimates.
Then (4.9) on printed p. 24 (PDF p. 24) gives $\log|\det V_q|\ge \tfrac12 d\log N-O(\Delta)$ for every cover, with entries bounded by one.

Prescribing $r=O(E)$ rows for deletion permits a choice of $r$ columns by Laplace expansion.
There are at most $d^r$ terms and the removed minors have modulus at most $r^{r/2}$ for $r>0$.
Some complementary minor loses at most $O(E\log N)$ in log modulus.
The same reasoning applies with columns prescribed.
First delete the supplementary rows this way.
Later prescribe the remaining unindexed columns and choose the matching rows.
The argument gives no lower bound for arbitrarily prescribing both sides.

<a id="nd26-u003-index"></a>
## Indexing at one infinite place

For §4.3 on printed p. 24 (PDF p. 24), at most $L$ roots have $G(\alpha,Y)$ identically zero, by any one nonzero coefficient polynomial.
For the others the coefficient vector has projective height at most $Lh(\alpha)+h_1(G)$ by evaluation at each place.
For a root of a nonconstant polynomial with maximum coefficient modulus $C$ and actual leading coefficient $c$, the modulus is at most $C/|c|$ at finite places and $1+C/|c|$ at infinity by summing the lower powers geometrically.
Applying this to $\alpha^B$ and using the product formula for $c$ gives $(B-L)h(\alpha)\le h_1(G)+\log 2$.
This bound is independent of $m$ even if the degree drops.
The roots outside the exceptional fibres form whole $K$-orbits.
On each orbit the mean of $|\log|\alpha|_v|$ is at most $2h(\alpha)/n_v$, since the total weighted absolute logarithm equals $2h(\alpha)$ and the embeddings over $v$ give that orbit with equal multiplicity.
Thus the sum is $O(d/B)$, also on any subset retained later.
For each nonzero coefficient $c_j$ of the original $G$, the nonnegative $\log(A_w(G)/|c_j|_w)$ have weighted sum $h_1(G)$.
Consequently all nonzero normalized coefficients at $v$ have modulus bounded below by a uniform positive constant.

In §4.4 on printed pp. 24–25 (PDF pp. 24–25) use $x=e^{\mathrm i t}$ and

$$
w=N^{-40\delta}/L,\qquad u=wN^{-80\delta},\qquad \eta=wN^{-120\delta}.
$$

Partition $[0,2\pi]$ into intervals $I$ of lengths in $[w,2w]$ with a cut at zero.
Their midpoint discs of radius $8w$ map injectively under $t\mapsto x$ with bounded overlap, since $w=o(1)$ and the centers are spaced by at least $w$ modulo a period.
The polynomial $G_0$ has coprime coefficients in $K[x]$ by (4.2) at $q=1$ and exclusion of $x,y$ as factors.
It is separable over $K(x)$, so $R=\operatorname{Res}_y(G_0,\partial_yG_0)$ is nonzero with degree at most $(2n-1)L$.

At a fibre $x_0$ put $f=G_0(x_0,y)\ne0$, $b=n-\deg f$ and $g=\deg\gcd(f,f')$.
The specialized Sylvester map takes $(A,C)$ of degrees at most $n-2,n-1$ to $Af+Cf'$ of degree at most $2n-2-b$, divisible by the gcd.
The rank is at most $2n-1-b-g$.
Constant row operations therefore give at least $b+g$ rows vanishing at $x_0$, so $\operatorname{ord}_{x_0}R\ge b+g$.
This also covers constant $f$ with $g=0$.
Among the $n$ limiting projective roots, $b$ are at infinity and a multiple finite root of multiplicity $e\ge2$ accounts for at most $2(e-1)$ branches.
A simple zero costs at most one more.

Follow the roots from a regular base point along paths defining generators around the zeros of $RG_0(x,0)$ in the disc.
Mark the germs arriving at infinity, a multiple root or zero.
Continuity of the projective root multiset gives the counts above along each path.
Every unmarked germ arrives at a simple finite nonzero value for every chosen path, hence extends there by the implicit function theorem and is fixed by all the generators.
It is single valued throughout the punctured disc and extends across the punctures, with the surviving branches pairwise distinct.
Summing $b+2g+\mathbf1_{f(0)=0}$ with bounded overlap gives (4.10), a total of $O(nL)$ missing branches over the intervals.

For (4.11) on printed p. 25 (PDF p. 25), each surviving branch $y_i$ has $\log|y_i|$ harmonic.
The supremum $A_{I,i}$ of its absolute value on the radius-$4w$ disc is bounded by $O(w^{-2})$ times its absolute integral over the radius-$8w$ disc by submean.
Almost everywhere in $|\operatorname{Im}t|<8w$ the branches occur among the nonzero roots of $G(e^{\mathrm i t},Y)$ counted with multiplicity.
Let $C_+,C_-$ be the highest and lowest nonzero coefficient polynomials in $Y$.
After removing the lowest power, the coefficient sum in modulus is at most $e^{8Lw}$.
Jensen's formula for this polynomial and its reversal bounds the sum of absolute root logarithms by $16Lw-\log|C_+(x)|-\log|C_-(x)|$.
For each sign the horizontal period mean of $\log|C_\pm|$ is at least $\log|c_\pm|-8Lw$ by removing the initial $x$-power and applying Jensen at zero, where $c_\pm$ is the first nonzero coefficient.
The uniform coefficient bound therefore gives an integral $O(w)$ over the strip in one period.
Bounded overlap yields $\sum_{I,i} A_{I,i}\ll1/w$, so discarding $A_{I,i}>N^{40\delta}$ costs $O(L)$ more branches.

Subdivide into patches of lengths in $[u,2u]$ and assign distinct labels $1,\ldots,n$ to the surviving branches on each patch, independently across patches and once for all covers.
Choose $g_i=\log y_i$ with imaginary part in $[-\pi,\pi]$ at the patch midpoint.
On the $2u$-neighbourhood the interior gradient bound for $\operatorname{Re}g_i$ gives $|g_i'|\ll N^{40\delta}/w$.
Since $uN^{40\delta}/w=o(1)$, integration gives $|\operatorname{Im}g_i|\le\pi+1$ and $|g_i|\ll N^{40\delta}$.

In (4.12)–(4.13) on printed pp. 25–26 (PDF pp. 25–26) represent $k$ by $0\le k<B$ and put $t_k=2\pi k/B$.
For each label present with $t_k$ at distance at least $4\eta$ from the patch ends, the map $t\mapsto t_k+g_i(t)/(\mathrm i B)$ contracts the closed disc of radius $C_1N^{40\delta}/B$ about $t_k$ into itself for fixed large $C_1$.
Indeed $N^{40\delta}/(B\eta)\le N^{-800\delta}$ and $N^{40\delta}/(Bw)\le N^{-920\delta}$.
Its fixed point gives $\alpha=e^{\mathrm i t}$ with $\alpha^B=y_i(t)$.
All such $\alpha$ are distinct since the real parts stay inside their respective patches in $(0,2\pi)$, branches in a patch have distinct values and $\mathrm i Bt=g_i(t)+2\pi\mathrm i k$ recovers $k$ on a branch.
Missing labels and trimmed patch ends cost respectively

$$
O(nL(Bw+1)) + O((n/u)(B\eta+1))=O(E),
$$

using $Lw=\eta/u=N^{-40\delta}$ and $(Bu)^{-1}\le N^{-880\delta}$.
Remove the at most $L$ exceptional vertical fibres too.
At least $N-O(E)$ distinct roots of a polynomial of degree at most $N+L$ remain, so at most $O(E)$ roots of $H$ lack an index.
Keep the pairs giving roots of $H$ and write $I_i$ for their grid indices and $d_i=|I_i|$.
These sets are independent of $q$.
With $\theta_\alpha=\operatorname{Re}t$ and $\rho_\alpha=|\log|\alpha||$, the imaginary part of the fixed point equation and the orbit bound give

$$
|\theta_\alpha-t_k|\le(\pi+1)/B,\qquad
\sum_{\alpha\ \mathrm{indexed}}\rho_\alpha\ll d/B.
$$

<a id="nd26-u003-approximation"></a>
## Fourier approximation and selection of columns

Lemma 4.2 on printed p. 26 (PDF p. 26) uses $P_*=\lceil LN^{300\delta}\rceil$ and $s=\lceil N^{70\delta}\rceil$.
Each patch has its own function, holomorphic and bounded by two on its $\eta$-neighbourhood.
The periodic cutoff is the indicator of distances at least $3\eta/2$ from all endpoints convolved with $s+2$ probability boxes of radius $\eta/(4(s+2))$.
Their total radius is $\eta/4$, so the cutoff vanishes within $\eta$ and equals one beyond $2\eta$.
Differentiating $j\le s$ separate boxes costs at most $(Cs/\eta)^j$ by total variation and leaves two boxes for continuity.
The piecewise product is periodic and $C^s$ because it vanishes near every cut.
Cauchy's estimate on circles of radius $\eta/2$ and Leibniz's rule bound its $s$th derivative by $C(Cs/\eta)^s$.
Integrating by parts $s$ times gives a real uniform Fourier tail at most

$$
C P_*\left(\frac{Cs}{\eta P_*}\right)^s\le e^{-3N^{60\delta}},
$$

since $\eta P_*/s\gg N^{70\delta}$ and $P_*\le B\le N$ eventually.
The Laurent truncation $p$ has support in $[-P_*,P_*]$ and circle supremum at most three.

At a real $t_0$ at least $3\eta$ from the endpoints write $t=t_0+z/P_*$ and let $D(z)$ be the given patch function at $t$ minus $p(e^{\mathrm i t})$.
Since $1/P_*<\eta$, the error $D(z)$ is holomorphic near the closed unit disc and the cutoff is one on its real diameter.
The maximum principle applied to $X^{P_*}p(X^{\pm1})$ gives $|p(e^{\mathrm i t})|\le3e^{P_*|\operatorname{Im}t|}$, hence $|D|\le2+3e$ there.
In the upper half-disc $U=2\operatorname{Im}z+\operatorname{Re}(z^2)$ is harmonic, nonnegative on the diameter and equal to $1+2y(1-y)\ge1$ on the semicircle with $y=\operatorname{Im}z$.
For $A=3N^{60\delta}$, subharmonic comparison gives $\log|D|\le-A+(A+\log(2+3e))U$.
Reflection covers the lower half-disc.
Taking $t_0=\operatorname{Re}t$ gives $|z|\le C_1 P_*N^{40\delta}/B=o(1)$ in the required strip, proving (4.14) with error $e^{-N^{60\delta}}$.

Write $e(t)=\exp(2\pi\mathrm i t)$ and $h=k\bmod q$ in $\{0,\ldots,q-1\}$ using the fixed representative of $k$.
On printed pp. 26–27 (PDF pp. 26–27) a sheet is a pair $(i,h)$.
The identity $B=qB_q+a$ and (4.12) give $\alpha^{B_q}=e(h/q)\exp((g_i(t)-\mathrm i at)/q)$.
Apply the lemma separately for each $b,\lambda,i$ to

$$
f_{b\lambda i}(t)=
 \exp\big(b(g_i(t)-\mathrm i at)/q\big)
 F_\lambda(e^{\mathrm i t},y_i(t)),
$$

using zero on patches lacking the label.
When $|y_i|\le1$ the powers contributing to the modulus have exponents at least $b/q$.
For $|y_i|>1$ the complementary expression gives exponents at most $-1+b/q<0$.
The remaining bound is $e^{(L+q)\eta}\le2$ by normalization.
The root parameters lie in the trimmed region of (4.14).
For the retained rows and indexed columns the approximation (4.15) is $\alpha^l e(bh/q)p_{b\lambda i}(\alpha)$.
Multiplying the error by $|\alpha|^l\le\exp(O(N^{40\delta}))$ leaves entrywise error at most $e^{-N^{60\delta}/2}$, so the approximating entries have modulus at most two.

After the two prescribed deletions the exact minor still has log modulus at least $\tfrac12d\log N-O(\Delta)$.
Expand its determinant column by column into approximations and errors.
By Hadamard, terms using more than $E$ error columns have total modulus at most $\exp(O(d\log N)-EN^{60\delta}/2)$, negligible since $EN^{60\delta}=N^{1+30\delta}$.
Among the remaining at most $2^d$ terms, a largest one loses at most $O(d)$ in log modulus.
Expanding it along its error columns costs another $O(E\log N)$.
This gives a square minor of the approximation alone of size $d'=d-O(E)$ with the same lower bound up to $O(\Delta)$.
Its selected columns may depend on $q$.

<a id="nd26-u003-gram"></a>
## Gram determinants and separated additions

For (4.16) on printed p. 27 (PDF p. 27), put $m_q=h_q+2P_*$.
Form $W$ with $d'$ columns and $nqm_q$ rows $(i,h,l')$ for $-P_*\le l'<h_q+P_*$.
A column has $\alpha^{l'}$ on its own sheet and zeros elsewhere.
The selected approximation matrix is $UW$, where row $(l,b,\lambda)$ of $U$ has entry $e(bh/q)[X^j]p_{b\lambda i}$ at $(i,h,l+j)$ for $|j|\le P_*$ and zeros elsewhere.
By circle Parseval the squared row norm is at most $9nq$.
Cauchy–Binet and Cauchy–Schwarz on the minors, then Hadamard, yield

$$
|\det(UW)|^2\le\det(UU^*)\det(W^*W)\le(9nq)^{d'}\det(W^*W).
$$

Thus $\log\det(W^*W)\ge d'\log(B/q)-O(\Delta)$ since $N=nB$.
Full column rank forces at most $m_q$ columns per sheet.
We have $nqP_*\ll N^{1-699\delta}$, so $nqm_q=d+O(E)$ and $m_q\sim d/(nq)$.
Shifting every exponent by $P_*$ multiplies each column by $\alpha^{P_*}$ and changes the logarithm by at most $2P_*\sum\rho_\alpha=O(d)$.

On printed pp. 27–28 (PDF pp. 27–28), add $r$ unit points to each shifted block $W_0$ missing $r$ columns, maximizing the resulting Vandermonde modulus.
The average of the squared modulus over independent points with Haar probability measure equals $r!\det(W_0^*W_0)$.
Indeed, expansion in the new columns gives alternants with disjoint Fourier supports for different row sets and $r!$ distinct signed monomials for each set.
Cauchy–Binet sums the old squared minors, with empty determinant one if the block was empty.
The maximum is positive and at least the square root of that average.
Varying one added point gives a polynomial of degree below $m_q$ attaining its circle maximum there and vanishing at every other added point.
Reversal bounds the supremum out to radius $1+1/m_q$ by $e$ times the maximum, so Cauchy's derivative estimate gives angular separation at least $1/(em_q)$ between added points on that sheet.

With $V_{i,h}$ the completed matrices and $M_q=B/q$, the block product and $(nqm_q-d')\log M_q=O(E\log N)$ give (4.17),

$$
\sum_{i,h}\log|\det V_{i,h}|^2\ge nqm_q\log M_q-O(\Delta).
$$

If $r_i$ original columns remain on label $i$, then $\sum_i(d_i-r_i)\le d-d'$ and $\sum_i(qm_q-r_i)=nqm_q-d'$.
Adding $|nqm_q-d|$ bounds $\sum_i|d_i-d/n|$ by $O(E)$, as in (4.18).

<a id="nd26-u003-energy"></a>
## Logarithmic energy and the return to the grid

For (4.19) on printed pp. 28–29 (PDF pp. 28–29) put $M=M_q$, $u_\alpha=\exp(-\rho_\alpha)$ and $\rho_\alpha=0$ on added points.
On a completed sheet write $Z_j=\sum_\alpha u_\alpha^{|j|}e^{\mathrm i j\theta_\alpha}$ and $s=e^{-1/M}$.
Absolute convergence of the logarithm series and pairing conjugate terms give

$$
\sum_{j\ge1}\frac{s^{2j}|Z_j|^2}{j}
=-\sum_{\alpha,\beta}\log|1-s^2u_\alpha u_\beta
 e^{\mathrm i(\theta_\alpha-\theta_\beta)}|.
$$

Since $1-s^2u_\alpha^2\ge 1-e^{-2/M}\gg 1/M$, the diagonal contributes at most $m_q\log M+O(m_q)$.
For $z=u_\alpha u_\beta e^{\mathrm i(\theta_\alpha-\theta_\beta)}$ the difference $|1-s^2z|^2-s^2|1-z|^2$ equals $(1-s^2)(1-s^2|z|^2)\ge0$.
Divide $|\alpha-\beta|$ by $\max(1,|\alpha|)\max(1,|\beta|)$.
The quotient equals $|1-z|$ for moduli on opposite sides of one.
Otherwise its square falls short of $|1-z|^2$ by $(1-u_\alpha^2)(1-u_\beta^2)$.
The ordered off-diagonal pairs thus contribute at most $-\sum_{i,h}\log|\det V_{i,h}|^2$ over all sheets plus

$$
O\left(nqm_q^2/M + m_q\sum_\alpha\rho_\alpha\right)=O(d),
$$

since $m_q\ll M\le B$ and (4.13) holds.
The diagonal main term cancels by (4.17).
Since $s^{2j}\ge e^{-6}$ up to $3M$, conjugating for negative frequencies yields $\sum_{i,h}\sum_{1\le|j|\le3M}|Z_{i,h,j}|^2/|j|\ll\Delta$.

For (4.20) on printed p. 29 (PDF p. 29), bounded occupancy means at most a constant number of angles on any arc of length $1/M$.
The grid points on a sheet are spaced by at least $2\pi q/B$ away from the single wraparound gap, so this holds even for $q\nmid B$.
Perturbations by $O(1/B)$ preserve bounded occupancy, and the added points satisfy it separately by separation.
For a trigonometric polynomial $f$ of degree at most $3M$, bound each $|f(\theta)|^2$ by its average on a centered arc of length $1/M$ plus $\int 2|ff'|$ on that arc.
Bounded overlap and $\|f'\|_2\le3M\|f\|_2$ give $\sum_\theta |f(\theta)|^2\ll M\int_0^{2\pi}|f(t)|^2dt$.

Define $Z'_j$ by returning each retained original point to $e(k/B)$ and leaving the additions fixed.
For $f(z)=\sum_{1\le j\le3M}a_j z^j$ use paths from the grid along the circle to $e^{\mathrm i\theta_\alpha}$ and then radially to $u_\alpha e^{\mathrm i\theta_\alpha}$.
Their lengths $L_{i,h}$ summed within each sheet satisfy $\sum_{i,h}L_{i,h}\ll d/B$ by (4.13) and $1-u_\alpha\le\rho_\alpha$.
On a sheet the angular arcs have bounded overlap, so the integral of $|f'|^2$ along them is $O(\sum j^2|a_j|^2)$.
On the radial paths extend to $0\le r\le1$ and apply (4.20) at each radius to $f'(re^{\mathrm i t})$.
Integration bounds the radial total by $O(M\sum j^2|a_j|^2/(2j-1))$.
Both bounds are $O(M\sum j|a_j|^2)$.
Cauchy–Schwarz on the paths gives

$$
\left|\sum_j a_j(Z_j-Z'_j)\right|^2
\ll L_{i,h}M\sum_j j|a_j|^2.
$$

Taking $a_j=\overline{Z_j-Z'_j}/j$ and summing the resulting bounds over sheets costs $O(Md/B)=O(d)$ in the weighted squared error.
This proves (4.19) for $Z'$ using only the first moment of $\rho_\alpha$.

<a id="nd26-u003-frequencies"></a>
## Rounding and summing rational frequencies

In (4.21)–(4.22) on printed p. 29 (PDF p. 29), for $0\le b<q$ and integer $j,\ell$ write

$$
S_i(\ell)=\sum_{k\in I_i}e(\ell k/B),\qquad
T_{i,b,j}=\sum_{k\in I_i}e(bk/q+jk/B),\qquad
T'_{i,b,j}=\sum_{h=0}^{q-1}e(bh/q)Z'_{i,h,j}.
$$

Orthogonality in $h$ multiplies the squared norm by $q$, giving $\sum_{i,b}\sum_{1\le |j|\le3M}|T'_{i,b,j}|^2/(q|j|)\ll\Delta$.
At zero each completed sheet has $m_q$ points, so $T'_{i,b,0}=0$ for $b\ne0$.
Before the transform the difference consists of omitted grid points and added points with opposite signs.
For each set of $r$ such points on a sheet the sampling operator of (4.20) has norm $O(\sqrt M)$ on the coefficient space by Parseval.
Its adjoint applied to point weights of modulus one gives squared Fourier norm $O(Mr)$ over $|j|\le3M$.
The total count is $O(E)$, so $\sum_{i,b}\sum_{|j|\le3M}|T_{i,b,j}-T'_{i,b,j}|^2\ll qME=BE$.

For (4.23) on printed p. 30 (PDF p. 30) the missing phase in $S_i(bB_q+j)$ relative to $T_{i,b,j}$ is $\exp(-\mathrm i ba_qt_k/q)$.
Apply Lemma 4.2 on the cut patches to $\exp(-\mathrm i ba_qt/q)$, bounded by $\exp(q\eta)\le2$, taking the exact constant one when $b=0$.
At the original grid angles the cutoff is one, so the resulting coefficients satisfy

$$
S_i(bB_q+j)=\sum_{|l|\le P_*} c_{b,l}T_{i,b,j+l}
 +O(B e^{-N^{60\delta}}).
$$

The plus shift gives the multiplier $p_b(e^{-\mathrm i t})$ for the Fourier convention $\sum_j a_je^{\mathrm i jt}$.
Its circle bound gives operator norm at most three on $\ell^2(\mathbb Z)$.
For $|j|\le M$ first truncate the inputs at $3M$, valid since $P_*=o(M)$.
The total squared cost of replacing $T$ by $T'$ is $O(BE)$ by (4.22), and the approximation error is negligible over $O(nqM)=O(N)$ outputs.

For (4.24) on printed p. 30 (PDF p. 30) take $J_0=BN^{-6\delta}$ as a lower frequency cutoff.
On $J_0\le j\le M/2$ the error weighted by $1/(qj)$ costs $O(N^{6\delta}E)=o(d)$.
Each dyadic output interval $[J,2J)$ beginning at $J_0$ uses inputs only in $[J/2,3J]$ since $P_*=o(J_0)$.
The weights there are comparable to $1/(qJ)$ and the enlarged intervals have bounded overlap.
Applying the multiplier bound on each interval and then (4.21) gives

$$
\sum_{i,b}\sum_{J_0\le j\le B/(2q)}
 \frac{|S_i(bB_q+j)|^2}{qj}\ll\Delta.
$$

For $1\le\ell<B$ with $\|q\ell/B\|_{\mathbb R/\mathbb Z}\le1/Q$ choose the nearest integer $b$ and set $j=\ell-bB_q$.
If that integer is $q$, use $b=0$ and $j=\ell-B$ instead.
In either case $\ell=bB_q+j\bmod B$ and $|j|\le B/(qQ)+q$.
Because $q+P_*=o(B/(qQ))$, the necessary inputs satisfy $|j'|\le2B/(qQ)$.
The zero input of $T'$ vanishes for $b\ne0$, and for $b=0$ the convolution is the identity with $j\ne0$.
Each remaining input satisfies $q|j'|\le2B/Q$.
Distinct $\ell$ give distinct pairs $(b,j)$ for fixed $q$.
The convolution bound and (4.21) thus bound the sum of $|S_i(\ell)|^2$ over these $\ell$ and $i$ by $O(BE+B\Delta/Q)$.
Summing for $q\le Q^{1/4}$ gives $O(BEQ^{1/4}+B\Delta/Q^{3/4})=o(dB/\log N)$.

For each remaining $\ell$ on printed p. 30 (PDF p. 30), placing the $Q+1$ fractional parts of $j\ell/B$ for $0\le j\le Q$ in $Q$ equal intervals and reducing the resulting fraction gives coprime $b_0,q_0$ with

$$
Q^{1/4}<q_0\le Q,\qquad
|\ell/B-b_0/q_0|\le1/(q_0Q).
$$

A smaller reduced denominator would already have been counted.
In each full block of $q_0$ consecutive $q$ up to $Q$, the residues $v=qb_0\bmod q_0$ run through all classes.
For $4\le v\le q_0/4$ the error in $q\ell/B$ is at most $1/q_0$, so no integer is crossed.
Putting $b=\lfloor q\ell/B\rfloor$ and $j=\ell-bB_q$ gives $0\le b<q$ and

$$
\frac{B(v-1)}{qq_0}\le
j=\frac Bq\{q\ell/B\}+\frac{ba_q}{q}
\le\frac{B(v+1)}{qq_0}+q.
$$

Here $j\ge3B/Q^2\ge J_0$ and $q^2q_0\le Q^3=o(B)$ gives $j\le B/(2q)$ and $1/(qj)\gg q_0/(Bv)$.
The harmonic sum in each block contributes $\gg q_0\log q_0/B$.
There are at least $Q/(2q_0)$ blocks, so every remaining $\ell$ receives weight $\gg Q\log Q/B$.
Each $(q,b,j)$ specifies just one residue $\ell$.

Summing (4.24) over $q$ and restoring the small denominators gives the conclusion on printed p. 31 (PDF p. 31),

$$
\sum_i d_i(B-d_i)=\sum_i\sum_{\ell=1}^{B-1}|S_i(\ell)|^2
\ll \frac{B\Delta}{\log Q}=o(dB).
$$

The equality is finite Parseval with the zero term $d_i^2$ removed, and $\log Q\sim\delta\log N$.
On $[0,B]$ the function $t(B-t)$ is $B$-Lipschitz.
Using (4.18) at $d/n$ makes the left side $dB(1-d/(nB))+O(BE)$.
Since $E=o(d)$ this proves (4.3).

<a id="nd26-u003-discriminant-use"></a>
## The relative discriminant in §7.1

The conventions on printed p. 2 (PDF p. 2) take Laurent polynomials up to scalar monomial units.
For an integral matrix $U$, $F_U$ sends exponent $v$ to $U^t v$, and $\nu(U)$ is the least sup norm of a nonzero integral $v$ with $U^t v=0$, or infinity for an empty set.
The superscript $\circ$ removes all geometric factors $X^v-\zeta$ for primitive $v$ and roots of unity $\zeta$, with multiplicity.
Full affine rank means the exponent differences span the ambient real vector space.

On printed p. 38 (PDF p. 38), fix a number field $K$ and an irreducible Laurent polynomial $F$ over $K$ in $r\ge2$ variables of full affine rank $r$.
Write $\mathbf a=g\mathbf a_*$ with $g>0$ the coordinate gcd and $\nu(\mathbf a)=\nu(\mathbf a_*)\to\infty$.
Then $N_*=\|\mathbf a_*\|_\infty\to\infty$ since only finitely many primitive columns of bounded norm exist and each has a nonzero integral relation.
The rational squarefree part $R$ of the product of the conjugates of $F$ is irreducible over $\mathbb Q$ because the geometric factors of $F$ are transitive over $K$ and taking all embeddings gives one orbit over $\mathbb Q$.
The factor $F$ divides $R$ by separability, so additivity of widths gives full rank.

For a nontorsion root $\alpha$ of $F_{\mathbf a}$, the number $\alpha^g$ is a nontorsion root of $R_{\mathbf a_*}$.
Use Theorem 3.1 on printed p. 11 (PDF p. 11) conditionally for this fixed rational polynomial and primitive column.
It gives simplicity, $h(\alpha^g)\ll_{K,F}1/N_*$ and

$$
\log\operatorname{rd}(\mathbb Q(\alpha^g))\ge
\log N_*-O_{K,F}(\log\log N_*),
\qquad \operatorname{rd}(D)=|\operatorname{Disc}D|^{1/[D:\mathbb Q]}.
$$

Changing the Euclidean norm to the sup norm costs $O_F(1)$ in the logarithm.
Simplicity passes to $F_{\mathbf a}$ since $T\mapsto T^g$ has nonzero derivative at $\alpha$.
For $H$ the minimal polynomial over $K$ and $K'=K(\alpha)$, the discriminant tower formula gives $\operatorname{rd}(K')\ge\operatorname{rd}(\mathbb Q(\alpha^g))$ by integrality of the relative discriminant norm.
The same formula over $K$ and (4.4) give exactly (7.1),

$$
D_K(H)\ge \frac{\log\mathrm N_{K/\mathbb Q}\mathfrak d_{K'/K}}{[K:\mathbb Q]}
=d\big(\log\operatorname{rd}(K')-\log\operatorname{rd}(K)\big)
\ge d\log N_*-O_{K,F}(d\log\log N_*).
$$

Both logarithms carry the factor $d=[K':K]$.
For $g\le(\log N_*)^4$ the change to $X=\|\mathbf a\|_\infty=gN_*$ adds at most $4\log\log N_*$ to the main logarithm.

<a id="nd26-u003-plane"></a>
## Application to the plane section in Lemma 7.4

On printed pp. 41–42 (PDF pp. 41–42), use $X$ for the size called $N$ there and $N_4$ for the size in Theorem 4.1.
Take $\mathbf a=V\mathbf w$ with the columns of $V$ a basis of a saturated rank-$s$ lattice, $s\ge2$, $\|V\|_\infty\le N_*^{o(1)}$ and $\nu(\mathbf w)\ge N_*^\rho$ for fixed $\rho>0$.
Assume $G=F_V^\circ$ remains irreducible over $K$ under every full-rank lattice in $\mathbb Z^s$ containing $\mathbf w$.
First assume $g\le(\log N_*)^4$.
Since $\nu(V)\ge\nu(\mathbf a)$, Lemma 7.2 on printed p. 40 (PDF p. 40) supplies full rank of $G$ conditionally.
Its coordinate widths are bounded by those of $F_V$, hence $X^{o(1)}$.
Choose an invertible square submatrix of $V$ of order $s$.
Its integral determinant has modulus at least one, and its cofactors have size at most $X^{o(1)}$, so inversion on the chosen rows gives a left inverse of size at most $X^{o(1)}$.
Together with $\mathbf a=V\mathbf w$ this yields $\|\mathbf w\|_\infty=X^{1+o(1)}$, and $\nu(\mathbf w)\ge X^{\rho/2}$ eventually.

With $\rho/2$ as input, take (6.1)–(6.2) of Theorem 6.1 on printed p. 37 (PDF p. 37) conditionally.
Write $\delta_6=\gamma/(4s)$ for its fixed positive exponent, where $0<\gamma<\min(\rho/4,1/(8s))/(100(C_s+1))$ in its notation.
It supplies $\mathbf w=\mathbf r+B\mathbf c$, $1\le\|\mathbf c\|_\infty\le X^\gamma$, $B\sim\|\mathbf w\|_\infty/\|\mathbf c\|_\infty$ and $\|\mathbf r\|_\infty\le BX^{-2\delta_6}$.
Use the same $B,\mathbf r,\mathbf c$ for every $q\le X^{\delta_6}$.
Let $J=F(x^{V\mathbf r}y^{V\mathbf c})$ and let $J_0$ be the primitive part in $y$ of $G(x^{\mathbf r}y^{\mathbf c})$ over $K[x^{\pm1}]$.
Shift both by monomials to ordinary polynomials divisible by neither variable.
The Laurent divisibility gives $J_0\mid J$ in $K[x,y]$ since least exponents add in each variable.
Substitution $y=x^{a_q}z^q$ multiplies the coefficients of $J_0$ by Laurent units in $x$ at distinct powers of $z$, preserving primitivity.
Over $K(x)$ the resulting polynomial agrees up to a Laurent unit with $G(x^{\mathbf r+a_q\mathbf c}z^{q\mathbf c})$.
Thus (6.2) supplies (4.2) by Gauss's lemma.

For the identity $J_0(T,T^B)^\circ=F_{\mathbf a}^\circ$ up to units on printed p. 41 (PDF p. 41), all terms of $F_{\mathbf a}$ remain distinct by $\nu(\mathbf a)\to\infty$.
Consequently none of the factors vanishes identically, and removed torsion factors specialize to units or products of torsion factors.
A nontorsion zero $\beta\ne0$ of the removed content would make $F(\beta^{V\mathbf r}y^{V\mathbf c})$ identically zero.
Since $V\mathbf c\ne0$ and $F$ has full rank, grouping terms by their $V\mathbf c$ weights gives at least two classes.
At $y=\beta^B$ each class gives a vanishing proper subsum at $\beta^{\mathbf a}$.
Such a subsum is coprime to $F$ because divisibility would force a quotient of width zero in every direction by support inclusion, hence a monomial unit preserving the number of terms.
There are only finitely many fixed subsums.
The common-zero input of §7.1 would exclude all these $\beta$ for sufficiently large $\nu(\mathbf a)$.

On printed p. 42 (PDF p. 42), put $n_0=\deg_yJ_0$, $L=\max(1,\deg_xJ)$ and $N_4=n_0B$.
The distinct terms after line specialization were already distinct on the plane, so $h_1(J)$ is bounded by the fixed coefficient data of $F$.
The $x$-width is $O_F(\|V\|_\infty\|\mathbf r\|_\infty)$ and $B\ge X^{1-\gamma-o(1)}$, hence $L\le BX^{-\delta_6}=o(X)$ eventually.
The extremal $y$-terms of $J$ differ after specialization by at least $B\deg_y J-L$, giving $N_4\le B\deg_y J\le\operatorname{width}(F_{\mathbf a})+L=O_F(X)$.
Conversely Lemma 7.2 and the preceding identity give $X\ll_{K,F}\operatorname{width}(F_{\mathbf a}^\circ)\le N_4+L$.
Thus $1\le n_0\le\deg_y J$, $N_4\asymp X$ and $L=o(N_4)$.

A splitting gives an irreducible nontorsion factor $H$ of degree $1\le d\le(N_4+L)/2$ dividing $J_0(T,T^B)$ after clearing units, squarefree in characteristic zero and with $H(0)\ne0$.
Equation (7.1) gives $D_K(H)\ge(1-o(1))d\log N_4$ because $\log N_4=\log X+O(1)$.
Apply Theorem 4.1 along any sequence of splittings to $(J,J_0)$ with $\sigma=\delta_6/2$.
Indeed $L\le BN_4^{-\sigma}$ and $\lfloor N_4^{\sigma/1000}\rfloor\le X^{\delta_6}$ eventually.
Its conclusion $d/N_4\to1$ contradicts the half-degree bound.
For arbitrary $g$, saturation gives $\mathbf w_*=\mathbf w/g$ integral.
For $t\mid g$ with $t\le(\log N_*)^4$, every full-rank lattice containing $t\mathbf w_*$ contains $\mathbf w$ and $\nu(t\mathbf w_*)=\nu(\mathbf w)$.
Thus the same check applies along any sequence of such divisors to $t\mathbf a_*$.
The rest of the passage to arbitrary $g$ on printed p. 42 (PDF p. 42) requires further results outside this inspection.

<a id="nd26-u003-inputs"></a>
## Dependencies and limits of the evidence

The proof of Theorem 4.1 uses ordinary facts about number field absolute values, polynomial arithmetic, finite-dimensional determinants, holomorphic functions, covering spaces and Fourier series.
I checked the estimates above using these foundations.
The theorem assumes the discriminant lower bound and all the cover irreducibilities.
Its proof uses neither Theorem 3.1 nor the construction of the covers.
For the applications in §7 the outstanding checks are the discriminant bound of Theorem 3.1, the simultaneous choices in Theorem 6.1 and the full rank and width estimates of Lemma 7.2, at the exact scopes above.

The content argument also needs the following input on printed p. 38 (PDF p. 38).
For fixed coprime Laurent polynomials $P,Q$ over a number field, no nontorsion $\beta\in\overline{\mathbb Q}^{\times}$ may satisfy $P(\beta^{\mathbf a})=Q(\beta^{\mathbf a})=0$ once $\nu(\mathbf a)$ is sufficiently large, including nonprimitive $\mathbf a$.
A common geometric factor would bring its whole Galois orbit, so the common locus and the finite union of its conjugates have codimension at least two when nonempty.
The latter union is defined over $\mathbb Q$ and admits fixed integral equations.
The initial review did not include reference [2].
The coordinating agent subsequently checked [AAS25, Theorem 1.2](../AAS25/Yin_U001.md#aas25-u001), including the [fixed number-field case](../AAS25/Yin_U001.md#number-field).
This covers all nonzero directions, also after replacing the parameter by any positive power.

The introductory comparison on printed p. 20 (PDF p. 20) cites Mah64, Theorem 1, for bounded Mahler measure.
For $H=c\prod_{i=1}^d(T-\alpha_i)$ write $M(H)=|c|\prod_i\max(1,|\alpha_i|)$.
Under the bound $|\operatorname{disc} H|\le d^d M(H)^{2d-2}$, taking logs gives the stated upper bound $d\log d+O(d)$ for bounded multiplicative $M(H)$.
On printed p. 21 (PDF p. 21), (3.1) on printed p. 12 (PDF p. 12) would give vanishing heights, and nontorsion makes a one-dimensional sequence strict because proper algebraic subgroups are finite.
This matches the [local account of Bil97, Theorem 1.1](../Bil97/Yin_U001.md#strict-small-points-and-orbit-measures), printed pp. 465–467 (PDF pp. 1–3), for weak convergence of full orbit probabilities.
I checked that comparison through the local account only.
Ordinary weak convergence allows alternating vertices and does not imply the needed grid estimate.

The reference to DNS17, Theorem 1.2 on printed p. 21 (PDF p. 21), the historical comparisons with Birch and Merriman [9], Nakagawa [38, Proposition 1.1] and Wood [57, §2.1] on printed p. 22 (PDF p. 22), and the comparison with Sou19 [53] on printed p. 28 (PDF p. 28) supply context.
The truncation discriminant identity and Fourier bounds used here are derived in the text.
I did not inspect the original sources behind these comparisons or Mah64 and Bil97.
The corresponding bibliography entries appear on printed pp. 45–47 (PDF pp. 45–47).
For [53] the rendered entry on printed p. 47 (PDF p. 47) gives DOI `10.1080/00029890.2019.1546078`.
On 27 December 2026 UTC the coordinating agent checked the [publisher record](https://www.tandfonline.com/doi/abs/10.1080/00029890.2019.1546078) and the [Crossref entry](https://api.crossref.org/works/10.1080/00029890.2019.1546078) for the same title, volume 126, issue 3 and pp. 226–236.
Both support the DOI printed in [53].
This resolves the locator discrepancy with the former local Sou19 entry ending in 1546083 and has no effect on (4.19)–(4.24).
