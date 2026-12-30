---
author: Yin
---

# Active orders, sampling on arbitrary grids and the Salem trace lifts

## Finding

At 2026-12-30T10:03 UTC I found no mathematical gap in the [statement of C992 v8](../../claims/Yin_C_G0992_v8.md#statement), bounds (A)–(G), the supporting arguments or the stated limits of their applications.
I reviewed the entire 41,614-byte working file of 30 December 2026 with SHA-256 `83937A0DF9F1818E9FDBF4A85319025FE34CC9008C402115C13CECC3657177DD`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed candidate, the mathematical objective, the delegation limits and the requested checks.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld.
I then compared the relevant decisions, earlier findings and retained source evidence at their actual uses.
I received no development dialogue or author defense.
This finding covers an intermediate Claim and makes no Task decision.

### Normalization and the values at active points

I used probability arclength and total natural logarithmic measure including the leading scalar.
An origin factor contributes zero to the circle mean and can be removed before centered Jensen.
Zeros and poles on the circle have integrable logarithms, so the identities of means apply also to the rational functions here.
Inversion permutes the roots and gives $P(X)=\prod_\alpha(1-\alpha X)$.
Since $r_T=d=2g$, the identity $-Y=gH+\sum_{j=1}^T r_jX^j$ gives the correct coefficient even at multiples of $T$.
The formal series for $L/A$ has integer coefficients by the trace congruences, including when $T\le d$ or $D$ is even.
Multiplication by $A$ gives integral $L$, and both end coefficients of the numerator defining $L$ vanish in grade $d+T$.

The character $n\mapsto\xi^{-n}$ gives $b_\xi=-Y(\xi)/(DT)$ with $\sum_\xi b_\xi=d/D$.
Evenness makes the weights real, and rationality makes the nonzero set a union of whole primitive orbits.
At an active point $L(\xi)=Tb_\xi P(\xi)$.
At each root $\alpha$ of $P$, simplicity and absence of torsion give $DL(\alpha)=H(\alpha)\alpha P'(\alpha)\ne0$.
These evaluations isolate precisely the inactive linear factors of $H$ as the common divisor.
The normalized products $G,Q$ have integral coefficients and unit endpoints, so division preserves integrality and removes zero logarithmic measure also in the joint height.
The reduced entries $A_0,C_+,C_-$ have degree $n=N+d$, constant one and unit leading coefficients.
Conjugation preserves the mean, and $\mu\le h$ and $0\le b\le h+\log 2$ follow.

The inverse column for $I-XU_0$ is $H^{-1}\sum_{j=0}^{T-1}X^je_j$ at $e_0$.
Expansion in the added row gives $c_\delta\det(I-XV_\delta)=c_\delta H+i\sum_{j=1}^Tr_jX^j/D=S_\delta$ with the positive sign.
Each factor $1-\lambda X$ costs $\log^+|\lambda|$ with algebraic multiplicity, leaving the scalar $\log|c_\delta|$ in the mean.
For $W_P=(\partial P-gP)/P$, reciprocity makes $W_P$ and $Y/H$ purely imaginary on the regular circle.
The reflected kernel of v1 has positive real part in the disk, center value one and boundary imaginary part $-\operatorname{Im}W_P/g$.
Consequently the factor $\sqrt{1+|W_P|^2/(D\delta)^2}$ from Cauchy–Schwarz has logarithmic mean at most $\log(1+g/(D\delta))$ by centered Jensen applied to the kernel majorant in v1.
Taking $\delta=\sqrt{g/D}$ yields (1).

### The two scales in (A)

Set $\Lambda=\lceil J/M\rceil$ and $K=\Lambda M$.
Then $n,dE\le K$, $n/M\le\Lambda$ and $Ks\ge1$ throughout $1/M\le s\le1$.
I used $K$ for the degree and Fourier cutoff and $M$ for the grid, cell probabilities and radii throughout.
For $R=C_+/A_0$, the derivatives of the logarithms of $C_+/C_-$ and $C_-/A_0$ are $2f/(2-R)$ and $-Rf/(2-R)$.
Their moduli divided by $|f|$ dominate $\max(1,|R|)/|2-R|$ on taking the maximum.
The three derivatives divided by $n$ admit the two radial groups for each sign and the constant group of v2.
Each group is controlled by a function $V$ of nonnegative real part with $0\le V(0)\le2$.
Taking the real part of the mean of $\log^2(1+V)$ on an interior circle gives the second moment of $\log|1+V|$ as $\log^2(1+V(0))$ plus the mean square of $\arg(1+V)$.
This is at most $\log^2 3+\pi^2/4$, also in the boundary limit by exhaustion away from the finite pole set.
This proves the required positive logarithm bounds.
Using $m(f)=\log M+\int v\,d\nu$ in the height comparison and $|Z/M|\le2\Lambda|f/n|$ gives exactly the losses in (2).

The principal part of $f$ at an active grid point $\xi$ is $-\xi/(X-\xi)$, giving $Z(\xi)=M$ and $v(\xi)=0$.
Removing all grid factors of $\Omega$ with multiplicities preserves integrality by monic cyclotomic division.
The product of $\Omega_0$ over the grid is a nonzero integer by the multiplication determinant modulo $X^M-1$.
The grid multiplier cancels every grid pole of $f$, and $\Omega_0$ clears all remaining finite poles.
Boundedness at infinity gives the degree increment at most $M$.
Thus subtracting the two radial errors gives the upper bound in (3) with $+Ms/2$, including the nonnegative contribution $s/2$ of any numerator zero at the origin.
At $s=1/M$ the extra smoothed mean from each root is at most $(\log2)/M$ by the product over the full grid.
The unsmoothed sum is nonnegative, giving the cost $\mu+2b+3n(\log2+1/2)/M\ll b+\Lambda$.

For the reflected roots of $P$, the diagonal costs at most $d\log(2R_0)$.
The distinct ordered pairs give the negative log discriminant, the normalization $2(d-1)\mu$ and at most $d(d-1)/(2R_0)$ from radial contraction.
Indeed $|1-rz|\ge\sqrt r\,|1-z|$ for $|z|\le1$ with $r=e^{-1/R_0}$, and the reflected distances dominate the original distances divided by the two exterior modulus factors.
At $R_0\ge K$ this is bounded in total by $O(K+d\log(R_0/K))$ since $\mu\le2$, $dE\le K$ and $d\log(2K/d)\ll K$.
The Parseval weight left after extracting $1/j$ is at most $s$ through $K$ and $2^{-l}/K$ on the next dyadic blocks starting at $2^lK$.
Taking the damping cutoff at each upper endpoint costs only a constant there.
The tail sums to $O(1)$ and the first block costs $O(Ks)$.

For $Q$, C345 v934 (3) applies to any finite nonempty set of orders, including order one and every arc radius $0<a\le1/2$ in turns.
Here the set is nonempty by density, and each primitive fraction is counted once.
The variance at exponent $1/8$ gives the two norm powers $1/2$ and $9/16$.
The centered radial sum in v5 integrates the centered counts against a weight bounded by $C\min(a^{-1},s^2a^{-3})$.
Substitution $a=sy$ gives $O((Ns)^\beta)$ for either power $\beta$, since $0<\beta<2$.
Using $N\le K$ and $Ks\ge1$ proves both bounds in (4) without fixing $J/M$.

### Cell counts and block averages

The endpoint moduli give total depth $2\mu+4b$ for the $3n$ roots of $\Omega$.
For the threshold $\Lambda\lambda$, only $4\pi/c_1\le\lambda\le3M$ needs the arc argument, so $s=c_1\lambda/M$ stays in $[1/M,1]$ for sufficiently small absolute $c_1$.
Cells with at least half the threshold at depth greater than $s$ cost $O((1+h)/(\Lambda\lambda^2))$ in probability.
On an arc of radius $s/2$ about a cell center the shallow roots of that cell are within angular distance $3s/4$.
Their radial denominators are $O(s^2)$ and the increments are at least $s^2/2$.
Summing the lower bounds counts each occurrence on its own arc once even when arcs overlap.

For $B$ such shallow cells, the lower bound is $c_2 B\Lambda\lambda s$ with absolute $c_2>0$.
The mean term is at most $3c_1 B\Lambda\lambda s/(4\pi)$.
Each ratio logarithm has integral of its positive part at most $h+\log2-\mu$ and signed mean $b-\mu$, so the convolution difference costs $O(1+h)$ in $L^1$.
After choosing $c_1$ to absorb the mean term, the centered term $O((Ks)^{9/16}\sqrt{Bs})$ costs a further quarter of the lower bound and $O((\Lambda\lambda)^{1/8})$.
Dividing by $M\Lambda\lambda s$ leaves $\Lambda^{-7/8}\lambda^{-15/8}$ up to an absolute constant for the latter term.
Both tail powers exceed $7/4$, proving (5) with the indicated normalization.

Giving each cell mass $1/M$ yields $\|c/\Lambda\|_1=(3n/M+2\mu+4b)/\Lambda$.
The inequality $w_l/\Lambda\le(a_l/\Lambda)^{5/6}(c_l/\Lambda)^{1/6}$ gives the exponent $9/14=(5/6)(4/7)+1/6<2/3$ and hence $\|w\|_{3/2}\ll\Lambda(1+h/\Lambda)^{9/14}$.
For a root of depth $u\le1$ and cell distance $r\ge2$, integration of the radial derivative up to $t/M$ gives both $O(t/r)$ and $O(t(Mu+t)/r^2)$.
Interpolation with weights $5/6,1/6$ and $Mu+t\le t(1+Mu)$ gives the v3 bound.
At $r<2$ the logarithmic bound $O(\log(2t))$ suffices, and for $u>1$ the cost $O(t/M)$ fits the same majorant.
The translates have summable weights $(1+r)^{-7/6}$ with at most two at each distance.
Pairing the sum with $(t^*)^{7/6}$ in $L^3$ uses precisely $\|t^*\|_{7/2}^{7/6}$ and gives (6) with no extra grid factor.

Membership depends on $M/\gcd(j,M)$ for every grid, so v3 applies with the actual density at least $\rho$ even when $M$ does not divide $T$.
Its lower tail covers intervals containing fewer than a quarter of the expected count.
Each rejected half supplies a comparable number of distinct such starts, with boundedly many lengths per dyadic class.
Thus the block lengths assigned to indices have class probabilities $O_\rho(R_0^{-4})$ and bounded $7/2$ moment.
A block of length $t$ has at least $\rho t/16$ active points, and the kernel there is bounded below by a constant times $M/t$.
Averaging therefore costs $O_\rho(1/M)$ per summand, with enlargement allowed by nonnegativity.
Moving a center by at most $2\pi/M$ and changing scale by at most two gives the integral comparison in each class.
Contraction and Cauchy–Schwarz cost $O_\rho(R_0^{-2}\|v_+\|_2)$, summable over the dyadic classes.
Since $1+\log\Lambda\ll\Lambda$, division by $\Lambda$ leaves an error $O_\rho((1+h/\Lambda)^{9/14})$ that can be absorbed above a fixed threshold.
This proves (A) for all the stated representatives and all $M\ge2$.

### Shrinking measures and active orders

The bounded coefficient boxes force $d\to\infty$ when $\mu\to0^+$.
I used the first inequality of v5 (1) only on the tail $\mu\le1$, where $L_0/A_0$ has precisely $P$ as its simple nontorsion pole polynomial and the denominator has measure $\mu$.
This gives $x\ll1+h$ without a grid hypothesis.
The product of $DL_0(\alpha)=Q(\alpha)\alpha P'(\alpha)$ over $P$ gives $D^{2d}\le|\operatorname{disc}P|\cdot|\operatorname{disc}(PQ)|/|\operatorname{disc}Q|$ after squaring.
The Vandermonde row bounds in v5 (11) then give $N\gg d\log(2d)$ for $D=5^d$, by separating $n\ge d^2$ from $n<d^2$.
Thus $E\le\log d$ gives $J\ll N$.
In (A) the terms $1+b=o(x)$ are absorbed uniformly over the qualifying grids for fixed $\rho$, giving (B).
Equation (1) implies the same smallness of $b$ from $\mathcal E_\delta=o(x)$.

If $\varphi(W)/W\ge c$, each active $m\ge2$ contributes at least $(4c/5)m$ points on its own grid.
Since $N\to\infty$, at least one such order exists eventually, so $1\ll_c N/x$ covers order one too.
For each prime-to-five part $u$ the sum through the highest active level $j_u$ is at most $\varphi(u)5^{j_u}\le u5^{j_u}\ll_c N/x$.
The actual counts sum to $N$, requiring $\gg_c x$ distinct parts and hence at least that many divisors of $W$.
This argument needs the stated totient hypothesis.

For C933 v35 (9), a strict improvement through degree $d$ excludes removable zero roots and a factor of smaller degree with positive measure at most the minimum.
Below $\log2$ both endpoints are units, and the reviewed strict reciprocity threshold applies eventually, giving even degree and constant one.
If $L'=\mathbb Q(\alpha^j)$ were a proper subfield of $K'=\mathbb Q(\alpha)$, all extensions of a given embedding of $L'$ give equal moduli on $\alpha$.
For $\gamma=\mathrm N_{K'/L'}\alpha$, the total measure of its minimal polynomial would be $\mu/[L':\mathbb Q(\gamma)]>0$ in lower degree, contradicting strict improvement even at equality.
This verifies the application to shrinking records with all integer competitors.

### The polynomial and the primary periods

The finite prime product contains the harmonic subsum over integers congruent to one modulo thirty up to the cutoff.
Taking logarithms forces divergence of the reciprocal prime sum above five.
An eventual bound on dyadic prime counts would give a convergent geometric majorant, so the required choices exist with $y\ge k^2$.
The parity of $d$ gives an integral reciprocal $D_0=X(1+X^2+\cdots+X^{d-2})$ in grade $d$.
The real function $z^{-g}D_0(z)=\sin(g\theta)/\sin\theta$ at the indicated half steps has alternating signs and magnitude at least one.
The coefficient five exceeds the bound four for $z^{-g}F(z)$, giving $g-1$ upper semicircle roots and their conjugates.
The real evaluations after division by $z^d$ are negative at five and positive at six by $d>2$ and $(1-6^{-2})^2>30/35$.
The exterior root and its reciprocal exhaust the degree, so all roots are simple.

Any irreducible factor missing the exterior root has all roots of modulus one by its nonzero integral constant term.
At these conjugates $|D_0|\le4/5$ forces zero integral norm.
A common zero of $D_0,F$ must equal one since $\gcd(d,U)=\gcd(d,\ell)=1$.
This is impossible because $D_0(1)=g$.
This proves irreducibility, the Salem assertion and $\log5<\mu<\log6$.
Every embedding fixing $\lambda^j$ sends $\lambda$ to a root of modulus $\lambda$, which determines it uniquely.
Separability and conjugation prove the degree assertion for every root and every positive power.

The factors grouped by residual order are pairwise coprime modulo five with both occurrences of one in the same factor.
In v4 the monic lift corrections are solved modulo each entire factor.
The product of the other lifts is invertible modulo the chosen lift by its unit multiplication determinant.
This gives integral shift projections, so a period of the sum descends to every component.
The monic factors with unit constants give integral bilateral traces and inversion preserves each order.

For $v_5(z-1)>1/4$ finite, the linear term in the fifth power has valuation $1+v_5(z-1)$ strictly below the higher terms.
Prime-to-five powers preserve the valuation by the geometric sum, and inversion preserves it too.
At a simple residue root of order $u>1$, its unique torsion lift of order $u$ has both $\omega^2-1$ and $\omega^d-1$ units.
Consequently $v_5(P(\omega))=1$, the unique matching root satisfies $v_5(\alpha-\omega)=1$ and $P'(\alpha)$ is a unit.
For $u\mid m$ this gives $v_5(\alpha^m-1)=1+v_5(m)$ by (7), and otherwise reduction gives valuation zero.
This proves (8) and the period $uq$.
For any period $m$ of this component, the integral coefficients of $P(X)/(X-\alpha)$ applied to $d$ successive differences give $P'(\alpha)(\alpha^m-1)$ of valuation at least $d$.
Hence $uq\mid m$.

The two roots above one are inverse and $P(1)=-5g$ gives the common depth $t_*=(1+e)/2$ with $e=v_5(g)$.
The difference for the pair is $(\beta^m-1)\beta^{-n-m}(\beta^{2n+m}-1)$ of valuation $1+e+v_5(m)+v_5(2n+m)$.
This includes the infinite value at $2n+m=0$, and varying $n$ gives minimum zero for the last term since two is a unit.
Thus the least period here is $5^{d-1-e}$, with $e<d-1$.
The components of orders $U,\ell$ already require the full least common multiple $T=Wq$.

### Forced orders and the signed samples

Inversion closure gives $Q(\mathsf E)r=0$, hence $Q(\mathsf E)t\equiv0\bmod D$.
Applying the same coefficient functional gives (9).
Reduction of $\Phi_{v5^j}$ has precisely order $v$ at its roots for $5\nmid v$, since the level $j\ge1$ reduction is $\bar\Phi_v^{\varphi(5^j)}$.
At a simple residual order $u$, the valuation from level zero is one and (8) gives one more from each successive quotient at $u$.
All $d$ available levels are required since $Q$ is squarefree.
At $\beta$, the derivative has valuation $t_*$ because $\beta+1$ is a unit.
The factor $\Phi_1$ contributes $t_*$ when present and each higher pure level contributes one.
This gives the displayed constraint in the candidate and forces all pure levels when $e=0$.

For the transfer from v6, $u_0=W5^s$ divides $T$ and $\bar P\mid X^{u_0}-1$ includes the repeated root.
Thus $\Delta$ maps the bilateral recurrence module into five times itself.
Testing $\Delta^2t$ at a simple residual root gives $2\le l_0\le2+2s$, so $R_*=5^{d-l_0}\gg5^d/d^2$.
Invertibility of the recurrence gives a unit entry of $5^{-l_0}\Delta^2t$ in each block of length $d$.
At such a starting index, the binomial factors of v6 are identity modulo five since $j-1-v_5(j)\ge1$ for $j\ge2$.
The mixed difference at positive shifts $a,b'$ therefore has exact valuation $l_0+v_5(a)+v_5(b')$.
The shifts $T/u_0,1$ give $R_*\mid T/u_0$.

For harmonic $m\ne0$, off the multiples of $R_*/\gcd(R_*,m)$ the translation by $5^{d-l_0-v_5(m)-v_5(a)-1}$ multiplies the correlation summand by a fixed nontrivial fifth root.
On the subgroup the ratios form a character, giving squared coefficient zero or $\gcd(R_*,m)/R_*$, including the trivial quotient.
For the three allowed lifts, the difference between the normalized lift and the normalized centered residue belongs to $\{-1,0,1\}$, including on the orbit of zero.
The cubic test has moments of orders zero through two equal to zero and third moment $-9/(16\pi^3)$.
The endpoint values vanish, so the cyclic second differences have mean absolute size $O(D^{-2})$ and the nonconstant Fourier coefficients are $O(|m|^{-2})$.
Pairing with the phase estimate gives an error $O(R_*^{-1/2}(1+\|\widehat z\|_1)^3)$, forcing $\|\widehat z\|_1\gg R_*^{1/6}$ for the progression in v6.

The phased and unphased restrictions both have Euclidean norm at most $3/2$.
Deleting $j$ classes costs at most $3\sqrt j$ in their combined bounds before subtracting $d/D$ and halving for negative mass.
For a sufficiently small fixed multiple of $R_*^{1/3}$ classes the remaining negative mass is still $\gg R_*^{1/6}$.
Deleting every class with a negative weight of magnitude at least a sufficiently small multiple of $R_*^{1/6}/N$ therefore requires $\gg R_*^{1/3}$ classes.
Distinct $\xi^{u_0}$ give distinct $\xi^W$, and the sample size is $|Y(\xi)|/D=T|b_\xi|$ on the full grid.
With v6's prime-to-five part equal to $W$ and support size equal to $N$, taking no deletions gives negative mass $\gg R_*^{1/6}\gg5^{d/6}/d$.
The deletion bound gives $\gg5^{d/3}/d^2$ distinct values of $\xi^W$ with negative witnesses satisfying $T|b_\xi|\gg(T/N)5^{d/6}/d$.
This also gives the lower bound for the number of negative weights.
The new depth estimate supplies the only measure-sensitive step in that transfer.

### Integral representatives and simultaneous activation

The coordinates modulo $q,W$ are independent.
On slice $c$, the periods just proved make $A_i^*$ depend only on $x\bmod U_i\ell$ and $B_i^*$ only on $x\bmod U$.
The opposite offsets cancel modulo $D$ in the sum of the two centered integers.
The sum has modulus at most $D-1$ and differs from $c_D(t_n)$ by a multiple of $D$ of modulus less than $2D$.
At zero the offset vanishes and the two counts add to $d<D/2$.
Negation preserves the choices and inverts the roots, proving symmetry.
Any shorter period would descend to the residues.
The zero extensions have periods $T/p_i$ and $T/\ell$, proving (E) by translation of the Fourier sum.
These are lifts of the actual integral traces, with $|r_n|<D$ and least period $T$.

Modulo five, removing the orders divisible by $p_i$ leaves the full $U_i$ group and the full $\ell$ group, counting one twice.
The geometric sums give (10).
At a unit increase of the offset the two endpoint crossings contribute respectively minus and plus one after division by $D$, giving (11) also at wraparound.
For a nonzero pair of slices the opposite summand is the conjugate, so the change is $(2/q)\Re(\gamma^c W^{-1}\sum_x f_z(x)\eta^x)$ as in (12).

For order $\ell u$ with $1<u<U$ and $u\mid U$, choose $p_i\nmid u$.
The $B_i^*$ indicator is independent of the $\ell$ coordinate, so its coefficient vanishes.
Summing the other indicators over $z\equiv U_i+\ell\bmod5$ selects the two zero coordinates, with both nonzero coordinates also selected when the sum vanishes modulo five.
The two restrictions of the character are nontrivial, even for proper $u\mid U_i$, and each sum over nonzero elements is $-1$.
Thus the combined coefficient is $-1/(U_i\ell)$ or $-2/(U_i\ell)$.
For $\eta=1$, summation over $z\equiv0\bmod5$ gives a difference of means at least $(1-2/U_i)/\ell>0$ for $k\ge2$.
Since $\gamma^c$ has odd order, its real part is nonzero even at level zero.
In either case some consecutive offsets change the target coefficient on each given pair.

Including all pure levels gives $m_0=d(2^k-1)\le d^2$ targets, even when some are already compulsory.
Since $d^4=o(q)$, the $(q-1)/2$ available pairs suffice for $m_0$ disjoint groups of $m_0$ pairs each.
For each target orient the changes positively and take successive prefixes in its group.
Fixing the other groups and all outside choices gives a strictly increasing coefficient, so at most one of $m_0+1$ prefixes fails.
The union bound $m_0/(m_0+1)<1$ proves simultaneous completion for every allowed outside choice.
Cyclotomic irreducibility extends each target to its orbit.
Together with the compulsory orders and the squarefree factorization of $W$, this gives exactly (F).

Summing $\varphi(5^j)$ gives $q$, hence $N=q(W-\varphi(W))$.
The sum $\sigma=\sum_{p\mid W}1/p$ over primes is comparable to $k/y$ and tends to zero.
The bounds $1-e^{-\sigma}\le1-\varphi(W)/W\le\sigma$ give the claimed size, and each orbit has size at most $T/y$.
For any $m\ge1$ put $m'=\gcd(m,T)$.
If $m'$ misses a prime of $W$, the count is at most $T/y$ and division by $N$ suffices.
Otherwise each grid $T/p$ intersects the grid of order $m'$ in $m'/p$ points, so division by $m\ge m'$ gives at most $\sigma$.
These two bounds prove the supremum in (G).

### Cost and limitations

For the unreserved pairs a nonzero change at $\xi=1$ gives a nonzero integral polynomial $F_c$ in $Z_r=L/P$ supported on at most $2W$ indices with coefficients of modulus one on its support.
The pairs have disjoint indices and $m(F_c)\ge0$ even when $F_c(0)=0$.
Thus $\int\log^-|F_c|\le\log(2W)$.
Since $W\le d^2$ and $\log q=(d-1)\log5$, the failure probability in arclength at threshold $q^{-1/4}$ is $O(\log d/d)$ per pair.
There are eventually at least $q/4$ free pairs, so outside a set of measure $o(1)$ at least $q/8$ pass by averaging the number of failures.

At each regular point there, the independent fair choices give second moment $V_*\ge q^{1/2}/32$.
The extra sign on the whole sum gives independent signs also on its mean term by a bijection of sign vectors.
Only equal pairs survive in the square of the off-diagonal real sum, giving fourth moment $V_*^2+4\sum_{i<j}(\Re(a_i\overline{a_j}))^2\le3V_*^2$.
Cauchy–Schwarz above half the second moment yields probability at least $1/12$ for modulus at least $q^{1/4}/8$.
Averaging indicators avoids any integrability assumption on moments near poles and yields one choice on a set of measure at least $1/24$.
Completing the reserved groups changes the value by at most $4Wm_0^2=O(d^6)=o(q^{1/4})$ uniformly there.
The surviving modulus $q^{1/4}/16$ and $|H|\le2$ give $h\ge\mu+\log(q^{1/4}/32)/24\gg d$.

Under (F) the grid $M=T/p_1$ is full and $J/M=O(k)=o(d)$ by (G) and $E\le\log d$.
This is compatible with (G) since its denominator includes $N$.
Equations (A) and (1) force $b,\mathcal E_\delta\gg d$ for the same completed lift.
The circle bound on $Y/D$ and $\log T=O(d)$ give the matching upper bounds by (1), and (A) gives $h=O(d)$ under (F).
The lower bounds are existential.

Every monic irreducible positive-measure input $P_0$ with the stated reduction has degree $d$ and is coprime to $F$.
The product of $((F-P_0)/5)(\alpha)$ over its roots is a nonzero integer, so $5^d\le|\operatorname{Res}(P_0,F)|\le4^d\exp(d\,m(P_0))$ even with the repeated root of $F$.
This gives $m(P_0)\ge\log(5/4)$, and (C) itself exceeds the constant competitor's measure $\log2$.
For the final proposed test, $gH-Y=\sum_{n=0}^{T-1}r_nX^n$ gives exactly the displayed polynomial identity.
The circle factor above with auxiliary parameter one has mean logarithm at most $\log(1+g/D)$.
Together with $|H|\le2$ and $\int\log^+|L/A|=h-\mu$ this gives the asserted upper bound $h+O(1)$.
A uniform lower bound of order $d$ there would force $b\gg_\rho d$ since $J/M=o(d)$.
Under $b=o(x)$, (B) would also give $x\ll_\rho N/M=o(d)$, a contradiction.
The uniform lower bound and small cost on shrinking records remain unresolved.

### Evidence and scope

With LF endings and one final newline before assessment history, the bodies of C992 v1 through v6, C345 v934 and C933 v35 match the respective digests in R2829, R2830, R2832, R2833, R2834, R2843, R1836 and R1890.
I checked the decisions and relevant bindings at these fixed versions.
I used the reviewed polar height estimate, interval tail, all-radius variance and strict record reduction at those interfaces.
For the variance I used the finite estimates only on the positive support and the valuation assertions only on the retained vertices as in R1836.
The decision on unrestricted period jets in C904 v269 cites R1459 and the current selector there points to v264.
I used v269 for the origin of the sign and norm method and checked the argument for (C) directly.

I found the source evidence adequate for the stated uses.
I accepted the recorded measure and transform conventions, the centered Jensen formula with its boundary treatment and cyclotomic irreducibility over the rationals.
The proof and centered formula recorded for Hay59 clarify the defective electronic theorem display.
Sut21 supplies attribution for divergence at fixed modulus, and the elementary product argument gives the prime choices here directly.
I did not re-audit the original publications or the full upstream proof chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C992 v8 origin](../../claims/Yin_C_G0992_v8.md#origin) | I distinguished the earlier model and grid test from the assertions under review. |
| [Finding](#finding) | [C992 v8 statement](../../claims/Yin_C_G0992_v8.md#statement) | I checked the normalization, hypotheses, quantifiers, (1), (A)–(G) and the scope of the cost bounds. |
| [Finding](#finding) | [C992 v8 samples](../../claims/Yin_C_G0992_v8.md#samples) | I checked division, the three derivatives, cancellation, sample values and both estimates in (3). |
| [Finding](#finding) | [C992 v8 loads](../../claims/Yin_C_G0992_v8.md#loads) | I checked both cutoffs, the variance, depth, arc overlaps, absorption and the moment in (4) and (5). |
| [Finding](#finding) | [C992 v8 averaging](../../claims/Yin_C_G0992_v8.md#averaging) | I checked (6), the block weights, uniformity in (A) and (B), and the count of distinct parts. |
| [Finding](#finding) | [C992 v8 salem](../../claims/Yin_C_G0992_v8.md#salem) | I checked prime availability, circle signs, real roots, the norm and degree preservation in (C). |
| [Finding](#finding) | [C992 v8 period](../../claims/Yin_C_G0992_v8.md#period) | I checked (7) and (8), projections, the inverse pair over one and the least common multiple. |
| [Finding](#finding) | [C992 v8 levels](../../claims/Yin_C_G0992_v8.md#levels) | I checked (9), all compulsory levels and the depth substitution for the signed samples. |
| [Finding](#finding) | [C992 v8 slices](../../claims/Yin_C_G0992_v8.md#slices) | I checked the actual traces, admissible integers in (D), least period, support in (E) and (10). |
| [Finding](#finding) | [C992 v8 offsets](../../claims/Yin_C_G0992_v8.md#offsets) | I checked both endpoint crossings, conjugate pairing and nonzero changes in (11) and (12). |
| [Finding](#finding) | [C992 v8 simultaneous](../../claims/Yin_C_G0992_v8.md#simultaneous) | I checked the target count, disjoint pairs, strict monotonicity and simultaneous equality in (F). |
| [Finding](#finding) | [C992 v8 distribution](../../claims/Yin_C_G0992_v8.md#distribution) | I checked the exact cardinality, primitive orbit bound and all grid orders in (G). |
| [Finding](#finding) | [C992 v8 cost](../../claims/Yin_C_G0992_v8.md#cost) | I checked the two moments, the probability and arclength bounds, completion and all three costs. |
| [Finding](#finding) | [C992 v8 limits](../../claims/Yin_C_G0992_v8.md#limits) | I checked the resultant, the exclusion of records and the conditional final test. |
| [Finding](#finding) | [C992 v1 statement](../../claims/Yin_C_G0992_v1.md#statement) | I matched the pencil and its hypotheses for arbitrary periods and representatives. |
| [Finding](#finding) | [C992 v1 period](../../claims/Yin_C_G0992_v1.md#period) | I checked the trace series with its last coefficient and integral multiplication. |
| [Finding](#finding) | [C992 v1 division](../../claims/Yin_C_G0992_v1.md#division) | I checked the common divisor and the surviving nontorsion poles. |
| [Finding](#finding) | [C992 v1 matrix](../../claims/Yin_C_G0992_v1.md#matrix) | I checked the row, sign, scalar and eigenvalue multiplicities in (5). |
| [Finding](#finding) | [C992 v1 circle](../../claims/Yin_C_G0992_v1.md#circle) | I checked (10) with the chosen delta and again with parameter one. |
| [Finding](#finding) | [C992 v2 period](../../claims/Yin_C_G0992_v2.md#period) | I checked the multiplication determinant for the nonzero integral product. |
| [Finding](#finding) | [C992 v2 loss](../../claims/Yin_C_G0992_v2.md#loss) | I checked the comparison of three logarithmic derivatives after common division. |
| [Finding](#finding) | [C992 v2 grid](../../claims/Yin_C_G0992_v2.md#grid) | I checked monic removal of complete grid factors with all multiplicities. |
| [Finding](#finding) | [C992 v3 comparison](../../claims/Yin_C_G0992_v3.md#comparison) | I checked the uniform second moment before scaling by the grid order. |
| [Finding](#finding) | [C992 v3 poisson](../../claims/Yin_C_G0992_v3.md#poisson) | I checked the radial error per root, its sign and the origin case. |
| [Finding](#finding) | [C992 v3 larger](../../claims/Yin_C_G0992_v3.md#larger) | I checked (11) for all depths and cyclic distances with grid order M. |
| [Finding](#finding) | [C992 v3 blocks](../../claims/Yin_C_G0992_v3.md#blocks) | I checked the density hypothesis and the index distribution in (12) and (13). |
| [Finding](#finding) | [C992 v3 sampling](../../claims/Yin_C_G0992_v3.md#sampling) | I checked the block average and kernel comparison in (14). |
| [Finding](#finding) | [C992 v4 pencil](../../claims/Yin_C_G0992_v4.md#pencil) | I checked the shift annihilation in (8) up to the normalizing sign. |
| [Finding](#finding) | [C992 v4 components](../../claims/Yin_C_G0992_v4.md#components) | I checked lifting, bilateral integrality and projections with a repeated root. |
| [Finding](#finding) | [C992 v4 contact](../../claims/Yin_C_G0992_v4.md#contact) | I checked the coefficient functional in (10) on each component. |
| [Finding](#finding) | [C992 v4 levels](../../claims/Yin_C_G0992_v4.md#levels) | I checked the cyclotomic reduction at every level including zero. |
| [Finding](#finding) | [C992 v5 statement](../../claims/Yin_C_G0992_v5.md#statement) | I checked the notation and the unrestricted first inequality of (1) on the shrinking tail. |
| [Finding](#finding) | [C992 v5 reduction](../../claims/Yin_C_G0992_v5.md#reduction) | I checked the pole class and the new grid comparison in (4) and (5). |
| [Finding](#finding) | [C992 v5 discriminant](../../claims/Yin_C_G0992_v5.md#discriminant) | I checked the reflection inequality and the cutoff change in (6) and (7). |
| [Finding](#finding) | [C992 v5 cyclotomic](../../claims/Yin_C_G0992_v5.md#cyclotomic) | I checked the integral of the centered primitive counts leading to (8). |
| [Finding](#finding) | [C992 v5 clusters](../../claims/Yin_C_G0992_v5.md#clusters) | I checked the depth and shallow cell estimates with the scaled threshold. |
| [Finding](#finding) | [C992 v5 periods](../../claims/Yin_C_G0992_v5.md#periods) | I checked (11) and the degree comparison for modulus five to the power d. |
| [Finding](#finding) | [C992 v6 statement](../../claims/Yin_C_G0992_v6.md#statement) | I matched the signed bounds, support size, frequency classes and comparison example. |
| [Finding](#finding) | [C992 v6 depth](../../claims/Yin_C_G0992_v6.md#depth) | I checked the quotient identity of (5) and the normalized bilateral recurrence. |
| [Finding](#finding) | [C992 v6 differences](../../claims/Yin_C_G0992_v6.md#differences) | I checked the integral commuting operators and the exact valuation in (6). |
| [Finding](#finding) | [C992 v6 phase](../../claims/Yin_C_G0992_v6.md#phase) | I checked the correlation translation and the subgroup transform in (7). |
| [Finding](#finding) | [C992 v6 cubic](../../claims/Yin_C_G0992_v6.md#cubic) | I checked the three lifts, test moments, decay and Fourier error in (8). |
| [Finding](#finding) | [C992 v6 signs](../../claims/Yin_C_G0992_v6.md#signs) | I checked the deletion estimate (9), sample size and distinct five-primary components. |
| [Finding](#finding) | [C992 v6 model](../../claims/Yin_C_G0992_v6.md#model) | I checked the role of the prescribed residues and the elementary prime product argument. |
| [Finding](#finding) | [C345 v934 orders](../../claims/Yin_C_G0345_v934.md#orders) | I checked the domain of the arithmetic estimates including order one. |
| [Finding](#finding) | [C345 v934 variance](../../claims/Yin_C_G0345_v934.md#variance) | I checked use of (3) at exponent one eighth for all radii and complete primitive orbits. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), the full competitor class, reciprocity threshold and the norm descent. |
| [Finding](#finding) | [C904 v269 arbitrary-jets](../../claims/Yin_C_G0904_v269.md#arbitrary-jets) | I compared the circle and norm method with the direct proof for (C). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms, probability measure and the leading coefficient in arXiv v1, §1, pp. 1–2. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary zeros in the TIFR electronic edition, Part I, §1.2, pp. 1–4. |
| [Finding](#finding) | [San20 U001](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked the averaging and conjugation convention in arXiv v5, §1, pp. 1–2. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked irreducibility over the rationals in the Kea Books edition, Theorem 5.10, pp. 83–84. |
| [Finding](#finding) | [Sut21 U001](../literature/Sut21/Yin_U001.md#sut21-u001) | I checked the fixed modulus attribution in Lecture 18, §18.4, pp. 7–8. |
| [Finding](#finding) | [R1459](Yin_R_G1459_v1.md#finding) | I checked the cited coverage of the earlier sign and norm argument as provenance. |
| [Finding](#finding) | [R1836](Yin_R_G1836_v1.md#finding) | I checked the all-radius variance scope and the support qualifications for the finite estimates. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the strict record reduction and preservation of degree under all powers. |
| [Finding](#finding) | [R2829](Yin_R_G2829_v1.md#finding) | I compared the pencil, circle and determinant coverage with v1. |
| [Finding](#finding) | [R2830](Yin_R_G2830_v1.md#finding) | I compared the complex quotients and grid division coverage with v2. |
| [Finding](#finding) | [R2832](Yin_R_G2832_v1.md#finding) | I checked the nonempty interval tail and the block weights used from v3. |
| [Finding](#finding) | [R2833](Yin_R_G2833_v1.md#finding) | I checked the coverage of repeated components, projections and reduction in v4. |
| [Finding](#finding) | [R2834](Yin_R_G2834_v1.md#finding) | I checked the fixed ratio proof, unrestricted height input and degree comparison in v5. |
| [Finding](#finding) | [R2843](Yin_R_G2843_v1.md#finding) | I checked the scope of the phase and sign arguments and the earlier model comparison in v6. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited locator for the supplied delegation context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I matched the class of polynomials and the total logarithmic measure. |
| [Finding](#finding) | [Periodic representatives](../../strategies/Yin_S_G0068.md#trace-pencils) | I matched the cited small expansion question as motivation only. |
