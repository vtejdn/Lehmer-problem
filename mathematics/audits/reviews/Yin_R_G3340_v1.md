---
author: Yin
---

# Full orbits for moments with phase weights in C1028 v18

## Finding

At 2027-01-01T14:25 UTC I found **no mathematical gap** in (3), (4) or the stated consequences under their respective hypotheses.
I checked the entire working file [C1028 v18](../../claims/Yin_C_G1028_v18.md#statement) at SHA-256 `EC35BE4C4C66F5F9BFBA62A877497901439041D8DAA79EE4BA48CAB3FAC808B3`.
Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in developing or repairing the argument.
I received the fixed input, the objective, the questions for review and the main agent's startup information.
I formed my initial findings from the candidate and the relevant mathematical bodies of its dependencies with assessment histories withheld.
I then checked the applicable input decisions, earlier review scopes and local source evidence.
I received no proposer discussion or defense.
This finding concerns the intermediate implication and gives no Task verdict.

### The pair and its circle cost

At $X=x(1+t)$ the summand indexed by $x$ has principal part $w_x/(Mt)$ and the other summands are regular.
Thus every point is a genuine simple pole and the numerator is nonzero.
The coefficients of $f$ through degree $n$ are integral by (1), including zero constant term.
Multiplication by the monic integral $D$ gives every coefficient of $F$ since $\deg F\le n$.
The finite maxima of the pair are one, also at ramified primes.
Factoring out $D$ almost everywhere and counting every embedding gives $T(F,D)=W+\mathbb E_\sigma I(f^\sigma)$ since the roots are units.

For $B=1+n/M$ the inside and outside formulas give a constant of modulus at most $n/(MB)$ and eight or fewer positive kernel sums up to unit scalar factors and reflection of the variable.
Each sum has mass at most $n/(MB)$ by splitting the embedded weights into signed real and imaginary parts.
For $|b|\le1$ the real part of $1/(1-bZ)$ is nonnegative in the disk and on its regular boundary.
Hence $|1+K|\ge\max(1,|K|)$ there.
Jensen applied separately to the numerator and denominator gives mean $\log(1+K(0))\le\log 2$ for $\log|1+K|$, with integrable boundary singularities.
Bounding the sum by nine times the product of the individual maxima with one and restoring $B$ once proves (5) with coefficient one on $\log B$.

### The box at the actual joint height

I checked the one-variable construction of C904 v309 before any use of rational divisors or of invariance of pole orders.
Poisson majorization gives two bounded analytic quotients at each embedding, with total squared Taylor mass at most two by integration on increasing radii.
The same bound holds for the averaged mass.
In C147 v310 the parity decomposition modulo twice a lattice gives the translate inequality by Cauchy–Schwarz.
Summing over cosets proves monotonicity even for different ranks by absolute convergence, and the orthogonal sum and difference map gives $A_{\sqrt{2}s}(y)^2\ge A_s(y)$ for Gaussian width $s$.
At the selected stage in C147 v310 the weighted mass sum is at most $3\tau$ by averaging.
Earlier translates contribute $O(\tau)$ to the integrated excess by the decay $16^{-(j-i)}$.
Close later pairs come from the same or adjacent stages and contribute at most $4\tau v$ to the square of the remaining mass $v$.
The other pairs have integrated contribution $O(\tau^2)$ by the summable bound $4^a(15/16)^{256^{a-1}}$ for stage distance $a\ge1$.
Division by $4\tau$ and the cutoff of mass at most $\tau/4$ give the exterior row estimate with an absolute constant.

With $\tau=c e^{-4H}$ the dimension and the log radius are $O(e^{4H})$, so counting the box gives $\log(2s)=O(e^{8H})$ for the size $s$ of the shift set.
The first independent rows are chosen before division, so the triangular transformation scales a maximal minor of rank $p$ by $e^{-pL_\sigma}$ at each embedding.
At rank $2s$ the product formula gives a mean logarithm at least $-2sH$.
At least $s$ retained rows lie outside the shift set, with total mean squared norm for any chosen $s$ of them at most $C\tau s$.
The other $s$ norms squared have means at most two.
The row determinant bound and concavity give at most $-2sH+(s/2)\log(2Cc)$, a contradiction for $2Cc<1$ even at $H=0$.
The signed minors at smaller rank give a relation over the given field with both rows nonzero and coefficient height at most $pH\le2sH$ by the column norm bound.

The choice of $C_0$ gives $\log(2s)\le(\log\log u)/8$ and $k,\log(2R)=O(\sqrt{\log\log u})$.
In particular $k\log(2kR)=O(\log\log u)$ and $s^2(1+W)\ll(\log u)^{1/4}(1+\log\log\log u)=o(\log u)$.
A gap exceeding $n$ leaves disjoint product intervals, so each occupied block presents $f$ and deletion decreases or preserves every coefficient maximum.
Subtracting the lift of the block minimum puts every chosen vector in the doubled box and gives distinct weights in $I\subseteq[0,sn]$.
The system has positive rank since $f$ has a pole.
Reducing free coordinates modulo a nonzero pivot determinant preserves integral pivot coordinates by the adjugate formula.
The determinant and cofactors are bounded by $(kR)^k$, giving $\|v\|_2\le(2kR)^{O(k)}(1+sn)\le M u^{o(1)}$ using $n/M\le\log u$.

### Counting exceptional parameters

Let $r$ be the number of short minima, $d_T=k-r$, $g=\gcd_i |v_i|$ and $D_0=2kR$.
Saturation gives a split torus with a Laurent polynomial ring, and the character quotient retains the distinct occupied weights since $v$ annihilates the relations.
In particular every factor of the denominator specializes nontrivially.
The primitive direction $v/g$ parametrizes the image curve injectively, giving exactly $g$ parameter preimages under $v$.
The remaining relations generate a finite-index subgroup of the full perpendicular lattice together with the saturated prefix, so their common zero set on $T$ is a finite disjoint union of translates of that curve.

A monomial shift gives degree at most $D_0$ for the denominator and each test.
Over a common number field of definition of all the geometric components, the sum of divisor degrees is at most $D_0\deg T$.
Each test proper on its divisor costs at most another factor $D_0$ and leaves dimension at most $d_T-2$.
For $d_T=1$ the divisor is a point and a nonvanishing test there gives no exceptions.
Otherwise a contained component costs no factor at a later cut and a proper cut costs at most $\sqrt k\lambda_i$ while lowering dimension.
Induction on the remaining cuts bounds the final sum of degrees from any component by its degree times the largest product of at most its dimension many remaining factors.
A positive-dimensional final component meeting the image curve would contain it, contradicting nonzero specialization of the divisor equation.
Thus isolated points suffice even when other translates contribute components of positive dimension.

For $d_T\ge2$ and up to four tests per divisor the parameter count is bounded by
$$
 4gD_0^2\deg T\prod_{i=r+2}^{k-1}\sqrt{k}\lambda_i
 \le 4D_0^2 2^{k/2} k^k \|v\|_2/\lambda_{r+1}.
$$
Indeed $\deg T\le 2^{k/2}\prod_{i\le r}\lambda_i$, and the full lattice has covolume $\|v\|_2/g$ by extending its basis by a vector pairing to one with $v/g$.
Minkowski's bound in its real span cancels the preimage factor $g$.
The omitted minimum exceeds $B_1$ and the prefactor costs $u^{o(1)}$, proving (8) with the changed sizes.
The case $k=1$ already belongs to $d_T=1$.

### Orders and rounding

For an irreducible $Q$, divisibility of a nonzero Euler derivative by $Q$ forces the quotient to have zero coordinate widths by additivity of widths and support inclusion.
The resulting monomial translates a finite support into itself, hence has exponent zero.
The divisibility criterion is therefore constancy of the direction's weight on the support, including the zero derivative case.
A specialization with a nonzero root excludes constancy for $v$.
The pivot construction on the $r$ short relations gives spanning integral directions of size at most $B_1^r$ by the row determinant bound, with the coordinate directions available for $r=0$.
Linearity supplies one $c$ per divisor with $Q\nmid\partial_c Q$.

Every pole requires a factor with $l>j$ because orders add after specialization.
The Vandermonde matrix of the distinct Euler weights bounds multiplicity at a nonzero root by the term count minus one, so $l<s$.
Write $V=Q^lV_0$ and $U=Q^jU_0$ on $T$.
Modulo $Q$ the three tests give $l!(\partial_v Q)^lV_0$, $l!(\partial_c Q)^lV_0$ and $j!(\partial_v Q)^jU_0$.
Each is nonzero in the quotient domain, also for $j=0$.
Off their zeros the specialized factor has a simple zero and both residual factors are nonzero.
The pole has order $l-j=1$, and its coefficient in the parameter $t$ is $U_0/((\partial_v Q)V_0)=w_y/M$.
The mixed derivative on $V$ contributes $l!$ against $(l-1)!$ on $U$, giving exactly the factor $Ml w_y^{-1}$ in (9).

Comparing the fractional parts of the first $\lceil e^{u^{2/3}}\rceil^k+1$ multiples starting at zero gives one $q,a$ for all divisors with $\log q\le u^{2/3+o(1)}$.
Each integer pairing of $a$ with a short relation has modulus at most $\sqrt k B_1 e^{-u^{2/3}}<1$, hence both $a$ and $b=qv-Ma$ descend as directions.
The first expression for the value in the rounding step is bounded at each finite prime by the joint coefficient maximum because the multipliers are integral and $y,w_y$ are units.
The second gives $|b\cdot e|/M\le kR e^{-u^{2/3}}$ at infinity.
The common nonnegative weights bound the mean evaluation cost by $sn h(y)\le s(\log u)u^{1/3}$ at the cutoff.
Together with $2sH$ and $O(sk\log(2kB_1R))$ this costs at most $u^{1/3+o(1)}$, contradicting the product formula for a nonzero value.
The mixed derivative then forces $\partial_b Q(y^v)=0$ because $(\partial_c Q)^{l-1}V_0$ is nonzero there.
When $Q\nmid\partial_b Q$, the fourth test reduces to $l!(\partial_b Q)^lV_0$, nonzero modulo $Q$ and zero at this point.
All tests retain the original box and are fixed per divisor.
If $b=0$ every factor passes the divisibility test directly.

### Common supports and occupancy

For each surviving factor, constancy of the $b$-weight gives $M\mid q(v\cdot e)$ on every support difference in the character quotient.
Consequently its own specialized zero set is stable under $\boldsymbol\mu_N$ with $N=M/\gcd(M,q)$.
This $N$ divides $M$ and exceeds or equals $M e^{-u^{3/4}}$ since $\log q=o(u^{3/4})$.
All points of $S$ outside the exceptional set are poles satisfying (9) regardless of height.
Every pole off that set with $Mh(y)\le u^{1/3}$ lies in $S$, so at most $Z+MWu^{-1/3}$ poles are missed.
Thus $G=S\setminus\mathcal X$ lies in $E$, $|S|\le n+Z\le Mu$ and $|E\setminus G|+|S\setminus G|\le3Z+MWu^{-1/3}\le Mu^{-1/4}$ eventually.

One factor supplies all zeros on each chosen coset, so $l,c$ can be held fixed on it.
In (11) differentiation only multiplies original coefficients, and substitution of $\beta t$ multiplies the coefficient of weight $i$ by $\beta^i$.
The two supports therefore lie in the same $I$ on every coset and (9) ensures the denominator is nonzero at every prescribed point.
No estimate of $Z/N$ is needed since a coset with no prescribed point imposes no equation.
The parameters of v17 are $C=1$, $\eta=1/4$ and $\kappa=1/2$, with $|I|\le s$ and the bound $|I|^2(1+W)=o(\log u)$ from (6).

I checked the stronger conclusion in v17 through the rotation argument.
The unit constant term of the recurrence for inverse nodes propagates the moment ideal in both directions.
For $s'=|I|$ the cofactor basis uses at most $2s'$ signed minors per vector, each with at most $(2s')!$ terms.
At each prescribed point a minimal vanishing part must mix the two column types somewhere in the basis, since separate vanishing would force the given denominator to vanish.
The rational relation bound applies to the signed roots, including repetitions.
Comparisons within a type and between mixed pairs leave exponents in $(I-I)\cup((I-I)-(I-I))$.
For a relation of order greater than $H_0$, the character is uniform on its image and hits a specified translate of $\boldsymbol\mu_{Q_0}$ on at most $NQ_0/H_0$ positions.
With the notation of v17 the discard costs at most $|S|\,2k_1^4 Q_0/H_0\le M u^{-5/4}$ and the common kernel $\Gamma$ has $\log(N/|\Gamma|)\le2(s')^4\log H_0\le u^{o(1)}$.
Here $\log k_1=O(s'\log(2s'))=o(\log u)$.
On each smaller coset meeting the retained set, choose a mixed pair with exponents $a,b$ at one retained point.
The resulting character has exponent $a-b$, which can vary between cosets.
On translation by $\xi\in\Gamma$ and multiplication of the phase by $\xi^{a-b}$ all terms in each minimal part acquire the same factor.
This preserves the basis equations and hence the given quotient wherever its denominator is nonzero.

For a generator $\xi$ the rotation polynomial of degree $b_0=|I-I|\le s^2$ multiplies moment $j$ by the algebraic integer $P_0(\xi^j)$.
Its output is bounded by $2^{b_0}$ at every embedding and has support in $b_0+1$ rotations of $E$.
An orbit inside $S$ gives zero output whenever all $b_0+1$ tested positions belong to the retained set.
On an orbit outside $S$ a nonzero output requires a tested position in $E$.
Its support size $r'$ is at most $3(b_0+1)M u^{-1/4}$ and its total point height is at most $(b_0+1)W$.
If $r'>0$, evaluation against the product of the other linear factors and the norm of the resulting derivative product give
$$
  \log M\le b_0\log2+\log r'+2(b_0+1)W
  \le \log M-\tfrac14\log u+o(\log u).
$$
For the first inequality the product of the derivatives is a signed square of the Vandermonde determinant, whose modulus is bounded by the product of row norms, including $r'=1$.
The second uses $s^2(1+W)=o(\log u)$.
Thus the recurrence holds everywhere.
Every cyclic interval of length $b_0$ on a nonzero orbit meets the support, so each $x\in E$ has at least $|\Gamma|/b_0\ge N\exp(-u^{o(1)})$ occupied positions in its $N$-coset.
All size errors above are bounded using (2) and absolute constants, uniformly in the field and the data.

### Full conjugate orbits and the scope of the bound

A rational algebraic unit has finite order, so the distinguished degree $d$ is at least two.
Degree preservation for $M$ separates the $M$-th powers of all $d$ conjugates and thus separates their $N$-th powers since $N\mid M$.
Their disjoint cosets have constant point height $h(\alpha)$.
Under (2) the occupancy bound implies $W\ge M^{1/4}d h(\alpha)>2M^{1/4}/\log^3(3d)$ by Vou96.
Since $d\le n\le M\log u$, this contradicts (2).
For $n\le M\log u$ we obtain $H>\tfrac18\log\log\log u-C_0$.
Combining this with the upper bound (5) gives (4) since $u=\log M$.
For larger $n$ the term $\log(1+n/M)$ alone exceeds $\log\log u$.
Exponentiating (4) at bounded $W$ and absorbing the additive one gives the stated factor $(\log\log\log M)^{1/8}$.

For strict records below $\log2$, the coefficient bound gives attainment and strict decrease rules out a zero root and a lower-degree positive-measure factor.
The leading and constant coefficients have absolute value one, and positive measure implies infinite order for the irreducible roots.
If $L=\mathbb Q(\alpha^M)$ had smaller degree, $\gamma=\mathrm N_{\mathbb Q(\alpha)/L}\alpha$ would be a unit of smaller degree.
Equal moduli over each embedding of $L$ give $m(P_\gamma)=m(P_\alpha)/[L:\mathbb Q(\gamma)]>0$, contradicting strict decrease even in the equality case.
This supplies the orbit hypothesis for every $M$.
Existence of the required moment data for general records remains open.

### Evidence and limits

I found the cited evidence sufficient at the scopes below.
I compared the selected decisions with the mathematical inputs used here.
The bodies of v16 and v17 through their final mathematical sentences, with one terminating newline, match the candidate hashes in their respective independent findings.
I checked the changed hypotheses directly throughout the geometric argument.
The large-prime conclusion of v16 serves only as a comparison.

I used the local source inspections and checked the substitutions and local deductions above.
Den09 supplies the integral convention, Hay59 supplies centered Jensen including boundary zeros, and Smy08 gives $d h(\alpha)=m(P_\alpha)$ with the leading coefficient included.
I used the recorded RS17 translate passages together with the local parity and inclusion arguments and the recorded Eve99 statement together with the local proof of the rational relation bound.
I accept the polynomial factorization input of Hun74, the two degree estimates of AAS25, the successive minima inequality of Hen02 and Corollary 2 of Vou96 at statement and applicability depth.
I did not reinspect original publications, Mann's original proof, the underlying intersection theory, Henk's proof or Voutier's determinant proof and numerical verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v18 Context](../../claims/Yin_C_G1028_v18.md#origin) | I checked how the two earlier arguments are used for unrestricted prime divisors. |
| [Finding](#finding) | [C1028 v18 Statement](../../claims/Yin_C_G1028_v18.md#statement) | I checked (1)–(4), the absolute constants, the uniform tails and the bounded height consequence. |
| [Finding](#finding) | [C1028 v18 Circle estimate](../../claims/Yin_C_G1028_v18.md#cost) | I checked integrality, the pair height identity and the single scaling in (5). |
| [Finding](#finding) | [C1028 v18 Support bounds](../../claims/Yin_C_G1028_v18.md#supports) | I checked the dimension, radius, support size, height and integral lifting in (6)–(7). |
| [Finding](#finding) | [C1028 v18 Geometric argument](../../claims/Yin_C_G1028_v18.md#geometry) | I checked (8)–(9), the four tests and the rounding error at the modified sizes. |
| [Finding](#finding) | [C1028 v18 Common exponents](../../claims/Yin_C_G1028_v18.md#profiles) | I checked (10)–(11), all hypotheses of v17 and the conclusion for each occupied point. |
| [Finding](#finding) | [C1028 v18 Consequences](../../claims/Yin_C_G1028_v18.md#conclusion) | I checked the orbit obstruction, both size ranges, the iterated logarithms and the record application. |
| [Finding](#finding) | [C1028 v16 Earlier range](../../claims/Yin_C_G1028_v16.md#statement) | I compared the former record, weight, size and prime restrictions with the new hypotheses. |
| [Finding](#finding) | [C1028 v16 Kernel sums](../../claims/Yin_C_G1028_v16.md#circle) | I checked both pole locations and the signs for complex phases. |
| [Finding](#finding) | [C1028 v16 Blocks and lifts](../../claims/Yin_C_G1028_v16.md#box) | I checked the block decomposition and pivot determinant bound with the new height and size. |
| [Finding](#finding) | [C1028 v16 Short relations](../../claims/Yin_C_G1028_v16.md#torus) | I checked saturation, the image curve, its fibers and the lattice covolumes. |
| [Finding](#finding) | [C1028 v16 Intersections](../../claims/Yin_C_G1028_v16.md#count) | I checked the degree induction, containment, isolated points and omission of one minimum. |
| [Finding](#finding) | [C1028 v16 Divisor orders](../../claims/Yin_C_G1028_v16.md#orders) | I checked transverse directions, multiplicities and the two factorials in the residue identity. |
| [Finding](#finding) | [C1028 v16 Approximation](../../claims/Yin_C_G1028_v16.md#round) | I checked the common approximant, the two local expressions and the fourth test. |
| [Finding](#finding) | [C1028 v16 Cosets](../../claims/Yin_C_G1028_v16.md#cosets) | I checked the divisibility of weight differences and the two exceptional sets in (11). |
| [Finding](#finding) | [C1028 v17 Grid hypotheses](../../claims/Yin_C_G1028_v17.md#statement) | I matched the moment, support, height, size and error hypotheses with their simultaneous choices. |
| [Finding](#finding) | [C1028 v17 Relations](../../claims/Yin_C_G1028_v17.md#relations) | I checked the cofactor basis and the need for a mixed minimal sum. |
| [Finding](#finding) | [C1028 v17 Subgroup](../../claims/Yin_C_G1028_v17.md#subgroup) | I checked the discard bound, common kernel index and preservation of the actual equations. |
| [Finding](#finding) | [C1028 v17 Rotation](../../claims/Yin_C_G1028_v17.md#operator) | I checked the moment multiplier, output size and height on all rotations. |
| [Finding](#finding) | [C1028 v17 Norm comparison](../../claims/Yin_C_G1028_v17.md#determinant) | I checked interpolation at the surviving points and the strict contradiction from the determinant. |
| [Finding](#finding) | [C1028 v17 Occupancy](../../claims/Yin_C_G1028_v17.md#occupancy) | I checked the recurrence and the stronger bound before passage to a fixed power of the modulus. |
| [Finding](#finding) | [C1028 v17 Conjugates](../../claims/Yin_C_G1028_v17.md#orbit) | I checked disjointness and the lower bound for the sum of heights. |
| [Finding](#finding) | [C904 v313 Pair convention](../../claims/Yin_C_G0904_v313.md#statement) | I checked the joint height in (1) for the actual pair before cancellation. |
| [Finding](#finding) | [C904 v313 Local maxima](../../claims/Yin_C_G0904_v313.md#places) | I checked the field extension and product formula normalization used in (5) and rounding. |
| [Finding](#finding) | [C904 v275 Local degrees](../../claims/Yin_C_G0904_v275.md#layers) | I checked the ideal exponents and embedding multiplicities in (16). |
| [Finding](#finding) | [C904 v279 Projective normalization](../../claims/Yin_C_G0904_v279.md#statement) | I checked the finite weights and invariance under common scaling. |
| [Finding](#finding) | [C904 v309 Shared box](../../claims/Yin_C_G0904_v309.md#box) | I checked the one-variable construction at the actual height over an unrestricted number field. |
| [Finding](#finding) | [C904 v284 Coefficient height](../../claims/Yin_C_G0904_v284.md#statement) | I checked the coefficient maximum convention for nonzero pairs. |
| [Finding](#finding) | [C904 v284 Independent rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked the common denominator, triangular action and both minor estimates. |
| [Finding](#finding) | [C904 v284 Signed minors](../../claims/Yin_C_G0904_v284.md#translates) | I checked the relation on all rows and its coefficient height. |
| [Finding](#finding) | [C147 v199 Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | I checked Poisson majorization and the square sum bound used for complex coefficients. |
| [Finding](#finding) | [C147 v310 Shift estimate](../../claims/Yin_C_G0147_v310.md#shifts) | I checked (1)–(2) for the averaged mass and the chosen scale. |
| [Finding](#finding) | [C147 v310 Translate comparison](../../claims/Yin_C_G0147_v310.md#affinity) | I checked monotonicity and the change of Gaussian width. |
| [Finding](#finding) | [C147 v310 Stages](../../claims/Yin_C_G0147_v310.md#stages) | I checked the generator count and the choice of a stage by averaging. |
| [Finding](#finding) | [C147 v310 Excess](../../claims/Yin_C_G0147_v310.md#bounds) | I checked the earlier translates and the close and remaining pairs. |
| [Finding](#finding) | [C147 v310 Truncation](../../claims/Yin_C_G0147_v310.md#cutoff) | I checked the mass loss, existence of a nonempty set and the bound on its radius. |
| [Finding](#finding) | [C345 v924 Parity identity](../../claims/Yin_C_G0345_v924.md#correlation) | I checked the equal parity parametrization of the Gaussian product. |
| [Finding](#finding) | [C934 v13 Factorization](../../claims/Yin_C_G0934_v13.md#proof) | I checked the use of Hun74 III.6.11–14 on pages 162–164 and localization over a field. |
| [Finding](#finding) | [C934 v13 Hun74 evidence](../../claims/Yin_C_G0934_v13.md#origin) | I checked the recorded depth of the polynomial factorization input. |
| [Finding](#finding) | [C147 v287 Prefix degrees](../../claims/Yin_C_G0147_v287.md#flag) | I checked the upper degree estimate in (2) for saturated prefixes. |
| [Finding](#finding) | [C147 v217 Euler directions](../../claims/Yin_C_G0147_v217.md#direction) | I checked the support criterion by additivity of widths in Laurent coordinates. |
| [Finding](#finding) | [C345 v204 Rational relations](../../claims/Yin_C_G0345_v204.md#orders) | I checked the prime power grouping for ratios within a minimal vanishing sum. |
| [Finding](#finding) | [C933 v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, unit roots and norm descent. |
| [Finding](#finding) | [C1028 v1 Record comparison](../../claims/Yin_C_G1028_v1.md#support) | I checked the power degree assertion at the start of this section. |
| [Finding](#finding) | [C231 v1 Relative norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding counts and possible equality in (17)–(19). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and natural logarithms in v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction with multiplicities and the leading coefficient after removing zeros at zero. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the boundary argument in the TIFR edition, Part I, pages 3–4. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute height conversion in v2, Sections 1–4, pages 322–327. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the prime ideal convention in v5, Section 2, page 4. |
| [Finding](#finding) | [RS17 edition](../literature/RS17/readme.md#edition) | I checked the recorded v3 evidence for Theorem 2.1, Corollary 2.2 (4c) and Proposition 4.3 on pages 3–4 and 8. |
| [Finding](#finding) | [AAS25 U002](../literature/AAS25/Yin_U002.md#inputs) | I checked v2 Lemmes 2.2–2.3 and the degree part of Théorème 4.1 on pages 5–6 and 8–9 for geometric components over a common field. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#minima) | I checked Theorem 1.3 in v1 on page 2 for the unit ball in the real span. |
| [Finding](#finding) | [ND26 U005](../literature/ND26/Yin_U005.md#nd26-u005-mann) | I checked the published Eve99 Section 2 evidence on pages 46–48 for signed terms and repeated roots. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked the author manuscript statement of Corollary 2 in Section 1 on pages 1 and 3–4 for the degree of the individual unit. |
| [Finding](#finding) | [R2861 v1](Yin_R_G2861_v1.md#finding) | I checked the scope of the common box calculation for C904 v309. |
| [Finding](#finding) | [R3337 v1](Yin_R_G3337_v1.md#finding) | I compared the v16 input hash and the coverage of the intersection and approximation steps. |
| [Finding](#finding) | [R3338 v1](Yin_R_G3338_v1.md#finding) | I checked the v16 input hash and the recorded scope of the geometric and source checks. |
| [Finding](#finding) | [R3334 v1](Yin_R_G3334_v1.md#finding) | I compared the v17 input hash and the scope of the uniform occupancy finding. |
| [Finding](#finding) | [R3335 v1](Yin_R_G3335_v1.md#finding) | I checked the v17 input hash and the coverage of the sharper bound and orbit application. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the scope of the independent norm descent check for C933 v35. |
