---
author: Yin
---

# Independent review of power degrees and Mahler measure for a constant tail

## Finding

I found no mathematical gap in (A)–(E), the local formula (5), the rotation estimate (7) or the stated consequences and limitations of [C1030 v3](../../claims/Yin_C_G1030_v3.md#statement).
This finding covers the complete intermediate argument for the specified real root, including the two separate hypotheses on (C) and (D).
It makes no Claim assessment or Task decision.

I completed this review for Sheng Yin at 2027-01-01T15:54 UTC as an isolated agent in a fresh context with no role in proof development or repair.
I checked the entire working file `mathematics/claims/Yin_C_G1030_v3.md` with SHA-256 `333351FB0B6C4940E8AE38346D2B4B86AFE8BDB2D798AC3EED0663BA4E44445F`.
I formed my first findings from the candidate and the relevant mathematical bodies of its cited Claims with assessment histories withheld.
I gave the candidate's references to earlier checks no evidentiary weight at that stage.
I then compared the relevant fixed decisions, their findings and the cited source evidence with the uses below.
I received no proof-development dialogue or author defense.

### The polynomial and the input bounds

The entry in row $u_{j-1}$ and column $u_j$ contributes the adjacency sign and exactly the $u_j$-th power of the signed argument.
Closing the word includes the edge from $2h$ to $1$.
Complementation changes the adjacency count by $2h-2\sum u_j$ and preserves the sign from the four negative positions.
Positivity of the exponents leaves unique constant words at the extremes, both with coefficient one, and summing the progression and tail gives $5h^2+hb\le8h^2$.
The orthogonal columns have length $\sqrt2$ on the circle, giving the trace bound $2^{h+1}$ for $P$.
At one the first $2h-4$ factors give $2^{h-2}I$ and the last four give $-4I$, also for $h=4$.
The sign change from zero to one and reciprocity give a nonempty finite set of real roots above one.
The monic minimal polynomial $Q$ of the selected root divides $P$ in $\mathbb Z[X]$ by Gauss's lemma and has unit constant term.
Torsion of any conjugate would contradict $\beta>1$.

I used Haar probability and natural logarithms.
After removing the monomial at zero, Jensen's formula at radius one adds $\log(1/|\alpha|)$ for each interior zero to the logarithm of the absolute constant term.
Boundary singularities are integrable and contribute zero correction.
This gives the total measure including $\log|c|$ and all multiplicities, so $\mu\ge\log\beta>0$.
Den09 supplies the convention and its local audit derives the root formula using Hay59 (1.2), with the boundary argument and the electronic display qualification recorded there.

For $0<|X|<6^{-1/h}$ each argument $t_j$ has modulus below $1/6$.
The slope map $(1-t_jw)/(1+t_jw)$ sends $|w|\le2$ strictly inside that disk, precluding a scalar square of the invertible product and hence a zero trace.
Reciprocity of $P$ gives the other radius even if the factor is nonreciprocal.
C855 v2, part A, applies to a nontorsion unit at the original degree, counting both embeddings at every complex place.
In its norm descent with relative degree $e$ and remaining index $f$, the sum of squares changes by $e/f$ and the degree by $1/(ef)$, so the lower bound at the final unit passes back through power collisions.
The reciprocal estimate (SC15) and the nonreciprocal estimate $2\log\theta_0>1/\sqrt{10}$ cover both endpoints at the scope of R1086.
The product formula now gives
$$
  1/10\le d\sum_\alpha\log^2|\alpha|
  \le (d\log6/h)\sum_\alpha|\log|\alpha||
  =2d\mu\log6/h.
$$

### Reduction, multiplicities and the resultant

In characteristic two the word sum factors into the binomials in the candidate.
Every root of $Q$ is a unit, and reduction is bijective on the $q$-th roots of unity for odd $q$ by separability and the full split factorization.
Thus $0<x_\alpha<\infty$ and $m_\xi$ counts the actual conjugates reducing to $\xi$.
Expanding the adjacency factors forces the bits incident to a set of $l$ edges and contributes $(-2)^l$.
If every $1-\alpha^{a_j}$ had valuation below $1/2$, changing signs by twice a unit would preserve those valuations, and losing at most $2l$ binomials would leave every nonempty selection strictly above the empty one.
For a matching odd exponent the difference quotient reduces to $\xi^{a_j-1}$.
For any positive multiple $n$ of $q$ the quotient $(\alpha^n-1)/(\alpha-\zeta_\xi)$ is integral.
These facts give both alternatives of (2), including an even tail.

When $q\nmid b$ each matching position contributes one copy to the full multiplicity in $\overline P$.
I checked the truncation in C1030 v2 by taking disjoint symmetric blocks of radii $w(j,q)$, using spacing $q$.
At the lift such a block is $2^w T(1)$.
After substituting $\zeta_\xi+\pi Y$ with $\nu(\pi)=t>0$, its coefficient valuations are at least $\min(t,w)$.
The minimum coefficient valuation adds on polynomial products by scaling to nonzero reductions and multiplying in a domain.
Applying this to all linear factors proves the full truncated inequality.
At $t'=\min(t,w_{m_\xi})$ the omitted weights all contribute $t'$ and the omitted roots contribute at most that much each.
This proves the inequality for $Q$ on increasing the left truncation back to $t$, also when $t'=0$.
At the smallest weight every root must meet that lower bound, and above the largest weight the assigned sum is bounded by the actual sum of valuations.

The roots of $Q(X^2)$ are simple since the roots of $Q$ are simple and nonzero.
A common root would be carried to its square by a finite-order automorphism and would be torsion.
The product has degree $3d$ and measure $2\mu$ since the two square roots share the original contribution.
Its nonzero integral discriminant contains the squared resultant.
Squaring the Vandermonde row bound $\sqrt{3d}\max(1,|z|)^{3d-1}$ in the determinant estimate gives exactly the stated upper bound on $V\log2$ by Smy08 (33).

Take a finite Galois extension of $\mathbb Q$ containing the roots and lifts.
At the chosen prime over the discrete valuation ring $\mathbb Z_{(2)}$ the residue extension is finite and separable.
I accept the surjection of Tag 09ED in The26b U001 at this scope, including ramification.
A lift $\tau$ preserves the valuation and sends $\zeta_\xi$ to $\zeta_\xi^2$ by uniqueness.
Both $\alpha^2$ and $\tau\alpha$ differ from this latter lift by elements of valuation at least $x_\alpha$.
The pairs indexed by $\alpha$ are distinct in the resultant product and all other terms have nonnegative valuation.
Separately, every pair over $(\xi,\xi^2)$ for $q\nmid b$ contributes at least $1/2$ by (2), and the class sizes agree under Frobenius.
This proves both lower estimates in (3) without adding overlapping contributions.
The upper estimate follows from $d\le8h^2$ and $\mu\le1$.

### The degree estimate used from C1030 v2

I checked (C) there with the single interval $[1,h]$ and the single remaining delay $b$.
When $q\mid b$, each tail position supplies $2^{\nu(b)}$ zero weights by reduction of its binomial.
The preceding truncation proof still works with these entries ordered first among zeros because the tail factors need only be integral.
For assigned progression weights in $[r,2r)$, a contributing class admits one multiple of its order among $1,\ldots,4r$ or the delays within distance $2r$ of an end.
Truncation at $2r$ charges at least $r$ per such weight to the norm for that chosen multiple.
The translates of $[0,r-1]$ in the exponent set of v2 give at least $r$ differences per chosen multiple, with at most $15r$ exponents bounded by $7h$.
The Vandermonde products over all embeddings cancel the monomial factors by the unit norm.
After division by $r^2\log2$ the count is $O(d\log(2r)/r+h\mu)$.
The low weights below a fixed large cutoff cost $O(h)$ by endpoint counts and order spacing.
For $\mu\le1$ the high weights above a sufficiently large multiple of $\log(3d)+\mu$ cost at most $d/8$ by the discriminant estimate.
The first term over the intervening dyadic ranges costs at most $d/8$ on increasing the low cutoff, and the second costs $O(h\mu\log\log(3h))$.
The tail entries are bounded by $2\log R_b/\log2$ by (2), hence by $d/4+O(h\mu)$ with a fixed sufficiently large $K$ in the norm inequality below.
Absorbing gives (1) in the range needed for (D).
The arbitrary-measure version in v2 takes the low cutoff also at least $\mu$, costing $O(h(1+\mu))$ and keeping the same bound on the number of ranges.

### The first term with other matching positions present

Under (4) the smallest weight gives a matching position within $R+1$ from an end.
Here $q\le6h$ and $q>100(R+2)$ ensure $h>4$ and $2(R+1)<h$.
Two matches within $q/20$ of the ends would give a nonzero same-end difference of magnitude below $q$ or the positive combination $3a_{+,k}-2a_{-,l}=6k+4l-5<q$.
Both contradict divisibility.
Every other match has weight at least $q/20-1\ge q/25$.

Write $\zeta=\zeta_\xi$ and $\Delta=\alpha/\zeta-1$.
At $X=\zeta$ the arguments at equal distances from a matching center within the progression have product one, and direct multiplication gives $T(A)T(1)T(B)=2T(AB)$.
At the left end the cyclic order is $2h,1,\ldots,2k$.
The inner $2k-1$ positions give $2^{k-1}T(1)$ and the outer pair has arguments $-\zeta^b,\zeta^{2k}$, giving $2^kT(-\zeta^{b+2k})$.
At the right end the inner interval is $[h+2-2k,h]$ and the outer arguments are $\zeta^{-2k},+\zeta^b$, giving $2^kT(\zeta^{b-2k})$.
The positive sign at $h+1$ uses $h>4$.
Both calculations include $k=1$.

The blocks of radius $R+2$ at the other matches are disjoint by spacing $q$ and avoid the end block since $q/20>2k+R+2$.
With $Y=X/\zeta-1$ each such block has constant matrix $2^{R+2}T(1)$.
Dividing its value at $\Delta$ by $\Delta$ preserves trace vanishing, since each division scales the product by a nonzero scalar.
The constant contribution then has valuation at least two and all terms of degree at least two give positive valuation.
Only the linear coefficient survives reduction, even for fractional $x_\alpha$.

A reduced matrix with equal rows has form $\mathbf{1}v$ for the column $\mathbf{1}=(1,1)^{\mathsf T}$.
The trace of a product is the product of the scalars $v\mathbf{1}$.
In each normalized block the unique matching row sum has zero constant and derivative one modulo two, since its exponent is odd.
All other row sums there have nonzero constants, as do the uncovered positions, including the tail since $q\nmid b$.
Thus these outside matrices contribute the same nonzero factor $c_*$ to both coefficients when the end block alone is expanded.

For $t=\xi^{2\sigma}$ and $z=\xi^b$ the constant after removing $2^k$ has reduced trace $c_*(1+zt^k)$ because the two outer signs coincide in characteristic two.
For the linear term the matching derivative leaves the tail factor $1+z$, the paired factors $(1+t^l)(1+t^{-l})$ for $1\le l<k$ and the extra $1+t^k$.
The resulting $c_*(1+z)L_k(t)$ is nonzero since $z\ne1$ and $t$ has order $q>2k$.
Vanishing of the first coefficient would force $q\mid b+2\sigma k$ and hence divisibility of $4h-1-b$ or $6h+1-b$.
In $2^kA+\Delta B+\Delta^2 C_*=0$ the first two valuations must therefore agree, since $2x_\alpha>x_\alpha$.
This gives $x_\alpha=k\le R$ and reduction of $-A/B$ gives exactly (5).

### The three rotation equations

In characteristic two the paired factors equal $T^{-l}(1+T^{2l})$.
Removing the Laurent monomial gives $G_i$ of degree $k+k(k-1)=k^2$ with coefficients $\chi_{j-M}$ at $j=0,2,4$ in vector notation.
For the reciprocal series the partition counts through five are $1,1,2,3,5,7$ by multiplication of the five geometric series.
Since $k\ge15$, the coefficients at $j=0,2,6,8,10$ are $\chi_{M+j}$.
The first test has three distinct indices for every odd prime.
The second has them at offsets $0,2,10$ for $p=3$ and $0,2,6$ for $p\ge5$.
Vandermonde independence makes each test span the entire three-dimensional space.

For $c=0$ the common nonzero multiplier in (7) puts $G$ in the span of $\chi_0,\chi_k$ at every solution.
For $c+k=0$ the common nonzero right side puts the reciprocal vector in the span of $\chi_0,\chi_c$.
A nonzero constant functional annihilating the indicated span gives a nonzero polynomial by the corresponding test, with at most three denominators to clear.
This covers coincident columns in either span.
In the remaining case substitution of $U=ut^{-M}$ gives (8) with a plus sign on the third column in characteristic two.
The first two columns are independent over $F(t)$.
If the determinant vanishes identically, generic consistency would put $G$ in the constant plane spanned by $\chi_0,\chi_{c+k}$, contradicting the first test.
Some nonzero augmented minor thus vanishes on all solutions.

For nonzero determinant, Cramer's rule leaves the exceptional determinant zeros and the numerator of $V_*-Uz$.
If this constraint were an identity, $U=0$ would force collinearity of $\chi_0,\chi_{c+k}$.
An identically zero factor $1+r^{ci}z$ would force the corresponding right side to vanish with constant $z$, impossible for indeterminate $t$.
For $v(z)>10-k$, including $z=0$, the vector $G_i^{-1}(1+r^{(c+k)i}t^kz)$ agrees with $G^{-1}$ through degree ten and lies in the span of $\chi_0,\chi_c$ over $F(t)$.
Applying a nonzero constant annihilator contradicts the reciprocal test.
Otherwise $w=1/z$ has order at least $k-10$ and $\ell=\min(v(w),k)\ge5$.
Dividing by $r^{ci}z$ gives
$$
 UG_i=(r^{-ci}w+r^{ki}t^k)/(1+r^{-ci}w)
     =r^{-ci}w+r^{ki}t^k+O(t^{2\ell}).
$$
Independence of $\chi_{-c},\chi_k$ prevents simultaneous leading cancellation even at equal orders.
Thus $v(U)=\ell$ and a nonzero constant functional annihilating those two columns takes $G$ to order at least $\ell>4$, contradicting the first test.
All minors and products used in clearing the constraint have boundedly many factors of degree at most $k^2$.
The resulting $O(k^2)$ bound is uniform in $p,r,c$.

### Discarded roots and arbitrary power losses

Along a sequence with $\mu\le1$ and $d/h\to\infty$ the degree ceiling forces $h\to\infty$.
For $H=\lceil\log^2(3h)\rceil$, (3) discards $O(d\log(3h)/H)=o(d)$ roots of larger valuation.
For $q\le h^{1/3}$ with $q\nmid b$ there are $O(h^{2/3})$ distinct residues.
Cauchy–Schwarz with (3) therefore bounds their total multiplicity by $O(h^{1/3}\sqrt{d\log(3h)})=o(d)$.

For C147 v6 (1) at $a=n,M=1$ the original-field norm is a positive integer in absolute value and counts every powered embedding with its full multiplicity.
The product of $(1-z^j)^{K-j}$ for $1\le j<K$ has degree $K(K^2-1)/6$ and circle bound $K^{K/2}$ by the Vandermonde determinant.
The polynomial and its reversal give this bound times $\max(1,|z|)^{K(K^2-1)/6}$ everywhere.
The first cyclotomic factor has weight at least $K^2/8$, and the discarded norm logarithms are nonnegative.
This gives $\log R_n/d\le4\log K/K+8Kh\mu/d$ uniformly for $1\le n\le6h$.
Take the upper limit for fixed $K\ge2$ and then let $K$ grow.
The three exceptional exponents and the first fourteen from either end are positive and at most $6h$ for large $h$.
Each excluded root contributes at least $1/2$ at one of these norms by (2) and divisibility, giving only $o(d)$ roots since $\nu(R_n)\log2\le\log R_n$.

Eventually $h^{1/3}>100(H+2)$, so (5) applies at $15\le k\le H$.
In a remaining repeated class all assigned weights after the first cost at least $q/25$ each.
The full class thus costs at least $m_\xi q/50$ in the actual sum, including previously discarded members.
By (3) these classes contain $O(d\log(3h)/h^{1/3})=o(d)$ roots.
The remaining $d-o(d)$ roots have distinct simple residues.

For any power loss let $L=\mathbb Q(\beta^n)$ and let $e>1$ be the relative degree.
The $e$ conjugates over $L$ are $\beta$ times roots of unity and their product is real because $L\subset\mathbb R$.
Their product equals $\pm\beta^e$, so $X^e-\beta^e$ lies in $L[X]$ and equals the minimal polynomial by its degree.
For any prime $p\mid e$, transitivity transports the full set of $p$ rotations to every conjugate since the group of $p$-th roots of unity is invariant.
This works for varying composite $n$.
Opposite roots would have equal reductions, excluding $p=2$.
For odd $p$ the multiplier retains order $p$ and each orbit has length $p$.
At most one residue per orbit has order prime to $p$, since every nontrivial ratio has order $p$.
At least $(1-1/p)d-o(d)$ retained roots thus require $p\mid a_{\sigma,k}$.
For $p>2(H+1)$ there is at most one such exponent per end, supplying at most $12h$ simple residues in total, a contradiction.

For smaller $p$ the first three rotations are simultaneously retained for $d-o(d)$ starting roots by the union bound.
Their orders share the order of the common $p$-th power, at least $q/p>10(H+1)$ eventually.
The same-end difference and (6) force a common end and $k$.
Multiplication by $\omega^i$ carries the odd lift to the new lift, so the normalized displacement is unchanged.
The substitutions $r=\bar\omega^{2\sigma}$ and $r^c=\bar\omega^b$ give (7) with the same nonzero $u$.
For each end these parameters are fixed and $\xi\mapsto\xi^{2\sigma}$ is injective.
Summing $O(k^2)$ gives $O(H^3)=o(d)$, a contradiction also for $p=3$.
Any unbounded set of ratios for the degree-loss inputs would yield such a sequence, proving the uniform assertion (A).
The lower bound in (1) then gives the positive gap on that subfamily, with $\mu>1$ immediate.

### The radical and the repeated residue blocks

Assume every positive power preserves degree.
Symmetry makes $A_n$ integral, and each powered list is a full simple orbit.
An intersection of the fourth and eighth powers would identify the orbits although the two maximum moduli are $M^4$ and $M^8$ for $M=\max|\alpha|>1$.
Thus $A_8/A_4$ has a simple zero and the normalized square root is nonrational.
For $A_n(X)=B(X^2)+XC(X^2)$, multiplication at $X,-X$ gives $A_{2n}=B^2-XC^2$.
This operation fixes the input modulo two and raises congruence modulo $2^s$ to congruence modulo $2^{s+1}$ for $s\ge1$ by factoring differences of squares.
Thus the successive differences are divisible by $2,4,8$.
The denominator has constant term one, and writing the ratio as $1+4Z$ gives the unique zero-constant solution of $Y+Y^2=Z$ by integral coefficient recursion.
Hence $f=1+2Y$ has integer coefficients.

Both groupings by the powered residue $\eta$ have degree $m_\eta$ and reduction $(1-\eta X)^{m_\eta}$ because the two power maps permute residues with multiplicities.
If some block difference had valuation below three, choose a coefficient $\pi$ of least valuation among all differences.
Its valuation is positive.
In the product difference divided by $\pi$, global congruence kills the left side in the residue field and terms with two or more differences vanish.
Modulo $(1-\eta X)^{m_\eta}$ the remaining cofactor for $\eta$ is invertible, forcing divisibility of the normalized difference by this entire power.
Degree at most $m_\eta$ and constant term zero force zero reduction, contradicting the choice of $\pi$.
This argument needs coprimality only between distinct classes and works in a ramified extension.

The inverse substitution is $X=y/(1+\theta y)$.
Multiplying by the common $(1+\theta y)^{m_\eta}$ preserves congruence modulo eight, with new factors $1-(\alpha^n-\theta)y$.
Since $\theta=\zeta_{\bar\alpha}^n$, each difference has valuation at least $\delta_\eta$.
Products and inverse geometric series give the lower bound $j\delta_\eta$ at degree $j$.
The congruence gives the additional bound three for the positive-degree coefficients of the ratio minus one.
In the square root, the coefficient $\binom{1/2}{l}$ has valuation $-l-\nu(l!)\ge-2l$.
For a decomposition $j=\sum j_i$ into positive degrees, $\max(3,j_i\delta_\eta)-2\ge j_i\delta_\eta/3$ pays for this loss and gives the claimed bound including all cross terms.

Truncation after $\lceil3s/\delta_\eta\rceil-1$ keeps a nonnegative degree, possibly zero, and every omitted term has valuation at least $s$.
Substitution of $X/(1-\theta X)$ has integral coefficients and zero constant, so the error stays in $2^s\mathcal O[[X]]$.
Clearing that power of $1-\theta X$ bounds both degrees by the truncation index.
The normalized exact roots multiply to $f$ by uniqueness and all factors are integral.
The sum of the degree bounds is at most $3s\sum_\eta\delta_\eta^{-1}\le6sS$ since the reciprocal minimum is a maximum bounded by the sum over two permutations.
This verifies (9) with one contribution per distinct residue and no squarefree reduction hypothesis.

### Shifted determinants over the two fields

For a numerator and denominator of degrees at most $m$ with denominator constant one, the coefficient equation above degree $m$ expresses shifted column $j\ge m$ in the preceding $m$ columns since $i+j+1>m$.
A constant gives the zero shifted matrix.
This accounts for polynomial parts and bounds the rank of the approximating matrix by $6sS$ over the extension field.
The formal Hankel convention is that of BR10 for one letter applied to $(f-1)/X$.
Least-valuation pivots divide every entry in the remaining block over $\mathbb Z_2$, giving integral invertible operations and diagonal valuations $e_i$, infinite at zeros.
Hun74 supplies the PID terminology.
Applying the same operations to the approximant preserves congruence modulo $2^s\mathcal O$.
On the indices with $e_i<s$, dividing by the exact diagonal entries leaves the identity plus entries of valuation at least $s-e_i>0$ in row $i$.
This gives an invertible minor of size $\#\{i\mid e_i<s\}$ and hence $\#\{i\mid e_i<s\}\le6sS$ without descending the approximants.

For each $s$ at least $(N-6sS)_+$ valuations are at least $s$.
Summing these lower bounds over positive $s$ bounds $\nu(\Delta_N)$ from below, also for singular matrices.
With $a=\lfloor N/(6S)\rfloor$ the sum is $Na-3Sa(a+1)=N^2/(12S)+O(N)$ for fixed input.
For nonvanishing, start at $\Delta_0=1$ and solve the monic orthogonality equations of degree $n$ using a nonsingular leading block.
If $\mathcal L(X^jR)$ always vanished, the monic recurrence would make $(f-1)/X$ rational.
At its first nonzero index $j\ge n$, the mixed block vanishes since $(n-1)+(j-n)<j$.
In the remaining block $\mathcal L(X^{u+v}R^2)$ vanishes for $u+v<j-n$ and equals $\mathcal L(X^jR)$ at equality by monicity.
The triangular basis change preserves the determinant and the nonzero antidiagonal gives $\Delta_{j+1}\ne0$.
This proves arbitrarily large nonzero indices and agrees with BNZ22 at index $N-1$.

### Capacity and the constant in (C)

I checked the common disk comparison of C855 v2 at radius one with both powered lists, without assuming reciprocity of $Q$.
After rotation the map $z+1/z$ identifies the exterior of one slit and disk with the complement of an interval of length $2+e^v+e^{-v}$.
Its leading coefficient is one, so the quarter-length formula gives $\cosh^2(v/2)$.
Inversion makes the common exterior a disk with finitely many inward radial slits, contractible toward zero.
Boundary regularity also follows by comparison at each boundary point with a disk or a segment contained in the compact set through that point.
The differences $g_0-g_i$ extend across infinity and are nonnegative by the minimum principle.
At each boundary point some $g_i$ vanishes with $g$, so $\sum_i(g_0-g_i)-(g_0-g)$ has nonnegative boundary values and a removable singularity at infinity.
Evaluation there gives $\log\operatorname{cap}K\le\sum_i 2\log\cosh(v_i/2)$, allowing repeated directions.
Since $2\log\cosh(v/2)\le v^2/4$, the two powers cost at most
$$
  (4^2+8^2)\sum_\alpha(\log^+|\alpha|)^2/4
  \le 20\mu\log6/h.
$$

After inversion the radicand equals one at infinity and all its zeros and poles lie in $K$.
Simple connectivity gives a single normalized branch on the exterior.
On a positive enclosing contour the integral against $z^j\,dz/(2\pi i)$ extracts $f_{j+1}$ by deformation to a large circle.
Expanding two Vandermonde determinants and relabeling variables leaves $N!$ identical determinant contributions, giving the factor $1/N!$ and the ordinary square in the integral.
Taking absolute values contributes $A_\Gamma^N/N!$ times the squared Vandermonde maximum.
Its transfinite diameter exponent is $N(N-1)$, and the prefactor has logarithm $o(N^2)$ on each fixed contour.
For the normalized exterior map $\phi$ the curve $\phi(a\mathbb T)$ bounds the exterior parametrized by $\phi(aw)$, giving capacity $a\operatorname{cap}K$.
Taking the determinant limit first and then $a\downarrow1$ needs no estimate uniform in the changing polynomial.
On the unbounded nonzero subsequence integrality and (10) give
$$
  \frac{\log2}{12S}\le\limsup_N N^{-2}\log|\Delta_N|
   \le\log\operatorname{cap}K\le\frac{20\mu\log6}{h}.
$$
This is (C) with denominator constant $240$, for every permitted measure under the power hypothesis.

### The reciprocal sum and the remaining limits

For $\mu\le1$, $D\ll1+\log\log(3h)$ and classes with minimum above $D$ cost at most $d/D\le h$.
Write $b=2^e b_0$ with $b_0$ odd.
If $q\mid b$ and $x_\alpha<2^{-e-1}$, the odd power preserves that valuation in the difference from one and each subsequent squaring doubles it since the incoming value is below one.
The result contradicts (2), including when $e=0$.
There are at most $b_0$ distinct residues of these orders, so their entire cost is at most $2^{e+1}b_0=2b$.

All remaining summands are at most two.
Small orders contribute $O(h^{2/3})$ and the exceptional exponent list costs $O(h)$ by counting distinct roots of each binomial.
For large $h$, apply (5) with $R=D$ to a minimizing root of each remaining class.
This gives $\rho_\xi=k$ with $15\le k\le\min(h,D)$.
The earlier weight argument bounds the repeated classes by $O(d\log(3h)/h^{1/3})=o(h)$ using (1) here.
Each simple class occurs in the specified count with its actual order, which can be a proper divisor of the delay.
Only the upper bound $S\le E+O(h)$ is needed, so any additional classes counted by $E$ are harmless.
Each position supplies at most $6h$ residues, giving $E\ll h(1+\log D)\ll h(1+\log^+(d/h))$.
For bounded $h$, $S\le2b+2d$ and $d\le8h^2$ cover all cases including empty sums.

Thus (D) holds for $\mu\le1$ irrespective of degree losses.
Combining it with (C) under degree preservation and using (A) with (1) otherwise gives the first bound of (B).
Equation (1) bounds its denominator by a constant times $\log(2+\log\log(3h))$ in this range.
Both denominators are bounded away from zero for $h\ge4$, covering $\mu>1$ directly.
Under $E\le Ch$, (D) gives $S\ll_C h$ when $\mu\le1$, so (C) in the degree-preserving case and the gap in the degree-loss case give $\mu\gg_C1$.
If $\mu\to0$, eventually every positive power preserves degree, the first inequality of (B) forces $\log(d/h)\ge c_0/\mu$ on decreasing the absolute constant, and $S\gg h/\mu$ absorbs the additive $O(h)$ in (D).
These are the two necessary conclusions in (E).

The middle primitive orders in v2 (F) concern the specified central interval.
A primitive residue there is simple and contributes its squaring orbit of size at least $\log(a_i+1)/\log2$.
Transitivity would transport any collision of dyadic powers to the unique conjugate above that residue, where injectivity of Frobenius rules it out.
The discriminant bound (7) there with $2^K\le\log h$ and $K\asymp\log\log h$ would force $d\gg h\log\log h$, incompatible with (1) on a shrinking sequence.
This exclusion leaves the endpoint counts in v3 possible.
Also $L_k(t^{-1})=t^{-k}L_k(t)$, so simultaneous inversion multiplies numerator and denominator of (5) by the same $z^{-1}t^{-k}$.
The harmonic upper bound still grows with the cutoff.
A uniform $E\ll h$ under the indicated hypotheses would suffice for this family and remains unproved here.
The argument supplies neither a universal positive lower bound nor a sequence of positive total measures tending to zero.

### Scope of the evidence

I checked the selected decisions and relevant finding scopes for C1030 v1 and v2, C147 v6, C855 v2 and C858 v4.
For the text before the assessment history with one final LF, the C1030 v2 digest agrees with the input in R3342 and R3343.
The corresponding C1030 v1 digest begins `EE1650D7` and the earlier digests in R3336 and R3339 begin `3B2D84A1`.
I checked the current specialization, word formula and three-matrix identity directly.
The C858 v4 prefix under the same convention has SHA-256 `6C6DFF950B699F4F0D7120489FF47B4F51A6298A80AF3944DDCC8C5BAA65FD81`, while R1497 records `E54C14F32758C826D3D8BADD641F0AB7497090F8049CBF8659ADD6268AAA00D1`.
These comparisons identify different byte strings and do not determine what changed.
I transferred no verdict across either difference.
The current construction and shifted rank method are checked above, including the repeated classes and splitting-field argument required here.
R1255 covers the original-embedding convention and R1086 covers the unit bound at their recorded scopes.

I read the cited passages in the local Dim19 and BNZ22 PDFs and checked the arXiv versions.
Dim19 v1, pages 3–4, gives the modulo-four congruence and the constant-one square-root mechanism.
The extra digit and ratio argument are local.
I accept the classical capacity, transfinite diameter and conformal normalization used in Dim19 v1, pages 12–15, at the scope of C855 v2.
The contour calculation above supplies the needed bound directly.
BNZ22 v3, pages 4–6, gives the arbitrary-field criterion for the nonzero shifted series.
I checked the remaining cited source interfaces through their local records.
The For19 edition note identifies (1.7) for attribution only and I did not independently inspect its online original.
The local Tag 09ED check includes the short proof and leaves its ancestors outside that inspection.
I did not re-audit the original proofs of the accepted external theorems or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G1030_v3.md#origin) | I checked the constant tail specialization and the limited role of the earlier middle-order exclusion. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1030_v3.md#statement) | I checked every hypothesis and conclusion in (A)–(E), the definitions of the counts and the total measure convention. |
| [Finding](#finding) | [Signed product](../../claims/Yin_C_G1030_v3.md#inputs) | I checked both signs, the real root, (1)–(2), odd lifts and the assigned weights. |
| [Finding](#finding) | [Valuation sum](../../claims/Yin_C_G1030_v3.md#budget) | I checked the resultant and discriminant, the Frobenius lift and both separate counts in (3). |
| [Finding](#finding) | [End blocks](../../claims/Yin_C_G1030_v3.md#ends) | I reconstructed (4)–(6) at both ends, including the other matching positions and the common nonzero factor. |
| [Finding](#finding) | [Rotation equations](../../claims/Yin_C_G1030_v3.md#rotations) | I checked (7)–(8), exceptional spans, both determinant cases, both series tests and uniformity. |
| [Finding](#finding) | [Power degrees](../../claims/Yin_C_G1030_v3.md#powers) | I checked the discarded multiplicities, all relative degrees, rotation orbits and the contradiction for varying powers. |
| [Finding](#finding) | [Integral radical](../../claims/Yin_C_G1030_v3.md#radical) | I checked the power lists, nonrationality, congruences, integrality and the historical hash qualification. |
| [Finding](#finding) | [Residue blocks](../../claims/Yin_C_G1030_v3.md#blocks) | I checked block congruence with multiplicities, substitution, coefficient losses and the total degree bound (9). |
| [Finding](#finding) | [Shifted determinants](../../claims/Yin_C_G1030_v3.md#hankel) | I checked the extension-field rank comparison, Smith counts, (10) and unbounded nonvanishing. |
| [Finding](#finding) | [Capacity estimate](../../claims/Yin_C_G1030_v3.md#complex) | I checked (11), the branch, contour identity, both limits and the constant in (C). |
| [Finding](#finding) | [Distinct residues](../../claims/Yin_C_G1030_v3.md#harmonic) | I checked all contributions to (D), including even tails, repeated classes, proper divisors and small parameters. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G1030_v3.md#limits) | I checked (B), (E), the conditional uniform bound, inversion and the remaining scope. |
| [Finding](#finding) | [C1030 v1 product](../../claims/Yin_C_G1030_v1.md#statement) | I compared the product at full initial length with every remaining exponent equal to the same delay. |
| [Finding](#finding) | [C1030 v1 words](../../claims/Yin_C_G1030_v1.md#words) | I checked the cyclic entry formula (9) with the closing edge and complement signs. |
| [Finding](#finding) | [C1030 v1 evaluation](../../claims/Yin_C_G1030_v1.md#evaluation) | I multiplied the matrices in (11) and checked the outward collapse. |
| [Finding](#finding) | [C1030 v2 statement](../../claims/Yin_C_G1030_v2.md#statement) | I checked the single-interval and single-delay hypotheses of (C) and the precise range of (F). |
| [Finding](#finding) | [C1030 v2 annulus](../../claims/Yin_C_G1030_v2.md#roots) | I checked the slope disk and the original-degree square sum giving (2) there. |
| [Finding](#finding) | [C1030 v2 multiplicities](../../claims/Yin_C_G1030_v2.md#weights) | I checked reduction (3), the odd orders and the repeated weight list (4). |
| [Finding](#finding) | [C1030 v2 truncation](../../claims/Yin_C_G1030_v2.md#truncation) | I checked (5) at the smallest and largest required cutoffs and its restriction to a factor. |
| [Finding](#finding) | [C1030 v2 primitive residues](../../claims/Yin_C_G1030_v2.md#powers) | I checked the simple orbit and the discriminant estimate used in the contextual exclusion (F). |
| [Finding](#finding) | [C1030 v2 resultant](../../claims/Yin_C_G1030_v2.md#total) | I checked (8)–(9) for the actual product and the use of the squared resultant. |
| [Finding](#finding) | [C1030 v2 weight ranges](../../claims/Yin_C_G1030_v2.md#scale) | I checked the determinant count for one progression behind the degree bound. |
| [Finding](#finding) | [C1030 v2 summation](../../claims/Yin_C_G1030_v2.md#sum) | I checked the low and high cutoffs and the number of intermediate dyadic ranges. |
| [Finding](#finding) | [C1030 v2 remaining delays](../../claims/Yin_C_G1030_v2.md#alphabet) | I checked the signed edge expansion (13), norm absorption (14) and the constant tail instance of (C). |
| [Finding](#finding) | [C147 v6 harmonic estimate](../../claims/Yin_C_G0147_v6.md#harmonic) | I checked (1) at the first cyclotomic index for arbitrary positive powers using every original embedding. |
| [Finding](#finding) | [C855 v2 part A](../../claims/Yin_C_G0855_v2.md#statement) | I checked the universal raw square norm bound for the original nontorsion unit. |
| [Finding](#finding) | [C855 v2 unit normalization](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked (SC17)–(SC20) for complex pairs, relative norms and the two terminal cases. |
| [Finding](#finding) | [C855 v2 capacity argument](../../claims/Yin_C_G0855_v2.md#argument) | I checked the common disk and contour reasoning (SC1)–(SC7) with the new endpoints and the reciprocal bound (SC15). |
| [Finding](#finding) | [C855 v2 sources](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | I checked the scope of the classical capacity identities and the limits of the original-source inspection. |
| [Finding](#finding) | [C858 v4 radical](../../claims/Yin_C_G0858_v4.md#construction) | I compared (2) for square root order two and levels two and three with the present ratio. |
| [Finding](#finding) | [C858 v4 shift argument](../../claims/Yin_C_G0858_v4.md#rank-proof) | I checked the shifted convention, pivot comparison and leading-block reasoning adapted in v3. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention of the v1 preprint. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient, monomial removal and all multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula (1.2) and the boundary-zero qualification of the TIFR edition. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked (33) and its Vandermonde proof for a monic polynomial of degree three times the factor degree. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | I checked the statement-level nonreciprocal endpoint input to C855 v2 at its recorded scope. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tag 09ED for the chosen decomposition group over a discrete valuation ring with finite residue extension. |
| [Finding](#finding) | [BR10 U002](../literature/BR10/Yin_U002.md#formal-hankel-rank) | I checked the one-letter formal Hankel matrix for the shifted coefficient sequence. |
| [Finding](#finding) | [Hun74 U005](../literature/Hun74/Yin_U005.md#torsion-and-invariants) | I checked the invariant factor convention over a commutative principal ideal domain. |
| [Finding](#finding) | [For19 edition](../literature/For19/readme.md#edition) | I checked the recorded attribution to page 2, (1.7), for the expansion of the two determinants. |
| [Finding](#finding) | [Dim19 v1 arithmetic](../../literature/pdf/Dim19.pdf#page=3) | I checked pages 3–4 for Lemma 2.1 and Proposition 2.2 before reversal and the additional squaring. |
| [Finding](#finding) | [Dim19 v1 geometry](../../literature/pdf/Dim19.pdf#page=12) | I checked sections 3–4 on pages 12–15 for capacity, transfinite diameter and the shifted determinant convention. |
| [Finding](#finding) | [BNZ22 v3](../../literature/pdf/BNZ22.pdf#page=6) | I checked section 2.2 on pages 4–6 for Corollary 2.3 and the index shift by one. |
| [Finding](#finding) | [R1255](Yin_R_G1255_v1.md#finding) | I checked the original-field norm multiplicities and the determinant weights in the adopted C147 v6 finding. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the coverage of the unit floor and the analytic and source limits of the C855 v2 finding. |
| [Finding](#finding) | [R1497](Yin_R_G1497_v1.md#finding) | I checked its recorded candidate digest and the scope of the construction and rank references only. |
| [Finding](#finding) | [R3336](Yin_R_G3336_v1.md#finding) | I compared the historical C1030 v1 identity and scope for the cyclic words and evaluation. |
| [Finding](#finding) | [R3339](Yin_R_G3339_v1.md#finding) | I checked the recorded C1030 v1 digest and the coverage of the collapse identity. |
| [Finding](#finding) | [R3342](Yin_R_G3342_v1.md#finding) | I checked the C1030 v2 input and coverage of the valuation, multiplicity and degree arguments. |
| [Finding](#finding) | [R3343](Yin_R_G3343_v1.md#finding) | I checked the C1030 v2 input and coverage of the original-degree and bounded-tail estimates. |
