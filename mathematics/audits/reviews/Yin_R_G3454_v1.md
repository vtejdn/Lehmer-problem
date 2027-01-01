---
author: Yin
---

# Independent review of relative cyclotomic products and integral ends in C1038 v4

## Finding

I found no mathematical gap in the [statement and complete argument of C1038 v4](../../claims/Yin_C_G1038_v4.md#statement).
For fixed $0<\mu<1/10$ and $0<\xi<1/4$, every sufficiently large even $d=2s$ and every integer $Z\ge 2H$ admit the asserted construction with arbitrarily large ramification index.
One polynomial serves all the monomials in (1) and all the unbounded tests in (2) and (3).
The favorable signed permutation in the proof of (1) may depend on the monomial and the order.
The products are relative to $K$ and the estimates concern one real embedding.
This finding covers an intermediate proof and makes no Task assessment.

I completed this review at 2027-01-01T20:55 UTC as an isolated Codex reviewer for Sheng Yin, the human record author.
I took no part in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1038_v4.md` with SHA-256 `062AA1AC0D1E0F06E5A3EE164925C92E967DF4191D02395FF25ED130DE3B3E0A`.
I formed my initial findings from the candidate and the mathematical bodies of its cited inputs with assessment histories and prior findings withheld.
I then checked the relevant decisions, earlier findings and local source evidence at their actual uses.
I received no proof-development discussion or author defense.

### The number and type of residues

The initial count is $\lceil H/2\rceil$ because the orders run over the odd integers.
The floor in $H$ changes the slack $s-\lceil H/2\rceil$ by $O(1)$ from $20d/\log d$, and $d/H$ and $\log d/\log H$ both tend to one.
The smallest power of two above $L$ satisfies $L<r\le 2L$, so $r+7L=o(H/\log H)$ and $4$ divides $r$ eventually.
Every odd order occurs in a finite field of characteristic two since some power of two is one modulo that order and the multiplicative group is cyclic.
Order one uses the identity.

Since $Q^2>H$, each order containing a prime $p>Q$ contains it once and has cofactor at most $H/Q<Q$.
These groups are disjoint from one another and from the orders divisible by a higher prime power above $Q$.
Making each group even with a second pure label costs one label for odd initial size and two for even initial size.
Writing $\pi(H)$ for the prime count, the binomial bound for the sum $\vartheta(H)$ of their logarithms gives $\pi(H)\le\sqrt H+2\vartheta(H)/\log H\le4H/\log H$ eventually.
This covers the stated cost of $8H/\log H$.
The reciprocal prime sum from $Q$ to $H$ is $O(\log\log H/\log Q)$ by summing the same bound on dyadic intervals.
Thus the whole population of these groups is $o(H)$ even including all the multiples already present.
Counting bases up to $\sqrt H$ and at most $\log_2 H$ powers per base bounds the extra duplicates by $O(\sqrt H\log H\cdot H/Q)$.
This and the $O(Q\log H)$ small prime labels are each $o(H/\log H)$.
Consequently the $D$ uncommitted identity labels exceed $10H/\log H$ eventually.

For the prefix, multiply the polynomial on the already chosen traces by $U^6U^{[2]}$.
In degree $j$ counted down from the leading term, the new unknown $b_j$ contributes $6b_j+b_j^2=b_j^2$ in characteristic two.
Any product with another positive degree uses only earlier unknowns.
Frobenius is bijective on the chosen finite field, so the first $L$ trace coefficients can all be set to zero.
Over its algebraic closure, each occurrence of a root $z+z^{-1}$ of $U$ contributes six copies of that trace and one of its square.
The representatives $z$ and $z^2$ realize these traces including the repeated root case $z=1$.
Only the resulting polynomial needs its coefficients in the chosen residue field.

### Assigning an arbitrary exponent vector

The signed group permits absolute entries followed by independent choices of signs.
For $j_o=1$ the initial product is empty.
For $j_o>1$, the inequality $A\le H/3<s$ ensures that a list without a repeated positive entry contains a zero.
Choose $b>0$ with a second copy if possible and otherwise use that zero as the spare entry.
Writing $b_o$ for the odd part of $b$, the order $t=j_ob_o$ is at most $H$ and $\gcd(t,b)=b_o$ because $j_o$ is odd.
The initial power therefore has order $j_o$ even when $j_o$ and $b_o$ share prime factors.
Using both duplicates with $b,b$ doubles the exponent without changing its odd order, and $b,0$ gives the original contribution.
In a large prime group a distinct pure label changes only the $p$ component, doubling its exponent or adding zero there.
This preserves its order even when $p\mid b$, and leaves an even number of unfilled positions in every group.
These choices cover both a single nonzero entry and full support.

At each choice of a block of four or seven, only $o(s)$ entries have been spent.
Seven equal entries supply either relation since the coefficients in (4) sum to zero.
Otherwise at least a constant multiple of $s$ distinct values remain.
Among the ordered pairs of distinct values at most $19(2H+1)$ have a difference of multiplicity below twenty.
Of the $\gg s^2$ remaining pairs, each has a difference with at least twenty representations.
Two disjoint representations of a frequent difference give the zero signed sum on four labels.
For (4) some second value $e'$ has at least two distinct first values $a',b'$ with frequent differences.
For either fixed difference each forbidden value eliminates at most two ordered pairs.
The second additional representation needs to avoid at most five values, so both can be taken disjoint from one another and from the first three values.
Then $a'-e'=c'-d'$ and $b'-e'=f'-g'$ give (4) with coefficient $-2$ at the squared representative.
This cancels the entire block for every choice of its trace, including trace zero.

Through the remaining duplicated orders only $o(H/\log H)$ entries are spent.
The number available thus exceeds $(t+1)/2$ for every odd $t\le H$.
Two lie in one sign class modulo $t$, and signs can make their sum zero there since the representatives agree.
This finishes the blocks whose products must be fixed before normalization.

### Removal and independent prime corrections

In a nonzero remaining list the entries divided by their current greatest common divisor $g$ have gcd one.
A deficient prime therefore removes at least one entry, and the original values retained are all divisible by $pg$.
If any positive value remains, the next gcd is at least $pg$ and at most $A\le H$.
Including a possible last removal to an all-zero list gives at most $1+\log_2 H$ removals.
The cost $O(\tau\log H)=O(H/\log^2 H)$ fits in $D$.
The discarded original values sit on identity labels and the previous blocks keep their original exponents.
An all-zero remainder fills every open position with zero.

Otherwise the final normalization leaves at least $\tau$ entries prime to each small odd prime.
Earlier selections for other primes cost at most $O(Q\log H)=o(\tau)$ in total.
For the maximal power $q\le Q$ of each such prime, some invertible class modulo $q$ still has at least $\tau/(2q)\gg\log^3 H$ entries.
This exceeds $\lceil\log_2 q\rceil$ and gives disjoint selections.

For $p>H/3$ the odd cofactor can only be one, so each group consists of two pure labels after augmentation.
Descending through these groups costs at most $8H/\log H$ entries in addition to the earlier $o(H/\log H)$.
Even for $p$ near $H$ more than $(p+1)/2$ entries remain when a pair is needed.
For $Q<p\le H/3$ the total cost is still $o(H)$, leaving more than $(p+1)/2$ at every choice.
Equality up to sign modulo $p$ suffices because the whole group uses the same primitive $p$ component.
No condition on the paired cofactors is needed beyond their size.

Every residual primary component now has order dividing the corresponding $q$, since the large primes were canceled and the larger prime powers already paired.
For the selected common unit residue $b$ and $l=\lceil\log_2 q\rceil$, the subset sums of the weights $2^i$ for $0\le i<l$ give every integer from zero through $2^l-1$.
The signed sums thus form a progression of step $2b$ invertible modulo $q$ and length at least $q$.
Each set of signs can cancel its own component without affecting another prime.
Raising the resulting identity to the final $g$ restores exactly the remaining original exponents.
This argument needs no inverse for $g$ modulo any order.

### The rational center and its margins

I checked the specialization of C1038 v3 with $p=3$, $m_0=2$, $b=s$ and its prefix length $K=L$.
The modulus is admissible eventually for every fixed $\xi>0$.
The prescribed reduction $X^s(X+X^{-1})^s$ is monic reciprocal of degree $2s$ with constant one.
The coefficient of $Y^{s-i}$ in a monic trace polynomial first contributes to $X^{2s-i}$ with multiplier one.
Successive subtraction over the integers and modulo two therefore gives an even integral prefix for $F_*$ and recovers the original integral prefix of $P_*$.
No particular integers are prescribed in v4.

I checked that the construction supplying this center allows its four additional reductions simultaneously.
The binomial bounds give enough primes in $(\log^2 d,8\log^2 d]$, and twice the product of the four selected primes is eventually at most $d^{\xi/16}$.
In the notation of v3 the rounding step for trace $i$ has size $im_1$, independent of the earlier coefficients.
The rounding error satisfies $Km_1/d^{1/2-7\xi/8}\le d^{-\xi/16}$.
The prime pairs in the high frequencies cancel the linear sums below $d^{2/3}$ and retain the quadratic weights by (7) of v3.
For the paired estimates, the omitted independent copies in a common stratum give the diagonal correction $\log n-\log k+3/2-\log\pi$ at fixed $k$ up to $o(1)$.
Here the chord scale is $\pi k/n$ and the mean of $\log|u-v|$ for two independent uniform points of $[0,1]$ is $-3/2$.
The doubly centered fourth moment has at most four surviving indices, and the independent projections use (8) of v3.
The union over pairs costs a summable multiple of $M^{-2}$ below $d^{2/3}$ with vanishing probability at each fixed pair, and $O(\log^4 d/d^{2/3})$ above.
The single sum and correction events leave probability at least $5/8$ before the vanishing losses.

The sine matrix in v3 has inverse norm $O(K^{-1/2})$, and the derivative perturbation after applying that inverse is $O(K/\sqrt d)=o(1)$ on the correction ball.
On a constant-sum slice of two neighboring free strata the motion of the corrected coordinates is $O(K/d^2)$ in norm over the slice.
The relative error in the controlling derivative is $O(K^{7/2}/d^2)=o(1)$, so the two main curvature terms have the same sign throughout.
The original product density and union over the possible adjacent pairs give the bound $O(d^3 A K^{1/4}\sqrt\lambda)$ in v3.
With $\lambda=(dA)^{-10r}$ at support $r$, summation costs $O(K^{1/4}/d)$.
This avoids assuming independence of the corrected angles.
The truncated variation bound for a reserved angle is uniform in its value, and the total weighted losses are $O((Kd^{-3/4}+K^2/d+K/\sqrt d)\log d)=o(1)$.
The resulting single and paired margins in (18) and (19) survive the rational approximation since its angular error is at most $\exp(-d^6)$ and the small-range divisor distances are at least $d^{-820}$.

For larger supports the C984 v4 estimate applies with its real parameter equal to $\mu$.
The signed Fourier sums of v3 cover all doubled frequencies needed through $2d^{140}$.
The angular perturbation preserves the first separation bound through $\exp(d^4)$ since its relative cost is at most $\exp(-d^6+O(d^5))$.
Beyond this range the height of each root of the rational center is $(d^9\log 3+\sigma)/d$ for exterior logarithm $\sigma$, and the logarithm of the multiplier in the logarithmic form estimate is $O(d^2\log d)$ using degree at most $d!$.
This fits the second separation bound.
For $jA\le d^{40}$ and support size $N$ between three and $200\log d$, the three distinct circle draws when the real label is unoccupied give the moment bound $O(d^{-3/2}\log^6 d)$ after removing coincidences.
When the real label is occupied the two remaining draws give $O(d^{-1}\log^4 d)$ with probability weight $N/s$.
For larger supports the first $\lfloor100\log d\rfloor$ absolute cosine means are bounded by $4/5$ conditionally.
The squared geometric sum then bounds the probability of the singular arc by $O(d^{-3/2}\log^6 d)$, giving relative error $O_\mu(d^{-1/2}\log^7 d)$ after separation and divisor summation.
For $jA>d^{40}$ the main term divided by the divisor count is at least a constant times $(jA)^{9/10}/d$, which dominates the separation costs in their respective ranges.
For the other one and two coordinate cases the factors converting the mean into the stated sums are $d$ and $d-2$.
Hence the center has the simultaneous coefficients $\mu/4$ in the single and paired bounds, $\mu/16$ beyond $\log M$ in the unequal case and $\sigma/(16d)$ multiplying $\varphi(j)\sum_i|a_i|$ in the monomial mean.
The proof of v3 supplies its own angles for every sufficiently large even degree.

### The two field extensions and the approximation

The finite field of the chosen coefficients has size $2^f$ with $f\ge2$.
A full Frobenius orbit of length $f$ exists since the union of fixed sets for the smaller positive powers has size at most $\sum_{i=1}^{f-1}2^i<2^f$.
Coprimality permits lifting its irreducible polynomial with the four congruences and negative constant term.
The positive real root has degree $f$ by monicity and irreducible reduction.
At every place above two its residue has degree $f$, so the local degree sum forces one place with ramification index one.

There are arbitrarily large integral $e$ satisfying the displayed strict bound since $c_*$ is fixed before $e$.
The congruences for $c,b$ are compatible with evenness and arbitrarily large nonnegative choices.
The second polynomial has opposite signs at zero and one.
At each place above two its root $\varpi$ is integral and reduces to zero.
Both intermediate terms then have valuation greater than one, forcing $e v(\varpi)=1$.
Every local ramification index above two is divisible by $e$ and the residue degree is at least $f$.
The local degree sum and the upper bound $ef$ on the global degree force equality, uniqueness of the place and full degree in each step of the tower.
The constant term makes $\varpi$ a unit at every other finite place.

At $q_i$ the first defining polynomial has value zero and derivative one at zero modulo $q_i$.
The second has value $1+c+b-2\equiv0$ and derivative $e+2c+b\equiv1$ at one.
For either polynomial $D$ the next digit $h$ changes $D(t)$ by $hq_i^nD'(t)$ modulo $q_i^{n+1}$ at stage $n\ge1$.
This uniquely lifts both roots into $\mathbb Q_{q_i}$.
The second polynomial is minimal over $K_0$ by the degree equality, so the second lift extends the first embedding.
The image contains $\mathbb Q$, giving completion $\mathbb Q_{q_i}$ and residue field $\mathbb F_{q_i}$.

The zero residue prefix permits $H_0$ to have the exact first $L$ coefficients of $F_*$.
In (5) both the denominator term and $2V$ start below that prefix.
The coefficient of $Y^{s-r}$ has valuation $-1/e$ since $\varpi F$ reduces to $-\bar H_0$.
Triangularity gives the same first failure at $X^{2s-r}$ in $P$, and all coefficients are integral away from two.
At the four chosen places every residual difference below the prefix can be divided by two in the prime field and realized by simultaneous integer congruences for $V_0$.
Writing $Q_0=\prod_i q_i$, the rounding step for the free coefficients of $F$ is $2Q_0\varpi^T$.
It preserves the finite reductions and yields errors at most $Q_0\varpi^T$ at the real embedding with integer multipliers of size $O(\varpi^{-T})$.
For fixed $d$ the simple real traces of the center lie off $\pm2$.
The nonzero derivatives of $F_*$ there give disjoint sign changes within $O(\varpi^T)$, and the inverse trace maps have bounded derivatives on these fixed neighborhoods.
This preserves the root signature and eventually the strict inequality $|\nu-\mu|<1/d$.

### Galois action after changing the base field

At each chosen place the reduction separates all $2s$ roots because distinct traces give disjoint pairs and none is a branch trace.
In the finite Galois splitting extension, surjectivity from the decomposition group gives a lift of the $q_i$ power map over the degree one residue field.
The action on reduced roots determines the actual permutation even if the place ramifies.
An $s$-cycle and an $(s-1)$-cycle give transitivity on pairs and transitivity of a point stabilizer on the complement.
In the third type the lengths beside the quadratic are $s-2$ for odd $s$ and $1,s-3$ for even $s$.
An odd common multiple isolates a transposition in the projection, so double transitivity gives every transposition.
At the fourth prime the remaining long degree $h$ is $s-1$ for even $s$ and $s-2$ for odd $s$.
An element of this odd degree has degree one over its trace field since that degree divides $h$ and is at most two.
Thus the $h$th power fixes both members throughout that orbit and any extra split linear pair, reversing just the nonsplit linear pair.
Conjugation supplies the entire inversion kernel.
This proves the full signed action directly over $K$ without assuming the rational splitting field stays disjoint from $K$.

Transitivity on roots gives irreducibility and excludes torsion roots by the exterior modulus.
Dividing a torsion relation by its image under the inversion at a nonzero entry would make $x_i^{2a_i}$ torsion.
This excludes every nontrivial torsion monomial, including the quotient of two distinct roots from different pairs and the square from a single pair.
Consequently the images of each root stay distinct under every common nonzero integer power, including negative powers, and the orbit degree stays $d$.

### Precision at the place above two

I used $v(2)=1$ at a fixed extension of the unique place of $K$ above two.
For $v(y)<0$ the leading term of $H_0(y)$ has strictly least valuation.
Subtracting $(s-r)v(y)$ from the lower bound $1+(s-L-1)v(y)$ for $v(2V(y))$ gives the inequality before (6).
If the two valuations in $y^r-\varpi^{-1}$ differ, their minimum is at most $rv(y)$, strictly below $1+(r-L-1)v(y)$.
Hence $v(y)=-1/(er)$ and
$$
 v(\varpi y^r-1)\ge 1+1/e-(r-L-1)/(er)\ge1.
$$
Replacing each factor belonging to a trace of negative valuation by $1-Y/y$ gives an integral polynomial reducing to the monic product over the integral traces.
It and $\varpi F$ are scalar multiples with minimum coefficient valuation zero.
The scalar is a unit, so comparison of degrees gives exactly $r$ traces of negative valuation and comparison of roots gives the prescribed residue multiset with multiplicities.

For a trace with $v(y)<0$, the inverse roots have opposite nonzero valuations and the smaller valuation is $v(y)$.
For two such traces (6) gives $v((y/y')^r-1)\ge1$.
The ratio reduces to one since $r$ is a power of two.
If the difference of the ratio from one had valuation strictly between zero and $1/r$, its $r$th power would be the unique term below valuation one in the binomial difference because all intermediate coefficients are even.
Thus $v(y/y'-1)\ge1/r$.
In $y-y'=(x-x')(1-1/(xx'))$ the second factor is a unit and $v(x')=v(y')$.
The same relative bound holds for $x/x'$.
A zero signed sum lets one divide every representative of negative valuation by a common one, so even large positive or negative exponents preserve precision $1/r$ in their product.

For an integral trace, $v(y^r-\varpi^{-1})=-1/e$ gives $v(H_0(y))\ge1+1/e$ and the inverse roots are units.
Reduction of the quadratic permits either specified orientation, with both roots reducing to one at residue trace zero.
The distinct reductions of the roots of $X^t-1$ for odd $t$ give a unique odd order lift $\zeta_z$.
A common odd multiple proves uniqueness across orders and multiplicativity.

The degree of $z$ over the residue field of $K_0$ is at most $2(s-r)$ by the trace polynomial and the quadratic.
A monic lift of its minimal polynomial splits into integral roots in a finite extension and reduction of that factorization supplies $w$ with residue $z$.
Every strictly positive valuation in $K_0(w)$ is at least $1/(2fs)$ by the degree bound.
For $t$ the order of $z$, all factors of $w^t-1$ except $w-\zeta_z$ are units, giving $v(w-\zeta_z)\ge1/(2fs)$ also when the difference vanishes.

In the expansion of $H_0$ at $u=w+w^{-1}$, the multiplicity $m$ of the residue specifies the first unit coefficient.
If $0<v(y-u)<1/(2fs^2)$, its term has valuation $mv(y-u)<1/(2fs)$.
Earlier terms have valuation at least $1/(2fs)$ and later ones strictly exceed $mv(y-u)$.
This contradicts the lower bound for $H_0(y)$, and equality $y=u$ already meets the required precision.
For $z\ne1$, the factor $1-1/(xw)$ is a unit since $z^2\ne1$, giving (7) by comparison with $w$.
For $z=1$ the expansion at $2$ has coefficients in the unramified field $K_0$ at two, so the same comparison gives $v(y-2)\ge1/s$.
The equality $y-2=(x-1)^2/x$ gives $v(x-1)\ge1/(2s)$.
The precision for unit roots is independent of the ramification index $e$.

### Relative integrality and the length comparison

Integer powers preserve a unit congruence of positive precision by the geometric sum and inversion.
The signed action realizes the residue assignment at the chosen place, with the nonunit contribution close to one and the unit contribution close to the multiplicative lift of exact order $j_o$.
If $j/j_o=2^k>1$, a primitive multiplier of that order has difference from one of valuation $1/2^{k-1}$.
Indeed for $n=2^{k-1}$ the extreme terms in $(1+X)^n+1$ must tie at its positive-valuation root, covering $n=1$ as well.
Since $j\le Z$, adjoining this multiplier keeps precision at least $c_*$ and gives exact order $j$.
For odd $j$ no multiplier is needed.
One linear factor at the favorable unit thus has valuation at least $c_*$ and the others have nonnegative valuation.

At any assignment there are just $r$ contributions of possible magnitude at most $A/(er)$ to the valuation of the monomial.
Every cyclotomic factor therefore has valuation at least $-\varphi(j)A/e\ge-Z/e$.
There are $2^s s!$ group elements, so the product has valuation at least $c_*-2^s s!Z/e>0$.
Its invariance puts it in $K$, where the unique place over two suffices.
Away from two the roots are units by the monic equation with constant one, and cyclotomic coefficients are integral.
The product on distinct conjugates is invariant as well, and raising it to the stabilizer order gives the full product.
Dividing valuations by that positive integer preserves the conclusions.

For one or two occupied entries the signed group covers the roots or the ordered pairs of roots from distinct inverse pairs with constant multiplicity.
The homogeneous multiplier $y^{w\varphi(j)}$ has total product one by pairing inverses.
The same integrality argument therefore covers the products underlying $W_j$ and $B_j$ in their stated finite ranges.
For $jA\le H$ both indices $j,2j$ have the required odd part and satisfy the full bound at $Z=2H$.
For a root coordinate of exponent one, the product over roots equals the product of $P$ on primitive nodes since the degree is even.
The minus binomial uses indices dividing its exponent $n$, and the plus binomial uses $2j$ with $j\mid n$ and $n/j$ odd.
This proves both complete readings by multiplication through $H$.

With $k=s-L$, a denominator would leave a nonzero scaled trace reduction of degree at most $k-1$.
An integral primitive product forces at least one zero for each distinct order after removing the residue characteristic.
Equal traces force equality or inversion of the roots, hence equality of their orders.
At length $2k-1$ either single sign gives $k$ distinct stripped orders at two and at least $k$ at every odd prime.
This contradicts the degree bound and verifies the leading constant comparison because $(2k-1)/d$ and $H/d$ tend to one.
The argument uses individual primitive integrality and requires no division of integral complete readings.

### Uniformity at the one real embedding

Fix $d,\mu,\xi,Z$, the field and the auxiliary choices before sending $T$ to infinity.
The rational center and the varying polynomial each have the full signed action over their respective base fields.
I matched the exterior roots and the nearby oriented circle roots.
This compares two means on the same set of signed assignments, since the restrictions to the field of a monomial have equal multiplicities.

At every embedding of $K$, (5) and the integer rounding bound give coefficient sizes at most $\exp(O(T))$.
Dividing the monic equation of a root of modulus above one by its modulus to the power $d-1$ bounds that modulus by the sum of the lower coefficient moduli.
At the finite places the absolute logarithmic height receives at most $(\log 2)/(er)$ from two and zero elsewhere, using local degree weights summing to the global degree.
Thus each absolute height is $O(T)$, and at each $T$ the field generated by the logarithm arguments has degree at most $ef\,d!$.
The estimate needs only a uniform degree bound as the splitting field varies.

For a divisor $l\mid j$ write $R=jA$ and consider one image $Y'$.
With nonzero exterior exponent, removing the larger modulus leaves a distance between $1-e^{-\mu/2}$ and two.
Otherwise the circle logarithms with coefficients $la_i$ up to signs and permutation, corrected by $-2k\log(-1)$, give a purely imaginary form $\Lambda$ of modulus at most $\pi$.
It is nonzero since $(Y')^l\ne1$, and $|2k|=O_d(R)$.
The arguments differ from zero and one and the theorem permits $-1$.
In the Wus02 normalization each modified argument height is $O(T)$ and division by the gcd of the integer coefficients only reduces the logarithmic size bound $O_d(\log(2R))$.
With at most $s+1$ logarithms and bounded degrees the theorem constant is bounded for the fixed data.
The chord inequality $|1-e^\Lambda|\ge 2|\Lambda|/\pi$ gives (8) together with the upper bound two.
For the fixed rational center the same argument gives the exponent bound with $T=1$.

Möbius inversion of $X^j-1$ supplies the coefficient $\sum_{l\mid j}\mu_{\rm M}(j/l)l=\varphi(j)$ in (9).
Dividing its error by $A\varphi(j)$ costs at most a constant times
$$
 T^{s+1}\log(2R)\frac{\tau(j)^2}{R}
 \ll T^{s+1}\log(2R)R^{-98/100}.
$$
Here $\varphi(j)\ge j/\tau(j)$ since each factor $p/(p-1)$ is at most two.
The bound $\tau(j)\ll j^{1/100}$ follows by bounding $(b+1)/p^{b/100}$ separately at the finitely many primes below $2^{100}$ and using $b+1\le 2^b$ for the others.
The last expression tends uniformly to zero above $T^{4(s+3)}$ since the power loss at that endpoint exceeds $s+1$ and the logarithm times the negative power decreases eventually.
The mean of $\log^+|Y'|$ is $\nu\sum_i|a_i|/(2s)$ by the uniform coordinate and sign at the exterior pair.
As $d$ is fixed, $\nu>\mu/2$ and $\sum_i|a_i|\ge A$, this gives (2) in the large range.
The single sum multiplies the mean by $d$, and $d(d-2)$ ordered choices with divisor $d$ give multiplier $d-2$ for the paired sum.
The homogeneous factor has mean logarithm zero by inversion.
This gives the leading terms $\nu u\varphi(j)$ and $(1-1/s)\nu(u+w)\varphi(j)$ with uniform relative errors tending to zero.
For $j=1$ in the large paired range $M$ tends uniformly to infinity, so $\log M=o(M)$ suffices for the additional bound.

For $R\le T^{4(s+3)}$, (8) at the center bounds each circle distance below by $(2R)^{-C}$ for a fixed $C$.
The change in angle is $O(R\varpi^T)$ even for full support because $s$ is fixed.
It is eventually less than half that lower bound throughout the range.
The change in each log distance is consequently $O(R(2R)^C\varpi^T)$.
With an exterior exponent the leading logarithm changes by $O(R\varpi^T)$ and the residual distance stays bounded away from zero with the same bound on its change.
At most $j\le R$ divisor terms and the fixed normalization factors leave a uniform $o(1)$.
Eventually $\nu\le2\sigma$, so the center margin in (2) is at least $\sigma\varphi(j)\sum_i|a_i|/(32d)$ before this error.
The margins in (3) are at least $\mu u\varphi(j)/8$, $\mu M\varphi(j)/8$ and $\mu M/32$ respectively.
All have a positive lower bound at fixed data.
One sufficiently large $T$ therefore works in both ranges, including order one and the equality case $u=w$ wherever asserted.

Adding the inverse pairs to $dB_j(u,w)$ contributes $W_j(u+w)$ to the primitive increment.
At unequal powers the identical indices add $W_j(|u-w|)$ as well.
At equality the discriminant omits those indices.
These positive increments imply the stated numerical comparisons and strict growth under a further nontrivial common power by summing over divisors.
Nontorsion excludes vanishing distances in every retained product.

### Evidence and limits

I matched the six directly cited Claim versions to their selected decisions and checked the scopes of the earlier findings listed below.
For each version the bytes preceding the separator before the assessment history agree with the digest in both of its cited reviews.
R3419 limits the comparison for general integer inputs to pairwise independence across inverse pairs.
The inversion identity used in v4 is independent of that comparison.
The signed action proves joint independence for the actual constructed list.
R2710 records a conditional review of an earlier example with clustered angles.
C1038 v3 supplies the list and the hypotheses needed for the cited arguments on that list.

I accept the stated external inputs at the scopes recorded in the local inspections.
Mil22 in the 2022 Kea Books edition supplies the finite field facts on pages 65–66 and the characteristic zero splitting field and orbit facts in Chapters 2 and 3.
The Stacks Project tags 00GQ, 09EC, 09ED and 09E8 apply to the integral inclusions of integer rings, the local discrete valuation rings and the finite separable or Galois extensions used here.
The normalized valuation and absolute height agree with BGH21 v5 and Smy08 v2.
I used the primitive factorization in Bel17 and the ordered product conventions in Smy08 and JT26.
The root sum in the Den09 inspection follows from Hay59, Part I, (1.2), with Haar probability measure as in Den09.
I used the Baker–Wüstholz bound as stated in Wus02, Section 5, pages 5–6.
I checked the recorded statements, conventions and applications without rereading the external originals or auditing the original proof of the logarithmic form theorem.

With natural logarithms the total measure includes the logarithm of the absolute leading coefficient and every exterior root with multiplicity.
The centered Jensen formula allows the circle roots.
At this embedding the polynomial is monic with one exterior root, so $m(P)=\nu$ can approach zero by first choosing $\mu$ and then taking sufficiently large even degrees.
The coefficient of negative valuation persists, the field varies, and the proof gives neither rational integrality of the relative products nor simultaneous size control at the other embeddings.
It gives no estimate removing the cost of the leading coefficient for a primitive integer polynomial.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope of the construction](../../claims/Yin_C_G1038_v4.md#origin) | I checked which features of the two earlier constructions are combined. |
| [Finding](#finding) | [C1038 v4](../../claims/Yin_C_G1038_v4.md#statement) | I checked all parameters, the simultaneous assertions (1) through (3), the degree statements and the cutoff comparison. |
| [Finding](#finding) | [Residue counts](../../claims/Yin_C_G1038_v4.md#labels) | I checked disjointness, parity, all three costs and the available identity labels. |
| [Finding](#finding) | [Trace prefix](../../claims/Yin_C_G1038_v4.md#prefix) | I checked the triangular Frobenius equations and the representatives of every trace with multiplicity. |
| [Finding](#finding) | [Exponent assignment](../../claims/Yin_C_G1038_v4.md#balance) | I checked the initial exact order, both block relations and the remaining duplicated orders. |
| [Finding](#finding) | [Prime corrections](../../claims/Yin_C_G1038_v4.md#corrections) | I checked adaptive removal, disjoint selections, descending pairing, sign choices and restoration of the gcd. |
| [Finding](#finding) | [Field construction](../../claims/Yin_C_G1038_v4.md#field) | I checked the two degrees, ramification, real roots and the four local embeddings. |
| [Finding](#finding) | [Approximation and action](../../claims/Yin_C_G1038_v4.md#approximation) | I checked the common prefix, denominator, real perturbation, reductions, group and power degrees. |
| [Finding](#finding) | [Finite precision](../../claims/Yin_C_G1038_v4.md#valuations) | I checked the root count, (6), the ratios and (7) for both kinds of unit trace. |
| [Finding](#finding) | [Relative products](../../claims/Yin_C_G1038_v4.md#products) | I checked the favorable conjugate, total valuation, stabilizers and single, paired and complete products. |
| [Finding](#finding) | [Uniform estimates](../../claims/Yin_C_G1038_v4.md#transfer) | I checked heights, logarithmic forms, inversion, the two ranges, averaging and the discriminant and resultant consequences. |
| [Finding](#finding) | [Arithmetic scope](../../claims/Yin_C_G1038_v4.md#limits) | I checked the limiting order and the restriction to one embedding and relative products. |
| [Finding](#finding) | [C1038 v3](../../claims/Yin_C_G1038_v3.md#statement) | I checked the rational center with prime three, modulus two, the specified reduction and both uniform margins. |
| [Finding](#finding) | [C1038 v3 reductions](../../claims/Yin_C_G1038_v3.md#local) | I checked the trace coordinate change and all four patterns for both parities. |
| [Finding](#finding) | [C1038 v3 moments](../../claims/Yin_C_G1038_v3.md#density) | I checked the allowed rounding error and the two frequency ranges giving the center. |
| [Finding](#finding) | [C1038 v3 selection](../../claims/Yin_C_G1038_v3.md#sampling) | I checked the paired and single estimates and their joint probability. |
| [Finding](#finding) | [C1038 v3 equalities](../../claims/Yin_C_G1038_v3.md#correction) | I checked the invertibility and size of the exact correction. |
| [Finding](#finding) | [C1038 v3 separation](../../claims/Yin_C_G1038_v3.md#separation) | I checked the curvature bound and summation over all supports. |
| [Finding](#finding) | [C1038 v3 stability](../../claims/Yin_C_G1038_v3.md#stability) | I checked the losses after correction and the margins in (18) and (19). |
| [Finding](#finding) | [C1038 v3 rational realization](../../claims/Yin_C_G1038_v3.md#mesh) | I checked the prefix, four preserved reductions, trace gaps and signed group. |
| [Finding](#finding) | [C1038 v3 estimates](../../claims/Yin_C_G1038_v3.md#transfer) | I checked the uniform range, the common embedding mean and the constants used at the center. |
| [Finding](#finding) | [C1038 v1](../../claims/Yin_C_G1038_v1.md#statement) | I checked the definitions of the cyclotomic products and the precise numerical comparisons (1) through (3). |
| [Finding](#finding) | [C1038 v1 inversion](../../claims/Yin_C_G1038_v1.md#inversion) | I checked the primitive expansion, the removed indices and strict growth under common powers. |
| [Finding](#finding) | [C910 v22](../../claims/Yin_C_G0910_v22.md#statement) | I checked the reciprocal class and the unrestricted coefficient row of (4) with prefix length L. |
| [Finding](#finding) | [C910 v22 reduction](../../claims/Yin_C_G0910_v22.md#nodes) | I checked odd order lifting and the effect of trace identification in characteristic two. |
| [Finding](#finding) | [C910 v22 degree count](../../claims/Yin_C_G0910_v22.md#necessity) | I checked the reduced degree at a denominator with an integral prefix. |
| [Finding](#finding) | [C910 v22 tower](../../claims/Yin_C_G0910_v22.md#ramification) | I checked the monic lift and the general ramified polynomial with constant term of absolute value two. |
| [Finding](#finding) | [C910 v22 cutoff](../../claims/Yin_C_G0910_v22.md#prefix) | I checked the counts after stripping either single sign. |
| [Finding](#finding) | [C910 v22 binomials](../../claims/Yin_C_G0910_v22.md#complete) | I checked the two primitive factorizations and the direction used for integrality. |
| [Finding](#finding) | [C910 v18 prime bound](../../claims/Yin_C_G0910_v18.md#small) | I checked the dyadic upper estimate for the sum of prime logarithms. |
| [Finding](#finding) | [C910 v18 lifting](../../claims/Yin_C_G0910_v18.md#local) | I checked the digit congruence with a unit derivative for each defining polynomial. |
| [Finding](#finding) | [C910 v18 dyadic roots](../../claims/Yin_C_G0910_v18.md#unbounded) | I checked the binomial valuation for each required power of two including order two. |
| [Finding](#finding) | [C1036 v9 measure](../../claims/Yin_C_G1036_v9.md#statement) | I checked the natural logarithm, leading coefficient, multiplicities and circle zeros. |
| [Finding](#finding) | [C1036 v7 places](../../claims/Yin_C_G1036_v7.md#places) | I checked the local degree sum, valuation normalization and invariance under field extension. |
| [Finding](#finding) | [Mil22 finite fields](../literature/Mil22/readme.md#finite-fields) | I checked the finite fields, multiplicative orders and power automorphisms in Propositions 4.19 and 4.20. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the factorial degree bound, fixed field and identification of orbits with conjugates. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the degree sum and the hypotheses for lifting residue Frobenius in the splitting field over K. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#the26b-u002) | I checked lying over for the injective integral extensions needed to compare algebraic numbers. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree weights, finite valuations and the leading term of the primitive minimal polynomial. |
| [Finding](#finding) | [Wus02 U001](../literature/Wus02/Yin_U001.md#logarithmic-form) | I checked the allowed logarithms, field degree, two modified heights and nonzero form in (8). |
| [Finding](#finding) | [C984 v4 hypotheses](../../claims/Yin_C_G0984_v4.md#statement) | I checked the signed mean estimate used in the rational center with its real parameter set to the prescribed measure. |
| [Finding](#finding) | [C984 v4 large range](../../claims/Yin_C_G0984_v4.md#large) | I checked domination of the two separation bounds by the main term. |
| [Finding](#finding) | [C984 v4 moments](../../claims/Yin_C_G0984_v4.md#moments) | I checked the distinct draws, occupancy of the real position and long products of cosines. |
| [Finding](#finding) | [C984 v4 logarithm](../../claims/Yin_C_G0984_v4.md#singularity) | I checked the radial cutoff, exceptional arc estimate and resulting uniform error. |
| [Finding](#finding) | [C984 v5 finite fields](../../claims/Yin_C_G0984_v5.md#approximation) | I checked the full orbit count and trace perturbation used by the rational construction. |
| [Finding](#finding) | [C984 v5 large exponents](../../claims/Yin_C_G0984_v5.md#separation) | I checked the dependence on the number of logarithms, field degree and root heights at the rational center. |
| [Finding](#finding) | [C1036 v3 binomial bounds](../../claims/Yin_C_G1036_v3.md#primes) | I checked the prime logarithmic weights used in both prime counts. |
| [Finding](#finding) | [C904 v275 local degrees](../../claims/Yin_C_G0904_v275.md#layers) | I checked the contribution of the ramification index and residue degree in (16). |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the conversion from prime ideal order to the valuation giving the rational prime value one. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the primitive product definition, integrality, degree and divisor factorization. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm conventions. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the one variable formula from the centered Jensen identity. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with zeros on the boundary. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the ordered product for the absolute discriminant of a monic polynomial. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic resultant product with every cross pair counted. |
| [Finding](#finding) | [R3421](Yin_R_G3421_v1.md#finding) | I matched the reviewed C1038 v3 body and the scope of the prescribed congruences and inequalities. |
| [Finding](#finding) | [R3424](Yin_R_G3424_v1.md#finding) | I matched the C1038 v3 body and the checks of the rational mesh, signed action and all supports. |
| [Finding](#finding) | [R3418](Yin_R_G3418_v1.md#finding) | I matched the C1038 v1 body and the scope of the primitive inversion. |
| [Finding](#finding) | [R3419](Yin_R_G3419_v1.md#finding) | I matched the C1038 v1 body and checked the limitation on the comparison for integer inputs. |
| [Finding](#finding) | [R3448](Yin_R_G3448_v1.md#finding) | I matched the C910 v22 body and the scope of the ramification and node arguments. |
| [Finding](#finding) | [R3449](Yin_R_G3449_v1.md#finding) | I matched the C910 v22 body and checked the distinction between primitive and complete products. |
| [Finding](#finding) | [R3422](Yin_R_G3422_v1.md#finding) | I matched the C910 v18 body and checked the scope of the prime and lifting calculations. |
| [Finding](#finding) | [R3427](Yin_R_G3427_v1.md#finding) | I matched the C910 v18 body and the scope of the dyadic calculation. |
| [Finding](#finding) | [R3408](Yin_R_G3408_v1.md#finding) | I matched the C1036 v7 body and the reviewed scope of the local contributions. |
| [Finding](#finding) | [R3417](Yin_R_G3417_v1.md#finding) | I matched the C1036 v7 body and the reviewed scope of height invariance. |
| [Finding](#finding) | [R3404](Yin_R_G3404_v1.md#finding) | I matched the C1036 v9 body and the review of the one variable convention. |
| [Finding](#finding) | [R3405](Yin_R_G3405_v1.md#finding) | I matched the C1036 v9 body and the review of the Jensen input. |
| [Finding](#finding) | [R2709](Yin_R_G2709_v1.md#finding) | I checked the range and the hypotheses of the reviewed uniform monomial estimate. |
| [Finding](#finding) | [R2710](Yin_R_G2710_v1.md#finding) | I checked the conditional scope of the earlier rational example and the separation argument used in C1038 v3. |
