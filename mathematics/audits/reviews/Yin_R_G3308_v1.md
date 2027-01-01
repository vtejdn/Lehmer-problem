---
author: Yin
---

# Independent review of the two integral radical constructions in C1029 v3

## Finding

I found no mathematical gap in (1)–(4) for either construction under the stated hypotheses.
The second pair forces a logarithmic cost of at least $2\log d-2\mu$ for every admissible nonzero combination after the extra poles have been removed.
For the first pair the argument establishes simplicity of the critical numerator and leaves the bounded cost problem open.

Sheng Yin is the human author of this record.
I completed this intermediate proof review as a separate Codex agent for Yin at `2027-01-01T12:34` UTC in a fresh context with no role in proof development or repair.
I checked the entire working file [C1029 v3](../../claims/Yin_C_G1029_v3.md#statement) with SHA-256 `6840388379DB5495BDAB8A497A5D10941B6CC885756C6A0156032574C6E600FB`.
I formed my initial findings from the candidate and the mathematical bodies of its cited inputs with assessment histories withheld.
I then compared the relevant fixed decisions, review bindings, source evidence and the supporting evaluation determinant.
I used no development dialogue or author defense.
This finding applies to the specified revision and makes no Task assessment.

### Parameters and the prescribed factor

The half-open interval for $n$ contains exactly one power of two, which is even for large $d$.
Exactly one of the two choices for $k$ makes $h$ odd.
Since $b=\lceil 10q\log(2q^4)\rceil$ and $2qbM\le N\le 2qbM+n$, we have $q^6\le N\le q^7$ eventually.
For both choices of $e$, $(n+4)e+ng=O(qd^4)=O(q^5)$ and $k\ge20d q^5\log(2M)$.
This leaves positive shifts in (7) and room for both coefficient changes in the first pair.
All these comparisons are uniform for $0<\mu\le1$.

For the nonconstant factor I checked C1025 v5 at free length $L_*=d^5$, with $a=b=1$ and both prescribed lists equal to $(1)$.
The modulus of the interior Blaschke product at zero is $\exp(-\mu)$ by the product of the root moduli.
Thus the two Taylor norms equal $\exp(\mu)$ and $E_1=10d^2\log d/(d^5-2d)=o(1)$.
The norm bound is $2\exp(E_1+\mu)+2d^{10}\le3d^{10}$.
The two prescribed ends give degree $d^5+1$, leading and constant coefficients one, and $\ell(F)\le3d^{10}\sqrt{d^5+2}\le d^{14}$.

The two extreme terms of $F(X)F(1/X)$ each have coefficient one.
The extra factor increases the radius by one and is at least $d$ on the circle.
Consequently $D_o$ has the required two ends and $m(D_o)\ge\log d+2m(F)\ge\log d$, with the zeros of $F$ allowed by logarithmic integrability.
Divisibility of $F$ by $P$ gives $p_c\mid u$, and $1+(d+4)d^{28}\le d^{30}$ bounds both coefficient sums.
For $D=1$ these estimates on the sums hold with $u=0$.

In $(1+Y)\Phi'(Y)+4\Phi(Y)$ the coefficients cancel through degree $n-1$, leaving $(n+4)\binom{n+3}{3}Y^n$ since $n$ is even.
The product $(1+Y)^4\Phi(Y)$ therefore differs from one by an integral multiple of $Y^{n+1}$ and is at least one for real $Y\ge0$.
This proves both uses of the inverse.
Summing the absolute binomial coefficients gives $\binom{n+4}{4}$, so (5) follows from $120+30n+4\le100n$, $n+4\le q$ and $100n\le q$ eventually.

### Simultaneous congruences and integral branches

Pairing the positive ratios in the kernel denominator gives a lower bound of one, and the numerator has coefficient sum in absolute value at most one.
On the circle the numerator is a squared modulus.
Inversion of the variable and conjugation of coefficients each permute the factors, giving a real symmetric $U$ between zero and one there.
At $\gamma=r\omega$ the two averages are exactly $a_M(r)$ and $a_M(1/r)$.
Each distinct root therefore has multiplicity at least $n$ in $1-U$, also when directions coincide.
Since $P$ is separable, $p_c^n$ divides $1-U$ in the real Laurent ring.
The radius is at most $qb(M-1)<N/2$.
These checks justify the change of parameters and multiplicity from C1025 v6.

In (7) the shifted terms reach radii $ng+4e+(k-4e-ng)=k$ and $ng+4e+(m-4e)=N$ with unit extreme coefficients.
The remaining terms lie strictly inside by (6) and the radius bound on $U$.
Modulo $p_c^n$, $L_c$ is one integrally and $A_{0,c}$ is one over the reals.
Modulo $D^4$ the two residues are $p_c$ and $p_c^n$.
The inverse $\Phi(u)$ makes the two ideals comaximal, so the numerator of (8) is divisible by their product in the real Laurent ring.
Its extreme terms at both ends cancel.
Laurent extremes add under multiplication, so the symmetric quotient has radius at most $N-1-ng-4e=m-4e-1$, with the zero quotient allowed.

Symmetric rounding and the permitted changes keep $D^4J+t$ within radius $m-1$.
Thus $T$ uses positions $1$ through $2m-1$ at most and $P^nT$ has degree at most $2N-1$ and zero constant term.
Centering gives the asserted reciprocal polynomials, and $P(0)=1$ makes $X$ invertible modulo every $P^r$.
This descends the Laurent congruence for $L$ to the ordinary integral ring.
Equation (9) gives the full modulus $2nP^n$ for $A-L^n$, and taking the $n$th power of the first congruence gives the residue $X^N$.

For $n=2^r$ the constant witness one works modulo $2^{r+1}=2n$ in C858 v4.
Indeed the coefficient of degree $i\ge1$ in $(1+2nY)^{1/n}$ has valuation $i-v_2(i!)\ge1$ at two because each $1-jn$ is odd.
At odd primes coefficient recursion divides by the unit $n$.
The unique formal root with constant term one in $\mathbb Q[[Y]]$ therefore lies in $\mathbb Z[[Y]]$.
The argument $P^nT/L^n$ has order at least one at zero and in $X^{-1}$ at infinity, since $L$ has both end coefficients one and $nd+2m=2N$.
In the $P$-adic completion $L$ is a unit and the argument belongs to $(P^n)$.
Each substitution is defined modulo every finite order.
Multiplication by $L$ gives a series in $1+X\mathbb Z[[X]]$ at zero and in $X^{2k}(1+X^{-1}\mathbb Z[[X^{-1}]])$ at infinity.
In the completion it gives the common residue $X^k$ modulo $P^n$.
Taking the $n$th power gives $A$ in all three rings.
At each complex root of $P$ the completion maps to the formal expansion there because $P^r$ vanishes to order $r$.

### Critical roots and the two squarefreeness tests

Equation (9) gives $\theta A/n=L^{n-1}\theta L+2\theta(P^nT)$ integrally.
The end coefficients of $F_1$ are $-h$ and $2k-h-d=h$.
Differentiating $Z$ gives $\theta Z=nX^{-m}P^{-n-1}F_1$, hence $G_1=F_1/(AP)$.
A change of $t$ translates $Z$ by a constant and leaves $F_1$ fixed.
Inversion fixes $Z$ and negates $\theta Z$, so both regular fixed points $1,-1$ are forced zeros.
At every root $\gamma$ of $P$ one has $F_1(\gamma)=-\gamma^{N+1}P'(\gamma)\ne0$.

For $D=1$ the change $cS_{m-1}$ adds $2nc$ to $A_1$.
It changes $[X]F_1$ by $2c$ modulo $h$, so oddness of $h$ allows residue one, proving primitivity together with the constant term.
The change $aS_1$ starts in degree $m-1>1$ in $A$ and adds $2aX^{m-1}P^{n+1}(X^2-1)$ to $F_1$.
After removal of $X^2-1$ the only zeros of $Q$ are zero and the roots of $P$, where $R$ is nonzero.
The degree difference is $m-1$.
Thus $R'Q-RQ'$ has nonzero leading term and degree at most $\deg R+\deg Q-1$.
At a multiple root $Q$ is nonzero and the point determines $a=-R/Q$ uniquely.
There are fewer than $2\deg R$ such values and at most two further values at the fixed points since $Q(\pm1)\ne0$.
With $\deg R=2N+d-2$ the allowed integers through $10N+10$ suffice.

In each pencil for $A$ the direction $2nX^mP^n$ has degree $2N-m$.
The values one at zero and $\gamma^N$ at the roots of $P$ establish coprimality with the initial polynomial.
The same derivative count excludes fewer than $4N$ parameters for each pencil.
Their union misses an integer among the $10N+1$ choices starting at $N^{1000}$.
This proves simultaneous squarefreeness without disturbing either numerator.
In particular each simple zero of $A$ rules out a rational $n$th root by its order.

### The forced cube and the cost of clearing poles

In the second pair $A_c\equiv(1+2nt)p_c^n\bmod D^4$ and $D\equiv1\bmod p_c$.
Since $1+2nt\ne0$ and $D_o(0)=1$, every zero of $D_o$ avoids $XAP$.
Inverting $X$ and $P$ gives $Z-(1+2nt)\in(D^4)$, so $\theta Z\in(D^3)$ by the product rule.
Equation (11) then gives $D_o^3\mid F_1$ over the rationals, and monic division gives the integral quotient.
This uses the entire power even for repeated factors of $D_o$.

Differentiating the expression for $\theta Z$ once more gives
$$
 AH=B\bigl(P\theta F_1-(mP+(n+1)\theta P)F_1\bigr)+CPF_1 .
$$
Each term is integrally divisible by $D_o^2$.
For a rational Laurent polynomial $H$ as in (4), coprimality with $A$ removes $A$ from the divisibility test over the rationals.
After clearing negative powers with a sufficiently large monomial, division of the integral right side by the monic $AD_o^2$ has integral quotient and zero remainder, proving $H/D_o^2\in\mathbb Z[X^{\pm1}]$.
The nonzero quotient has nonnegative total logarithmic measure.
Consequently
$$
 I(BG_2+CG_1)\ge\int\log|H/P^2|\,d\nu
 =m(H)-2\mu\ge2\log d-2\mu .
$$
This holds for multipliers of arbitrary degree, even if $H$ cancels some poles at roots of $P$.

### Positivity and the derivative constants

Substituting (8) in (9) gives (12) with the rounding term $2nD^4E_J$.
Counting the symmetric errors and both changes gives $\ell(E_J)\le(2N+1)/2+2h+2(10N+10)\le N^2$.
The radius of $W$ is at most $m$, and $q^{120}\le N^{20}$ gives $\ell(W)\le N^{20}(2+2nN^2)\le N^{24}$.
Thus $|\theta^j W|\le N^{24+j}$ for $0\le j\le2$.
The centered $p_c$ is real on the circle, so its even power is positive at regular points and $V\ge0$ there.
The common choice of $t$ gives $Z\ge1+2nt-N^{24}\ge nt$.
At the remaining circle points $A\equiv X^N\bmod P^n$ gives $A_c=1$, proving positivity everywhere.

For angular distance $0<|v|\le\pi$, the chord bound gives $|a_M(e^{iv})|\le\pi/(M|v|)$.
The distance from $e^{iv}$ to the nonnegative ray is $|\sin v|$ up to $\pi/2$ and one thereafter, hence at least $|v|/\pi$.
Off the arcs each linear factor has modulus at least $2/M$ and $|V_\gamma|\le1/4$.
Its radius and coefficient bound give $|\theta^jV_\gamma|\le M^j$ for $j=1,2$.
For $K_\gamma$ the respective multipliers of $4^{-b}$ are bounded by $1,4bM$ and $(16b(b-1)+4b)M^2\le16b^2M^2$.
Summing the kernels bounds $U$ by $q4^{-b}$.
There are $q$ single choices and $q(q-1)$ ordered distinct pairs, giving derivative bounds $4qbM4^{-b}$ and $16(qbM)^2 4^{-b}$.

For $Y=p_c^{-n}$ we have $|Y|\le(M/2)^q$, $|\lambda|\le q(1+M)/2\le qM$ and $|\theta\lambda|\le q(M^2/4+M/2)\le qM^2$.
The last estimate uses $|\gamma|\le1+|X-\gamma|$.
The three derivative orders of $Y$ are bounded by $2N^2q^{4q}$ using $\theta^2Y=(\lambda^2+\theta\lambda)Y$.
The corresponding bounds are $N^2q^q$ for $D^4\Phi(u)$ and $16N^2 4^{-b}$ for $U$.
The product rule has total weight at most nine, so the coefficient in (13) can be taken as $9\cdot2\cdot16=288<300$.
Since $b\ge40q\log q$ and $N\le q^7$, the logarithm of $300N^6q^{5q}4^{-b}$ in (13) is at most $\log300+42\log q+(5-40\log4)q\log q<0$ eventually.
For $j=1,2$ this gives
$$
 |nN^{7/2-j}G_j|\le N^{7/2-j}(N^{24+j}+1)/(nt)<1 .
$$
The positive logarithms therefore vanish off the arcs.

### Exceptional arcs and actual costs

Write $\delta=\nu(E)$, so $0<\delta\le2d/M<1$ even with coincident directions.
The angular bound gives a normalized integral at most $\pi^{-1}\int_0^{\pi\epsilon}\log(\pi\epsilon/v)\,dv=\epsilon$ for $\log^+(\epsilon/|X-z|)$ at any nonzero $z$ and $0<\epsilon\le1$.
Taking $\epsilon=\delta$ separately at the $d$ roots gives (14).
Off $E$ the upper bound is $4nt$ for $Z$, and on $E$ the extra term is at most $q^q|P|^{-n}$.
Hence
$$
 \log(nt)\le\int\log Z\,d\nu
 \le\log(8nt)+\delta q\log q+q\delta(1+\log(1/\delta)).
$$
The last two terms are $O(qd\log q/M)$ by monotonicity of $x(1+\log(1/x))$ on $(0,1]$.
Both logarithms involving $t$ have order $\log q$ by (6) and the permitted interval.
Positivity gives $Z=|A|/|P|^n\ge1$ almost everywhere, so this same integral equals $m(A)-n\mu=nI(A^{1/n}/P)$.
The identity uses only the modulus of the radical.
Since $(\log q)/n\le\sqrt\mu+(\log n)/n$ and $n\to\infty$ as $d\to\infty$, the cost tends to zero along shrinking inputs.
A fixed positive lower bound on $\mu$ gives $n\asymp\log d$, so $\log(nt)/n$ then stays bounded away from zero.

For $s=2N+d$ all $s$ roots of $AP$ counted with multiplicity are nonzero.
Using $\epsilon=\delta/s$ at each root bounds the integral over $E$ of $\log(1/\rho)$ by $\delta\log(s/\delta)+s\epsilon$, proving (15).
Here the nearest root contributes the excess over $\log(s/\delta)$ whenever it is positive.
The expression for $\Lambda$ has the shift contribution $-m$ and total absolute root weights $2N+nd\le3N$.
Every differentiated fraction has modulus at most $1/\rho^2+1/\rho\le2/\rho^2$ because $|z|\le1+|X-z|$.
Thus $|\Lambda|\le4N/\rho$ and $|\theta\Lambda|\le6N/\rho^2$.
For the second derivative use $\theta^2 Z/Z=\Lambda^2+\theta\Lambda$, giving $16N^2+6N\le22N^2$ in front of $\rho^{-2}$.
For both orders the integral of the positive logarithm is at most
$$
 \delta\log(22N^{7/2})+j\delta(1+\log(s/\delta))
 =O(d\log q/M).
$$
This bound uses $s\le3N$, $N\le q^7$ and the same monotonicity argument.
It controls the two individual scaled functions before any pole cancellation.
For the first pair it remains open whether integral $B,C$ can remove all extra poles, retain double poles at every root of $P$ and keep the cost bounded.

### Scope of the completion input

I checked the ingredients of the upper bound in C1025 v5 at the required length.
At threshold $d^2>2\sqrt2\,\mathrm e^2d$ the terminal divisor in C986 v25 is $P$ times a cyclotomic product of degree less than $d$.
Write $h_*$ for its total degree, so $h_*<2d$.
The shift volume increment in C1025 v4 is at most $\mu+h_*^2\log L_*/(2(L_*-h_*))$.
Indeed the successive distances decrease by shifting, and the linear factor minor expansion costs at most $L_*^{h_*^2/2}$ beyond the exponential measure factor.
Reflection preserves the Gram matrix by full circle orthogonality and gives constant coefficient of modulus $\exp(\mu)$.
Dividing by the projected shift length yields a contraction ratio at least $e^{-E_1}$.
Reversing the second lift in its nominal length preserves divisibility up to sign and the two lifts leave the opposite prescribed positions untouched.
The quotient recursions with unit pivots are disjoint since $L_*\ge h_*$.
Subtracting the integral reference solution thus leaves only the $L_*$ free positions.

For the basis bound, evaluation at the distinct roots gives Gram determinant at most $(2d)^d e^{2(2d-1)\mu}$ after division by the absolute discriminant, which is at least one.
The orthogonal lattice has the same covolume by the unit minor, so the translated cube gives an initial cofactor of degree below $d$ with product norm at most $2\sqrt2\,\mathrm e^2d$.
At every successful test, failure of divisibility by the next cyclotomic factor would give a nonzero integral resultant and force the initial product norm above the threshold.
At terminal width $j_*=L_*-h_*$, shortening by twice the residual cofactor degree $k_*<d$ raises the logarithmic unit point test by $O(d^3\log L_*/L_*)=o(1)$.
This follows from the ratio of the two shift volumes and the decreasing increments, also at a root of the divisor.
The remaining cyclotomic tests are at most $2d^2$.
For the other factors removal of powers of $X$ excludes zero.
If the measure bound in C986 v19 failed, paired power sums of orders $l,pl$ for $1\le l\le d$ would be congruent modulo $p$ and differ by at most $2\sqrt{\mathrm e}\,d<4d<p<8d$.
Equality determines the same root multiset after powering, forcing cyclotomicity.
With $r_*=j_*-2k_*\ge L_*-4d$ the resulting log test bound $h_*\log 2+\mu-(r_*-1)/(16d^3)$ is negative eventually.

The basis theorem of C986 v17 applies at $j_*=r_*+2k_*$.
I checked the cancellation of the evaluation determinant in the quotient volume bound, its continuity for repeated roots and the shift inclusions for the largest minimizing subspaces.
Equal consecutive codimensions force consecutive multiples of a primitive divisor, whose quotient volume bound forces full dimension by maximality.
For a constant cofactor the fitting shifts already span.
Primitive lifts with reverse reduction therefore give basis norms at most $2j_*\max(2\sqrt2\,\mathrm e^2d,2\sqrt{k_*}\,d^2)\le4L_*\sqrt d\,d^2$.
Independent rounding with mean preserved costs expected squared norm at most $(L_*-h_*)(4L_*\sqrt d\,d^2)^2/4\le4L_*^4$.
This verifies the $2d^{10}$ term at the original free length.

### Source evidence and record specialization

I found the recorded source evidence sufficient at the indicated scopes.
I used local source inspections and the cited fixed mathematical arguments without reopening external publications or conducting new audits of their proofs.
Den09 v1, Section 1, supplies the normalized integral.
The root sum follows from the centered formula (1.2) of Hay59 after removing a monomial at zero.
Interior corrections cancel the negative logarithms of root moduli and the boundary argument permits circle zeros, leaving the full leading coefficient term.
I used full circle orthogonality for coefficient norms.
For the completion input I accepted the recorded cyclotomic irreducibility and modulus one prime count at statement depth.
The latter gives a prime in $(4d,8d)$ by subtraction with exponent two and supplies no explicit degree threshold.
The cube argument uses strict volume excess, and the resultant uses a monic first polynomial.
C858 v4 and R1497 identify Pomerat and Straub, arXiv 2406.12010v1, Theorem 1.1 and Proposition 1.2, pages 1–2, for the integral root criterion.
The direct coefficient check above suffices here.

For the strict records in C1028 v1 the ceiling $\log 2$ bounds the absolute coefficients at degree $j$ by $2\binom ji$ in position $j-i$, giving attainment and forcing unbounded degrees along shrinking minima.
Below the ceiling the leading coefficient has absolute value one, strict decrease excludes a zero root and the nonzero constant coefficient has modulus at most $e^\mu<2$.
A proper factorization would give a lower degree integer factor of positive measure at most $\mu$ by additivity and nonnegativity.
After the sign choice the minimizer is monic irreducible and every root is an algebraic integer different from zero and one.
Eventually $\exp(\mu)$ lies strictly below the real root greater than one of $X^3-X-1$.
I accepted Smy71, printed page 169, at this precise threshold using the retained inspection of pages 169–175.
The nonreciprocal argument applies the coefficient lemma with constant term $e^{-\mu}\in(0,1)$, avoiding both undefined endpoints.
Reciprocity then gives constant term one and inverse pairs without fixed points, hence even degree.
Only these eventual hypotheses enter the specialization.
Existence of a shrinking sequence remains conditional.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1029 v3 context](../../claims/Yin_C_G1029_v3.md#origin) | I checked the roles of the fourth power, rounding and the constant shift. |
| [Finding](#finding) | [C1029 v3 statement](../../claims/Yin_C_G1029_v3.md#statement) | I checked the common input class, parity, quantifiers, normalizations and all conclusions in (1)–(4). |
| [Finding](#finding) | [C1029 v3 factor](../../claims/Yin_C_G1029_v3.md#factor) | I checked the completion, the size and measure of the divisor, the inverse polynomial and (5). |
| [Finding](#finding) | [C1029 v3 interpolation](../../claims/Yin_C_G1029_v3.md#lift) | I checked the multiplicities, simultaneous residues, extreme coefficients, support after rounding and integral congruences in (6)–(9). |
| [Finding](#finding) | [C1029 v3 branches](../../claims/Yin_C_G1029_v3.md#branches) | I checked integrality, convergence in each formal ring and the residues of (10). |
| [Finding](#finding) | [C1029 v3 first numerator](../../claims/Yin_C_G1029_v3.md#simple) | I checked (11), the content, both fixed roots and the exceptional parameters of the first pencil. |
| [Finding](#finding) | [C1029 v3 common parameter](../../claims/Yin_C_G1029_v3.md#constant) | I checked the two coprime pencils and the count giving one integer for both. |
| [Finding](#finding) | [C1029 v3 forced divisor](../../claims/Yin_C_G1029_v3.md#multiple) | I checked the cube, the differentiated identity, monic division and the lower bound for every allowed nonzero combination. |
| [Finding](#finding) | [C1029 v3 away from the arcs](../../claims/Yin_C_G1029_v3.md#bounds) | I checked positivity, coefficient estimates and the constants in (12)–(13) through two derivatives. |
| [Finding](#finding) | [C1029 v3 integrals](../../claims/Yin_C_G1029_v3.md#arcs) | I checked (14)–(15), the two normalized derivative costs, the radical cost and the strict record specialization. |
| [Finding](#finding) | [C1029 v3 limits](../../claims/Yin_C_G1029_v3.md#limits) | I checked the two regimes for the measure, the rational root obstruction and the remaining conditions on the first pair. |
| [Finding](#finding) | [C1025 v5 completion](../../claims/Yin_C_G1025_v5.md#statement) | I checked (1)–(2) with one coefficient equal to one at each end and $d^5$ free positions. |
| [Finding](#finding) | [C1025 v5 reflection](../../claims/Yin_C_G1025_v5.md#factor) | I checked the open disk product and the modulus of its constant coefficient. |
| [Finding](#finding) | [C1025 v5 projection](../../claims/Yin_C_G1025_v5.md#projection) | I checked the volume ratio at one prescribed coefficient and the placement of the reflected second solution. |
| [Finding](#finding) | [C1025 v5 integrality](../../claims/Yin_C_G1025_v5.md#integer) | I checked the reference solution, the free interval and the squared rounding error. |
| [Finding](#finding) | [C1025 v5 Taylor bound](../../claims/Yin_C_G1025_v5.md#taylor) | I checked the first bound at truncation length one. |
| [Finding](#finding) | [C1025 v6 kernels](../../claims/Yin_C_G1025_v6.md#peaks) | I checked node interpolation, symmetry, the geometric sum and the angular bound as used with new parameters. |
| [Finding](#finding) | [C858 v4 series](../../claims/Yin_C_G0858_v4.md#root-test) | I checked the sufficiency proof with witness one and the recorded PS24 attribution. |
| [Finding](#finding) | [C1028 v1 records](../../claims/Yin_C_G1028_v1.md#statement) | I checked the minimum over all integer polynomials and the eventual hypotheses on the monic minimizer. |
| [Finding](#finding) | [C1028 v1 reduction](../../claims/Yin_C_G1028_v1.md#support) | I checked the strict decrease and reciprocity arguments up to the even degree conclusion. |
| [Finding](#finding) | [C933 v35 minima](../../claims/Yin_C_G0933_v35.md#records) | I checked finiteness at the ceiling, (9), irreducibility, the unit property and inverse pairing. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in Section 1 of the 2009 preprint. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction for Laurent polynomials with leading coefficient, multiplicities and circle roots. |
| [Finding](#finding) | [Hay59 U001 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, Section 1.2, (1.2) and the recorded boundary argument on printed pages 3–4. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the eventual monic irreducible minimizer. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope on printed pages 169–175 and the qualification on the coefficient lemma. |
| [Finding](#finding) | [Smy71 U001 endpoint](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | I checked the denominators at the constant endpoint. |
| [Finding](#finding) | [Smy71 U001 constants](../literature/Smy71/Yin_U001.md#smy71-inner-products) | I checked the common constant term in the nonreciprocal branch. |
| [Finding](#finding) | [R1497 v1](Yin_R_G1497_v1.md#finding) | I compared the binding to C858 v4 and the recorded source check for the dyadic test. |
| [Finding](#finding) | [R3283 v1](Yin_R_G3283_v1.md#finding) | I compared the interpolation and angular estimates at the original multiplicity in C1025 v6. |
| [Finding](#finding) | [R3288 v1](Yin_R_G3288_v1.md#finding) | I compared the coverage of the strict minimum and the strict Smyth threshold in C1028 v1. |
| [Finding](#finding) | [R3276 v1](Yin_R_G3276_v1.md#finding) | I checked the coverage of C1025 v5 through the common divisor, projection, integral basis and rounding. |
| [Finding](#finding) | [C1025 v4 increments](../../claims/Yin_C_G1025_v4.md#growth) | I checked the decreasing distances, linear factor minors and (4) for a monic polynomial allowing repetitions. |
| [Finding](#finding) | [C1025 v4 rounding](../../claims/Yin_C_G1025_v4.md#basis) | I checked the basis length and variance bound in the free interval. |
| [Finding](#finding) | [C1025 v3 division](../../claims/Yin_C_G1025_v3.md#division) | I checked the disjoint integral quotient recursions with unit end coefficients. |
| [Finding](#finding) | [C933 v172 convention](../../claims/Yin_C_G0933_v172.md#statement) | I checked the finite product over the open disk roots. |
| [Finding](#finding) | [C986 v25 basis bound](../../claims/Yin_C_G0986_v25.md#statement) | I checked the input class, threshold and basis at the assigned length. |
| [Finding](#finding) | [C986 v25 termination](../../claims/Yin_C_G0986_v25.md#selection) | I checked divisibility into the initial cofactor at every successful test. |
| [Finding](#finding) | [C986 v25 width](../../claims/Yin_C_G0986_v25.md#length) | I checked the volume ratio and the uniform shortening by at most twice the degree. |
| [Finding](#finding) | [C986 v25 basis](../../claims/Yin_C_G0986_v25.md#basis) | I checked the residual factors, width condition and norm bound at the terminal polynomial. |
| [Finding](#finding) | [R2743 v1](Yin_R_G2743_v1.md#finding) | I compared the coverage of the determinant bound, shortening and terminal basis in C986 v25. |
| [Finding](#finding) | [C986 v17 test](../../claims/Yin_C_G0986_v17.md#statement) | I checked (1) at equality in the length condition and the constant cofactor case. |
| [Finding](#finding) | [C986 v17 quotient](../../claims/Yin_C_G0986_v17.md#volume) | I checked the evaluation determinants and continuity for repeated roots. |
| [Finding](#finding) | [C986 v17 subspaces](../../claims/Yin_C_G0986_v17.md#cut) | I checked the shift inclusions and the equal codimensions forcing the full minimizing space. |
| [Finding](#finding) | [C986 v17 lifts](../../claims/Yin_C_G0986_v17.md#basis) | I checked primitive successive lifts and the reverse reductions giving the factor twice the length. |
| [Finding](#finding) | [C986 v17 cofactor](../../claims/Yin_C_G0986_v17.md#finite) | I checked the orthogonal lattice argument giving (5). |
| [Finding](#finding) | [C986 v19 other factors](../../claims/Yin_C_G0986_v19.md#other) | I checked (4)–(5) including the leading coefficient, power sums and excluded zero. |
| [Finding](#finding) | [C986 v2 growth](../../claims/Yin_C_G0986_v2.md#growth) | I checked the upper volume estimate in (1) at the lengths used. |
| [Finding](#finding) | [C209 v1 determinant](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | I checked the distinct root evaluation and the row estimate in (2). |
| [Finding](#finding) | [Sha23 circle](../literature/Sha23/readme.md#fourier-scope) | I checked the full circle convention at the top of page 97 for the coefficient norm. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the primitive root description, integrality and the recorded irreducibility statement. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the product formula for the resultant of a monic cyclotomic polynomial and a cofactor. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the modulus one prime count at statement depth for the interval from $4d$ to $8d$. |
| [Finding](#finding) | [Fuk19 attribution](../literature/Fuk19/readme.md#edition) | I checked the attribution of the strict volume argument to Section 1.3 of the Spring 2019 notes. |
