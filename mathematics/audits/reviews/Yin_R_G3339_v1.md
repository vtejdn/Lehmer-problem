---
author: Yin
---

# Independent review of the signed cyclic products in C1030 v1

## Finding

I found no mathematical gap in the full statement and argument of [C1030 v1](../../claims/Yin_C_G1030_v1.md#statement), including (1)–(14) and the final conditional implication.
The estimates apply to the prescribed family and the specified factors.
The distribution of primitive residues among the factors remains undetermined.
This finding gives no Task verdict.

Sheng Yin is the human author of this review, recorded at 2027-01-01T14:13 UTC.
I reviewed the working file `mathematics/claims/Yin_C_G1030_v1.md` with SHA-256 `3B2D84A13EAA03469300CA2DA9935BB84DA9F31F8430AC8D08B22CE3B8452586`.
I worked as an isolated agent in a fresh context and had no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the selected decisions for C147 v6 and C855 v2, the relevant portions of their adopted findings and the cited source units.
I received no development discussion or author defense.

### Integral polynomial and root bounds

The cyclic row and column indices give the sign $(-1)^{u_{j-1}u_j}\epsilon_j^{u_j}$ at position $j$ and weight $a_ju_j$ in the exponent.
Complementation changes the adjacency count by the even number $2h-2\sum_j u_j$ and multiplies the sign from the positions by $\prod_j\epsilon_j=1$.
Positive weights make both extreme words unique, with coefficient one.
The degree is at most $4hL+L^2+3h(2h-L)\le8h^2$.
For $L=h$, every sum of two weights is at least $2h$.
With the four negative positions fixed at $3h$, the coefficients from $h+1$ through $2h-4$ recover exactly the chosen subset of the $h-4$ possible weights.
This gives $2^{h-4}$ distinct choices even at $h=4$, where the subset is empty.

At $X=1$ the product is $2^{h-2}(-4I)$, giving trace $-2^{h+1}$.
The sign at zero and reciprocity give a positive exterior root.
For $0<|X|<6^{-1/h}$ one has $|tw|<1/3$ throughout $|w|\le2$, so the slope denominator stays nonzero and the image has modulus strictly below two.
Each determinant is $-2t\ne0$.
Trace zero would make the square of the product a nonzero scalar and fix every boundary line, contradicting strict inclusion.
Excluding zero separately and applying reciprocity gives both weak endpoints of the annulus in (2).

For $0<x\le1$ with $x^{3h}\ge3/5$, the initial even block $C$ is entrywise nonnegative by the paired product, whose upper left entry is positive.
Left and right multiplication by each positive-argument matrix preserve the cone $p\ge q\ge0$ on columns and rows respectively.
Applying them to the first coordinate vector gives $C_{21},C_{12}\le C_{11}$ with $C_{11}>0$.
The last four indices lie beyond $L$ even when $h=L=4$, so each unsigned argument belongs to $[3/5,1]$.
I multiplied the last four matrices and divided by $(1+a)(1+c)$.
The diagonal entries are $st-b$ and $d_0(sbt-1)$, and the cross terms are $d_0(bt-s)$ and $t-sb$.
As $0\le s,t\le1/4$, the second diagonal entry is negative and each cross term is at most $1/4$.
Consequently the normalized trace is at most $(1/16-3/5+1/2)C_{11}=-3C_{11}/80$.
This excludes equality at the inner positive threshold and gives the strict lower bound for every positive exterior root by inversion.

### Exact valuations and multiplicity

Fix a place over two in the common splitting field with $\nu(2)=1$.
Put $v=v_i$.
The reductions of all $v$ roots of $X^v-1$ are distinct by separability in characteristic two, so reduction preserves orders and identifies the primitive roots on both sides.
Multiplying out $T(A)T(1)T(B)$ gives $2T(AB)$.
Each pair at distance $1\le k<i$ from $i$ has positive signs and exponent sum $2v$, so the first $2i-1$ positions give $2^{i-1}T(1)$.
This includes the empty sequence of pairs at $i=1$.
Cyclically moving the last negative position to the front combines it with position $2i$ of positive sign, including $2i=L$, and gives precisely the negative argument and factor $2^i$ in (11).
The combined exponent lies strictly between $v$ and $2v$ since its deficit from $2v$ is $4h-1-a_{2h}\in[h-1,3h-1]$.
Every remaining progression exponent lies in the same open interval and the tail exponents lie below $v$.

Modulo two the column times row decomposition gives the trace as $\prod(1+t)$.
All these factors for the residual trace are nonzero at a primitive residue, proving $\nu(P(\zeta))=i$ exactly.
For the original polynomial only the factor $1+X^v$ vanishes there, and its derivative is nonzero.
Reducing the full monic linear factorization therefore gives one root of $P$ counted once above this residue.
All other differences from $\zeta$ are units, so the unique difference has valuation $i$.
For each monic divisor $Q$, separability of $\overline\Phi_v$ makes the gcd degree the number of distinct primitive residues represented in $Q$.
The product of the $Q(\zeta)$ equals the resultant up to sign, and the normalized valuation restricts to $\nu_2$ on the resulting rational integer.
This proves nonvanishing and (3), allowing repeated factors elsewhere and the divisor one.

For a torsion lift the quotient $\eta=\alpha/\zeta$ would reduce to one and differ from one by (10).
Its odd order part is trivial by injectivity of reduction on odd order roots of unity.
For order $2^k$ with $k\ge1$, the equality $\eta^{2^{k-1}}=-1$ gives $1-\eta\mid 2$ by the geometric sum.
Thus $\nu(\zeta-\alpha)\le1$.
For $i\ge2$ all $\varphi(v_i)$ primitive residues survive the removal of every cyclotomic factor with full multiplicity.
At $i=1$ this argument permits equality.

### Total measure

For a nontorsion unit of degree $d$, the Vandermonde product used in C147 v6 has degree $K(K^2-1)/6$ and circle bound $K^{K/2}$ by the row norms.
The polynomial and its reversal give the stated bound on both sides of the circle.
For $m\le M\le K/2$, at least $K/(4m)$ multiples of $m$ have weight at least $K/2$, including the endpoint $2m=K$.
Dividing by $K^2/8$ after summing over embeddings gives $4d\log K/K$ and a measure coefficient $(4/3)(K-1/K)$ at power one.
Monic rational factors of $P$ are integral and have unit constant terms.
For each irreducible factor of $F\mid P_{\rm nt}$ the full norm is the absolute resultant, a positive integer at every order.
Adding with factor multiplicities and retaining the dyadic contributions at the distinct $v_i<6h$ for $i\ge2$ gives (13) with $M=6h$ and $K\ge12h$.
For $F=1$ both sides vanish.

For $F=P_{\rm nt}$ the measure is unchanged and $f\le8h^2$.
When $L\ge h^{1/4}$ and $h$ is sufficiently large, $I$ starts at least at two and $N\ge L/8$.
The step two is invertible modulo every odd prime $p$, giving at most $N/p+1$ multiples.
The union bound over prime divisors loses at most $N\sum_{k\ge3}k^{-2}+1+\log(6h)\le N/2+1+\log(6h)$ from the initial count $N$ in the sum of totient ratios.
Hence $\sum_I\varphi(v_i)/v_i\ge N/4$ uniformly for large $h$.
Weighting by $i\ge L/4$ proves (14) with $c_0=(\log 2)/128$.

With $B=\max\{h,h^2\log(2h)/L^2\}$ and fixed $A\ge256/c_0$, the ceiling satisfies $12h\le K\le2AB$ and eventually $\log K\le4\log(2h)$ since $B\le h^3$.
The degree term is at most $128L^2/A\le c_0L^2/2$.
The remainder gives $m(P)\ge3c_0 L^2/(16AB)$, with $L^2/B$ exactly the minimum in (4).
For $L<h^{1/4}$ this minimum is at most $1/(h\log(2h))$, covered by (2).
The same root bound covers the bounded range of $h$ with an absolute constant since the minimum is at most $h$.
The upper bound is $8h\log 6$.
At the stated threshold the two terms are at least $c^2\sqrt{\log(2h)}$ and $c^4$.
For $L=h$ the minimum is $h$, so the contribution limit $(\log 6)/h$ per exterior root gives the quadratic count with multiplicity.

### Individual factors and the remaining question

Let $Q$ now be a monic noncyclotomic irreducible factor of $P$ of degree $d$.
Every root of $Q$ is a nontorsion unit.
I checked the normalization in part A of C855 v2 with both embeddings at a complex place.
Under its ordinary norm descent the square sum changes by $e/f$ and the degree by $1/(ef)$, since each of the $e$ extensions has the same modulus and each norm conjugate is repeated $f$ times.
Thus the squared quantity changes by $1/f^2$, and the endpoint bound applies back at the original degree even when powers lower degree.
At a power-stable reciprocal endpoint of degree $D'$, (SC9) and (SC14) at $s=1$ give $10E_2\ge1/(2D')$, and pairing opposite logarithms doubles $E_2$ in the full square sum.
At a nonreciprocal endpoint the accepted Smyth bound and Cauchy–Schwarz give a raw norm at least $2\log\theta_0>2/5>1/\sqrt{10}$.
Thus $d\sum_j u_j^2\ge1/10$ at the original degree.
The unit constant term gives $\sum_j u_j=0$, so $\sum_j|u_j|=2m(Q)$.
The annulus bounds the square sum above by $2m(Q)(\log 6)/h$, proving (5).

Suppose $Q$ has a positive root $\beta>1$.
For $r\ge1$ write $e_r$ for the degree of $\mathbb Q(\beta)$ over $\mathbb Q(\beta^r)$.
Separability gives exactly $e_r$ extensions of the identity on the smaller field to embeddings of the larger one.
Their images of $\beta$ are distinct roots of $Q$ with common modulus $\beta$.
Their contributions give (6), and the ratio of each such degree to $h$ is bounded by $3m(Q)/\log(5/3)$ uniformly in $r$.

For any sequence of the specified irreducible factors with $h\to\infty$ and $m(Q)\to0$, equation (5) forces $d/h\to\infty$.
For $U=h+\sqrt{d\log(2h)}$ and fixed $A\ge12$, the choice $K=\lceil AU\rceil$ gives $\log K\le3\log(2h)$ eventually by $d\le8h^2$.
After division by $U$, the right side of (13) is at most $12/A+(4/3)(A+1)m(Q)$.
Taking the upper limit first and then sending $A$ to infinity proves (7) since $\log 2>0$.
For $L=h$ the indices in (8) eventually start at two or higher, $i/v_i\ge1/24$ there and $U=O(h\sqrt{\log(2h)})$.
This gives (8) and the proposed conditional exclusion for the least positive exterior root.
The argument supplies no lower bound of the required size for that factor's own residue count.

### Source evidence and limits

The cited local source records support the uses checked here.
I accept the Haar probability convention from Den09 v1 and the centered Jensen identity in Hay59 at the recorded TIFR edition and inspection scope.
Removing a monomial at zero preserves the integral, and adding the interior corrections to the logarithm of the remaining constant term gives $\log|c|+\sum_j\log\max(1,|\alpha_j|)$.
Boundary zeros are logarithmically integrable with zero correction.
The Den09 unit attributes this calculation to the local deduction from Jensen's formula.
The Erd14 v1 comparison agrees with the two coordinates of $T(X^{2^j})$ acting on a column.
C985 v1 supplies the projective method only.
I used the existing independent coverage of C855 v2 for its underlying square norm theorem, including the reciprocal capacity argument and accepted nonreciprocal input.
I did not re-audit the upstream source proofs or inspect original PDFs anew.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1030 construction](../../claims/Yin_C_G1030_v1.md#origin) | I checked the two mathematical comparisons and the scope of the family. |
| [Finding](#finding) | [C1030 statement](../../claims/Yin_C_G1030_v1.md#statement) | I checked all parameters, conventions and conclusions in (1)–(8). |
| [Finding](#finding) | [C1030 cyclic words](../../claims/Yin_C_G1030_v1.md#words) | I checked (9), signs, degree and distinct tail choices. |
| [Finding](#finding) | [C1030 annulus](../../claims/Yin_C_G1030_v1.md#annulus) | I checked the value at one, root existence and both radial endpoints. |
| [Finding](#finding) | [C1030 positive roots](../../claims/Yin_C_G1030_v1.md#positive) | I checked both cone inequalities and strict negativity through the threshold. |
| [Finding](#finding) | [C1030 odd orders](../../claims/Yin_C_G1030_v1.md#evaluation) | I checked the cyclic collapse, residual signs and exact valuations in (10)–(11). |
| [Finding](#finding) | [C1030 factor contributions](../../claims/Yin_C_G1030_v1.md#factors) | I checked (12), simple lifts, gcd counts and the cyclotomic exclusion range. |
| [Finding](#finding) | [C1030 harmonic estimate](../../claims/Yin_C_G1030_v1.md#harmonic) | I checked (13)–(14), uniform constants, small ranges and the exterior root count. |
| [Finding](#finding) | [C1030 individual factors](../../claims/Yin_C_G1030_v1.md#individual) | I checked the degree and field bounds and both limiting estimates. |
| [Finding](#finding) | [C1030 limits](../../claims/Yin_C_G1030_v1.md#limits) | I checked the conditional implication and the undetermined residue allocation. |
| [Finding](#finding) | [C147 v6 harmonic bound](../../claims/Yin_C_G0147_v6.md#harmonic) | I reconstructed (1) at power one with the full embedding count and cutoff $6h$. |
| [Finding](#finding) | [C147 v6 full norms](../../claims/Yin_C_G0147_v6.md#places) | I checked the power-one identification with absolute resultants. |
| [Finding](#finding) | [C855 v2 part A](../../claims/Yin_C_G0855_v2.md#statement) | I checked the universal unit hypothesis and the squared constant at degree $d$. |
| [Finding](#finding) | [C855 v2 unit normalization](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked the weights in (SC16)–(SC17). |
| [Finding](#finding) | [C855 v2 descent](../../claims/Yin_C_G0855_v2.md#the-exact-square-norm-change-in-c231s-descent) | I checked the degree and embedding factors in (SC18)–(SC19). |
| [Finding](#finding) | [C855 v2 reciprocal estimate](../../claims/Yin_C_G0855_v2.md#explicit-radial-square-mass-consequences) | I checked the passage from (SC14) and the established (SC9) to (SC15). |
| [Finding](#finding) | [C855 v2 endpoints](../../claims/Yin_C_G0855_v2.md#reciprocal-and-nonreciprocal-endpoints) | I checked the coverage of both alternatives in (SC20). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention in v1, section 1, pages 1–2. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction including the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered correction sign and circle zeros in Part I, section 1.2, pages 3–4, (1.2). |
| [Finding](#finding) | [Erd14 U001](../literature/Erd14/Yin_U001.md#erd14-u001) | I checked only the paired recursion in v1, section 1, pages 2–3. |
| [Finding](#finding) | [Erd14 retained edition](../literature/Erd14/Yin_U001.md#retained-original-check) | I checked the scope of the recorded page comparison for that recursion. |
| [Finding](#finding) | [C985 v1 method](../../claims/Yin_C_G0985_v1.md#product) | I checked attribution of the scalar-square contradiction and verified the new disk directly. |
| [Finding](#finding) | [R1255 v1](Yin_R_G1255_v1.md#finding) | I checked the adopted evidence for C147 v6 at the determinant and norm interface. |
| [Finding](#finding) | [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the adopted evidence for the C855 v2 unit bound and its source limits. |
