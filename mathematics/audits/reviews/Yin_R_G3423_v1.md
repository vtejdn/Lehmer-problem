---
author: Yin
---

# Independent review of integral interpolation at the order of a unit in C1036 v11

## Finding

At 2027-01-01T19:22 UTC I found the full argument for (1)–(5), the auxiliary estimates (6)–(7) and the stated consequences valid under the specified hypotheses.
The result for sparse numerators requires the stated local equality at one prime where $A$ is a unit.
The existence of a short presentation alone leaves this equality open.
This finding concerns the intermediate Claim only and makes no Task assessment.

I reviewed the working file [Yin_C_G1036_v11](../../claims/Yin_C_G1036_v11.md#statement) for Sheng Yin in a fresh, isolated agent context with no role in proof development.
The SHA-256 of the entire file was `D11F1D67071C8A9545608D097B956FDBE5F1E3FF4C1311D4B5815F04DAD3F669`.
The mathematical scope runs from the opening comparison through the last paragraph on strict records.
I formed my first findings from the candidate and the relevant mathematical arguments of its fixed project inputs with assessment histories withheld.
Only then did I consult the local literature inspections, selected input decisions and earlier findings at the interfaces below.
I received no development dialogue or author defense.
I checked the deductions directly and used the cited external statements at the documented inspection depth.

### Scope of the poles and normalization

For any modulus in the opening congruence, divisibility in the original order makes the constant $(\alpha^L-1)/M$ an integral representative.
In the opening comparison I read auxiliary poles as finite nonzero poles, as in C1036 v7.
Indeed $G$ has only the marked root and the $L$th roots of unity, some of which may cancel.
The distinction matters on the projective line.
For instance $B=A\alpha X^{-1}$ gives a pole at zero and $B=A(X/\alpha)^{L+2}$ gives one at infinity, with $B(\alpha)=A$ in each case.
Neither point enters the integral.
The trace comparison in C992 v25 concerns an interval after clearing the whole period and contributes no hypothesis on $P$ here.

Den09 v1, Section 1, pp. 1–2 supplies probability Haar measure and the natural logarithm.
After removing a monomial at zero, Hay59, Part I, Section 1.2, (1.2), pp. 3–4 adds $\log(1/|z|)$ per interior root to the log modulus at zero.
This gives the root sum with multiplicities, integrable boundary zeros and the full $\log|c|$.
Smy08 v2, pp. 322–327 gives $h=\mu/d$ for the monic minimal polynomial.
The unit norm makes the means of the positive and negative parts of $\log|\sigma\alpha|$ both equal to $h$, also when both members of a complex pair are counted.
The mean positive logarithm for either $\alpha^q$ or $\alpha^{-q}$ is therefore $qh$ even if the degree drops.

### Exact order, primes and the norm

The power basis is free over $\mathbb Z$, the constant coefficient gives $\alpha^{-1}\in R$, and positive measure excludes torsion and makes $s$ finite.
For $j\ge1$ the intermediate binomial terms in the $p$th power have depth at least $2j+1$ and the last has depth at least $pj$.
Both are at least $j+2$, including $p=3,j=1$.
Iteration keeps the leading residue $u_0$ and raising to an exponent $m$ prime to $p$ multiplies it by an invertible scalar modulo $p$.
Thus the depth in the original order at exponent $Tn$ is exactly $s+v_p(n)$ for every positive $n$.
Reduction first forces $T$ to divide every admissible exponent, so $L$ is least and $A$ has residue $u_0$.

Squarefreeness gives a product of fields in which some component of $u_0$ is nonzero.
The kernel of that component in $R$ lifts to a prime in every $\mathcal O_K$ by the injective integral inclusion of Stacks Tag 00GQ.
The residue degree of the component is unrestricted.
At each prime above $p$, $\beta$ reduces to one for every stated $q$ and every $\xi\in\boldsymbol\mu_N$ reduces to one after adjoining the roots, since $N=p^{a-s-b}$.
At any prime above $p$ where $A$ is a unit, every integral interpolant therefore takes unit values throughout this grid.
Negative powers preserve this comparison and $N=1$ gives the single point one.
Only existence of a unit component is needed.

Each conjugate occurs equally often, so $A_L$ is the normalized log absolute norm of the nonzero algebraic integer $A$.
This gives $A_L\ge0$, and $|\gamma^L-1|\le2\max(1,|\gamma|)^L$ gives $D_L\ge\log M-\log2$.
For $x=\gamma$ inside or on the circle and $x=\gamma^{-1}$ outside, the correction in $D_L-\log M$ is the mean of $-\log|1-x^L|$.
Inversion preserves degree $d$ and height $h$.
For Wus02, Section 5, pp. 5–6 the two arguments $x,-1$ generate a field of degree $d$ and $L\log x-2j\log(-1)$ is nonzero since $x^L\ne1$.
Taking $j$ nearest to $L\arg x/(2\pi)$ gives $2|j|\le L+1\le2L$, also allowing $j=0$.
Removing a coefficient gcd only decreases the height bound.
The three modified heights are at most $h+\pi/d$, $\pi/d$ and $\max(\log(2L),1/d)$, using $\lvert\log|x|\rvert\le dh$.
For $|1-x^L|<1/2$ the form is the principal logarithm with modulus at most $2|1-x^L|$ by segment integration.
The complementary case costs at most $\log2$.
The source constant is $864(32d)^4\log(4d)$ for two logarithms.
Since $h\le1/d$ and $L\ge3$, (1) follows with an absolute constant for every permitted exponent.

### Local weights, the pole and the product

With integer ideal orders the finite logarithm is $-\operatorname{ord}_{\mathfrak l}(x)\log\mathrm N\mathfrak l$.
The norm of a principal ideal gives the product formula for integers and division gives it for arbitrary nonzero scalars.
At each prime upstairs the logarithms of old moduli scale by the relative ramification index times residue degree, including for fractional coefficients.
These factors sum over the primes above a fixed prime to the relative field degree.
Each embedding has the same number of extensions as that degree.
This proves invariance of both heights and preserves local equalities and strict inequalities at every extension of the chosen prime.
In particular one may adjoin $\boldsymbol\mu_N$ and use the old $c_{\mathfrak l}$ separately at all primes over $\mathfrak l$.

The leading coefficient of $G$ is a unit, so all finite pair maxima for $(B,G)$ equal one.
The circle mean of $\log|G|$ averaged over embeddings is $h$, giving $\mathcal T(B,G)=h+J(B)$ by factoring out $|G|$ almost everywhere.
Common zeros have integrable logarithms.
The factor $X/\alpha-1$ becomes $t$ and the other factor has value $MA\ne0$, giving precisely $1/M$ in the specified coordinate.
On the circle $|G^\sigma|\le4\max(1,|\sigma\alpha|^{-1})$.
Thus $I(G)\le h+2\log2$ and $I(1/G)=I(G)-h\le2\log2$, which gives both directions of (6).

For (7) I fixed an arbitrary finite prime and divided $C,v$ by its chosen scalar.
The numerator for $D'$ vanishes at $\beta$ because $\beta^N-1=MA$.
Clearing Laurent powers, dividing by the monic $Y-\beta$ locally and undoing the shift gives integral $D'$.
In the free rank $N$ quotient by $Y^N-1$, the relation $(Y-\beta)D'=-MC'$ implies $(Y^j-\beta^j)D'\in M(O[Y]/(Y^N-1))$ for every $j\ge1$.
Subtracting the indicated multiples of the first column puts all other columns in the full ideal $MO$.
The determinant lies in $M^{N-1}O$, imposing order at least $(N-1)\operatorname{ord}_{\mathfrak l}M$ even with ramification.
This also covers primes away from $p$ and the empty set of column operations at $N=1$.

Diagonalization takes place over the characteristic zero splitting field, so repeated reductions do not affect it.
The signs from $(-M)^N$ and $\prod_\xi(\xi-\beta)=(-1)^NMA$ cancel.
Consequently $Z/(A c_{\mathfrak l}^N)=\det(D')/M^{N-1}$, where the determinant denotes multiplication in that quotient.
The assumed grid nonvanishing gives $Z\ne0$, and the calculation also allows $v=0$ under that assumption.
Applying the product formula to $Z/A$ gives the minus sign and the factor $N/[K:\mathbb Q]$ in (7).
No common global choice of a maximizing scalar is required.

### One progression and arbitrary supports

For support in $[0,N]$ the product over the grid is at most $2^\ell\exp(Nm(C^\sigma))$ in modulus at each embedding, by factoring with degree $\ell\le N$.
The empty product covers constants and the loss $\ell(\log2)/N$ reaches $\log2$ at the endpoint $\ell=N$.
Equation (7) with $v=1$ and local bounds one proves (2).
For support beyond $N$, the top coefficient of $MC+1-Y^N$ is $M$ times a nonzero algebraic integer.
For support below zero the reversed polynomial has the same property at its top, including when both ends extend.
A monomial shift preserves that coefficient, the integral and the nonzero root $\beta$ or $\beta^{-1}$.
The mean logarithm of the coefficient is at least $\log M$ by its norm, and the root contributes $qh$.
The circle upper bound costs $\log(M+2)+I(C)$, so the loss is at most $\log(1+2/M)\le\log2$.
Since $D_L\ge0$, this suffices even for arbitrarily distant exponents.
The map $z\mapsto z^q$ preserves probability arclength, so (6) gives the lower side of (3) with loss $3\log2+h$ in addition to $D_L/N$.

The representatives of $\beta^{-j}$ exist by rounding each of the $d$ integral coordinates modulo $M$.
The product with $Y/\beta-1$ telescopes modulo $MR$ to $\beta^{-N}Y^N-1$, also for $N=1$.
This gives an integral interpolant over $R$.
For $u_1=\max(1,|\gamma|^{-q})$ and $w_1=\max(1,|\gamma|^{d-1})$, the $N$ lifts each cost at most $(Md/2)w_1$ and the linear factor at most $2u_1$.
Thus $2/M+dNu_1w_1\le2dNu_1w_1$ since $M\ge2$.
The average positive logarithm is at most $\log(2dN)+qh+(d-1)h$.
Using $(d-1)h\le\mu$ and (6) proves the stated upper bound over the same range as the field-independent lower bound.

Adding zero to the residues allows the complement of any largest gap to lift to an interval containing zero with width $q-g_q(F)<q$.
Ties give the same width and a singleton gives $[0,0]$, including the formal case $q=1$.
Every occupied exponent has exactly one representative there.
Combining coincident powers in $C_F$ preserves evaluation and cannot increase the finite coefficient maximum since $\alpha$ is a unit.
For $B$, different representatives have distinct residues, so the mixed terms vanish on averaging the square over all $q$ roots of $y$.
Cauchy–Schwarz costs at most $\sqrt q$ because there are at most $q$ representatives.
The endpoint maximum is at least one and its mean logarithm is $(w-u)h$ for the interval $[u,w]$.
Subtraction from (2) gives the first part of (4), including the factor $\tfrac12\log q$.

### A single short presentation and the maximum on each fiber

I checked the one-variable argument in C904 v309 at the actual height of $(B,1)$, which is $H$.
A common monomial shift clears negative powers.
At each embedding the exponential of the analytic Poisson integral of the log maximum has constant term $e^{L_\sigma}$.
Reflection of interior zeros and integrability of the boundary logarithms give modulus at most one for each divided column function.
Integrating on increasing radii bounds each Taylor square sum by one, so the averaged mass is at most two.

For C147 v310 I checked the shift estimate (2) used on this mass.
The parity decomposition of the two lattice sums gives the translate inequality by Cauchy–Schwarz, and summing over cosets gives inclusion monotonicity.
The orthogonal change on two copies gives $A_{\sqrt2 s}^2\ge A_s$ for the normalized overlap.
Eight such changes give the exponent $256$ per stage.
Each added generator removes mass greater than $\tau$, and two overlap defects at most $1/16$ give new overlap at least $3/4$.
With $D=\lceil2/\tau\rceil$ the weighted mass at some stage is at most $6/D\le3\tau$ since the weights sum to at most three per batch.
The early level differences decay as $\sqrt{2\log2}\,16^{-(j-i)}$.
Later close pairs must have adjacent or equal batch indices and cost at most $4\tau v$, counting both orders and the final residual batch.
The other pairs contribute in integral at most $18\tau^2\sum_{a\ge1}4^a(15/16)^{256^{a-1}}$, a convergent series.
Dividing by $4\tau$ above the cutoff and adding the early mass gives integrated excess $O(\tau)$.
The radius $\lceil10Ds_j\rceil$ leaves tail at most $\exp(-(50\pi-4)D^2)\le\tau/4$.
Truncation adds at most twice that lost mass and retains integrated cardinality at least $1-\tau/4$.
Averaging and translating thus give a nonempty set, with the singleton available for an empty generator list.
At most $2k$ chosen indices cost another $8\tau k$ below the cutoff for a set of size $k$.

With $\tau=c e^{-4H}$, the dimension and log radius are $O(e^{4H})$, giving $\log(2k)\ll e^{8H}$ by counting the box.
The first independent rows are selected over $K$ before embedding and analytic division.
On the retained rows this division is triangular, multiplying each rank $r$ minor by $e^{-rL_\sigma}$ after embedding.
The finite determinant bound and product formula give mean log modulus at least $-rH$ for a fixed nonzero transformed minor.
At rank $2k$ choose $k$ retained indices outside the shift set.
Their total mean squared row norm is at most $C\tau k$ and the remaining means are at most two.
The row determinant bound and concavity give at most $-2kH+(k/2)\log(2Cc)$, strictly too small for a fixed $0<c\le1/2$ with $2Cc<1$.
This includes $H=0$.
At smaller rank the signed minors of a column basis and one extra column yield a relation over $K$ with both rows nonzero by independence of distinct shifts of either polynomial.
The divided column norms are at most one, so the joint height of these minors is at most $rH\le2kH$.
This proves the claimed support and height bounds before any choice of $q$.

Scaling by one coefficient of $V$ makes every local coefficient maximum at least one, so the mean archimedean log maximum is at most $2kH$.
Fourier coefficient extraction gives $\sup|V^\sigma|\ge1$, even for negative exponents.
BS13, Theorem 2.1, p. 556 applies with complex coefficients and purely imaginary frequencies on $[0,2\pi]$.
For $m_0\ge2$ its exponential factor equals one, giving relative sublevel length at most $c_0 e^{-t/(m_0-1)}\le c_0 e^{-t/k}$ with an absolute $c_0\ge1$.
Null sets satisfy the bound directly and one normalized term has modulus one.
The expected number of roots in the sublevel set is $q$ times its relative length by the power map.
Integrating $\min(1,c_0q e^{-t/k})$ with the split at $k\log(c_0q)$ gives $k(1+\log(c_0q))$.
The numerator adds at most $\log k+2kH$ on average.
Images of circle zeros form a finite exceptional set.
This proves the remaining estimate in (4) simultaneously for all the spacings without a restriction on the exponent span.

### Sparse numerators and the obstruction

For every nonzero presentation over $K$, integrality of $B$ gives $\|U\|_{\mathfrak l}\le\|V\|_{\mathfrak l}$ at each finite prime.
The maximum for $V$ bounds both $\|C_U\|_{\mathfrak l}$ and $|V(\alpha)|_{\mathfrak l}$.
It is attained by a coefficient $c_{\mathfrak l}$ and equals one away from finitely many primes.
At any prime satisfying the hypothesis of (5), the value $C_U(\beta)/c_{\mathfrak p}=A V(\alpha)/c_{\mathfrak p}$ is a unit.
Thus all $C_U(\xi)/c_{\mathfrak p}$ are units at every prolongation, for every spacing.
This establishes the characteristic zero nonvanishing needed in (7) for arbitrary coefficients under exactly the stated local test.

At infinity the sum before combining terms has at most $\#U$ summands bounded by the joint coefficient maximum times the endpoint maximum.
Taking full logarithms on the grid, dividing by $N$ and using (7) adds the finite log maxima exactly once, even when some are negative.
This gives $A_L/N\le\log\#U+h_{\rm coeff}(U,V)+(q-g_q(U))h$.
The identity $A_L/N=qh-D_L/N$ proves the upper inequality in (5).
At most $\#U+1$ positive cyclic distances sum to $q$, giving the lower inequality.

For bounded $J(B)$, (6) and $h\le1/d$ bound $H$ and allow a uniform bound on $k$.
Equation (4) then gives the claimed logarithmic gap estimate when $D_L/N\le1$.
If even one pair within the stated bounds passed the test at even one eligible prime, (5) would give $qh\le(k+1)(D_L/N+2kH+\log k)$.
Thus as $qh\to\infty$ the exclusion eventually holds for every such pair over every coefficient field and every prime above $p$ where $A$ is a unit.
The zero residues of $C_U$ use division by the locally maximizing coefficient of $V$.
A further argument would be needed to decide nonvanishing in characteristic zero.

For $B_0$, the numerator and reciprocal denominator in the geometric quotient each cost at most $\log2$, since the denominator has mean log modulus zero.
The value reduces to $n\ne0$ in characteristic $p$.
In the Laurent quotient modulo $X^{nT}-1$, multiplication by $X^T$ fixes $U$ and permutes indices in cycles of length $n$.
Collecting powers cannot create more than $\#U<n$ occupied positions, so the entire list is zero.
Cancelling $B_0$ in the Laurent domain gives divisibility of $V$ by $X^T-1$.
After division by any local maximizing coefficient, a monomial shift and monic division preserve integrality of the quotient at that prime.
Evaluation at the unit $\alpha$ therefore gives zero residue at every prime above $p$.
Infinite order of $\alpha^T$ makes the values for different $n$ distinct, so at most one can realize the prescribed $A$ for fixed input.

### Quantifiers and source limits

At degree $j$ and total log measure at most $\log2$, the coefficient bounds $2\binom ji$ and the constant competitor two give attainment of the positive minimum through each bounded degree.
Failure of a uniform positive gap forces infinitely many strict decreases to zero.
Below $\log2$ the leading coefficient has modulus one, a zero root would contradict strictness, and the nonzero constant coefficient has modulus at most $e^\mu<2$.
A proper factorization would give a lower-degree positive competitor by additivity.
This supplies precisely the irreducible units up to sign needed from C933 v35.
A nonzero integer in the ideal generated by $P,P'$ excludes only finitely many primes, leaving a choice of odd $p$ on each input.

With $\alpha,p$ fixed and $b=\lfloor(a-s)/2\rfloor$, the two exponents of $p$ in $q/T$ and $N$ are the floor and ceiling of $(a-s)/2$.
Thus $D_L=O_{\alpha,p}(a)$, $D_L/N\to0$, $qh\to\infty$ and $\log(2dN)=o(qh)$.
Both sides of (3) give the asserted ratio even for an infimum over fields.
The quantity $\log\log M=\log(a\log p)$ can exceed $(\log d)^\delta$ for each fixed $\delta>0$ after the input and prime are chosen.
This order of choices supplies no uniform rate along varying records.
The estimates leave open a useful nonvanishing criterion for the prescribed value and the unrestricted Mahler gap.

The local source evidence suffices for the stated uses.
I used the documented Stacks statement as inspected on 15 October 2026, the two-logarithm theorem as stated by Wüstholz and the measurable-set inequality as stated by Bownik and Speegle.
The local Stacks inspection includes the displayed proof and leaves its ancestors unchecked.
I checked the specializations from the recorded statements without reauditing the original external proofs or acquiring new editions.
BGH21 v5, Section 2, p. 4 supplies only the valuation convention here.
The input decisions select proofs at the cited versions.
I compared the prior findings with my checks of the common support, places, sublevel estimate, binomial expansion and record argument.
I used the two historical comparisons only to delimit the scope of the opening discussion.
I found no outstanding mathematical dependency or source mismatch within this scope.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Opening comparison](../../claims/Yin_C_G1036_v11.md#origin) | I checked the integral constant and the scope of the auxiliary poles. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1036_v11.md#statement) | I checked the hypotheses, all fields, the normalization and all assertions (1)–(5). |
| [Finding](#finding) | [Order and reduction](../../claims/Yin_C_G1036_v11.md#order) | I checked the exact lift in the order, existence of a unit component and simultaneous reduction. |
| [Finding](#finding) | [Orbit norm](../../claims/Yin_C_G1036_v11.md#norm) | I checked the two bounds for the deficit for all allowed exponents. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G1036_v11.md#heights) | I checked both local normalizations, the pole coordinate and (6). |
| [Finding](#finding) | [Product](../../claims/Yin_C_G1036_v11.md#product) | I checked Laurent division, the determinant ideal and (7) at arbitrary finite primes. |
| [Finding](#finding) | [Progression](../../claims/Yin_C_G1036_v11.md#progression) | I checked both support cases, the construction over the order and the asymptotic in (3). |
| [Finding](#finding) | [Exponent classes](../../claims/Yin_C_G1036_v11.md#classes) | I checked the cyclic representatives, the square average and the first inequality of (4). |
| [Finding](#finding) | [Fiber maximum](../../claims/Yin_C_G1036_v11.md#maximum) | I checked the common presentation and the integral of the sublevel bound in (4). |
| [Finding](#finding) | [Sparse numerator](../../claims/Yin_C_G1036_v11.md#sparse) | I checked the single-prime test, grid nonvanishing and both inequalities in (5). |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G1036_v11.md#limits) | I checked the record quantifiers, every eligible prime and the geometric sum example. |
| [Finding](#finding) | [C1036 v7 comparison](../../claims/Yin_C_G1036_v7.md#statement) | I compared (3)–(5) for the specified Frobenius poles and the allowance at zero and infinity. |
| [Finding](#finding) | [C1036 v7 heights](../../claims/Yin_C_G1036_v7.md#places) | I checked the denominator identity (6) at the displayed integral pair. |
| [Finding](#finding) | [C992 v25 comparison](../../claims/Yin_C_G0992_v25.md#statement) | I compared the cleared numerator in (1) and the empty interval in (A). |
| [Finding](#finding) | [C992 v28 precision](../../claims/Yin_C_G0992_v28.md#precision) | I checked the binomial mechanism in (6) and its direct use in the order. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked the product formula and changes of field for the two maxima. |
| [Finding](#finding) | [C904 v309 common support](../../claims/Yin_C_G0904_v309.md#box) | I checked the argument for the pair with second entry one, including both quantitative bounds. |
| [Finding](#finding) | [C904 v330 sublevels](../../claims/Yin_C_G0904_v330.md#circle) | I checked the sublevel step of (6) with an arbitrary normalized coefficient. |
| [Finding](#finding) | [C933 v35 minima](../../claims/Yin_C_G0933_v35.md#records) | I checked the attainment and strict decrease argument in (9) through irreducibility and the unit conclusion. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability measure and natural logarithm in Section 1 of v1. |
| [Finding](#finding) | [Den09 U001 deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the passage from Jensen to the root formula including the leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the treatment of boundary zeros in the electronic edition. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute height and degree factor in v2. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#the26b-u002) | I checked both inclusion hypotheses and lying over for every chosen component under Tag 00GQ. |
| [Finding](#finding) | [Wus02 U001 theorem](../literature/Wus02/Yin_U001.md#logarithmic-form) | I checked the degree, constant and three modified heights for the nonzero form. |
| [Finding](#finding) | [Wus02 U001 distance](../literature/Wus02/Yin_U001.md#unit-circle) | I checked the nearest integer, both distance cases and the conversion at exponent $L$. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked integer prime orders and absolute residue norms at the finite places. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | I checked Theorem 2.1 for measurable sets and all the Laurent frequencies used here. |
| [Finding](#finding) | [C904 v275 local degrees](../../claims/Yin_C_G0904_v275.md#layers) | I checked the embedding weights and norm formula (16) used for the places. |
| [Finding](#finding) | [C904 v279 conventions](../../claims/Yin_C_G0904_v279.md#statement) | I checked the projective sign and scalar invariance in (1). |
| [Finding](#finding) | [C904 v284 minors](../../claims/Yin_C_G0904_v284.md#rows) | I checked the triangular transformation and bounds (4) and (5). |
| [Finding](#finding) | [C904 v284 relation](../../claims/Yin_C_G0904_v284.md#translates) | I checked the recovery by signed minors on a basis and one extra column. |
| [Finding](#finding) | [C147 v199 majorization](../../claims/Yin_C_G0147_v199.md#separation) | I checked the Poisson argument used for complex columns and the square sums. |
| [Finding](#finding) | [C147 v310 shift estimate](../../claims/Yin_C_G0147_v310.md#shifts) | I checked the range and the cost of (1)–(2) for the averaged mass. |
| [Finding](#finding) | [C147 v310 overlap](../../claims/Yin_C_G0147_v310.md#affinity) | I checked the lattice comparison and width change. |
| [Finding](#finding) | [C345 v924 parity](../../claims/Yin_C_G0345_v924.md#correlation) | I checked the parity identity and the translate inequality used for inclusion. |
| [Finding](#finding) | [C147 v310 stages](../../claims/Yin_C_G0147_v310.md#stages) | I checked the removal budget and the weighted average including the residual mass. |
| [Finding](#finding) | [C147 v310 excess](../../claims/Yin_C_G0147_v310.md#bounds) | I checked the two pair estimates and integration giving (7). |
| [Finding](#finding) | [C147 v310 radius](../../claims/Yin_C_G0147_v310.md#cutoff) | I checked the tail, intersection and size of the translated set. |
