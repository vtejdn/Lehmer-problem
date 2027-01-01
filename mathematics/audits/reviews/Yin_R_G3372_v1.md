---
author: Yin
---

# Independent review of the endpoint count and the uniform bound for the constant tail

## Finding

I found no mathematical gap in either assertion of (2) in [C1030 v4](../../claims/Yin_C_G1030_v4.md#statement).
For the specified factor, $M\le Ch$ when $\mu\le1$, and $\mu$ has an absolute positive lower bound for all the stated $h,b$.
The conclusion concerns the factor containing the least real root greater than one for this signed product with one tail exponent.
It gives no reduction from unrestricted integer polynomials or from arbitrary tails.
This intermediate review makes no Claim assessment or Task decision.

I completed this review at 2027-01-01T16:36 UTC as the delegated agent for Sheng Yin under author key `Yin`.
I worked in a fresh isolated context and took no part in proof development or repair.
I received the objective, the fixed candidate and the requested checks without proposer dialogue or defenses.
I checked the entire working file `mathematics/claims/Yin_C_G1030_v4.md` with SHA-256 `B2C814C1D69D5608C3962C38A4F29ACBC5DE0AA4B5CBC7E57F1449DBE9130C5D`.
I first formed findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then compared the fixed decisions, source evidence and prior findings with the precise uses below.

### The polynomial and the degree estimates

The cyclic entry indexed by two successive bits contributes the adjacency sign and the power selected by the second bit.
Complementation changes the adjacency count by an even number and preserves the sign from the four negative positions.
The two constant words alone give the extreme coefficients, both one, at distance $5h^2+hb$.
At one the first $2h-4$ factors give $2^{h-2}I$ and the last four give $-4I$, hence the trace is $-2^{h+1}$ even for $h=4$.
The sign change and reciprocity give the required root, and monicity, constant term one and irreducibility give nontorsion unit conjugates of $\beta$.
With Haar probability and natural logarithms, factoring out the full power of $X$ at zero before applying centered Jensen gives the stated total with $\log|c_F|$ and all multiplicities.
Circle zeros have integrable logarithms and add zero to the correction.

I checked the degree input in v2 with just the first interval and $J=B_0=1$, including even $b$.
In the reduction of the trace each matching progression position contributes once, and a matching tail position supplies $2^{\nu(b)}$ zero weights.
The disjoint progression blocks of radii $w$ have constant matrices $2^w T(1)$ at the odd lift.
The tail matrices only need integral entries for the zero weights.
Substitution of $\zeta+\pi Y$ with $\nu(\pi)=t>0$ thus gives a lower bound $\sum\min(t,w)$ on the minimum coefficient valuation.
This minimum adds on the linear factors by scaling to nonzero reductions.
At $t'=\min(t,w_{m_\xi})$ each omitted weight contributes $t'$ and each omitted root contributes at most $t'$.
This proves the truncation for the factor, also for zero weights and ties, without identifying individual roots with positions.

In a range $[r,2r)$, truncation at $2r$ charges at least $r$ per entry to a single multiple of the order per class.
One can use the order itself through $4r$ or a delay within distance $2r$ of an end.
The translates of $[0,r-1]$ in v2 realize each such difference at least $r$ times with at most $15r$ exponents bounded by $7h$.
The Vandermonde products over the original embeddings cancel the unit monomials.
The row bounds divided by $r^2\log 2$ give $O(d\log(2r)/r+h\mu)$ entries.
For $\mu\le1$, the low progression weights below a fixed large cutoff cost $O(h)$.
The summable first terms above the cutoff and the total weight bound above a sufficiently large multiple of $\log(3d)+\mu$ together cost at most $d/4$.
The intervening second terms cost $O(h\mu\log\log(3h))$.
The single tail norm at $b$ bounds the assigned tail count by $d/4+O(h\mu)$ with a sufficiently large fixed $K$ in C147 v6.
Absorption proves the required degree estimate.

### Which residues remain

In the edge expansion a nonempty selection of $l$ edges removes at most $2l$ binomials and adds valuation $l$.
If all binomial valuations were below $1/2$, the empty selection would uniquely minimize the valuation.
Changing signs changes a binomial by twice a unit.
At a matching odd delay the difference quotient at the lift reduces to a unit.
This gives $x_\alpha\ge1/2$ for $q\nmid b$ and $\nu(1-\alpha^b)\ge1/2$ for $q\mid b$, even if the witness in the latter case lies in the progression.

A root conjugate to its square would be torsion by iteration.
Thus $Q(X)Q(X^2)$ is squarefree with degree $3d$ and measure $2\mu$, and its discriminant contains the squared resultant.
The Vandermonde row estimate in Smy08 (33) gives resultant valuation $O(d\log(3h))$ for $\mu\le1$.
Tag 09ED applies over $\mathbb Z_{(2)}$ in a finite Galois extension of $\mathbb Q$ containing the roots and lifts, with finite separable residue extension even at a ramified prime.
The Frobenius lift preserves the valuation and sends $\zeta_\xi$ to $\zeta_\xi^2$.
The pairs $(\alpha,\tau\alpha)$ in the resultant therefore pay at least $x_\alpha$ each.
Separately, for $q\nmid b$ the $m_\xi^2$ ordered pairs over $(\xi,\xi^2)$ pay at least $1/2$ each.
These two bounds imply (4) even when the counted pairs overlap.

Along a sequence with $M/h\to\infty$ the bound of $6h$ residues per position forces $D\to\infty$, hence $d/h\to\infty$ and $h\to\infty$.
Thus $d\asymp hD$ and (3) makes every fixed power of $D$ negligible compared with $H$.
The valuation sum discards $O(d\log(3h)/H)$ roots, and Cauchy–Schwarz discards $O(h^{1/3}\sqrt{d\log(3h)})$ roots of small order with $q\nmid b$.
Both counts are $o(d)$.
For the first cyclotomic factor the Vandermonde polynomial in C147 v6 has degree $K(K^2-1)/6$, circle bound $K^{K/2}$ and retained weight at least $K^2/8$.
Every embedding of the powered field occurs with its full relative multiplicity.
This gives the uniform bound $4\log K/K+8Kh\mu/d$ for $d^{-1}\log R_n$ through $6h$.
Taking the upper limit before increasing $K$ gives zero.
The three excluded integers and 28 end delays are positive and in range eventually.
Each root discarded by this list costs at least $1/2$ in one of these norms, so the list loses only $o(d)$ roots.

For $x_\alpha\le R$ under v3 (4), truncation at the smallest weight gives a match through $R+1$.
The step two at one end and $0<6k+4l-5<q$ across ends exclude two matches within $q/20$.
I checked the outer arguments in v3 at the lift, namely $-\zeta^b,\zeta^{2k}$ on the left and $\zeta^{-2k},\zeta^b$ on the right.
After the other blocks are divided by $\Delta=\alpha/\zeta-1$, their linear row sums are nonzero.
The end constant divided by $2^k$ has the nonzero factor $1+zt^k$ by the offset exclusions, and the linear coefficient has the nonzero factor $(1+z)L_k(t)$.
The higher terms have valuation at least $2x_\alpha>x_\alpha$, forcing $x_\alpha=k$.
Taking $R=H$ leaves $15\le k\le H$.
Every further assigned weight is at least $q/25$, so a repeated class costs at least $m_\xi q/50$ in the full valuation sum.
This removes $o(d)$ roots even counting earlier discards in those classes.
Each of the resulting $d-o(d)$ simple residues has sole weight $k-1$.

### Uniform nonvanishing

Among the retained simple residues, weights below $2\sqrt D$ cost $O(h\sqrt D)=o(d)$ by the position bound.
Summing the first term of v2 (10) over dyadic scales $r\ge\sqrt D$ costs $O(d\log(2D)/\sqrt D)$.
For any $O(\log D)$ such scales the other term costs $O(h\mu\log D)=o(d)$.
This establishes (5) uniformly for the intervals subsequently chosen from the support.

Dividing out the common power of two for the test preserves a hypothetical zero at $\beta$.
Monic division would then force every retained residue to annihilate the nonzero reduction.
Choosing one representation per occupied exponent after reduction accommodates all original collisions, including a reduction with just one term.
For a nonexceptional odd $n$, the pigeonhole difference gives $r=At\le6T_0$, $rb\equiv v$ and $rh\equiv-tc$ modulo $n$.
The new exponents $ri-tcj+vl$ are distinct even modulo $n$, so every coset representative gives a nonzero Laurent polynomial.
Its width is at most $B$ since $|c|\le2H$ and $|v|\le6h/T_0$.
With $g=\gcd(r,n)$ the image of the power map has $g$ cosets.
Each parametrization $Z\mapsto\gamma Z^r$ has at most $B$ parameter zeros and covers every zero in its target coset exactly $g$ times.
The bound is therefore $B$ for the whole group, including orders properly dividing $n$.
Over both ends the cost is $O(LH^6+Lh/H^3)=o(h)$ since $L=o(H)$ and $H^7=o(h)$.

For an exceptional $n$, the nonzero rational $\lambda=(e-e')/n$ has denominator dividing the witness $r$ and size $O(L)$.
When $l=0$, the bound $|A\lambda-j|=O(LH/h)=o(1/T_0)$ forces $A\lambda=j\ne0$, so $|c|\le6L$.
Otherwise every $\theta=(A\lambda-j)/l$ is within $O(LH/h)$ of $b/h$ and has denominator at most $6T_0L$.
Since $L^3HT_0^2=o(h)$, rational separation makes $\theta$ common across both ends whenever such witnesses exist.
Equation (9) then follows from $i+l\delta=\lambda c$ and $l\theta+j=A\lambda$.
Both quantities are nonzero even when $\delta=0$.

For $|u|\le2L$ at most one distinct fraction gives distance strictly below $1/(3L^2)$ by spacing $1/L^2$.
A zero distance never enters (9), and a positive exceptional distance can stand alone.
The other positive distances lie between $1/(3L^2)$ and $3L$, while $|u|>2L$ gives ratio at most three.
Thus numerator and denominator give at most four intervals per $A$ of ratio at most $81L^6$ for $|c|$.
The conversion to $(|c|-1)/2$ changes this ratio by at most a factor $3/2$.
Together with the $l=0$ case this needs only $O(\log D)$ dyadic ranges, even for arbitrarily small nonzero exceptional distances.
They contain $o(d)$ retained residues by (5).
The other $d-o(d)$ residues cannot fit the $o(h)$ zero bound.
The contradiction is uniform over all supports and coefficients in (6) on sufficiently late members of the sequence.

### Complement and order of multiplication

For every precision in use, $D<s\le D^8=o(H)$ and $q>100(s+2)$ eventually.
The separation argument makes the pairs counted in $M$ disjoint, and simplicity in $\overline Q$ gives exactly one root above each residue.
This applies to all of $M$ independently of the earlier discards.
If $x_\alpha\ge s$, including equality, then $V=\alpha^n\equiv1\bmod 2^s$.
In the other case v3 (4)–(5) at $R=s$ forces $x_\alpha=k$ at the selected match, so $V\in1+2\mathcal O$.

For $j=k$ the left neighbors at distances $k$ through $k+3$ are the four final negative positions in reverse order.
For $j=h+1-k$ the right neighbors from distance $k$ enter the positive tail and stay there since $s+D+4<h$.
Within the progression the arguments are $VX^{\pm2l}$.
All neighbors reduce away from one because $q>2s$ and $q\nmid b$.
Starting the cyclic trace at the center gives $T(V)R_0C_0L_0$ with the nearest right neighbor first and the nearest left neighbor last.

Every further match has index from each end exceeding $q/20>k+s+(k+1)$.
Spacing by $q$ leaves disjoint blocks of radius $k+1$ wholly inside the complementary progression.
Direct multiplication gives $T(a)T(1)T(b')=2T(ab')$, so each such block has constant matrix $2^{k+1}T(1)$.
After division by $\Delta$ its constant contribution has valuation at least one and terms originally of degree at least two have valuation at least $k$.
The surviving linear matrix has equal reduced rows.
The sum of entries in either row is nonzero because the row sums multiply and the unique vanishing central sum has derivative one in the residue field.
Consequently the normalized product stays integral and the trace still vanishes.
The last matrix $T(t_1^-)$ has first entry one and all preceding reduced row sums are nonzero, giving a unit $B_{11}$ even if there were no other matches.

For a column the new ratio is $\phi_t(z)$, and for a row the new ratio is $t(1-r')/(1+r')$.
Transforming the latter by $(1-r)/(1+r)$ gives the same iteration, starting at one on both sides and acting from the furthest position inward.
The transformed ratios stay in $1+2\mathcal O$ since every $1+tz$ is a unit.
The ordinary row ratio after each step reduces to $\bar t$, so its next normalization is also valid.
The reference first components are units by the row sum calculation.
The determinant of each length $s$ product has valuation $s$.
Comparison with the reference column on the left of $B$ and reference row on the right gives $B_{21}\equiv wB_{11}$, $B_{12}\equiv rB_{11}$ and $B_{22}\equiv wrB_{11}$ modulo $2^s$.
The trace is therefore congruent to $B_{11}(1+r+Vw(1-r))$.
Dividing by units gives exactly $V\equiv-1/(uw)\pmod{2^s}$.

### The common expression at precision $s$

At formal parameter zero the denominators are $1+X^{\pm2l}$ or $1\pm Z$, all invertible after adjoining $\Lambda^{-1}$.
The same order conditions make $\Lambda$ a unit at every selected evaluation.
Two inputs agreeing through order $a-1$ yield congruent products $tz$ modulo $(T')^a$ at each iteration.
Unit inversion preserves that agreement and the prefactor $T'$ gains one order.
The right side of (14) therefore determines a unique fixed point by stabilization.
In $\mathcal O/2^s\mathcal O$ substitution of two in the truncated series is a ring map, and $1-2=-1$ gives the sign in (13).
Starting with agreement modulo two and applying the same gain to the two approximate solutions proves agreement modulo $2^s$.
This argument only uses a finite quotient and works in a ramified extension.

Multiplication by $\Lambda$ gives the stated nesting because its absolute $X$ exponents are bounded by $s(s+1)$ and its $Z$ degree is two.
Cancellation of the appropriate factor places both starting fractions of the geometric expansion in $\mathcal A_1$.
For products or inverses of constant-one series, $l$ positive degrees summing to $a$ use index at most $2a-l$.
At degree $a-1$ of the denominator expansion the added $l+1$ indices give $2(a-1)-l+l+1=2a-1$, with the constant term used at $a=1$.
This proves the induction through (14) and all integer powers, including zero and negative powers.
Clearing to index $2s$ gives the support bounds $8s^3,4s$ and leaves precisely $\Lambda^{2s}$ modulo two.
The constant series covers the high valuation case and both choices may be imposed for every pair, using at most $4D$ systems.

### The two coefficient constructions

Each additive condition costs at most its modulus in index on the subgroup where it is imposed.
Indices multiply down each chain and the quotient by an intersection injects into the product of the quotients.
An inclusive box of side length $2^{\lceil B/N\rceil}+1$ has strictly more vectors than the index bound $2^B$.
The difference of two in one coset gives (16) with a nonzero polynomial whenever the original specialized exponents are distinct.
The precedent in C904 v47 concerns this counting idea only.

In (17) with distinct exponents, substituting $j=Am+r$ gives $Y^j=X^{-cm}Y^rV^m$ at evaluation.
The image with $B_m$ agrees with the original multiplied by $\Lambda^{2s}$ modulo $2^s$.
The extra $X$ width on each side is at most $2Ds+8s^3$, the $Y$ degree is below six and the $Z$ degree is at most $5s$.
For $s=D^3$ and $I=s^4$ the $O(Is)$ coefficients per system therefore cost $O(DIs^2)$ in the base-two logarithm of the total index.
Dividing by $(I+1)(s+1)^2$ gives $O(D)$, and (16) gives (19) since $\log N=O(\log D)$ and $I=o(h)$.

If two triples collide, equality of their last coordinates would imply equality of the other two since $I_0<h$.
Orienting the difference gives $ub=vh+w$ with $1\le u\le D^3$, $|v|\le D^3$ and $|w|\le D^{12}$.
This includes $w=0$, a tail equal to $h$ or $3h$, and even or nonminimal $u$.
With $s=D^8$ and $I=D^{48}<h$ the initial two-variable exponents are distinct.
Euclidean division in (21) gives the exact displacement $wa-cm$ and the remaining factor $V^m$ without extracting a root or dividing by $u$ in the valuation ring.

After collecting like terms, evenness of $P_t(G_t)$ makes $J_t(G_t)$ even since every $B_m$ has the same reduction.
Halving is additive on that kernel, so every later condition acts on a subgroup of the original coefficient space.
At a root, $\Lambda^{2s}G_t-2G_{t+1}$ has valuation at least $s$ at every step before division.
From the integrality of $G_s$, backward induction gives $\nu(G_t)\ge s-t$ since $\Lambda$ is a unit.
Thus successive divisions have already been accounted for in (22).

After the first step $j<A$ and $l\le u-1+4s\le5s$.
Throughout, $a\le5s$ and $|m|\le1+s+5s|v|$, allowing negative quotients.
The displacement bound is $O(D^{20}+D^{12}+D^{24})=O(s^3)$ per step, including the Laurent support of $B_m$.
Over $s$ steps this enlarges the $X$ interval by $O(s^4)$, within $O(I)$.
Only the reduced exponents of $P_t$ enter the parity tests, hence there are $O(Iu)$ tests at each step.
Restarting each system at $G_0$ and intersecting costs $O(DIus)$ in the logarithm of the index.
Division by $(I+1)(s+1)$ gives $O(Du)=O(D^4)$, proving (23) independently of the sizes of the intermediate coefficients.

### The original norm and the two power cases

Both constructions use initial indices below $D^{60}$ and degree $O(hs)$.
The nonvanishing test therefore gives $F(\beta)\ne0$.
With the original coefficients retained, the absolute norm is a positive integer of valuation at least $sM$ since every other factor is integral.
Multiplying the complex estimates over all $d$ embeddings gives (24) with exactly $\mu\deg F$ as the exterior cost.
Thus $M\ll h\mu+d/D^2$ in the first case and $M\ll h\mu+d/D^4$ in the second.
Both are $O(h)$ on the supposed sequence, even under alternation, which rules out an unbounded ratio.
This establishes a uniform constant by contradiction.
Empty sums give zero, and possible overlaps at bounded $h$ cause no problem since each of the at most $2h$ positions contributes at most $6h$.

I checked the arbitrary power qualification in v3 (A).
A relative degree $e>1$ over the real field $\mathbb Q(\beta^n)$ gives relative norm $\pm\beta^e$, forcing relative polynomial $X^e-\beta^e$.
For any prime $p\mid e$ transitivity carries the full set of $p$ rotations to every conjugate.
Opposite roots would preclude simple residues.
For odd $p$ at most one residue per orbit has order prime to $p$, leaving at least $(1-1/p)d-o(d)$ retained roots of order divisible by $p$.
If $p>2(H+1)$, at most one delay per end could account for these roots, supplying at most $12h$ simple residues in contradiction to $d/h\to\infty$.
For smaller odd $p$, three rotations are simultaneously retained for $d-o(d)$ roots.
The common order of their $p$-th powers is at least $q/p>10(H+1)$ eventually, forcing the same end and index by the separation inequalities.
Their normalized displacements coincide by uniqueness of the lifts.

For the resulting v3 (7), the coefficients of $G$ at $0,2,4$ span the three coordinates, and the inverse coefficients do so at $0,2,10$ for $p=3$ or $0,2,6$ for $p\ge5$.
The latter test uses the odd partition counts at the selected half-degrees below $k/2$.
These tests exclude an identity in the exceptional constant subspaces when $c=0$ or $c+k=0$ modulo $p$, including coincident columns.
In the remaining case an identically singular coefficient matrix has two independent first columns and generic consistency would put $G$ in the plane of $\chi_0,\chi_{c+k}$.
Thus a nonzero augmented minor restricts consistent specializations.
For a generically invertible matrix the extra Cramer relation cannot be an identity.
Order $v(z)>10-k$ would contradict the inverse test through degree ten, including $z=0$.
Otherwise $\ell=\min(v(1/z),k)\ge5$ and independence of $\chi_{-c},\chi_k$ forces order $\ell$ for $U$, even at equal orders.
Division by $U$ leaves $G$ in their plane through degree four, contradicting the first test.
Clearing the bounded number of factors of degree at most $k^2$ gives $O(k^2)$ possibilities per index and $O(H^3)=o(d)$ overall.
This excludes unbounded $d/h$ for any varying degree loss at $\mu\le1$.

The disk of slopes of modulus at most two is sent strictly inside itself at $0<|X|<6^{-1/h}$.
A trace-zero invertible product would have scalar square, so reciprocity of $P$ gives $\bigl|\log|\alpha|\bigr|\le(\log6)/h$.
The C855 v2 unit bound applies at the original degree even after power collisions.
Indeed the relative norm step with fiber size $e$ and remaining field index $f$ changes the square sum by $e/f$ and the degree by $1/(ef)$.
At termination the reciprocal bound uses (SC9) and (SC14) at $t=1/d_*$ for terminal degree $d_*$, and the nonreciprocal case uses the accepted Smyth bound and Cauchy–Schwarz.
Thus $1/10\le d\sum_\alpha\log^2|\alpha|\le2d\mu\log(6)/h$ since the unit logarithms sum to zero.
With v3 (A) this gives a uniform gap in the degree loss case.

When all positive powers preserve degree, the fourth and eighth powers form disjoint simple orbits by their different maximum moduli.
The square root in v3 is nonrational.
The even and odd decomposition of $A_n$ gives $A_{2n}=B^2-XC^2$ and gains one digit on each congruence starting modulo two.
Thus $A_8\equiv A_4\bmod8$, and the constant-one square root is integral by recursion for $Y+Y^2$.
For the block congruence, suppose a coefficient $\pi$ of least valuation among all block differences has $0<\nu(\pi)<3$.
Dividing the product difference by $\pi$ and reducing kills every term with two differences.
Reduction modulo the full power $(1-\eta X)^{m_\eta}$ then isolates the divided difference of the block at $\eta$.
Coprimality with the other blocks, the degree bound and zero constant force the divided difference to vanish on reduction, a contradiction.
The square-root coefficient at degree $j$ has valuation at least $j\delta_\eta/3$ since each positive degree $i$ pays $\max(3,i\delta_\eta)-2\ge i\delta_\eta/3$.
Truncating each square root after degree $\lceil3s/\delta_\eta\rceil-1$ and substituting $X/(1-\zeta_\eta X)$ preserves accuracy modulo $2^s$.
The two inverse Frobenius permutations give total numerator and denominator degrees at most $6sS$ with one denominator per distinct residue.

The shift by one gives rank at most this degree even with polynomial parts or a constant approximant.
After diagonalizing the exact matrix over $\mathbb Z_2$, dividing the corresponding rows of the approximant on indices $e_i<s$ leaves an identity minor on reduction over the extension ring.
Hence at most $6sS$ such indices occur.
Summation gives the determinant valuation lower coefficient $1/(12S)$.
The direct moment recurrence argument gives arbitrarily large nonzero shifted determinants since the first nonzero moment against the monic orthogonal polynomial yields a nonzero antidiagonal after triangular basis change.
The common disk contains the neutral and contracting endpoints, and radial slits include both exterior powers.
Inversion gives a contractible exterior, and the Green function differences have removable singularities at infinity and the required boundary signs also for repeated slits.
The single slit cost $2\log\cosh(v/2)\le v^2/4$ gives $(4^2+8^2)/4=20$ times the positive square sum.
The integral against $z^j$ extracts $f_{j+1}$, so the two Vandermonde determinants estimate the same shifted minors.
At fixed contour the squared maximum has transfinite diameter exponent $N(N-1)$ and the prefactor costs $o(N^2)$ in logarithms.
Taking the determinant limit before shrinking the contour gives $\log 2/(12S)\le20\mu\log(6)/h$ on the unbounded nonzero subsequence.

For v3 (D), minima above $D$ cost at most $d/D\le h$.
Writing $b=2^e b_0$ with $b_0$ odd, a valuation below $2^{-e-1}$ for $q\mid b$ would double at each squaring after the odd power and contradict the tail threshold.
These at most $b_0$ distinct residues cost at most $2b$.
The other excluded orders and first fourteen delays at each end cost $O(h)$.
Repeated surviving classes cost $O(d\log(3h)/h^{1/3})=o(h)$ by v3 (3) and $d\ll h(1+\log\log(3h))$ for $\mu\le1$.
The remaining minima contribute their exact $1/k$ in $E$, and $S\le2b+2d$ suffices for bounded $h$.
Therefore $15E\le M$ gives $S\le E+O(h)\ll h$ when $\mu\le1$.
Combining with v3 (C) under degree preservation gives the asserted gap with the factor $240$ in the denominator of the lower estimate for $S$.
The case $\mu>1$ is immediate.

### Scope of the evidence

I found the cited source interfaces sufficient at their recorded scopes.
The mathematical texts of C1030 v2 and v3 before assessment history with one final LF reproduce the SHA-256 values in R3342 and R3343, and R3355 and R3358, respectively.
Restoring the line break documented in the v1 decision in an in-memory comparison reproduces the digest in R3336 and R3339.
I checked the present word expansion and collapse directly.
The C858 v4 text under the same convention has digest beginning `6C6DFF95` and R1497 records `E54C14F3`.
I used that comparison only to identify the limit of the earlier evidence.
I checked the integral ratio and shifted determinant reasoning in v3 itself, including its extension to repeated residues and approximants over a splitting field.

I used the local source units and fixed findings for the cited editions.
I accept the classical capacity identities at the scope of C855 v2 and R1086, the nonreciprocal bound at Smy08 (15), the centered Jensen formula at Hay59 (1.2) and the decomposition group surjection at Tag 09ED.
The recorded Tag 09ED inspection covers the short proof and leaves its ancestors outside that check.
For Dim19 and BNZ22 I used the passage checks in the v3 findings and verified the adapted arguments above.
I did not inspect the original editions anew, audit the full external proofs or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1030_v4.md#origin) | I checked how the unweighted count implies the earlier harmonic criterion. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1030_v4.md#statement) | I checked the signed order, parameter range, factor, total measure, residue restrictions and both assertions of (2). |
| [Finding](#finding) | [Simple residues](../../claims/Yin_C_G1030_v4.md#residues) | I checked (3) and (4), uniform losses, proper divisors and the assignment to simple residues through $H$. |
| [Finding](#finding) | [Weight ranges](../../claims/Yin_C_G1030_v4.md#ranges) | I checked the low cutoff and the summation over any allowed collection in (5). |
| [Finding](#finding) | [Nonvanishing](../../claims/Yin_C_G1030_v4.md#nonvanishing) | I checked the universal support test, the coset multiplicity and the total zero count (7). |
| [Finding](#finding) | [Collisions](../../claims/Yin_C_G1030_v4.md#exceptions) | I checked (8) and (9), rational separation, zero distances and the number of exceptional dyadic intervals. |
| [Finding](#finding) | [Neighbors](../../claims/Yin_C_G1030_v4.md#neighbors) | I checked both cyclic orders in (10) and (11), the signs, disjoint roots and the two valuation cases. |
| [Finding](#finding) | [Complement](../../claims/Yin_C_G1030_v4.md#complement) | I checked the block radii, division by the central displacement and the unit first entry. |
| [Finding](#finding) | [Component ratios](../../claims/Yin_C_G1030_v4.md#ratios) | I checked the direction of both recursions, the two determinant comparisons and the sign in (13). |
| [Finding](#finding) | [Common series](../../claims/Yin_C_G1030_v4.md#precision) | I checked formal and evaluated uniqueness, denominator clearing and the bounds in (15) for every integer power. |
| [Finding](#finding) | [Coefficient count](../../claims/Yin_C_G1030_v4.md#index) | I checked the nested and intersected subgroups and the strict box count giving (16). |
| [Finding](#finding) | [Distinct exponents](../../claims/Yin_C_G1030_v4.md#distinct) | I checked the substitution (18), its support, the index per coefficient and all bounds in (19). |
| [Finding](#finding) | [Exact relation](../../claims/Yin_C_G1030_v4.md#relation) | I checked (20) through (23), including even divisors, additive halving, displacement and backward induction. |
| [Finding](#finding) | [One norm](../../claims/Yin_C_G1030_v4.md#norm) | I checked nonvanishing, all original embeddings, the valuation sum and the uniform contradiction in both cases. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G1030_v4.md#limits) | I checked the separate power hypotheses, the harmonic implication and the restriction to the given family. |
| [Finding](#finding) | [Common objective](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted polynomial domain solely to delimit the conclusion. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the cited continuation and its objective as context only. |
| [Finding](#finding) | [Factor question](../../strategies/Yin_S_G0096.md#allocation) | I identified the question about the exterior factor solely as context for the candidate. |
| [Finding](#finding) | [C1030 v1 product](../../claims/Yin_C_G1030_v1.md#statement) | I specialized the initial length to $h$ and used one common delay at every remaining position. |
| [Finding](#finding) | [C1030 v1 words](../../claims/Yin_C_G1030_v1.md#words) | I checked the closing adjacency sign and the two extreme coefficients in (9). |
| [Finding](#finding) | [C1030 v1 collapse](../../claims/Yin_C_G1030_v1.md#evaluation) | I multiplied the three matrices used to collapse each symmetric pair. |
| [Finding](#finding) | [C1030 v1 decision](../../claims/Yin_C_G1030_v1.md#decision-dyadic-allocation-for-cyclic-products) | I checked the recorded line break against the earlier reviewed digest. |
| [Finding](#finding) | [C1030 v2 degree](../../claims/Yin_C_G1030_v2.md#statement) | I checked (C) for one interval and one remaining delay, allowing repetitions and even exponents. |
| [Finding](#finding) | [C1030 v2 annulus](../../claims/Yin_C_G1030_v2.md#roots) | I checked the slope disk, scalar square and original degree in (2). |
| [Finding](#finding) | [C1030 v2 weights](../../claims/Yin_C_G1030_v2.md#weights) | I checked the copies of zero, ordered weights and multiplicity of the selected factor. |
| [Finding](#finding) | [C1030 v2 truncation](../../claims/Yin_C_G1030_v2.md#truncation) | I checked (5) at the smallest weight and above all weights, including omitted roots. |
| [Finding](#finding) | [C1030 v2 discriminant](../../claims/Yin_C_G1030_v2.md#powers) | I checked the row estimate (6) for the squarefree product. |
| [Finding](#finding) | [C1030 v2 total](../../claims/Yin_C_G1030_v2.md#total) | I checked the squared resultant and total weight estimates (8) and (9). |
| [Finding](#finding) | [C1030 v2 scale](../../claims/Yin_C_G1030_v2.md#scale) | I checked the two factors of the scale in (12) and the uniform cost in (10). |
| [Finding](#finding) | [C1030 v2 summation](../../claims/Yin_C_G1030_v2.md#sum) | I checked the three weight ranges used in the degree estimate. |
| [Finding](#finding) | [C1030 v2 tail](../../claims/Yin_C_G1030_v2.md#alphabet) | I checked the edge expansion and the single tail norm with absorption in (14). |
| [Finding](#finding) | [C1030 v2 decision](../../claims/Yin_C_G1030_v2.md#decision-assigned-multiplicities-and-tail-restrictions) | I matched the adopted degree bound and assigned weights with the inspected arguments. |
| [Finding](#finding) | [C1030 v3 criterion](../../claims/Yin_C_G1030_v3.md#statement) | I compared the definitions of $D$ and $E$ and the exact hypotheses of (A), (C) and (D). |
| [Finding](#finding) | [C1030 v3 inputs](../../claims/Yin_C_G1030_v3.md#inputs) | I checked the trace and the original degree, radial and valuation bounds (1) and (2). |
| [Finding](#finding) | [C1030 v3 budget](../../claims/Yin_C_G1030_v3.md#budget) | I checked both comparisons in (3) at the chosen dyadic place. |
| [Finding](#finding) | [C1030 v3 end terms](../../claims/Yin_C_G1030_v3.md#ends) | I checked (4) through (6) at both required cutoffs, including the offset exclusions. |
| [Finding](#finding) | [C1030 v3 rotations](../../claims/Yin_C_G1030_v3.md#rotations) | I checked the exceptional subspaces, singular system and both coefficient tests including the prime three. |
| [Finding](#finding) | [C1030 v3 power loss](../../claims/Yin_C_G1030_v3.md#powers) | I checked the retained simple classes and the uniform contradiction for varying composite powers. |
| [Finding](#finding) | [C1030 v3 radical](../../claims/Yin_C_G1030_v3.md#radical) | I checked orbit disjointness and integrality of the normalized square root. |
| [Finding](#finding) | [C1030 v3 residue blocks](../../claims/Yin_C_G1030_v3.md#blocks) | I checked blockwise precision and the single degree contribution for each distinct residue in (9). |
| [Finding](#finding) | [C1030 v3 determinants](../../claims/Yin_C_G1030_v3.md#hankel) | I checked the shifted rank over the extension, valuation sum (10) and unbounded nonzero subsequence. |
| [Finding](#finding) | [C1030 v3 capacity](../../claims/Yin_C_G1030_v3.md#complex) | I checked the common disk, both powered lists, contour limit and the factor 20 in (11). |
| [Finding](#finding) | [C1030 v3 reciprocal sum](../../claims/Yin_C_G1030_v3.md#harmonic) | I checked the cost of even tails, repeated classes, omitted orders and bounded parameters in (D). |
| [Finding](#finding) | [C1030 v3 decision](../../claims/Yin_C_G1030_v3.md#decision-constant-tail-and-reciprocal-valuations) | I matched the adopted statements and the separate uses of both independent findings. |
| [Finding](#finding) | [C147 v6](../../claims/Yin_C_G0147_v6.md#harmonic) | I checked (1) at cutoff one for every power through $6h$, with all original embeddings. |
| [Finding](#finding) | [C147 v6 decision](../../claims/Yin_C_G0147_v6.md#decision-harmonic-cyclotomic-bound) | I checked the adopted bound and its selection of R1255. |
| [Finding](#finding) | [C904 v47](../../claims/Yin_C_G0904_v47.md#auxiliary) | I compared the strict coset count on distinct exponents as a precedent for the new argument. |
| [Finding](#finding) | [C855 v2 Part A](../../claims/Yin_C_G0855_v2.md#statement) | I checked the original-degree square norm floor for nontorsion units. |
| [Finding](#finding) | [C855 v2 argument](../../claims/Yin_C_G0855_v2.md#argument) | I checked the common disk, contour bound and reciprocal endpoint calculation. |
| [Finding](#finding) | [C855 v2 unit descent](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked the embedding multiplicities and degree change in (SC17) through (SC20). |
| [Finding](#finding) | [C855 v2 sources](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | I checked the retained capacity conventions and the nonreciprocal endpoint input. |
| [Finding](#finding) | [C858 v4 ratio](../../claims/Yin_C_G0858_v4.md#construction) | I compared (2) at root order two and levels two and three with v3. |
| [Finding](#finding) | [C858 v4 rank](../../claims/Yin_C_G0858_v4.md#rank-proof) | I compared the shifted recurrence and diagonal comparison with the argument given in v3. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the natural logarithm and Haar probability in the v1 preprint, section 1. |
| [Finding](#finding) | [Den09 U001 deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local one-variable deduction with leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) in the TIFR edition and its treatment of boundary zeros. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tag 09ED for residue Frobenius at a possibly ramified dyadic prime. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked (33) at degree $3d$ and measure $2\mu$. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | I used the nonreciprocal algebraic integer bound in section 5.1 (15) at the terminal unit. |
| [Finding](#finding) | [BR10 U002](../literature/BR10/Yin_U002.md#formal-hankel-rank) | I matched the one-letter formal matrix in Chapter 2 to the shifted series. |
| [Finding](#finding) | [Hun74 U005](../literature/Hun74/Yin_U005.md#torsion-and-invariants) | I checked the invariant factor convention after IV.6.12 on page 225. |
| [Finding](#finding) | [For19 edition](../literature/For19/readme.md#edition) | I checked the attribution of the integrated determinant to (1.7) in the edition note. |
| [Finding](#finding) | [R1255](Yin_R_G1255_v1.md#finding) | I checked the first cyclotomic weight and the original embedding convention under power loss. |
| [Finding](#finding) | [R3355](Yin_R_G3355_v1.md#finding) | I matched the v3 digest and inspected the checks on rotations, repeated residues, determinants and source passages. |
| [Finding](#finding) | [R3358](Yin_R_G3358_v1.md#finding) | I matched the v3 digest and checked the separate power hypotheses, contour limit and evidence boundaries. |
| [Finding](#finding) | [R3342](Yin_R_G3342_v1.md#finding) | I compared the v2 digest and the inspected truncation, range count and absorption. |
| [Finding](#finding) | [R3343](Yin_R_G3343_v1.md#finding) | I checked the matching v2 digest, total weight and single delay degree estimate. |
| [Finding](#finding) | [R3336](Yin_R_G3336_v1.md#finding) | I compared the earlier v1 digest and the coverage of the words and collapse. |
| [Finding](#finding) | [R3339](Yin_R_G3339_v1.md#finding) | I checked the v1 digest and the scope of the three-matrix calculation. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the scope of the original-degree unit bound and the inspected capacity identities. |
| [Finding](#finding) | [R1497](Yin_R_G1497_v1.md#finding) | I compared the recorded digest only and used no transfer of this verdict. |
| [Finding](#finding) | [R562 v1671](Yin_R_G0562_v1671.md#finding) | I checked the scope of the earlier strict pigeonhole count only. |
