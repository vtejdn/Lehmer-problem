---
author: Yin
---

# Independent review of the gap for four powers with separate phases

## Finding

I found no mathematical gap in (1) of C901 v621 at the source scope described below.
The argument gives an absolute positive lower bound for the total natural logarithmic Mahler measure of the primitive integer minimum of every nonzero nontorsion algebraic number satisfying the stated relation.
It allows two to four distinct integral exponents, unbounded common dilation, arbitrary nonzero rational coefficients, independent roots of unity of unbounded order and proper vanishing subsums.
The existence of such a short relation is a hypothesis.
This intermediate review makes no Claim assessment or Task decision.

I completed this review for Sheng Yin (Yin) at 2026-12-27T19:50 UTC as a delegated Codex reviewer in a fresh isolated context with no role in proof development.
I checked the entire 32,744-byte working file `mathematics/claims/Yin_C_G0901_v621.md` with SHA-256 `38D3CB0FD45F07E5BC7199E4EFE06FA2F0BCDFE30F12150CC5AA0533AD9B9581`.
I received the fixed input, the mathematical scope and requested checks, and the main agent's startup information.
I formed my initial findings from the candidate and the mathematical bodies of its dependencies with assessment histories and selectors withheld.
I then compared the relevant fixed decisions, findings, bindings and local source evidence.
I used no development dialogue or author defense.

### Compression, degrees and uniformity

Failure of the bound gives a sequence with $\mu=[\mathbb Q(\alpha):\mathbb Q]h(\alpha)\to0$.
Both extreme coefficients have modulus at most $\exp\mu$, so both have modulus one eventually.
Smy71 applies to the resulting algebraic integer once $\exp\mu$ is below the real root greater than one of $X^3-X-1$.
Thus an automorphism of the algebraic closure takes $\alpha$ to $\alpha^{-1}$ and preserves both $\mathcal A$ and every cyclotomic field setwise.

A minimal zero subsum has at least two terms.
Translation of exponents, division by its first phase and rational scaling preserve minimality and leave the same $\alpha$.
At a minimizing power $a$, the conjugate ratios over $\mathcal A(\alpha^a)$ form a cyclic group of order $l$ dividing $a$.
Its fixed power $z=\alpha^l$ generates $\mathcal A(\alpha^a)$ over $\mathcal A$.
The degree of $\alpha$ over $\mathbb Q(z)$ is at most $l$ by the power equation and at least $l$ by base extension.
Galois base change therefore preserves the abelian intersection and gives $[\,\mathbb Q(z):\mathbb Q\,]=e_*D$ and $e_*Dh(z)=\mu$.
AD07 at relative degree $D$ gives $D\to\infty$ and $e_*\ll(\log D)^4$.
Every remaining positive power of $z$ generates the same field over $\mathcal A$ by minimality of $D$.
Grouping the normalized relation by residues modulo $l$ gives separate zero sums by the power basis, so minimality forces the sole class zero.

With one summand as anchor, the phase ratios solve an equation with sum one over $\mathbb Q(\alpha)$.
Every embedding fixing $\alpha$ preserves nondegeneracy, and distinct embeddings of the generated extension give distinct tuples.
The torsion tuple group has rank zero in ESS02, and a single free ratio is determined outright.
Hence $[E\mathbb Q(\alpha):\mathbb Q(\alpha)]\ll1$ and $e\ll e_*$ by intersection.
Multiplying $\varphi(\ell^a)^2/\ell^a$ over prime powers gives $w\le2e^2$, including $w=1$.
This bounds $\log(2w)$ by $O(\log\log D)$.

I checked both C944 estimates on the actual minimal sublist with $s=4$ and ratio degree bound $b=1$.
In v7 write $W_{\rm orig}=n_t-n_1$ for the span before division by $g$.
For any fixed $0<\eta<32^{-18}$ take $\epsilon=\eta/2$ in the first estimate of v7.
In the determinant argument with $r$ rows, a largest gap selects a minimal dependence meeting both sides and the nonzero cofactor sums force a crossing block for each last row.
On a subsequence violating that first estimate with height scale $H\gg D^\epsilon$, the field of the entries has degree at most $D^{2r}$ and logarithmic root discriminant $O(\log D)$ by the monomial determinant.
Thus the rate $\epsilon/(4r)$ gives field cost $O(D^{\epsilon/2}(1+\log D))=o(H)$ in C933 v53 (2).
The signed products are units, so all finite truncations vanish and the archimedean expression is the projective height.
A two-term block has ratio $-1$.
For larger blocks minimality gives the subsum hypothesis of (2) there, and fixed block size on a subsequence gives uniformity.
There are at most $(r!)^2$ choices for the crossing quotient as a function of the last entry.
The resulting positive fraction of mutually close conjugates gives transitive graph components of bounded diameter by disjoint neighborhoods along a shortest path.
Each component product has bounded degree over $\mathcal A$ and height at most $\mu$, hence is torsion by AD07.
The triangle inequality then contradicts the positive height of an entry by summing the pair distances within its component.

Since $l\mid g$, the inclusions $E(\beta)\subseteq E(z)$ and $E\subseteq\mathcal A$ give $D\le d\le e_*D$.
The polynomial over $E$ gives $d\le W$.
Since $W=W_{\rm orig}/g\le W_{\rm orig}/l$ and $h(z)=l h(\alpha)$, the bound $W_{\rm orig}h(\alpha)=o(D^\epsilon)$ and AD07 give $W=o(D^{1+\epsilon}(\log D)^4)=o(D^{1+\eta})$.
A basis of $E(z)$ selected from the indicated products has at most $ee_*D$ elements, each integral, with row maximum at most $\max(1,|\sigma z|)^{e_*D-1}$.
The embedding determinant and the discriminant tower give (2) since $2(e_*D-1)h(z)\le2\mu$ and $\log(ee_*D)\le\log d+O(\log\log d)$.

### The coefficient estimate

For v6 the compressed field over $K_0=\mathbb Q(\alpha)\cap\mathcal A$ has degree $D$ and is generated by every positive power of $z$.
Indeed $[K_0(z^j):K_0]$ lies between the abelian degree $D$ and $[K_0(z):K_0]=D$.
In the small-span contradiction of v6 a minimal dependence over $\mathcal A$ descends to $K_0$ by the same power basis.
The cofactor vector $c$ from the extending embeddings satisfies $h_1(c)\le\log(t'!)+(t'-1)Xh(z)=o(\log D)$ for its $t'$ terms and width $X$.
Uniqueness gives simplicity, and division of the exponents by their gcd keeps the same relative degree and field.
The primitive width $N_0$ satisfies $D\le N_0\le X=o(D(\log D)^5)$ by AD07.
These bounds and $\mathcal D(K_0)=O(\log D)$ meet C944 v5 (1).
The relative discriminant estimate transfers to the minimum of $z$ at width $X$ via the common field and the local index square, giving at least $(1-o(1))D\log D$ for its finite discriminant functional.

In C944 v4 the lower power degree excludes rank one.
The lifted factor has width comparable to $X$ and retains irreducibility on the required full rank lattices.
The simultaneous plane separates the terms, and content vanishing at $z$ would give proper zero subsums grouped by the second exponent.
The parent keeps its coefficient list and the primitive divisor contains the required minimum after substitution.
For the fixed positive $\sigma$ on that subsequence every cover through $\lfloor N_4^{\sigma/1000}\rfloor$ with residue $B\bmod q$ is available, where $N_4\asymp X$.
C944 v2 applies with the varying base, squarefree minimum and $o(\log N_4)$ parent height.
It gives $D/N_4\to1$, hence $Xh(z)\to0$.
The folded discriminant estimate in v6 then makes the angular averages small for all the finitely many exponent differences at one base embedding with small mean radial error.
The normalized coefficient vector gives mean square $1+o(1)$ there, while radial projection using the reversed polynomial outside the circle gives $o(1)$.
This establishes the span obstruction used in the gap argument of v6.
For the given coefficient vector $a$, the product formula for the nonzero upper subsum divided by $\alpha^{n_{j+1}}$ gives $(n_{j+1}-n_j)h(\alpha)\le h_1(a)$ across every gap.
Thus the lower bound returns to the original coefficients even if the minimal linear dependence used in v6 changed them.
Their projective height equals $L$ after the pairing below because coprime integers have finite maximum one and all phases have modulus one at every place.

### Inversion and the four coefficients

Two distinct powers cannot be dependent over $\mathcal A$ because every nonzero power of $\beta$ has degree at least $D$ there.
For three powers divide out the first and use the gcd of the two differences.
The resulting tuple recovers the corresponding power of $\beta$ by Bézout's identity.
Apply the inversion automorphism to the coefficients as well as to the point.
The line and the inverted line are irreducible in the torus with opposite triangular supports, so the degree bound is two for at least $D$ conjugates.
This excludes three terms and every shorter dependence on a four-term support.
Eliminating a coefficient proves uniqueness over $\mathcal A$.

Over $E$ the two equations with opposite simplex supports have degrees one and three after clearing monomials.
The proper section bound follows from the difference of the Hilbert polynomials for multiplication by the cutting form.
There are $d$ distinct points because $m$ is primitive.
No curve of the intersection lies on both character equations since their common torus parametrizes a nonzero polynomial.
The reduced lattice basis gives $d\le3\sqrt3\|c_2\|_2$ and $\|c_1\|_2\|c_2\|_2\le2\|m\|_2/\sqrt3$.
Thus $\|c_1\|_2\le6\sqrt3 W/d$ and the second basis has entries bounded by $12d^\eta$.
Every common divisor of the entries of $a$ divides every entry of $Va=m$, so $\beta^a$ still determines $\beta$.

The distinct projected terms have full rank, and decomposition by cosets of the support differences of $J$ forces one coset by minimality.
Each shifted coordinate width is at most $24d^\eta$ by additivity.
The coefficient image of $J$ with both variables inverted is irreducible over $E$ and vanishes at $\beta^a$.
A common geometric factor would bring its full normalized orbit product over $E$, forcing association.
Otherwise a proper cut would give $d\le48^2d^{2\eta}$.
Association gives central symmetry, and the maximizing faces of a product add, so both pairs of opposite edge normals persist in the four-point parent.
Ordering the vertices by pairing with $a$ gives $0,u,v,u+v$ with $0<u<v$ and $(u,v)=1$.

The reversed coefficient image is proportional to the original vector.
Taking the product of the four moduli gives proportionality modulus one because each rational magnitude is unchanged under every embedding.
Consequently the extreme magnitudes are $q$ and the interior ones $p$, with $(p,q)=1$.
With $C=b'c'q/(a'p^2)$, substitution gives
\[
 (Cq\rho\tau,-Cp\tau,-Cp\rho,Cq\delta)=(a',b',c',d').
\]
The rational magnitudes cancel in each phase, leaving signed products of the normalized roots in $E$ of orders dividing $2w$.
These identities transport under every embedding, including those inducing a nontrivial automorphism of $E$.
The case $\Delta=0$ forces $p=q$ and $\delta=1$, hence a torsion power from the factorization in (3).
Differentiation multiplies each coefficient by its distinct exponent in the logarithmic derivative, so a multiple root would contradict uniqueness.

### All scales in (4)

We have $L\gg\log D\sim\log d$ by the coefficient calculation.
The formula for $p/q$ is defined since $x+y=0$ would make $\beta^{v-u}$ torsion, and $A(x)=0$ would force $\Delta=0$.
Taking local maxima of the numerator and denominator in each formula gives
\[
 L-\log 2-h(x)\le h(y)\le L+\log 2+h(x).
\]
At a largest conjugate of $\alpha$ extend the embedding to all phases.
The inequality $q|x|^2\le2p|x|+q$ gives $|x|\le 2p/q+1\le 3\exp L$.
Dim19 at the original degree $d_\alpha>1$ gives $\log r\ge(\log 2)/(4d_\alpha)$.
Hence $h(x)=gu h(\alpha)\le4\mu(L+\log 3)/\log 2=o(L)$ and $h(y)=v h(\beta)\sim L$.
This gives $k=h(y)/h(x)\to\infty$.
For $q>2p$, each exterior $y$ has $|x|>1$ and $|y|\le(p+q)/(q-p)\le3$, contradicting the diverging height of the unit $y$.
Thus $\log p=L+O(1)$.
Also $d/2\le W/2\le v\le N\le W\le d^{1+\eta}$ eventually.
AD07 over $E$ gives $dh(\beta)\gg\log^{-4}(3d)$, hence $N/d\ll L\log^4(3d)$.
It follows that $\log N=O(L)$ and $\log(2+N/d)=o(L)$.

### The finite content and its recovery

On the graph, $qB+pA=-\Delta$ gives $R=Q(x)/A(x)$ with $Q(X)=u\Delta X-vA(X)B(X)$.
This expands to the displayed quadratic with leading coefficient $vpq$ and constant $vpq\delta$.
The derivative value is a nonzero algebraic integer.
Since $y=-B(x)/A(x)$ is a unit the two forms have the same finite valuation $a_\ell$.
If $p$ is a unit use $\delta A(x)-xB(x)=p(x^2-\delta)$, and otherwise $A(x)$ is a unit.
Thus the weighted mean cost of $a_\ell$ is at most $2h(x)+\log 2=o(L)$.

At $\ell\mid p$ a nonunit $v$ gives a unit middle coefficient since $v+u$ is a unit.
For unit $v$ reduction modulo $p$ leaves $(v+u)q^2\delta$ up to sign, giving the minimum with $v_\ell(p)$.
At $\ell\mid q$ the surviving term is $(v-u)p^2$ up to sign with the same test for $v$.
The respective congruences are $xy\equiv-\delta$ modulo $p$ and $y/x\equiv-1$ modulo $q$ in the local rings.
Squaring gives the first two congruences with their stated phases in (5), also at two.
For $\ell\nmid pq$ only $\ell\mid v$ matters, when $u$ is a unit and the middle expression is $v(p^2+q^2\delta)-u\Delta$.
The identity for $y^2-\delta$ follows by expanding $B^2-\delta A^2$ and gives valuation at least $v_\ell(\Delta)-a_\ell$.
These computations give (5) at each embedding and zero content outside $\mathcal P$.

Away from $2w$ a positive valuation of $\Delta$ in the third case makes $\delta$ the unique lift of a simple rational residue root of $T^{2w}-1$.
It lies in $\mathbb Q_\ell$, so $c_\ell$ is integral there even when the completion of $K$ is ramified.
Rounding down elsewhere loses at most $\sum_{\ell\mid2w}\log\ell\le\log(2w)=o(L)$.
The integer $m=\lfloor c_\ell\rfloor$ may vary across embeddings.
After raising $\omega_\ell$ to $s_\ell$, extraction of each $\ell^h$-th root is exponentiation by the inverse of $\ell^h$ modulo the remaining order, with the trivial root fixed.
All choices therefore lie in $E$ and are compatible, even when $E$ lacks some roots in $\mu_{2w}$.
For $1\le m\le v_\ell(n_\ell)$, $X_m$ is a unit in the chosen completion and $X_m^{\ell^m}=(\beta^{2n_\ell}/\omega_\ell)^{s_\ell}$.
The valuation is at least $m-a_\ell$ after subtracting one, including when this bound is nonpositive.

I used C901 v618 (1) separately where $m>0$.
Its trace-dual calculation gives the absolute different exponent divided by the ramification index.
For odd $\ell$ its extraction leaves $M=m-\lfloor a_\ell+1/2\rfloor$ positive levels when the discarded loss alone is insufficient.
The remaining error is strictly below $1/2$, so the extraction threshold exceeds $1/(\ell-1)$ even at three.
The representative derivative modulo the different supplies the extra level for a nontrivial residual root of unity, and the residue-one case uses $1/e_{\mathfrak p}$ with the lower different bound.
At two the loss $\lceil a_\ell\rceil+2$ and the cyclotomic loss of one fit the stated constants.
Thus each embedding needs at most one copy of its different.
The $e_{\mathfrak p}f_{\mathfrak p}$ embeddings over a prime contribute $f_{\mathfrak p}$ times its integral different exponent.

Compatibility makes $X_m^{\ell^{m-h}}$ independent of $m$ at each available level.
Enlarging to $v_\ell(n_\ell)$ at all embeddings costs at most $\log(2w)$ for $h\le r_\ell$ and $O(Y)$ for $1<\ell^{h-r_\ell}\le Y$ by the dyadic binomial bound in v618.
For each remaining prime the first further index $h_0$ is common to all embeddings.
For $h>h_0$ the inequality $r_{h-1}-r_h\ge\min(1,r_h)$ telescopes, giving at most $2r_{h_0}$ including the first term.
The difference defining $r_{h_0}$ is a single nonzero algebraic integer in $K$ up to transport.
Its norm bounds the weighted average of $2r_{h_0}$ by $2\log 2+4n_\ell h(\beta)/\ell^{h_0-r_\ell}$.
Here $n_\ell h(\beta)\le Wh(\beta)=O(L)$ and the prime product has logarithm $O(\log N)=O(L)$.
The factorial lower bound on that product gives $O(L/\log L)$ primes.
With $Y=L/\sqrt{\log L}$ the total is $O((1+L/Y)L/\log L)=o(L)$.
The weighted constant losses also sum to $o(L)$ since $\log\ell/(\ell-1)\le1$.
This verifies (6) without requiring a common integer content.

### Critical fields and excess

The nonzero constant of $Q$ and $Q=u\Delta X-vAB$ exclude zero and zeros of either form at every critical root.
The pair consisting of the embedding of $E$ and $r=(\xi/\rho,\psi/\tau)$ has stabilizer fixing $M_r=\sigma(E)(\xi)$ pointwise.
Its orbit size is $[M_r:\mathbb Q]\le2e$ and there are at most $2e$ labels altogether.
The determinant-one choice of $\mathbf b$ gives the two inverse characters and $D_r=-B(\xi)/u$ by the vanishing derivative along $\mathbf u$.
The binomial coefficient matrix of orders zero through three has nonzero Vandermonde determinant divided by $0!1!2!3!$.
This gives $2\le j_r\le3$ and $\lambda_r\ne0$, even for a repeated quadratic root.

The coefficient length of $Q$ at infinity is $O(v\max(p,q)^2)$ and its finite coefficients are integral.
The sum of the root heights is at most $h_1(Q)$ by local Gauss norms, Jensen and cancellation of the leading coefficient.
The rational formulas for $\psi,D_r$ and the four terms with binomial multipliers at most $W^3$ for $\lambda_r$ give the remaining height bounds in (7).
For a quadratic extension the basis $(1,\xi)$ costs at most $\log 2+2h(\xi)$ above $\mathcal D(E)\le\log e$ by C944 v5 (5), which allows denominators.
For relative degree one the extra cost is zero.
Thus $h(S_r)\ll vL$ while the normalized sum over its nonunit primes is $O(L)$ since each occurs for $\xi$ or $\psi$.
The same height argument for the excluded nonunits, the product bound for $\mathcal P$ and the primewise lower bound on the different give normalized bad-prime weight $O(L)$.

For $S_r\ne1$, use ND26 (2.1) with $A_*=32^{18}$ and $U=\lceil(1+v/d)\log d\rceil$.
The three bounds are
\[
 O(vL/U),\qquad O(U^3 L),\qquad
 O\big(U^{A_*}((1+\log(2e))^{A_*}+L)\big).
\]
Here $v/U\le d/\log d$ and $U\ll d^\eta\log d$ with fixed $\eta A_*<1$.
Since $e\ll(\log D)^4$, all three are $o(dL)$ uniformly.
The excess times the field degree equals the sum of positive ideal orders beyond one weighted by log norm plus all archimedean negative logarithms of $S_r-1$.
This follows by applying the product formula before subtracting the first orders.
Both parts are nonnegative and summing over the labels gives (8).

### Local contacts

Multiplicativity of the Gauss norm puts the negative root valuations of $Q$ in $c_\ell$ together with the leading valuation.
Since $x$ is a unit the remaining terms are the positive valuations of $x-\xi$ with multiplicities, and the denominator costs $-a_\ell$.
The terms with distance valuation at most $4a_\ell$ cost at most $8a_\ell$ in total.
At any closer root both forms retain valuation $a_\ell$ and $\xi,\psi$ are units.
After the phase divisions the integral characters preserve congruence to precision $t-a_\ell$.
The integral derivative in direction $\mathbf b$ gives $0\le v_\ell(D_r)=a_\ell-v_\ell(u)\le a_\ell$.
When $S_r\ne1$, the integral binomial expansion works also for negative entries of $\mathbf b$.
Since $v_\ell(S_r^{-1}-1)\ge t-a_\ell>a_\ell$, the linear term strictly dominates.
For $S_r=1$ the centre has multiplicity $j_r$, so simplicity excludes $\gamma=T_r$.

At a good contact of order one the critical completion is unramified and contains the embedded completion of $E$.
The polynomial $f(T_r(1+Z))$ has unit leading coefficient and constant of order one.
Its reduction has exact order $j_r$ at zero because $S_r$ reduces to one and $\lambda_r$ is a unit.
Hensel lifting separates the monic Eisenstein factor of degree $j_r$ containing the displacement.
The displacement has valuation $1/j_r$, so adjoining $\gamma$ gives index $j_r$ over the critical completion.
The compositum is unramified over the completion of $E(\beta)$ by unramified base change.
Thus the latter has absolute index $j_r$, without a disjointness assumption.
As $\ell>4>j_r$, the leading derivative term has valuation $(j_r-1)/j_r$ and all lower derivative terms have valuation at least one.
The complement and the change of variable contribute units.
Counting the whole derivative once per removed pair costs at most the tame different outside $\mathcal P$.

For a remaining contact $t\le2v_\ell(\gamma/T_r-1)$.
A double root can double this bound, and distinct embeddings with a fixed base label give distinct $\gamma$.
Translation by one preserves the Gauss norm in both directions.
Coprimality and the unit phases give norm one even after removal of the central power of $Z$.
Factoring the resulting polynomial bounds the sum of positive displacement valuations by the constant valuation.
This is $v_\ell(\lambda_r)$ at a central zero and $v_\ell(D_r)+v_\ell(S_r-1)$ otherwise.
Every remaining positive ideal order $b'$ of $S_r-1$ for $S_r\ne1$ is at most $2(b'-1)_++\mathbf1_{\rm bad}$ since all good simple pairs were removed.
Over an orbit each prime of local degrees $e',f'$ contributes at most $e'f'(b'/e')\log\ell=b'\log\mathrm N\mathfrak p$.
The full orbit of labels therefore pays the unnormalized cost from the normalized estimates exactly once.
The heights and bad primes cost $O(eL)$ and the excess costs $o(edL)$.
Adding a single averaged content and the negligible $a_\ell$ terms proves (9).

### The angular estimate

For the unit $x$ the mean absolute radial logarithm is $2h(x)$.
The three nonzero integral differences in $E_\gamma$ have mean negative logarithms at most their heights, each at most $2h(x)+\log 2$.
The exceptional indicator costs at most $2h(y)\log k/\sqrt k=o(L)$.
This proves (10) since the mean of $\log M_\gamma$ is $\log p+h(y)$.

Put $E'=E_\gamma$.
The identity with $\delta A-xB$ and $q/p\le2$ give $e^{-3E'}\le m_1\le e^{2E'}$.
If $m_0<e^{-10E'}$, then $\min(|y|,|y|^{-1})<e^{-7E'}$.
On the exceptional set $E'\ge\log k$.
On its complement $|\log|x||\le k^{-1/2}$ and $\big||x|-1\big|\le2/\sqrt k$.
A small $A$ puts $x$ within $(p/q)e^{-10E'}$ of $p/q$, with $p/q\le2|x|$.
A small $B$ puts it within $e^{-10E'}$ of $(q/p)\delta$.
Comparing the positive radii to one gives either $|x-1|\le4e^{-9E'}+2/\sqrt k$ or $|x-\delta|\le2e^{-10E'}+2/\sqrt k$.
Both left sides are at least $e^{-E'}$.
Thus $1/k\ge e^{-2E'}/16\ge e^{-4E'}$ in this second range, and the same final bound holds on the exceptional set.

Now $|\theta_Y F|/M_\gamma=m_0$.
For $|y|>1$ the small form is $A$, and $|\theta_X F|/M_\gamma\ge1-m_0-|x/y|\ge1/2$.
For $|y|<1$ it is at least $|x|(1-2|y|)\ge e^{-E'}/2$.
The reverse triangle inequality gives $|R|/(vM_\gamma)\ge e^{-5E'}/2-e^{-10E'}$ at this embedding.
This excludes $\Lambda>100E'$ and proves (11) without a circle count or a comparison requiring $p>q$.

### The two radii and the product formula

For $q/p\ge1/4$ use the leading coefficient of $Q$ and otherwise use $(v-u)p^2-(v+u)q^2$ with $u/v\to0$.
The maximum coefficient modulus is at least $vp^2/4$ and at most $2vpq\prod_i\max(1,|\xi_i|)$.
Using $|A(x)|M_\gamma=p^2m_1$ bounds the product of the two normalized root distances by $8m_1e^{-\Lambda}$.
When $\Lambda>100E'$, one distance is at most $3e^{E'-\Lambda/2}<1/2$, implying $|\xi|\le2\max(1,|x|)$ and $|x-\xi|\le e^{4E'-\Lambda/2}$.
By (11) each relative change in the forms is at most $2e^{14E'-\Lambda/2}$.
Taking their quotient and using $|x|\ge e^{-E'}$ gives the sum of relative coordinate errors at most $e^{16E'-\Lambda/2}$ and $|D_r|\ge pe^{-10E'}/(2N)$.
The phases cancel in those ratios.
Expand the two logarithms on the branch vanishing at one in the orthonormal basis $\mathbf u/N,k_\perp$.
This gives $|s|,|t'|\le e^{20E'-\Lambda/2}$ and the character identities $S_r=\exp(Nt')$ and $T_r=\gamma\exp(s/N-c'Nt')$, with $|c'|\le1/2$ by integral translation of $\mathbf b$.

The first cutoff discards $o(edL)$ by (4) and (10).
For each label the logarithms of $S_r$ differ by multiples of $2\pi\mathrm i$, giving at most $1+Nb_0/\pi$ choices for $t'$.
For fixed $t'$ the four frequencies $-m/N$ for $m=0,u,v,u+v$ are distinct and bounded by two in modulus.
Vandermonde permits normalizing the largest derivative of orders zero through three at zero to modulus one.
The companion system has row-sum norm at most $3^4$, so the function is bounded by $\exp(4\cdot3^4)$ on the radius-four disc.
Cauchy gives a point of modulus at most one with function modulus at least $1/6$.
Jensen at radius three about that point charges each zero in the unit disc at least $\log(3/2)$.
This bound is uniform even as frequencies coalesce in the limit.
The triple determines $\gamma$ by primitivity and the base label then determines the embedding.
Consequently $O(e(1+d/\log^5(3N)))$ embeddings survive, so applying the second cutoff incurs only $o(edL)$.

Above $200(E'+\log(3N))$ the bound $6Ne^{20E'-\Lambda/2}\le e^{-\Lambda/3}$ controls $\lambda=Nt'$ and both relative displacements.
The four term moduli at $r$ sum to at most $pe^{20E'}$ since $|y|\le e^{12E'}$, and the frequencies along $\mathbf b$ have moduli at most $2N$.
For $S_r\ne1$ the Taylor remainder divided by $|\lambda D_r|$ is $O(N^3e^{30E'}|\lambda|)=o(1)$ uniformly.
Thus $|f(T_r)|\ge|D_r||S_r-1|/2$ since $|e^\lambda-1|\le3|\lambda|/2$ eventually.
For $S_r=1$ simplicity again excludes the centre.
The displacement is nonzero and $\Lambda/12\ge2\log N$ gives the factor four at radius $N^{-2}$.

Jensen applies once per label to the distinct displacements after division by $Z^{j_r}$ at a central zero.
The division costs at most $6\log N$ on the boundary.
The two monomial perturbations cost bounded factors since $N|\lambda|=o(1)$ and $(1+N^{-2})^{u+v}\le e^{2/N}$.
Summing the positive coordinate logarithms and the negative logarithms of $D_r$ or $\lambda_r$ over complete orbits costs $O(eL)$.
The remaining negative logarithms of $S_r-1$ are covered by (8).
Boundary zeros have integrable logarithms and zero Jensen weight.
This proves (12) with no individual height bound on a chosen complex image.

Finally the mean finite valuation sum of $R$ with logarithmic weights equals its mean archimedean log modulus by the product formula in $K$.
It is at least $\log v+2L-o(L)$ by (10) and (12) and at most $\mathcal D(K)+o(L)$ by (6) and (9).
Since $v\ge d/2$, (2) would imply $2L\le O(1+\log\log d)+2\mu+o(L)$, impossible for $L\gg\log d$.
This contradiction uses the same original $\alpha$ throughout the sublist reduction.

### Evidence and limits

I matched the mathematical prefixes ending just before the extra newline ahead of the assessment history to the SHA-256 values in R2355, R2353, R2356, R2358, R2359 and R2365 for C944 v1, v2, v4, v5, v6 and v7 respectively.
The same check matched C901 v618 and v619 to R2361 and R2364, C345 v1000 to R2343, C940 v1 to R2336 and C933 v53 to R1994.
I used this coverage for unchanged arguments at the interfaces below.
In particular R2359 takes the varying-field estimates as inputs, with their separate reviews specified below.
The geometric use of v4 is independent of its conditional arithmetic application.
The rational argument of C901 v620 supplies context only.

I matched ND26 U001 through U004 to R2337, R2340, R2338 and R2339 respectively, Ser26 U001 to R2334 and Ope26u U001 to R1994 by SHA-256.
I also matched R2334 to the digest in R2337.
I accept ND26, Hexagon 2612.05226v1, Theorem 2.1 on p. 6 with the exponent on p. 10 at the inspected scope.
The alternative covering estimate suffices.
The two-step transcription uses Ser26 commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` with width $27\le32$ and a common point and valuation sets fixed before the tests.
It relies on the reported build, export correspondence and external kernel checks.
The intermediate declarations have no separate challenge comparison and J218 checks references only.
The local different calculation has the Conrad evidence and the unramified base change works for the embedded compositum.
The original sharper covering citation and Serre locator in ND26 are unnecessary here.
The closed-disc step within C944 v5 has the separate C940 calculation.
The decision for v618 identifies the directly proved power-basis and prime-power bounds in Sut19 and Dus10, resolving the attribution questions in R2361.
The elementary intersection estimate is proved locally, with the private Vak25 attribution outside my inspection.

I accept the equal-field Jacobian input (J) at statement and applicability depth for Ope26u revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
The fixed finite list precedes the eventual choice at every place.
The relative charge is zero and one nonunit penalty per selected tuple suffices in C933 v53.
The external comparison of the final higher $abc$ theorem supplies no separate challenge comparison for (J).
For AD07 I used the rational-base argument through the fixed quadratic auxiliary field, preserving the relative degree up to a factor of two.
I used Dim19 v1 Theorem 1 at the primary statement depth recorded in Smy08.
I found the local source evidence sufficient for the indicated uses.
I did not re-audit all transitive proofs, inspect private originals, replay formal verification or check any later revision.
The argument supplies no bound for an unrestricted number of terms and no reduction of every integer polynomial to this hypothesis.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C901 v621 origin](../../claims/Yin_C_G0901_v621.md#origin) | I checked the comparison with signed coefficients and the two changes required by twisting. |
| [Finding](#finding) | [C901 v621 statement](../../claims/Yin_C_G0901_v621.md#statement) | I checked (1), the measure convention, all coefficient and order quantifiers and proper subsums. |
| [Finding](#finding) | [C901 v621 fields](../../claims/Yin_C_G0901_v621.md#fields) | I checked the minimizing power, phase degree, span, intermediate fields and (2). |
| [Finding](#finding) | [C901 v621 shape](../../claims/Yin_C_G0901_v621.md#shape) | I checked uniqueness, both cuts, descent over E, the four coefficients, (3) and simplicity. |
| [Finding](#finding) | [C901 v621 sizes](../../claims/Yin_C_G0901_v621.md#sizes) | I checked every bound in (4), the original house and both height comparisons. |
| [Finding](#finding) | [C901 v621 content](../../claims/Yin_C_G0901_v621.md#content) | I checked the derivative, denominator, three local minima and the phases in (5). |
| [Finding](#finding) | [C901 v621 recovery](../../claims/Yin_C_G0901_v621.md#recovery) | I checked the embedding-dependent floors, compatible roots, local inequality, norm sum and (6). |
| [Finding](#finding) | [C901 v621 critical](../../claims/Yin_C_G0901_v621.md#critical) | I checked labels, orders, character inversion, heights, discriminants, (7), (8) and bad primes. |
| [Finding](#finding) | [C901 v621 finite](../../claims/Yin_C_G0901_v621.md#finite) | I checked the Gauss valuation, tame charges, repeated roots, orbit weights and (9). |
| [Finding](#finding) | [C901 v621 complex](../../claims/Yin_C_G0901_v621.md#complex) | I checked the averages and the two small-form alternatives in (10) and (11). |
| [Finding](#finding) | [C901 v621 radii](../../claims/Yin_C_G0901_v621.md#radii) | I checked proximity, both cutoffs, uniform zero counting, Taylor errors and Jensen summation in (12). |
| [Finding](#finding) | [C901 v621 conclusion](../../claims/Yin_C_G0901_v621.md#conclusion) | I checked the product formula, disjoint discriminant contributions, contradiction and scope. |
| [Finding](#finding) | [C901 v620 statement](../../claims/Yin_C_G0901_v620.md#statement) | I compared the rational four-term hypothesis with the twisted one. |
| [Finding](#finding) | [C901 v620 shape](../../claims/Yin_C_G0901_v620.md#shape) | I checked the signed equation only as context for the new normalization. |
| [Finding](#finding) | [C345 v775 compression](../../claims/Yin_C_G0345_v775.md#compression) | I checked the cyclic group, the ordinary degree and the abelian intersection. |
| [Finding](#finding) | [C944 v6 statement](../../claims/Yin_C_G0944_v6.md#statement) | I used the lower projective height bound at term count four and ratio degree one. |
| [Finding](#finding) | [C944 v6 compression](../../claims/Yin_C_G0944_v6.md#compression) | I checked the measure, least degree, abelian base and fields of all remaining powers. |
| [Finding](#finding) | [C944 v6 relative](../../claims/Yin_C_G0944_v6.md#relative) | I checked the common embedding and the contradiction between radial and angular means. |
| [Finding](#finding) | [C944 v6 dependence](../../claims/Yin_C_G0944_v6.md#dependence) | I checked rank descent, the minor height, simplicity and both widths. |
| [Finding](#finding) | [C944 v6 plane](../../claims/Yin_C_G0944_v6.md#plane) | I checked the common root field, index comparison and substitutions into v5, v4 and v2. |
| [Finding](#finding) | [C944 v6 coefficients](../../claims/Yin_C_G0944_v6.md#coefficients) | I checked return to the given coefficients by consecutive gaps. |
| [Finding](#finding) | [C944 v7 statement](../../claims/Yin_C_G0944_v7.md#statement) | I used (1) on one minimal sublist with its own gcd and fixed positive exponent. |
| [Finding](#finding) | [C944 v7 powers](../../claims/Yin_C_G0944_v7.md#powers) | I checked the residue class and the dependence spanning a largest gap. |
| [Finding](#finding) | [C944 v7 units](../../claims/Yin_C_G0944_v7.md#units) | I checked the determinant fields, the degree cost and the uniform unit specialization. |
| [Finding](#finding) | [C944 v7 last](../../claims/Yin_C_G0944_v7.md#last) | I checked the cofactor kernel, crossing pair and bounded number of choices. |
| [Finding](#finding) | [C944 v7 graph](../../claims/Yin_C_G0944_v7.md#graph) | I checked transitivity, diameter, the product degree and the height contradiction. |
| [Finding](#finding) | [C933 v53 statement](../../claims/Yin_C_G0933_v53.md#statement) | I checked the fixed sum inequality (2) for the signed unit blocks. |
| [Finding](#finding) | [C933 v53 jacobian](../../claims/Yin_C_G0933_v53.md#jacobian) | I checked the order of the finite list and the local maximizations in (12). |
| [Finding](#finding) | [C933 v53 relaxation](../../claims/Yin_C_G0933_v53.md#relaxation) | I checked the single prime loss and the independent sum bound. |
| [Finding](#finding) | [C933 v53 subsum](../../claims/Yin_C_G0933_v53.md#subsum) | I checked how basis exchanges give the required nonvanishing subsum case. |
| [Finding](#finding) | [C345 v864 ratios](../../claims/Yin_C_G0345_v864.md#ratios) | I checked the torsion tuple count for one normalized block and the intersection bound. |
| [Finding](#finding) | [C345 v1000 cuts](../../claims/Yin_C_G0345_v1000.md#cuts) | I checked the Hilbert polynomial calculation on each properly cut component. |
| [Finding](#finding) | [C944 v4 component](../../claims/Yin_C_G0944_v4.md#component) | I checked the coset decomposition and addition of maximizing faces over the coefficient field. |
| [Finding](#finding) | [C944 v4 statement](../../claims/Yin_C_G0944_v4.md#statement) | I used the geometric width comparison (1) within v6. |
| [Finding](#finding) | [C944 v4 coordinates](../../claims/Yin_C_G0944_v4.md#coordinates) | I checked the rank exclusion using the degrees over the abelian intersection. |
| [Finding](#finding) | [C944 v4 lattice](../../claims/Yin_C_G0944_v4.md#lattice) | I checked the lift preserving the component width and the pullbacks required for the plane. |
| [Finding](#finding) | [C944 v4 plane](../../claims/Yin_C_G0944_v4.md#plane) | I checked separation, primitivity, nonvanishing of content and the common range of covers. |
| [Finding](#finding) | [C944 v2 statement](../../claims/Yin_C_G0944_v2.md#statement) | I checked the varying-field degree implication at the original width of the selected dependence. |
| [Finding](#finding) | [C944 v2 place](../../claims/Yin_C_G0944_v2.md#place) | I checked the common weighted choice of embedding for both cover ranges. |
| [Finding](#finding) | [C944 v2 sum](../../claims/Yin_C_G0944_v2.md#sum) | I checked the scope of the final degree comparison with sublogarithmic parent height. |
| [Finding](#finding) | [C345 v869 degree](../../claims/Yin_C_G0345_v869.md#degree) | I used only the house bound at the degree of the original unit. |
| [Finding](#finding) | [C901 v618 statement](../../claims/Yin_C_G0901_v618.md#statement) | I applied the local inequality (1) separately for each positive rounded order. |
| [Finding](#finding) | [C901 v618 basis](../../claims/Yin_C_G0901_v618.md#basis) | I checked the trace dual, derivative congruence and absolute normalization. |
| [Finding](#finding) | [C901 v618 derivative](../../claims/Yin_C_G0901_v618.md#derivative) | I checked the extra level recovered by the representative derivative. |
| [Finding](#finding) | [C901 v618 lifting](../../claims/Yin_C_G0901_v618.md#lifting) | I checked the odd and dyadic thresholds and losses for real error. |
| [Finding](#finding) | [C901 v618 sum](../../claims/Yin_C_G0901_v618.md#sum) | I checked the dyadic prime-power estimate, telescoping and common norm after removing phase orders. |
| [Finding](#finding) | [C901 v619 shape](../../claims/Yin_C_G0901_v619.md#shape) | I transferred the two lattice cuts with the degree of each tuple proved by primitivity. |
| [Finding](#finding) | [C901 v619 divisor](../../claims/Yin_C_G0901_v619.md#divisor) | I compared the three cases of the content calculation with their phased versions. |
| [Finding](#finding) | [C901 v619 critical](../../claims/Yin_C_G0901_v619.md#critical) | I checked the integral characters, transverse derivative and orders two and three. |
| [Finding](#finding) | [C901 v619 excess](../../claims/Yin_C_G0901_v619.md#excess) | I checked (14) through (16) with the full varying degree term restored. |
| [Finding](#finding) | [C901 v619 finite](../../claims/Yin_C_G0901_v619.md#finite) | I checked positive distances, denominators and the local transverse expansion. |
| [Finding](#finding) | [C901 v619 simple](../../claims/Yin_C_G0901_v619.md#simple) | I checked the Eisenstein argument with the embedded cyclotomic base included. |
| [Finding](#finding) | [C901 v619 groups](../../claims/Yin_C_G0901_v619.md#groups) | I checked displacement multiplicities, the removed centre and the bad-prime inequality. |
| [Finding](#finding) | [C901 v619 proximity](../../claims/Yin_C_G0901_v619.md#proximity) | I checked (24) with the changed lower coefficient bound and transported coordinates. |
| [Finding](#finding) | [C901 v619 count](../../claims/Yin_C_G0901_v619.md#count) | I checked the uniform differential equation estimate and the logarithm spacing. |
| [Finding](#finding) | [C901 v619 jensen](../../claims/Yin_C_G0901_v619.md#jensen) | I checked the second threshold, remainder and both centre estimates with orbit sums. |
| [Finding](#finding) | [C944 v1 fields](../../claims/Yin_C_G0944_v1.md#fields) | I applied (3) to the cyclotomic basis and to a basis of the compositum. |
| [Finding](#finding) | [C944 v1 critical](../../claims/Yin_C_G0944_v1.md#critical) | I checked the full stabilizer of a label including its base embedding. |
| [Finding](#finding) | [C944 v1 groups](../../claims/Yin_C_G0944_v1.md#groups) | I checked the conversion of normalized bounds to full orbit costs. |
| [Finding](#finding) | [C944 v5 statement](../../claims/Yin_C_G0944_v5.md#statement) | I checked the relative estimate (2) used at primitive width within v6. |
| [Finding](#finding) | [C944 v5 minor](../../claims/Yin_C_G0944_v5.md#minor) | I used the local product bound for the sum of the two root heights. |
| [Finding](#finding) | [C944 v5 discriminants](../../claims/Yin_C_G0944_v5.md#discriminants) | I checked (5) for the relative basis with possible denominators. |
| [Finding](#finding) | [C940 v1 application](../../claims/Yin_C_G0940_v1.md#application) | I checked the strict radius threshold including zero local error within the earlier ramification input. |
| [Finding](#finding) | [Smy08 U001 height normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimum, scalar, ordinary degree and absolute height. |
| [Finding](#finding) | [Smy08 U001 house](../literature/Smy08/Yin_U001.md#smy08-house) | I checked the recorded Dim19 v1 bound for a noncyclotomic monic irreducible of degree greater than one. |
| [Finding](#finding) | [Smy71 U001 statement and conventions](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold and inversion for the eventual unit. |
| [Finding](#finding) | [ESS02 U001 exact counting bound](../literature/ESS02/Yin_U001.md#ess-exact-counting-bound) | I checked rank zero, uniformity in coefficients and nondegeneracy after division by an anchor. |
| [Finding](#finding) | [AD07 U001 rational base](../literature/AD07/Yin_U001.md#rational-base) | I checked the auxiliary quadratic extension and the relative degrees for the power, product and root. |
| [Finding](#finding) | [Ope26u U001 Jacobian](../literature/Ope26u/Yin_U001.md#jacobian) | I checked the finite list, fixed rate and varying degree in (J). |
| [Finding](#finding) | [Ope26u U001 Jacobian conventions](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | I checked the equal fields, local weights and the one-step penalty. |
| [Finding](#finding) | [Ope26u U001 Jacobian evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I retained the statement and applicability depth of the Jacobian declaration. |
| [Finding](#finding) | [Ope26u U001 evidence](../literature/Ope26u/Yin_U001.md#evidence) | I checked the scope of the reported comparison for the final theorem. |
| [Finding](#finding) | [ND26 U001 Theorem 2.1](../literature/ND26/Yin_U001.md#nd26-u001) | I checked the absolute constant, both prime sums and the exponent in Theorem 2.1. |
| [Finding](#finding) | [ND26 U001 approximation](../literature/ND26/Yin_U001.md#approximation) | I checked the role of the substitute covering bound in the auxiliary height estimate. |
| [Finding](#finding) | [ND26 U001 Witt](../literature/ND26/Yin_U001.md#witt) | I checked the chart sizes and the order of the two polynomial tests. |
| [Finding](#finding) | [ND26 U001 conclusion](../literature/ND26/Yin_U001.md#conclusion) | I checked the full range of (2.1) and the discriminant term multiplied by the power of the parameter. |
| [Finding](#finding) | [Ser26 U001 parameters](../literature/Ser26/Yin_U001.md#parameters) | I checked the width, exponent and degree range of the two-step input. |
| [Finding](#finding) | [Ser26 U001 chain](../literature/Ser26/Yin_U001.md#chain) | I checked that the point and valuation sets precede the polynomial choices. |
| [Finding](#finding) | [Ser26 U001 verification](../literature/Ser26/Yin_U001.md#verification) | I checked the transcription and the reported external evidence at its recorded scope. |
| [Finding](#finding) | [ND26 U002 base change](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the simple lifts, factor lifting, local degrees and unramified compositum. |
| [Finding](#finding) | [ND26 U002 different](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the primewise lower bound and equality at the tame contacts. |
| [Finding](#finding) | [ND26 U003 local](../literature/ND26/Yin_U003.md#nd26-u003-local) | I checked the local index square and degree normalization of (4.4) within v6. |
| [Finding](#finding) | [ND26 U003 discriminant use](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the tower formula and monotonicity of the logarithmic root discriminant. |
| [Finding](#finding) | [ND26 U004 plane](../literature/ND26/Yin_U004.md#nd26-u004-plane) | I matched the varying field and simultaneous cover hypotheses in the plane construction. |
| [Finding](#finding) | [Con26g U001 norm of the different](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the norm of the different and the residue degree in each prime contribution. |
| [Finding](#finding) | [Den09 U001 Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the leading coefficient in the one-variable root estimate. |
| [Finding](#finding) | [Hay59 U001 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the centred Jensen identity including boundary zeros at the two radii. |
| [Finding](#finding) | [R1994](Yin_R_G1994_v1.md#finding) | I matched the fixed proof of C933 v53 (2) and the evidence boundary for (J). |
| [Finding](#finding) | [R2334](Yin_R_G2334_v1.md#finding) | I checked the fixed review of the two Witt steps and the limits of the export comparison. |
| [Finding](#finding) | [R2336](Yin_R_G2336_v1.md#finding) | I checked the independent coverage of C940 v1 in the closed-disc step. |
| [Finding](#finding) | [R2337](Yin_R_G2337_v1.md#finding) | I checked the fixed deduction of (2.1) for every number field and its covering substitution. |
| [Finding](#finding) | [R2338](Yin_R_G2338_v1.md#finding) | I checked the scope of (4.4) and the discriminant towers in (7.1). |
| [Finding](#finding) | [R2339](Yin_R_G2339_v1.md#finding) | I checked the geometric evidence for simultaneous covers with varying field and polynomial. |
| [Finding](#finding) | [R2340](Yin_R_G2340_v1.md#finding) | I checked the local field arguments and the fixed-polynomial scope of the source theorem. |
| [Finding](#finding) | [R2343](Yin_R_G2343_v1.md#finding) | I checked the coverage and attribution limits of the elementary projective section bound. |
| [Finding](#finding) | [R2353](Yin_R_G2353_v1.md#finding) | I used the independent coverage of the varying-field degree estimate in C944 v2. |
| [Finding](#finding) | [R2355](Yin_R_G2355_v1.md#finding) | I checked coverage of the labelled argument in C944 v1 underlying v5. |
| [Finding](#finding) | [R2356](Yin_R_G2356_v1.md#finding) | I checked coverage of the geometric width, lattice and plane in C944 v4. |
| [Finding](#finding) | [R2358](Yin_R_G2358_v1.md#finding) | I checked coverage of the projective transfer and relative bound of C944 v5. |
| [Finding](#finding) | [R2359](Yin_R_G2359_v1.md#finding) | I checked the independent coverage of C944 v6 and its explicit dependence on the separate proofs. |
| [Finding](#finding) | [R2361](Yin_R_G2361_v1.md#finding) | I checked the scope of the local inequality and prime sum before the twisted application. |
| [Finding](#finding) | [R2364](Yin_R_G2364_v1.md#finding) | I checked the fixed rational calculations used in the changed setting. |
| [Finding](#finding) | [R2365](Yin_R_G2365_v1.md#finding) | I checked coverage of C944 v7 (1) with the fixed sum and Jacobian qualifications. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | I matched the revision and the direct declaration for (J). |
| [Finding](#finding) | [Sut19 power basis](../literature/Sut19/readme.md#power-basis) | I checked the identification of the monogenic formula proved in v618. |
| [Finding](#finding) | [Dus10 prime powers](../literature/Dus10/readme.md#prime-powers) | I checked the attribution of the weighted prime-power bound proved in v618. |
