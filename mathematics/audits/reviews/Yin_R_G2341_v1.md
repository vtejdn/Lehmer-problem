---
author: Yin
---
# The deduction of Theorem A from the inputs to §7 of ND26

## Finding

**Section 7 proves Theorem A conditional on the specified earlier results.**
For each fixed number field $K$ and irreducible Laurent polynomial $F$ over $K$ with $F^\circ\doteq F$, §7 gives a finite set of nonsingular integral matrices such that each $a$ of sufficiently large $\nu(a)$ admits $a=Ub$ with $U$ in the set.
For $F_U\doteq\prod_i J_i$ factored over $K$, the factors of $F_a^\circ$ are precisely the pairwise nonassociate nonunits $(J_i(T^b))^\circ$, each irreducible over $K$.
I found no missing implication in this assembly or material overstatement of it in U005.
The direct earlier inputs are Theorem 3.1, (4.4), Theorem 4.1 and Theorem 6.1.
Section 2 enters through Theorem 3.1 and §5 through the construction in §6.
I took those results at their statements and did not audit the internal proofs in §§2–6.
This finding concerns the fixed-polynomial factorization theorem and gives no degree-independent lower bound for positive logarithmic Mahler measure.

Sheng Yin (Yin) is the human author of this record.
I completed this independent review as a delegated agent in a fresh isolated context at 2026-12-27T17:19 UTC.
I had no role in developing the proof or preparing the source inspection.
I read the original mathematical argument and its earlier interfaces and formed my findings before reading U005 or any prior conclusions.
I then compared U005 with the paper, the indicated supporting passages and the direct arguments below.
I used no earlier review verdict.

The original is Khai-Hoan Nguyen-Dang, *Schinzel's factorization conjecture*, Hexagon 2612.05226v1, SHA-256 `9712d0fcc9d569c512357e4f819a7bf4f7b240ad8be50bbd30ab02fab02d78c7`.
I checked §1.1 on p. 2 and all of §7 on pp. 38–44 against the rendered pages.
Printed and PDF page numbers agree for ND26.
The inspected rolling [U005](../literature/ND26/Yin_U005.md#nd26-u005) had SHA-256 `2273F91F85ACB608899599C479A02559D9E7F04F77FCF73F628FFC1F046E64D7`.
The bindings specify the passages covered by this comparison.
I checked no other edition of ND26, external erratum or formalization.

### Specialization and arithmetic

Here $\doteq$ allows a nonzero scalar times a Laurent monomial, and $P^\circ$ removes all primitive geometric torsion binomials with multiplicity.
The column convention gives $(F_U)_B=F_{UB}$ and maps character exponents by $U^t$.
Write $\nu(U)$ for the least sup norm of a nonzero integral relation $v^tU=0$, with empty minimum $+\infty$.
For $\nu(U)$ larger than the maximum sup norm of the fixed support differences, all projected terms stay distinct.
Thus the eventual specializations are nonzero.
A finite isogeny is étale and maps each torsion hypersurface onto one, as seen by writing the map in Smith coordinates.
Its inverse image of such a hypersurface also consists of torsion hypersurfaces.
Hence removal commutes with isogenies, while restrictions to smaller tori require the two separate torsion estimates below.

For §§7.1–7.5 fix full affine rank $n\ge2$.
Normalizing each geometric factor at its lexicographically least exponent makes orbit products descend to the ground field.
Irreducibility over $K$ gives one orbit with multiplicity one, and a torsion factor would force rank one.
The squarefree part $R$ of the product of all conjugates of $F$ over the embeddings of $K$ has a single geometric orbit over $\mathbb Q$, since those embeddings extend to automorphisms.
It contains $F$ over $K$ and retains full rank by the Newton polytope product formula.

For coprime fixed $P,Q$ over $K$, a shared geometric divisor would descend with its orbit.
The coefficients in $Z$ of $\prod_\sigma(\sigma P+Z\sigma Q)$ cut out exactly the union of conjugate intersections, since over any point a zero product in $\overline{\mathbb Q}[Z]$ has a zero factor.
These coefficients are rational by Galois invariance, so one can discard zero equations and clear denominators.
Every component of this fixed system has codimension at least two if the locus is nonempty.
AAS25, Théorème 1.2, bounds the Euclidean length of a nonzero relation on $a\ne0$ whenever $\xi^a$ lies there and $\xi$ is nontorsion.
This bounds the sup norm too, uniformly over the finitely many codimensions and fixed pairs used on pp. 41 and 44.

Write $a=ga_*$ with positive gcd $g$, $N_*=\|a_*\|_\infty$ and $N=gN_*$.
A two-coordinate relation gives $N_*\ge\nu(a)$, with a coordinate vector available at a zero coordinate.
For a nontorsion root $\alpha$ of $F_a$, Theorem 3.1 applies to the primitive direction $a_*$ and the rational irreducible $R$ at $\alpha^g$.
It gives $gh(\alpha)\ll N_*^{-1}$ and simplicity, which persists under the power map since $g\alpha^{g-1}\ne0$.
Let $H$ be the minimal polynomial over $K$, $L=K(\alpha)$ and $d=[L:K]$.
Here $D_K(H)$ is the finite-place sum of $\log(\|H\|_v^{2d-2}/|\operatorname{disc} H|_v)$ weighted by $[K_v:\mathbb Q_v]/[K:\mathbb Q]$, with $\|H\|_v$ the Gauss norm.
By (4.4) for $H(0)\ne0$ and the discriminant tower formula,
$$
 D_K(H)\ge \frac{\log \mathrm N_{K/\mathbb Q}\mathfrak d_{L/K}}{[K:\mathbb Q]}
 =d\bigl(\log\operatorname{rd}(L)-\log\operatorname{rd}(K)\bigr)
 \ge d\log N_*-O_{K,F}(d\log\log N_*).
$$
Indeed $\operatorname{rd}(L)\ge\operatorname{rd}(\mathbb Q(\alpha^g))$ by the integral relative discriminant, and changing the Euclidean norm in Theorem 3.1 costs $O_n(d)$.
For $g\le(\log N_*)^4$ the extra $d\log g$ fits the error in (7.1).

### Components and the modulus

For a full-rank $K$-irreducible $J$ in $s\ge2$ variables, let $\Delta$ be the lattice of **vertex** differences and $e=d_2$.
Here $d_2$ is the second Smith invariant of $\Delta$ and $D$ is the total degree after removing monomials.
The index of $\Delta$ is divisible by $e^{s-1}$ and divides every full-dimensional vertex simplex determinant.
A simplex inside the polytope and the enclosing degree-$D$ simplex give $e^{s-1}\le\operatorname{Vol}_{\mathbb Z}\mathcal N(J)\le D^s$.
The assertion about multiples of $e$ on p. 40 concerns the component comparison.
The volume inequality cannot hold for arbitrarily large multiples.

Above a geometric factor $P$ of $J$, the power cover $mI_s$ has a transitive deck action, since a normalized orbit product has support in $m\mathbb Z^s$ and descends to a divisor of $P$.
For $c$ components, each Newton polytope is a translate of $(m/c)\mathcal N(P)$ by additivity and translation by deck elements.
Conjugacy makes $\mathcal N(J)$ a translate of an integral multiple of $\mathcal N(P)$.
The stabilizer fixes the normalized component equation, so every support difference annihilates it.
Thus $(m/c)\Delta$ lies in the integral character lattice annihilating the stabilizer, even without $c\mid m$.
Modulo $m\mathbb Z^s$ this lattice is dual to the deck group modulo the stabilizer, with order $c$ and exponent $q\mid m$.
Quotienting by an element $(m/q)w$ of order $q$ leaves order $c/q$, so $(m/q)\Delta$ lies in the cyclic subgroup it generates modulo $m$.
Cancellation shows that $\Delta$ modulo $q$ is cyclic.
The Smith orders $q/\gcd(q,d_i)$ form a descending divisibility chain, forcing the second order to equal one.

Consequently $q\mid e$ and every $e$th power fixes every component over $P$.
When $m\mathbb Z^s\subseteq L=U\mathbb Z^s$, the kernel of the map with matrix $mU^{-1}$ corresponds to $L/m\mathbb Z^s$ in the power cover.
The orbit argument applies again since the invariant exponents are $(mU^{-1})^t\mathbb Z^s$ by Smith form.
Adjoining $e\mathbb Z^s$ therefore leaves the orbits unchanged.
The resulting bijection lies over the original components and is Galois-equivariant because the maps are defined over $\mathbb Q$.
This proves the required comparison over $K$ even for geometric splitting.

### Torsion and multiplicity

The bound on all ratios used on p. 40 follows from the calculation in Eve99, §2, (2.1)–(2.5).
Lemma 1 by itself asserts a bound for one pair.
Normalize a minimal rational relation of length $k$ so its first root is one and let $d$ be the lcm of the orders.
For a prime $p$ with $p^j\Vert d$ and $j\ge1$, group by the $p$ cosets of $\mu_{d/p}$ in $\mu_d$ using a primitive $p^j$th root.
The zero class is nonempty and proper, so its coefficient is nonzero.
The resulting polynomial of degree at most $p-1$ over $\mathbb Q(\mu_{d/p})$ rules out $j>1$ by relative degree $p$.
For $j=1$ the minimal polynomial is $\Phi_p$, so all $p$ classes occur and $p\le k$.
This also covers $p=2$, repeated roots and signed rational coefficients, in agreement with the two cited direct proofs.

Choose $b$ with $K_0=K\cap\mathbb Q(\mu_\infty)\subseteq\mathbb Q(\mu_b)$.
For finite cyclotomic $E$ containing $\mathbb Q(\mu_b)$, restriction of $\operatorname{Gal}(KE/K)$ to $E$ has fixed field $K_0$.
Hence $[KE:E]=[K:K_0]$ and a $K_0$-basis stays independent.
For a minimal relation over $K$, expand each coefficient in that basis and the coordinates in powers of a primitive $b$th root.
The coordinate expansions use at most $bt$ rational terms apiece for $t$ original terms.
Joining original indices in each minimal rational part gives a connected graph, since each component would give a vanishing sum in every coordinate.
Undoing the $b$th roots and multiplying along paths puts every ratio in $\mu_l$ for $l=b\prod_{p\le bt,\ p\ {\rm prime}}p$.

For a torsion divisor $Y^e-\zeta$ in Lemma 7.2, distinct character classes modulo $\mathbb Ze$ are independent on that coset up to scalar factors.
If all differences within the minimal parts spanned one line, fixing its primitive character at the image of a torsion point would force a torsion divisor of $F$.
Thus there are independent differences $u,v$ with $U^tu=be$ and $U^tv=ce$ for nonzero signed integers $b,c$.
For a fixed orientation put $h=\gcd(|b|,|c|)$ and $m=\max(|b|,|c|)$.
The ratio bound gives $\zeta^{lb}=\zeta^{lc}=1$.
There are at most $lh$ choices of $\zeta$, and $(cu-bv)/h$ gives $\nu(U)\ll_F m/h$.
If $\nu(U)=\infty$ no such pair exists.
Each width is $|e^tz|\ll_F\|Uz\|_\infty/m$.
A transverse integral line separating the terms bounds multiplicity by $t-1$, since the first $t$ Euler derivatives starting at order zero give a Vandermonde matrix at any nonzero root.
Summing over finitely many pairs loses $O_{K,F}(\|Uz\|_\infty/\nu(U))$ from a width comparable to $\|Uz\|_\infty$ by full rank.
This preserves rank and gives degree comparable to $N$ on the line.

In Lemma 7.3 the sparse input is $J$ with at most $t$ terms and support differences bounded by $R$, even if $J^\circ$ is dense.
At $\eta=\xi^d$ with $\xi$ torsion and $J^\circ(\eta)=0$, if the differences in the minimal parts span one line then $J$ has a torsion divisor $X^e-\zeta$ of exact multiplicity $b$.
For $e_i\ne0$, restricting $(X_i\partial_{X_i})^bJ$ to the coset gives $b!(e_i\zeta)^b$ times the residual quotient.
This restriction is generically nonzero and vanishes at $\eta$ because $J^\circ$ divides that quotient.
A new partition therefore supplies a transverse difference within the original support, with the same $l$.
For independent differences $u,v$, both scalar products with $d$ are nonzero since $\nu(d)>R$.
The order of $\xi$ divides $l h$ with $h=\gcd(|u^td|,|v^td|)$.
Dividing $(v^td)u-(u^td)v$ by $h$ gives $h\nu(d)\le2rR^2\|d\|_\infty$.
At most $t^4$ pairs and the multiplicity bound for $J(T^d)$ give the claimed total for $(J^\circ)(T^d)$.

### The common plane and the degree contradiction

In Lemma 7.4 first suppose $g\le(\log N_*)^4$.
Assume $a=Vw$ with $V$ a basis of a saturated rank-$s$ lattice, $s\ge2$, $\|V\|_\infty\le N_*^{o(1)}$, $\nu(a)\to\infty$ and $\nu(w)\ge N_*^\rho$ for fixed $\rho>0$.
The inequality $\nu(V)\ge\nu(a)$ gives full rank of $G=F_V^\circ$ and coordinate widths bound its support differences by $N^{o(1)}$.
A nonzero maximal minor gives a left inverse of size $N^{o(1)}$, so $\|w\|_\infty=N^{1+o(1)}$.
Since $N=gN_*=N_*^{1+o(1)}$ in this case, $\nu(w)\ge N^{\rho/2}$ eventually.
Irreducibility of $G$ on every full-rank lattice containing $w$ is precisely the hypothesis of Theorem 6.1 with input $\rho/2$ and varying $G$.

I checked the interface with §5 described in U005.
Write $w=r+Bc$ as in (6.1), with $1\le\|c\|_\infty\le N^\gamma$, $a_q=B\bmod q$ in $[0,q)$ and $r_q=r+a_qc$.
With $\rho'=\min(\rho/4,1/(8s))$, $0<\gamma<\rho'/(100(C_s+1))$ and $\delta=\gamma/(4s)$, the excluded count $O_s(N^{s\rho'+2\delta})$ is smaller in order than the interval length $N^{1-2\gamma-3\delta}$.
Indeed each nonzero short $v$ has $v^tw\ne0$ and $v^tr_q=0$ determines at most one $\lfloor B/q\rfloor$ for fixed $q$, giving at most $q$ choices of $B$.
After a monomial shift $G(Yz^{qc})$ has positive $z$-degree $d_z\le N^{\gamma+\delta+o(1)}$ and nonzero constant coefficient in $z$.
For the shifted equation $Q$ with leading coefficient $a(Y)$, the change to $a^{d_z-1}Q(Y,z/a)$ multiplies the base exponent bound by at most $d_z$.
It stays invertible over the function field since $\nu(r_q)\ge N^{\rho'}$ separates the base terms in each extreme coefficient at $Y=x^{r_q}$.
Thus $D=\lceil N^{2\gamma}\rceil$ suffices and $(2D)^{2C_s+4}<N^{\rho'}$.
For the basis $L$ of $d_z\mathbb Z^s+\mathbb Zr_q$ in Lemma 5.2, the columns of $[L,qc]$ generate a lattice containing $w=r_q+\lfloor B/q\rfloor qc$.
The surjection onto that free lattice splits, so a unimodular change leaves its basis and one unused variable.
Irreducibility survives localization by positive $z$-width.
This checks the domain over $K$ in (6.2) without imposing geometric irreducibility on $G$.

Use the same $r,c,B$ for all $1\le q\le N^\delta$.
Normalize $J=F(x^{Vr}y^{Vc})$ and the primitive part $J_0$ of $G(x^ry^c)$ in $y$ by removing monomials.
Then $J_0\mid J$ in $K[x,y]$ since neither coordinate divides $J_0$.
The coefficients at $z^{qi}$ acquire only Laurent units $x^{a_q i}$, so primitivity and (6.2) give (4.2) by Gauss's lemma.
The case $q=1$ gives $n_0=\deg_y J_0\ge1$.
No factor vanishes identically on the line because $F_a\ne0$.
Discarded torsion binomials thus give only units or torsion.
A nontorsion root $\beta$ of the discarded content would give $F(\beta^{Vr}y^{Vc})=0$ identically in $y$.
Setting $y=\beta^B$ in each weight class separately gives a vanishing subsum at $\beta^a$.
There are at least two classes by full rank and $Vc\ne0$.
A proper subsum divisible by $F$ would have a quotient of width zero in all directions by containment of Newton polytopes, contradicting the smaller term count.
The common-zero result for finitely many fixed subsums gives $(J_0(T,T^B))^\circ\doteq F_a^\circ$.

Distinct terms on the line imply distinct terms on the plane, so $h_1(J)$ stays bounded with the archimedean sum and finite maximum in §4.
There is no height requirement on $J_0$.
By (6.1), $L=\max(1,\deg_x J)\le BN^{-\delta}=o(N)$ since $\|Vr\|_\infty\ll BN^{-2\delta+o(1)}$ and $N^{1-\gamma+o(1)}\le B\le N^{1+o(1)}$.
The extreme $y$-terms give $B\deg_y J\le w_{F_a}(1)+L$, where $w$ with a polynomial subscript denotes width.
Conversely $N\ll w_{F_a^\circ}(1)\le n_0B+L$ by Lemma 7.2 and divisibility.
Hence $N_4=n_0B\asymp N$.
For $\sigma=\delta/2$, we have $L\le BN_4^{-\sigma}$ and $\lfloor N_4^{\sigma/1000}\rfloor\le N^\delta$ eventually.
A splitting supplies a squarefree irreducible $H$ of degree $1\le d\le(N_4+L)/2$ with $H(0)\ne0$, hence an ordinary polynomial divisor of $J_0(T,T^B)$.
Equation (7.1) gives $D_K(H)\ge(1-o(1))d\log N_4$, so Theorem 4.1 forces $d/N_4\to1$, a contradiction.

### Arbitrary common divisors

Saturation gives an integral left inverse for $V$, so $w_*=w/g$ is integral.
Every lattice containing $tw_*$ for $t\mid g$ contains $w$.
The primitive size and both relation lengths are unchanged by passing to $ta_*,tw_*$.
A sequence of failing divisors would contradict the preceding argument along that sequence.
Thus for the normalized polynomial $f=F_{a_*}^\circ$ with $f(0)\ne0$, all $f(T^t)$ for $t\mid g$ and $t\le(\log N_*)^4$ are simultaneously irreducible eventually, including $f$.
Here removal commutes with the power isogeny for every $t>0$.

Take a root $\alpha$ of $f$, put $E=K(\alpha)$ and choose $\lambda^g=\alpha$.
The tower law gives $[K(\lambda):K]=[E(\lambda):E]\deg f$.
Comparing full degrees gives the composition equivalence in JP18, Theorem 2.1.
For $g>1$, Cap01, I and II, and JP18, Theorem 2.2, give reducibility of $X^g-u$ over a number field $k$ for $u\in k^\times$ exactly when $u\in k^p$ for a prime $p\mid g$ or $4\mid g$ and $u\in-4k^4$.
The following argument verifies the criterion directly.
For prime $p$, a proper monic factor of $X^p-u$ of degree $0<j<p$ has a product of roots $v\in k$ with $v^p=u^j$.
Since $\gcd(p,j)=1$, Bézout gives $u$ as a $p$th power.
If neither obstruction occurs for $g=rp$ with $p$ an odd prime, induction gives irreducibility at $r$.
A root $\theta$ there has norm $(-1)^{r+1}u$, so $\theta$ cannot be a $p$th power since the sign is a $p$th power.
The tower law gives degree $rp$.

For $g=2^j$ with $j\ge2$ and neither obstruction present, $s^2=u$ defines a quadratic extension $k(s)$.
The identity $s=(x+ys)^2$ with $x,y\in k$ would force $2xy=1$ and $u=-4x^4$.
Conjugation then excludes a square root of $-s$ as well when the obstruction is absent, ruling out $s\in-4k(s)^4$.
Induction over $k(s)$ at $g/2$ now gives full degree.
The even step of C345 v387 uses both sign exclusions in the ground field.
The quadratic calculation supplies the needed argument when $-u$ may be a square.
The converse follows by factoring a difference of powers or using
$$
 T^4+4z^4=(T^2+2zT+2z^2)(T^2-2zT+2z^2).
$$
Thus the exceptional case contradicts the test at $4$ when $4\mid g$.

If $\alpha=\beta^\ell$ in $E$ for a prime $\ell\mid g$, then $\beta$ is nontorsion and $D=[\mathbb Q(\beta):\mathbb Q]\le[E:\mathbb Q]\ll_{K,F}N_*$ by the width of $F_{a_*}$.
Hence $Dh(\beta)\le[E:\mathbb Q]h(\alpha)/\ell\ll_{K,F}1/\ell$.
For its primitive integral minimal polynomial with positive leading coefficient $a_D$, the height formula gives
$$
 Dh(\beta)=\log a_D+\sum_{\tau}\log\max(1,|\tau\beta|).
$$
The finite contribution follows by multiplicativity of the Gauss norm and primitivity.
This gives at least $\log 2$ for a nonintegral $\beta$.
In bounded degree the coefficient bounds $\binom Dj\exp(Dh(\beta))$ give finiteness at bounded height, and height zero would force two powers to coincide.
For algebraic integers of sufficiently large degree, Dob79, Theorem 1 with $\varepsilon=1/2$, gives $Dh(\beta)>\log(1+x_D/2)\ge x_D/3$ for $x_D=(\log\log D/\log D)^3\le1$.
Thus $\ell\ll_{K,F}(\log N_*)^3$ and the test at $\ell$ also gives a contradiction.
This uses total natural logarithmic measure with the primitive integral normalization.
An arbitrary Laurent scalar can change the measure, so an identity up to units alone would be insufficient.

**A qualification on the cited alternative statement.**
JP18, p. 48, assigns $c_2\in\mathbb Q$ in the additional norm factorization in Theorem 2.1.
Over $K=\mathbb Q(\sqrt2)$ take $g(X)=\sqrt2(X-1)$ and $h(X)=X^2$.
The root $1$ belongs to $K$, so the norms of the two monic factors are $X-1$ and $X+1$.
Their product requires $c_2=\sqrt2$.
For nonconstant $h$ the scalar multiplying a monic product must be $\operatorname{lc}(g)\operatorname{lc}(h)^{\deg g}\in K^\times$.
U005 explicitly omits this extra clause and the tower calculation suffices.

### Descent through intermediate lattices

Along a sequence with $\nu(a)\to\infty$, Theorem 7.5 assumes irreducibility of $F_L$ over $K$ on every full-rank lattice $L$ containing $a$.
It concludes eventual irreducibility of $F_L^\circ$ simultaneously on all positive-rank lattices containing $a$.
The full-rank case follows since an isogeny introduces no torsion divisor here.
Choose one failing $L$ per index along a subsequence of fixed rank $r<n$ after the larger ranks hold.
Lemma 7.2 excludes a unit since $\nu(L)\ge\nu(a)$ for any basis of $L$.
The saturation $T$ of $L$ and its integral normal lattice have equal covolume $M$ by Hodge duality of primitive basis wedges.
Each Euclidean successive minimum of the normal lattice is at least $\nu(a)$ and their product is comparable to $M$.
For the latter estimate, the lower bound follows from the volume of independent minimizing vectors.
For the upper bound project along a shortest primitive vector of length $\lambda_1$, dividing the covolume by $\lambda_1$.
Each nonzero projected vector lifts with longitudinal component at most $\lambda_1/2$, so its projected length is at least $\sqrt3\lambda_1/2$ and the lift costs a factor at most $2/\sqrt3$.
Induction on dimension gives the upper bound.

Thus $M\to\infty$ and a subsequence gives $\lambda_j=M^{\theta_j+o(1)}$ with nondecreasing nonnegative $\theta_j$ summing to one.
The first $k$ normals with zero limiting exponent define a saturated kernel $S$ of rank $s=n-k>r$ and covolume at most $M^{o(1)}$ by the same duality.
Independent vectors realizing successive minima span a sublattice of bounded index by the volume estimate, so in these coordinates only finitely many containing lattices occur.
This gives a basis $V$ of size $M^{o(1)}$ and, by Bézout on maximal minors and adjugates in fixed dimension, an integral $P$ of the same size with $PV=I_s$.
For $a=Vb$, every full-rank lattice containing $b$ maps to a rank-$s$ lattice containing $a$.
Induction and commutation with isogenies give the lattice hypothesis for $G=F_V^\circ$ at $b$, and Lemma 7.2 gives full rank.
For any basis $U=VW$ of a finite-index sublattice of $T$, a nonzero relation $x$ on $W$ lifts to $P^tx$ normal to $T$ with $V^tP^tx=x$.
It is independent of the first $k$ normals, hence has length at least $\lambda_{k+1}$ eventually.
This gives (7.2) with any fixed $0<\tau<\theta_{k+1}$.
For $r=1$ write $T=\mathbb Zu$ with $u$ primitive and $L=\mathbb Z(tu)$ with $t>0$.
Then $tu=Vw$, $b$ is a multiple of $w$, $M=\|u\|_2$ and $\nu(tu)=\nu(a)$.
Lemma 7.4 applies with primitive size $\|u\|_\infty$ regardless of $t$.

For $r\ge2$ a basis of $T$ of size $O_n(M)$ bounds the degree of $F_T^\circ$ polynomially by coordinate widths.
If it splits use $T$ itself, and otherwise apply Lemma 7.1 to transfer the failure to $L+e'T$ of index at most $(e')^r$ in $T$, with $e'$ polynomially bounded.
Thus a failing basis $U$ and $W=PU$ have polynomial size.
A second application to $G$ gives $e\le M^{o(1)}$ since its degree is bounded by the sum of its coordinate widths.
Every full-rank lattice containing $b'\equiv b\bmod e$ preserves irreducibility of $G$, since adjoining $e\mathbb Z^s$ puts $b$ in it.

Write $a=Ud_0$ and choose $A>1$ so $M^A$ bounds the sizes of $U,W$ and all support differences of $F_U$.
Put $H=M^{4rA}$ and $Z=H^{r+1}$ as on p. 43.
In the class $d_0+e\mathbb Z^r$ each coordinate in $[-Z,Z]^r$ has $\asymp Z/e$ choices uniformly in the residue.
Fixing the others leaves at most one choice on a nontrivial hyperplane and at most $1+2Z/(e\sqrt H)$ in a forbidden strip using a nonzero coefficient.
Excluding relations of norm at most $H$ and strips $|v^td|\le Z/\sqrt H$ for $0<\|v\|_\infty\le M^A$ removes a fraction $O_r(H^re/Z+M^{rA}(e/Z+H^{-1/2}))=o(1)$.
For a surviving $d$, a relation $x$ shorter than $M^\tau$ on $Wd$ gives $0\ne W^tx$ of size at most $sM^{A+\tau}<H$, contradicting (7.3).
Similarly a relation on $a'=Ud$ shorter than $\min(\nu(a),M^{\tau/2})$ restricts nontrivially by $V^t$ and contradicts $\nu(Wd)\ge M^\tau$.
Integrality of $P,V$ preserves the gcd in $a'=V(Wd)$.
A two-coordinate relation on the primitive part of $Wd$ and the bound on $P$ give $M^{\tau-o(1)}\le N_*'\le rM^AZ$.
Hence $\|V\|_\infty\le(N_*')^{o(1)}$ and $\nu(Wd)$ exceeds a fixed positive power of $N_*'$.
The congruence $Wd\equiv Wd_0=b\bmod e$ supplies the remaining lattice hypothesis of Lemma 7.4, giving irreducibility of $F_{a'}^\circ$.

Each nonunit factor of $F_U^\circ$ has differences bounded by $M^A$ by coordinate widths.
Its terms survive with width greater than $Z/\sqrt H$, counting nonzero roots with multiplicity.
Lemma 7.3 for $J=F_U$ bounds all torsion multiplicity in $(F_U^\circ)(T^d)$ by $O_{K,F}(ZM^{2A}/H)$.
The ratio to the width bound tends to zero since $M^{2A}/\sqrt H=M^{-2(r-1)A}$.
This strict saving requires $r\ge2$.
Every nonunit factor therefore contributes a nontorsion root, while the discarded torsion binomials yield units or torsion since $F_{a'}\ne0$.
A split would contradict irreducibility of $F_{a'}^\circ$.

### The final list and its limits

For full rank $n\ge2$ choose one column basis $U$ per lattice $\mathbb Za+d_2\mathbb Z^n$ and write $a=Ub$.
There are finitely many choices since the lattice depends only on $a\bmod d_2$.
For any full-rank $L$ containing $b$ one has $UL+d_2\mathbb Z^n=U\mathbb Z^n$.
The component bijection identifies precisely the orbit over each $K$-irreducible $J\mid F_U$, so $J_L$ is reduced and irreducible over $K$.
Deck transitivity over each base component and conjugacy across base components give translates of the same Newton polytope.
Their sum has full dimension, giving full rank of each $J$.
A relation on $b$ lifts by $\operatorname{adj}(U)^t$ with bounded cost over the finite list.
Theorem 7.5 therefore applies to each of the finitely many $J$ on $\mathbb Zb$, including nonprimitive $b$.
Each $(J_b)^\circ$ is a nonunit irreducible.
Two associates would share a nontorsion root, excluded by the fixed-pair result and also by simplicity for $F_a$.
Torsion multiplicities add in the product, giving precisely the asserted count after removal.
In the reciprocal example the two coefficient polynomials stay coprime after squaring the argument and the ratio has simple poles.
Hence the quadratic in $Y$ on the $2I_2$ cover is irreducible, which forces irreducibility on each listed intermediate lattice for $d_2=2$.

For $n=1$, every nonzero exponent has infinite relation length.
Use a monic polynomial representative $f$ with nonzero constant term and nontorsion root $\alpha$.
For $\beta^g=\alpha$, $g>0$, set $E=K(\alpha)$, $d=[E(\beta):E]$ and $z=\mathrm N_{E(\beta)/E}\beta$.
Then $z^g=\alpha^d$ and $dh(\alpha)/g=h(z)$ is bounded below by a positive constant in $E$ by the finiteness argument above.
Every root of $f(T^g)$ can be conjugated to a $g$th root of $\alpha$, giving degree at least a constant times $g\deg f$ over $K$.
This bounds the number of irreducible factors uniformly.
At a maximizing $m$ the factors remain irreducible under all positive powers since they stay nonconstant and coprime and all the pullbacks are squarefree.

Put $u=\gcd(g,m)$, $s=g/u$ and $t=m/u$.
The factorization at $gt=ms$ shows every monic polynomial divisor belongs to $K[T^s]$.
For each monic irreducible $A$ at $g$, apply this to $A(T^t)$.
Coprimality forces $A=B(T^s)$, with $B$ irreducible, and injectivity gives the product of the distinct $B$ equal to $f(T^u)$.
The exponent argument uses ordinary polynomial representatives with nonzero constant term, since an arbitrary Laurent monomial shift can destroy membership in $K[T^s]$.
The divisors $u$ of $m$ suffice, with column $-s$ for $-g$ by inversion.
There is no torsion loss, and $\nu(0)=1$ excludes the origin.

For affine rank $s<n$, the rank-zero case is a unit.
Extend a basis of the saturation of the lattice generated by the support differences to the rows of a unimodular $W$.
After a monomial shift the polynomial uses just the first $s$ characters, and any factorization or geometric torsion divisor there would persist after adjoining variables and changing basis.
A relation in the first $s$ coordinates of $Wa$ lifts by zero padding and $W^t$ with bounded cost.
For the reduced matrix $U_s$ use $W^{-1}\operatorname{diag}(U_s,I_{n-s})$ and append the unused coordinates of $Wa$ to the reduced column.
Adjoining Laurent variables preserves primality by the quotient domain, and the unused coordinates affect only a unit.
This includes rank one.

I checked the AAS25 and Dob79 inputs at statement and applicability depth only.
For the results attributed in ND26 to Mann and Lang, I verified the indicated alternative texts and direct arguments without inspecting those two originals.
The discriminant tower formula is standard background here.
The extra scalar claim in JP18 has no bearing on the conditional conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [U005](../literature/ND26/Yin_U005.md#nd26-u005) | The conditional assessment and inspected edition identified above. |
| [Finding](#finding) | [Statement](../literature/ND26/Yin_U005.md#nd26-u005-statement) | Theorem A, including its quantifiers, units, reciprocity and modulus. |
| [Finding](#finding) | [Tori](../literature/ND26/Yin_U005.md#nd26-u005-tori) | Column pullbacks, geometric factors, isogenies and restrictions. |
| [Finding](#finding) | [Arithmetic](../literature/ND26/Yin_U005.md#nd26-u005-arithmetic) | Common zeros, the rational squarefree part and (7.1). |
| [Finding](#finding) | [Modulus](../literature/ND26/Yin_U005.md#nd26-u005-isogenies) | Lemma 7.1, the volume bound and the component map. |
| [Finding](#finding) | [Torsion](../literature/ND26/Yin_U005.md#nd26-u005-torsion) | Both width and multiplicity estimates in Lemmas 7.2–7.3. |
| [Finding](#finding) | [Ratios](../literature/ND26/Yin_U005.md#nd26-u005-mann) | The rational order proof and its number field extension. |
| [Finding](#finding) | [Covers](../literature/ND26/Yin_U005.md#nd26-u005-covers) | Hypotheses and parameters for (6.1)–(6.2) and the §5 interface. |
| [Finding](#finding) | [Plane](../literature/ND26/Yin_U005.md#nd26-u005-plane) | Content, primitivity, heights, degree comparison and (4.1)–(4.3). |
| [Finding](#finding) | [Powers](../literature/ND26/Yin_U005.md#nd26-u005-powers) | Uniformity over divisors, tower law and the primitive size. |
| [Finding](#finding) | [Binomials](../literature/ND26/Yin_U005.md#nd26-u005-capelli) | Direct criterion, signs, fourth powers and the bound on prime divisors. |
| [Finding](#finding) | [Induction](../literature/ND26/Yin_U005.md#nd26-u005-induction) | Simultaneous quantifier, normal lattice, (7.2) and rank one. |
| [Finding](#finding) | [Directions](../literature/ND26/Yin_U005.md#nd26-u005-directions) | Both moduli, (7.3)–(7.4), primitive size and survival of every factor. |
| [Finding](#finding) | [Specialization](../literature/ND26/Yin_U005.md#nd26-u005-specialization) | The finite list, distinctness, signed powers and unused variables. |
| [Finding](#finding) | [Example](../literature/ND26/Yin_U005.md#nd26-u005-reciprocal) | The reciprocal example and its square cover. |
| [Finding](#finding) | [Dependencies](../literature/ND26/Yin_U005.md#nd26-u005-dependencies) | The sources and limits of the inputs to §7. |
| [Finding](#finding) | [ND26 p. 1](../../literature/pdf/ND26--hexagon-v1.pdf#page=1) | Opening example and version identifier. |
| [Finding](#finding) | [ND26 p. 2](../../literature/pdf/ND26--hexagon-v1.pdf#page=2) | §1.1, Theorem A and (1.1), with the surrounding definitions and example. |
| [Finding](#finding) | [ND26 p. 4](../../literature/pdf/ND26--hexagon-v1.pdf#page=4) | §§1.3–1.4 on pp. 4–5 for the roles of the earlier sections. |
| [Finding](#finding) | [ND26 p. 5](../../literature/pdf/ND26--hexagon-v1.pdf#page=5) | Absolute height, places and the role of Theorem 2.1 on pp. 5–6. |
| [Finding](#finding) | [ND26 p. 11](../../literature/pdf/ND26--hexagon-v1.pdf#page=11) | Theorem 3.1 and the norm convention, with the related uses in §3.1 on pp. 11–12. |
| [Finding](#finding) | [ND26 p. 21](../../literature/pdf/ND26--hexagon-v1.pdf#page=21) | Coefficient heights, discriminant normalization and Theorem 4.1 including (4.1)–(4.3). |
| [Finding](#finding) | [ND26 p. 22](../../literature/pdf/ND26--hexagon-v1.pdf#page=22) | The relative discriminant inequality (4.4) with its hypotheses. |
| [Finding](#finding) | [ND26 p. 31](../../literature/pdf/ND26--hexagon-v1.pdf#page=31) | Theorem 5.1, its constants and the monic change on pp. 31–32. |
| [Finding](#finding) | [ND26 p. 32](../../literature/pdf/ND26--hexagon-v1.pdf#page=32) | Lemma 5.2, its lattice and threshold over a characteristic-zero field. |
| [Finding](#finding) | [ND26 p. 36](../../literature/pdf/ND26--hexagon-v1.pdf#page=36) | The plane substitution introducing §6 on pp. 36–37. |
| [Finding](#finding) | [ND26 p. 37](../../literature/pdf/ND26--hexagon-v1.pdf#page=37) | Theorem 6.1 and (6.1)–(6.2), including the use of Lemma 5.2. |
| [Finding](#finding) | [ND26 p. 38](../../literature/pdf/ND26--hexagon-v1.pdf#page=38) | Opening conventions, §7.1 and (7.1), and the start of §7.2. |
| [Finding](#finding) | [ND26 p. 39](../../literature/pdf/ND26--hexagon-v1.pdf#page=39) | Lemma 7.1 and proof through its conclusion on p. 40. |
| [Finding](#finding) | [ND26 p. 40](../../literature/pdf/ND26--hexagon-v1.pdf#page=40) | The multiple of the modulus, §7.3 and Lemmas 7.2–7.3 through p. 41. |
| [Finding](#finding) | [ND26 p. 41](../../literature/pdf/ND26--hexagon-v1.pdf#page=41) | Lemma 7.4 and its proof for small common divisors through p. 42. |
| [Finding](#finding) | [ND26 p. 42](../../literature/pdf/ND26--hexagon-v1.pdf#page=42) | The unrestricted common divisor, Theorem 7.5 and the normal lattice. |
| [Finding](#finding) | [ND26 p. 43](../../literature/pdf/ND26--hexagon-v1.pdf#page=43) | The remainder of the lattice reduction, grid and (7.2)–(7.4). |
| [Finding](#finding) | [ND26 p. 44](../../literature/pdf/ND26--hexagon-v1.pdf#page=44) | End of Theorem 7.5 and all of §7.6. |
| [Finding](#finding) | [ND26 p. 45](../../literature/pdf/ND26--hexagon-v1.pdf#page=45) | Identification of references [2] and [16] on p. 45 and [31] and [36] on p. 46. |
| [Finding](#finding) | [AAS25 v2](../../literature/pdf/AAS25--arxiv-v2.pdf#page=2) | Théorème 1.2 and (1.1), p. 2, for fixed systems. |
| [Finding](#finding) | [AAS25 U001](../literature/AAS25/Yin_U001.md#aas25-u001) | The fixed-system consequence and the norm of the relation. |
| [Finding](#finding) | [Descent to rational equations](../literature/AAS25/Yin_U001.md#number-field) | The union of conjugate loci and fixed coprime pairs over a number field. |
| [Finding](#finding) | [Eve99 journal](../../literature/pdf/Eve99--published.pdf#page=2) | §2, pp. 46–48, (2.1)–(2.5) and the occupied classes in the proof of Lemma 1. |
| [Finding](#finding) | [Eve99 manuscript](../../literature/pdf/Eve99.pdf#page=2) | The corresponding rational relation and cyclotomic calculation on pp. 2–4. |
| [Finding](#finding) | [C262 v2](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | The two cyclotomic degree cases for the rational relation only. |
| [Finding](#finding) | [C345 v204](../../claims/Yin_C_G0345_v204.md#orders) | The paragraph deriving the order bound for minimal rational sums only. |
| [Finding](#finding) | [Cap01](../../literature/pdf/Cap01.pdf#page=2) | Criteria I and II(a)–(b), pp. 602–603, PDF pp. 2–3. |
| [Finding](#finding) | [JP18](../../literature/pdf/JP18--published.pdf#page=2) | Theorems 2.1–2.2 and Remark 2.3, p. 48, including the unused scalar qualification. |
| [Finding](#finding) | [JP18 U001](../literature/JP18/Yin_U001.md#jp18-u001) | The composition equivalence and binomial alternatives for number fields. |
| [Finding](#finding) | [C345 v387](../../claims/Yin_C_G0345_v387.md#substitutions) | Prime case and norm argument only, including the stronger even hypothesis there. |
| [Finding](#finding) | [Dob79 journal](../../literature/pdf/Dob79--published.pdf#page=1) | Definition of the measure and Theorem 1 on p. 391, right side of PDF p. 1. |
| [Finding](#finding) | [ND26 U002](../literature/ND26/Yin_U002.md#nd26-u002-degree) | Logarithmic conversion of Dob79 and application to Lemma 7.4 on p. 42. |
