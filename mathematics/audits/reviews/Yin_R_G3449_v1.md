---
author: Yin
---

# Independent review of the primitive resultant tests in C910 v22

## Finding

I find the full argument valid for both polynomial classes, including the converses, the sharp prefix lengths in their stated ranges and the comparison with complete products.
I reviewed the working file [C910 v22](../../claims/Yin_C_G0910_v22.md#statement) for Sheng Yin at 2027-01-01T20:27 UTC.
Its SHA-256 was `5A84DEB5790739A91CEB8C3CBEA79B01CEDEBC746CA74B787C4117A09A1C4017`.
I was the delegated reviewer in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the relevant input decisions, source evidence and earlier findings at their actual interfaces.
The conclusion concerns this intermediate result alone.

### Reduction and the free coefficients

For $0\le i\le s$, the coefficient of $X^{2s-i}$ in the reciprocal class is
$$
\sum_{a=0}^{\lfloor i/2\rfloor}\binom{s-i+2a}{a}[Y^{s-i+2a}]F.
$$
The term with $a=0$ gives the unit diagonal and all others involve earlier coefficients.
This proves the assertion about the prefix, preserves the coefficient field and gives equivalence of integrality at every finite prime.
The free powers of $Y$ run from $0$ through $k-1$ in either class.

In the reciprocal product each inverse pair contributes the square of its trace value since the monomial factors cancel.
At orders one and two the factors are $F(2)$ and $(-1)^sF(-2)$ respectively.
An integral square has an integral square root by transitivity of integrality, even when the entries initially lie in $\mathbb C$.
This also covers zero.

The inclusion of integer rings in a finite extension is injective and integral, so a prime extends to a common field of the nodes.
Writing $t=p^a m$ with $p\nmid m$, reduction kills the $p$-part and is bijective on all $m$-th roots since $X^m-1$ has simple reduction.
It preserves their orders, and multiplication by a primitive $p^a$-th root gives the required lifts.
The equation $Z^2-xZ+1=0$ identifies exactly an inverse pair for each trace $x$, allowing a repeated root even in characteristic two.
Thus distinct reduced orders stay disjoint and the $p^f$-power orbit closes exactly at the first return to the root or, for traces, to either member of the pair.
The lengths at $m=1$ and at $m=2$ for odd $p$ are one.

At a denominator prime, scaling by the inverse of a coefficient of least valuation leaves a nonzero reduction of degree at most $k-1$.
The scaled product on each nonempty group has positive valuation or vanishes, and every factor is integral there.
One zero per reduced order therefore forces its entire orbit over the actual residue field.
Counting each reduced order once gives (7), independently of the ramification.
This proves sufficiency of (2) and the algebraic case of (3).

Under (3) there are at least $k$ distinct groups before reduction.
For complex inputs the fixed leading terms and the unsquared observations are algebraic.
Over $\overline{\mathbb Q}$ the highest parts in the $k$ remaining variables are products of evaluation forms.
Modulo the other relations $I$, multiplication by $U$ maps the quotient by $(I,V)$ onto the kernel of reduction from the quotient by $(I,UV)$ to that by $(I,U)$.
The dimension inequality thus needs no injectivity.
Splitting ends with one evaluation per group, giving a nonsingular Vandermonde matrix even for a singleton group or $k=1$.
The homogeneous quotient has dimension at most the product of the chosen group sizes.
Replacing leading relations by the actual ones lowers the residual degree, so representatives of a homogeneous basis still span after specialization, including at zero observations.
The evaluation image is finite dimensional over $\overline{\mathbb Q}$ and the powers of each coordinate are linearly dependent there.
All coefficients consequently lie in one number field.

### Realization at a prescribed prime

For $f>1$ the first $f-1$ positive Frobenius powers fix altogether at most $\sum_{i=1}^{f-1}p^i<p^f$ elements of $\mathbb F_{p^f}$, including when $p=2$.
A full orbit supplies an irreducible of degree $f$, and a linear polynomial suffices for $f=1$.
A negative constant term in the monic lift guarantees a positive real root, and monic rational factors would reduce to factors of unchanged degree.
At every prime of $K_0$ above $p$ the residue of that root already has degree $f$.
The sum of the local degrees is $f$, forcing a single prime of ramification index one.

With $v(p)=1$, either proposed choice of $\pi$ gives $v(\pi)=1/e$.
For the more general polynomial the reduction forces positive valuation, the intermediate terms then have valuation greater than one and the constant term has valuation one.
At other primes a positive valuation would contradict the unit constant term.
At each prime of $K$ over $p$ the ramification index is divisible by $e$ and the residue degree is at least $f$.
Their product already reaches the upper bound $ef$ on the global degree, proving uniqueness and both equalities.
The converse realizes the specified data in the chosen ambient coefficient field.
Realizability inside every prescribed number field lies outside the assertion.

Each chosen orbit contributes its minimal polynomial to $\bar B$, of total degree $l=d_{p,f}(\mathcal T)<k$.
For every prolongation, every group of order $t$ maps onto the corresponding reduced group, so some $x$ in it gives $v(B(x))>0$.
This valuation is measured on $K_0(x)$ of degree at most $f\varphi(t)$, even after adjoining $\pi$.
Hence it is at least $1/(f\varphi(t))$, allowing infinity.
The term $pU(x)$ has valuation at least one, so it preserves the lower bound $1/(f\varphi(t))-1/e$ at that node and $-1/e$ at the others.
The product bound is strictly positive since $\lvert S_t\rvert\le\varphi(t)$ and $e>2f\varphi(t)^2$.
This counts the original nodes even when reductions repeat.
All evaluations are integral away from $p$.

The inequality $s-l>j$ leaves the first $j$ coefficients below the leading term of $D$ available for successive integral solution of the prefix equations in $BD$.
The terms $B/\pi$ and $pU$ have degree below $k$ and $\pi F$ reduces to $\bar B$, so the coefficient at index $l$ has valuation exactly $-1/e$.
This works for any prescribed rational integer prefix, including $j=0$ and $j=s-1$ when the test fails.
The empty test uses $B=1$.
A sufficiently large integer constant in $U$ dominates the other summand on the closed disk of radius two and excludes every torsion root in either class.
For failure of (3), a common multiple of the multiplicative orders of $p$ modulo the reduced orders greater than one makes every orbit length one.
One may take $f=1$ if there are no such orders.

### Rational sharpness and the three prefixes

For a positive even common multiple $m$, the value $\Phi_m(m)$ exceeds one by the root product for $m>2$ and equals three for $m=2$.
Since $\Phi_m(0)=1$, every prime divisor $p$ is odd and prime to $m$.
Separability and the divisor factorization give order exactly $m$ for the residue of $m$.
The unit derivative lifts all powers of that residue uniquely to $m$-th roots, preserving orders by uniqueness at each divisor.
Thus all nodes lie in $\mathbb Z_p$ in this realization.
Approximating the product of one linear factor per group modulo $p^M$ gives valuation at least $M-1$ at the selected node of each group after division by $p$.
The other valuations are at least $-1$, giving total at least $M-\lvert S_t\rvert>0$.
Galois invariance in the cyclotomic splitting field gives rationality.
Integrality at $p$ and the absence of other denominators give integer products.
Monicity of $B$ gives exact denominator $p$ at index $l$, and triangularity preserves the prefix and least denominator for $P$.
The constant perturbation again excludes torsion and works even with no groups.

At two all three reduced sets consist of the odd integers through $H$.
At odd $p$ put $A=\{1\le n\le H:p\nmid n\}$.
The three sets are $A$, $2A$ and $A\cup 2A$, with intersection of the first two of size $\lfloor H/2\rfloor-\lfloor H/(2p)\rfloor$.
Each set has size at least $H-\lfloor H/p\rfloor\ge\lceil H/2\rceil$.
The minimum is therefore $\lceil H/2\rceil$, giving $2k-1$ even at $k=1$, with $H=0$ failing.
Before reduction the union has $3a$ groups at $H=2a$ and $3a+2$ at $H=2a+1$.
The first index with at least $k$ groups is $\lfloor(2k+1)/3\rfloor$ for the union and $k$ for either sign alone.
Below these indices the rational construction applies.

At these indices $H\le k\le2H$, and $p>2H$ leaves every order distinct.
For $p\le2H$ and $H>6$ the exact number of eligible primes is
$$
\pi_{\rm pr}(H)-\pi_{\rm pr}(H/3)-\mathbf 1_{\{H/3<p\le H\}},
$$
where $\pi_{\rm pr}$ counts primes through its argument.
The two bounds in C910 v18 give $\vartheta(H)-\vartheta(H/3)\ge H(\log 2)/3-o(H)$.
Dividing by $\log H$ and allowing the one omission gives at least $c_1H/L$ primes for large $H$, where $L=\log(2H)$ and one can take $c_1=(\log 2)/6$.
Their reduced orders are $q$ for the minus sign and the union, and $2q$ for the plus sign at odd $p$ or $q$ at two.
They are distinct within each test.

For each fixed $p,f$, any selected order of orbit length $i\le T$ forces $q\mid p^{2fi}-1$ in both classes.
The product of all such distinct primes divides the product in the candidate.
The sum of exponents is $fT(T+1)$, giving the stated bound after division by $\log(H/3)$.
Take $c_1C_1>8$ and $T=\lceil C_1L\rceil$.
For large $H$ we have $\log p/\log(H/3)\le2$, $T+1\le(C_1+2)L$ and $f\le2cH/L^3$.
The excluded count is at most $4c(C_1+2)^2H/L$, at most $c_1H/(2L)$ for $0<c\le c_1/(8(C_1+2)^2)$.
The remaining contribution exceeds $c_1C_1H/2>2H$ uniformly, with the remaining primes allowed to depend on $p,f$.
This proves the second row for sufficiently large $k$, including rational inputs since $r=1$ is eventually allowed.

### Complete observations and source scope

For the minus sign the orders are all divisors of $n$.
For the plus sign an order divides $2n$ and fails to divide $n$ exactly when it is $2j$ with $j\mid n$ and $n/j$ odd.
In each recursion all proper factors have occurred earlier, so nonzero complete readings determine the primitive products, with reversal sign $(-1)^{n\deg P}$ for resultants.
Equal readings in equal degree give the same quotients as those of the integer input.
Integrality of complete readings alone can fail to give integral quotients.
Indeed every index below $2^{s-1}$ has dyadic valuation at most $s-2$, so the verified nontorsion rational reciprocal examples in C910 v18 apply for $s\ge4$ with fewer than $s$ distinct valuations.
For large $s$ this includes the prefix through $s$, where the primitive test already suffices with $j=0$.
The unrestricted algebraic threshold $2s-1$ counts binomial indices.
These results yield no positive uniform bound on the total logarithmic Mahler measure.

I found the source evidence adequate for the stated uses.
I used the recorded inspections of Bell's 2017 notes on pp. 3 and 6, Stacks Tag 00GQ as read on 15 October 2026 and Milne's Kea Books edition on pp. 44–45, 65–66 and 83–84.
The finite field orbit calculation uses the fixed field of the $p^f$-power map, whose elements are exactly the roots of $X^{p^f}-X$.
The degree bound uses the rational cyclotomic degree and the tower law without any disjointness assumption.
I did not re-audit the original source proofs.
I checked the cited decisions and compared [R562 v284](Yin_R_G0562_v284.md#finding) for the splitting prime and [R3422](Yin_R_G3422_v1.md#finding) and [R3427](Yin_R_G3427_v1.md#finding) for the prime estimates, lifting and complete test comparison.
I checked [R3428](Yin_R_G3428_v1.md#finding) and [R3434](Yin_R_G3434_v1.md#finding) for the homogeneous quotient.
I also compared [R2710](Yin_R_G2710_v1.md#finding) for the finite field count and [R3408](Yin_R_G3408_v1.md#finding) and [R3417](Yin_R_G3417_v1.md#finding) for the local degree convention.
I used the accepted realization in C910 v18 only for its comparison with complete readings.
The review covers the cited interfaces and their use in v22 and gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Earlier tests](../../claims/Yin_C_G0910_v22.md#origin) | I checked the distinct scopes of the two comparison results. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0910_v22.md#statement) | I checked both classes, all coefficient hypotheses, both equivalences, the sharp ranges and the recovery assertion. |
| [Finding](#finding) | [Primitive nodes](../../claims/Yin_C_G0910_v22.md#nodes) | I checked the signs, multiplicities, reductions, collisions and relative orbit lengths. |
| [Finding](#finding) | [Denominator obstruction](../../claims/Yin_C_G0910_v22.md#necessity) | I checked the scaled degree bound and algebraicity for complex inputs. |
| [Finding](#finding) | [Ramified examples](../../claims/Yin_C_G0910_v22.md#ramification) | I checked the unique prime, its two local degrees, the prescribed prefix and the valuation bound at every prolongation. |
| [Finding](#finding) | [Rational examples](../../claims/Yin_C_G0910_v22.md#rational) | I checked the common splitting prime, simultaneous approximation, exact denominator and exclusion of torsion. |
| [Finding](#finding) | [Sharp lengths](../../claims/Yin_C_G0910_v22.md#prefix) | I checked the three residue sets, lower thresholds, prime count and uniform bound on short orbits. |
| [Finding](#finding) | [Complete products](../../claims/Yin_C_G0910_v22.md#complete) | I checked both divisor recursions, nonvanishing, reversal signs and the two sampling comparisons. |
| [Finding](#finding) | [C345 v284 statement](../../claims/Yin_C_G0345_v284.md#statement) | The earlier test concerns distinct odd primes and rational reciprocal inputs. |
| [Finding](#finding) | [C345 v284 construction](../../claims/Yin_C_G0345_v284.md#sharpness) | I checked how the splitting prime and denominator compensation extend to the new groups. |
| [Finding](#finding) | [C910 v18 statement](../../claims/Yin_C_G0910_v18.md#statement) | I checked the measure and discriminant assumptions of the contextual short test. |
| [Finding](#finding) | [C910 v18 local examples](../../claims/Yin_C_G0910_v18.md#local) | I checked the even common multiple, simple lifts and applicability of the simultaneous examples. |
| [Finding](#finding) | [C910 v18 prime estimates](../../claims/Yin_C_G0910_v18.md#small) | I used the two elementary bounds for the sum of logarithms of primes on the stated interval. |
| [Finding](#finding) | [C910 v18 unrestricted comparison](../../claims/Yin_C_G0910_v18.md#unbounded) | I checked the lower bound on the largest index for complete positive binomial readings. |
| [Finding](#finding) | [C910 v19 finite algebra](../../claims/Yin_C_G0910_v19.md#algebra) | I checked product splitting and spanning after the prefix and observations are fixed. |
| [Finding](#finding) | [C984 v5 orbit count](../../claims/Yin_C_G0984_v5.md#approximation) | I checked the existence of an irreducible of every required degree over the prime field. |
| [Finding](#finding) | [C1036 v7 finite places](../../claims/Yin_C_G1036_v7.md#places) | I checked the normalized value group and the sum of ramification indices times residue degrees. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I used the primitive root definition, divisor factorization and integrality of cyclotomic polynomials. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#the26b-u002) | I checked lying over for the inclusions of integer rings used to extend primes. |
| [Finding](#finding) | [Mil22 finite fields](../literature/Mil22/readme.md#finite-fields) | I checked the Frobenius action and the use of the full residue field. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked rationality by invariance under the Galois group of the cyclotomic splitting field. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the degree bound for adjoining a primitive root to the lifted field. |
