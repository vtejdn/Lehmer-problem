---
author: Yin
---

# Independent review of the shape and scale of a rational relation on five powers

## Finding

I found no mathematical gap in the [necessary conditions of C901 v622](../../claims/Yin_C_G0901_v622.md#statement), including (1) through (4) and the concluding polynomial identities, at the input scope below.
The argument applies to any choice of the given rational dependence along the shrinking sequence.
It leaves open the exclusion of the centered five-term relation.

I completed this intermediate review for Sheng Yin (Yin) at 2026-12-27T20:11 UTC as a delegated Codex reviewer in a fresh isolated context with no role in proof development.
I checked the entire 29,106-byte working file `mathematics/claims/Yin_C_G0901_v622.md` with SHA-256 `65B830EE2CDA6B6DE20170F764864D29E5CC0A98DB06E3F711F9AD833221DD4B`.
I received the fixed input, the original question, the requested checks and the applicable work instructions.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment histories and selections withheld.
The mathematical statements included their own source qualifications.
I then compared the relevant decisions, earlier findings, bindings and local source evidence.
I used no development dialogue or author defense.
This review makes no adoption or Task decision.

### The original powers and the two height bounds

The leading coefficient and the absolute constant coefficient of the primitive minimum are positive integers bounded by $\exp\mu$.
Both equal one eventually, so $\alpha$ is a unit.
Smyth's theorem on p. 169 of Smy71 applies to this algebraic integer distinct from zero and one as soon as the multiplicative measure falls below the real root greater than one of $T^3-T-1$.
The resulting embedding taking $\alpha$ to its inverse also inverts every integral power.

At a minimizing $q$, adjoining $\alpha$ to $\mathcal A(\alpha^q)$ splits the separable binomial since all roots of unity lie in $\mathcal A$.
The ratios of the images of $\alpha$ to $\alpha$ form a subgroup of the $q$-th roots of unity of order $l$ by the tower law.
Thus $l$ is integral, $l\mid q$, and the subgroup fixes $z=\alpha^l$.
Together with $z^{q/l}=\alpha^q$ this gives $\mathcal A(z)=\mathcal A(\alpha^q)$.
The degree of $\alpha$ over $\mathbb Q(z)$ is at most $l$ by the power equation and at least $l$ by extension of the base to $\mathcal A(z)$.
Galois base change at $\mathbb Q(\alpha)\cap\mathcal A$ gives $[\mathbb Q(\alpha):\mathbb Q]=elD$.
Consequently $[\mathbb Q(z):\mathbb Q]=eD$ and $eD h(z)=elD h(\alpha)=\mu$.

The minimum and inclusion give $[\mathcal A(z^n):\mathcal A]=D$ simultaneously for every positive $n$, with the same field for $-n$.
This gives the required lower bound on each rational degree.
For AD07 one can take a finite abelian subextension containing $\mathbb Q(\sqrt5)$ and the coefficients of the minimum of $z$ over $\mathcal A$.
Its relative degree for $z$ is still $D$ by irreducibility over the larger field.
Theorem 1.3 over the fixed quadratic base gives
$$
\mu/e=D h(z)\gg(\log\log(5D))^3/(\log(2D))^4.
$$
This avoids the discriminant-one exception and forces $D\to\infty$ since the right side is bounded below on bounded degree ranges.
Using $\mu<1$ gives $e\ll(\log D)^4$ and $h(z)\gg 1/(D(\log D)^4)$.

C901 v620 (1) applies to both $\alpha$ and $z$ with the same positive measure tending to zero.
It covers arbitrary rational Laurent coefficients and all integral exponents.
After deletion of zero coefficients there must be five terms, and independence of every four gives rank four and a one-dimensional rational kernel.
Writing each $N_j$ as a residue plus a multiple of $l$ uses only integral powers of the unit $z$, including negative powers.
Independence of the first $l$ powers of $\alpha$ over $\mathbb Q(z)$ forces each occupied residue to give a vanishing sum.
Minimality permits just one residue.
Translation and division of the differences by $l$ preserve every coefficient of the chosen relation at $z$.

In C944 v7 (1) and v6 (1) the term bound is five, the degree bound on the ratios is one and the original span is $lW$.
No proper nonempty subsum vanishes and primitivity makes every finite coefficient maximum one.
Thus $Wh(z)=lWh(\alpha)=o(D^\epsilon)$ for every fixed $\epsilon>0$ and $L\gg\log D$.
The lower height bound gives $W\le D^{1+o(1)}$, while the polynomial at $z$ has degree $W\ge eD$.

The evaluation matrix has rank four after multiplication of the rational coordinate matrix by the invertible matrix of embeddings of the power basis.
The signed maximal minors of four independent rows give the same projective vector as the primitive coefficients.
Each row has local maximum $\max(1,|\sigma z|_v)^W$ because both extreme exponents occur.
The determinant expansion costs at most $4!$ at infinity and no factor at finite places.
Absolute height is invariant under conjugacy and the weights above infinity sum to one, so $L\le\log(4!)+4Wh(z)$.
For each consecutive gap $\Delta$, the translated upper sum is a nonzero algebraic integer by minimality.
Its modulus is bounded by $5H$ inside the closed unit disc and by $5H|\sigma z|^{-\Delta}$ outside using the opposite lower sum.
Taking the norm and dividing its logarithm by $eD$ gives $\Delta h(z)\le L+\log5$.
Summing gives $Wh(z)\le4(L+\log5)$, proving (1) since $L\to\infty$.

### The component through the point and the torus

C944 v4 (6) applies to the five distinct exponents of span $D^{1+o(1)}$ over $\mathbb Q$ on any infinite subsequence.
Eliminating a primitive short relation by a unimodular change preserves the pairings, and projection after deleting a zero coordinate preserves spanning.
The bounded number of Bézout operations with coefficients of size at most $D^{o(1)}$ preserves this bound on the rows.
The pairing equal to $W$ gives the lower size bound for $\mathbf k$.
A zero lower limit of $\log\nu(\mathbf k)/\log D$ in rank at least two would permit another elimination on a further subsequence.
Thus one obtains fixed $r,\rho$ as asserted, with equivalent Euclidean and maximum norms in these bounded dimensions.

Some coordinate of $p$ has degree at least $D$, and distinct embeddings of the field generated by the tuple give distinct tuples.
In rank one a monomial shift would give a nonzero polynomial of degree at most twice the largest absolute row entry, contradicting this degree bound.
For the rational factor $J$ through $p$, translating one exponent to zero makes multiplication by $J$ preserve every coset of its support difference lattice.
The subsum of $F$ in each occupied coset is therefore divisible by the translated factor and vanishes at $p$.
The unique occupied coset contains zero, so the lattice spans all $r$ directions.
Maximal forms multiply without vanishing, proving Newton addition and additivity of widths.
The sum of the coordinate widths of $F$ bounds the translated degrees of $J$ and $J^\iota$ by $D^{o(1)}$.
Rationality and inversion of $z$ put every conjugate of $p$ on both equations.

Dividing $\mathbf k$ by its positive gcd leaves its integral annihilator unchanged.
A completing row pairing to one with $\mathbf k_0$ has distance $1/\lVert \mathbf k_0\rVert_2$ from the hyperplane and gives a unimodular completion.
Thus the covolume is $\lVert \mathbf k_0\rVert_2$.
A shortest lattice vector is primitive, so projection perpendicular to it maps the remaining vectors of a completed basis to a lattice basis and divides covolume by its length.
Lifting a projected basis and reducing the parallel components preserves a basis since the kernel is generated by the shortest vector.
Each reduced lift has parallel part at most half its own length by shortestness.
The ratio of its length to its projected length is at most $2/\sqrt3$.
Induction from rank one therefore gives the product bound for an actual basis, and every basis vector has length at least $D^\rho$.

The unimodular completion identifies the simultaneous character equations with the first $r-1$ monomial coordinates equal to one.
The free coordinate parametrizes exactly $T^{\mathbf k_0}$, containing all the conjugates.
The exponents of the restriction of $F$ recover the distinct $n_j$ upon multiplication by the gcd.
Hence the restriction is nonzero and the divisor $J$ has only finitely many zeros there.

### Proper cuts and the number of vertices

A shared geometric factor of two rational Laurent polynomials yields a common rational nonunit divisor by taking the product of its distinct conjugates after normalizing the least exponent and its coefficient.
Normalization removes the scalar and monomial ambiguity, so the factors are pairwise nonassociate and the product and both quotients are invariant.
Inversion preserves rational irreducibility.
Consequently nonassociation would make the first cut by $J^\iota$ proper on every geometric component of $J$ in the torus.

For an integral projective closure of dimension $m>0$, multiplication by a form of degree $B$ that does not vanish identically is injective on its homogeneous coordinate ring.
The difference of Hilbert polynomials has leading term $B\deg(V)n^{m-1}/(m-1)!$.
Minimal primes of the nonzero principal ideal have height one, and their positive multiplicities bound the sum of reduced component degrees.
Discarding the boundary only decreases that sum.
The initial geometric factors have total degree at most the translated degree of $J$, so the first cut leaves dimension $r-2$ and total degree at most $D^{o(1)}$.

Every positive-dimensional descendant admits a proper character cut because containment in all the character equations would put it in the finite intersection above.
All conjugates lying on that component survive the cut.
Each used binomial $Z^{t_i}-1$ restricts to zero on every descendant and cannot be chosen again.
The cleared degree is at most $\lVert t_i\rVert_1\le B_i=\sqrt r\,\lVert t_i\rVert_2$.
Dividing each child's degree by the preceding product of bounds times the newly chosen $B_i$ gives total child weight at most the parent weight, even for different choices on different branches.
Every terminal point uses at most $r-2$ distinct indices, leaving at least one factor of size at least $D^\rho$ unused.
Thus the count with repetitions is bounded by
$$
D^{o(1)}D^{-\rho}\prod_{i=1}^{r-1} B_i
\ll_r D^{-\rho+o(1)}\lVert \mathbf k_0\rVert_2
\le D^{1-\rho+o(1)}.
$$
This includes the empty branch product for $r=2$ and contradicts the lower bound of $D$ distinct conjugates.

Association gives central symmetry of the full-dimensional Newton polytope of $J$.
Its opposite vertex pairs span after centering, so at least $2r$ vertices occur.
A functional exposing one vertex can be perturbed within its open cone to expose exactly one vertex of the other summand.
In every decomposition of the exposed sum, both summands must maximize this same functional, so the first vertex is determined by the sum.
Thus $2r\le5$, forcing $r=2$ and exactly four vertices of the symmetric polygon.

### The two polygons after the edge substitution

The matrix $U=|\det M|M^{-1}$ is integral and injective on rows, and $MU=|\det M|I_2$ sends the edge directions to the axes.
Translation to coordinate minima zero gives a rectangular divisor $J_0$ with all four corners present.
The transformed divisor divides both $G$ and $G^\ast$ since $J$ divides $F$ and $F^\iota$.
Additivity of coordinate minima makes both quotients ordinary polynomials.
This uses the entire divisor even if it splits under substitution.
The two axis restrictions of $J_0$ have nonzero constant terms and positive degrees, hence nonzero roots over the algebraic closure.

Each axial supporting face of $G$ contains a translate of a positive-length edge of $J_0$.
With four vertices these faces give the rectangle.
With five there is a single further normal, with both entries nonzero since all four axial normals already occur.
After orienting the axes, the extra edge joins interior points of the top and right sides since both sides still have positive length.
All five terms must be vertices.

For the pentagon, at a root $\eta$ of $J_0(0,Y)$ the two restrictions give $c_0=-c_4\eta^n$ and $c_2=-c_1\eta^j$.
Their derivatives are $nc_4\eta^{n-1}$ and $jc_1\eta^{n-1}$, so the common divisor has a simple zero on this axis and both quotient values are nonzero.
At fixed $\eta$ the lowest powers of $X$ are $i$ and $m-i$, with coefficients $c_3\eta^n$ and $c_3$.
Both orders are strictly below $m$ even if a coefficient of $X^m$ cancels.
The orders must agree and the coefficient ratio must equal the derivative ratio, giving $m=2i$ and $\eta^n=nc_4/(jc_1)$.

At a root $\xi$ of $J_0(X,0)$ one has $\xi^m=-c_0/c_1$ and $\xi^i=-c_3/c_4$.
The derivatives $mc_1\xi^{m-1}$ and $ic_4\xi^{m-1}$ again ensure nonzero quotient values.
The first terms in $Y$ have coefficients $c_2\xi^m$ and $c_2$ at orders $j$ and $n-j$, both strictly below $n$.
Thus $n=2j$ and $c_0=-2c_4^2/c_1$.
It follows that $(\xi^i c_1/c_4)^2=2$ with $\xi^i c_1/c_4$ rational, an impossibility.

In the rectangle one may interchange or reverse the axes to place an edge point on the bottom.
For $0<i<m$ both the extra term and its reflection disappear at $X=0$, including when $j=0$.
The common root there gives $c_0/c_3=c_2/c_1=\lambda\in\mathbb Q^\times$.
Thus $G-\lambda G^\ast$ has at most two corner terms and two further terms, allowing coincidence or cancellation.
The actual corner rows $s,t$ give the translation by $-s$ and the reversal by $t$ since $(t-s)U=(m,n)$.
Injectivity therefore gives the same support count for $F_1=F-\lambda Z^{s+t}F^\iota$, and inversion gives $F_1(p)=0$.

After combining identical rows, distinct rows in $S\cup(s+t-S)$ have nonzero differences of maximum norm at most $6\max_j\lVert b_j\rVert_\infty=o(D^\rho)$.
Their pairings with $\mathbf k$ cannot coincide.
Thus any nonzero remainder specializes to a nonzero rational Laurent polynomial on at most four distinct exponents vanishing at $z$.
C901 v620 excludes this uniformly since $m(P_z)=\mu$.
This step takes place in the original coordinates and requires no inverse integral substitution on the new torus.

Reflection now fixes the unique noncorner point and its nonzero coefficient forces $\lambda=1$.
Hence $2i=m$ and $2j=n$, excluding an edge point.
Pairing the reflection with $\mathbf k$ reverses the ordered list, so its constant sum is $W$, its midpoint is $n_2$ and opposite coefficients agree.
Every infinite subsequence admits a further subsequence with these identities, ruling out infinitely many failures.

### Centering and the field of the chosen power

The reflected identities give $g=\gcd(n_1,n_2)$, $v=n_2/g$, $u=(n_2-n_1)/g$ and $w=n_1/g$.
In particular $v>u>0$, $\gcd(v,u)=\gcd(w,u)=1$ and $W=2gv$.
Dividing by $\alpha^{N_2}$ multiplies the whole list by a single nonzero scalar and gives exactly the powers of $\beta$ at $-v,-u,0,u,v$.
All proper sublists stay independent.
Primitivity gives $\gcd(a,b,c)=1$.
If a prime $p$ divided $a$ and $b$, the unit equation would give $c/p\in\mathcal O_{E_0}\cap\mathbb Q=\mathbb Z$, contradicting primitivity.
The logarithmic derivative is integral because $\beta$ is a unit, and its vanishing would give a relation with all four nonconstant coefficients nonzero.
This proves (2).

Bézout's identity recovers $\beta$ from $x,y$ and the inversion embedding restricts to $E_0$.
For any varying $n\ge1$ the power $z^{gn}$ has degree at least $D$ and lies in $E_0\subseteq\mathbb Q(z)$.
The degree of $t^vf(t)$ gives $D\le d\le2v$, so $g\le W/D\le D^{o(1)}$.
From $D/2\le v\le W/2$ and $D\le d\le eD$ the asserted logarithmic equivalences and $v=d^{1+o(1)}$ follow.
Also $\log d=O(L)$ and $vh(\beta)=Wh(z)/2\asymp L$.

Dim19 v1, Theorem 1 applies to the monic irreducible noncyclotomic minimum of $z$ of degree $eD>1$.
Taking the same embedding on its $g$-th power gives $\log|\gamma|\ge g\log2/(4eD)$.
The sum of the moduli of the other four terms at $\gamma$ is at most $4H|\gamma|^u$, so $|a|\ge1$ gives $w\log|\gamma|\le L+\log4$.
Since $h(\beta)=g\mu/(eD)$, this yields
$$
w/v\le 4\mu(L+\log4)/(vh(\beta)\log2)=O(\mu).
$$
Hence $u/v\to1$, $h(x)=o(L)$ and $h(y)\asymp L$, as in (3).

For $N=eD$, the discriminant tower formula gives $\delta_{E_0}\le\delta_{\mathbb Q(z)}$ because the relative discriminant norm is at least one.
The squared modulus of the embedding determinant of $1,z,\ldots,z^{N-1}$ equals the absolute field discriminant times the squared integral index.
The row lengths are at most $\sqrt N\max(1,|\sigma z|)^{N-1}$.
Taking the product, squaring and normalizing the logarithm by $N$ gives $\delta_{\mathbb Q(z)}\le\log N+2(N-1)h(z)\le\log N+2\mu$.
The logarithms of $N,d,D$ differ by at most $\log e=O(\log\log D)=o(L)$, proving (4) without assuming small total measure for $\beta$.

Finally $xy=\beta^v$ gives the displayed equation and the minus sign on $P^*(x)/y$ in $R$ comes from the two negative exponents.
In $PB+P^*A$ the coefficients at $X$ and $X^{-1}$ both equal $(u+v)ab$.
The exponents in $PP^*$ lie between $-1$ and $1$, so $X^2Q$ has integer coefficients with both extreme coefficients equal to $((u+v)ab)^2\ne0$.
Its degree is four and the stated positive content is defined.

### Source evidence and limits

I found the source identifications and local evidence sufficient for the uses above.
I matched the mathematical prefixes of C901 v620, C944 v6 and v7, C944 v4, C901 v619 and C345 v1000 to the SHA-256 values in R2366, R2359, R2365, R2356, R2364 and R2343 respectively.
I used the selected four-term gap and the two selected uniform bounds at their reviewed scope.
In particular R2359 checks the synthesis using the separately reviewed ramification, geometry and degree inputs.
The two geometric uses of C944 v4 require only the coset argument and (6).
The basis construction and the section bound use no strict record hypothesis.
The C345 v1000 decision records the statement check for Vak25, Exercise 18.6.J on p. 520 of the 21 October 2025 draft.
I checked the section calculation directly and used the edition note and that decision for attribution without consulting the private original.

I used the Smy08 normalization, the inspected Smy71 theorem, the rational-base form of AD07 and the recorded statement of the 2019 Dimitrov preprint.
The upper span bound retains the statement and applicability scope of the Ope26u Jacobian inequality.
The reported challenge comparison concerns the final higher abc result and supplies no separate comparison for that declaration.
The coefficient and four-term bounds retain the ND26 inspections and the Ser26 transcription of the two Witt steps, including reliance on the pinned source, matching solution export and reported external checks.
I did not repeat external proofs, proof-assistant checks or a full audit of all antecedent results.
The unrestricted question allows arbitrarily many terms and lies outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Five powers](../../claims/Yin_C_G0901_v622.md#origin) | I checked which features of the original dependence the reduction retains. |
| [Finding](#finding) | [Necessary form](../../claims/Yin_C_G0901_v622.md#statement) | I checked all tail quantifiers, unrestricted rational data, degree bounds and (1) through (4). |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0901_v622.md#compression) | I checked inversion, the cyclic group, both rational degrees, the residue class and both height comparisons. |
| [Finding](#finding) | [Factor through the point](../../claims/Yin_C_G0901_v622.md#coordinates) | I checked the subsequence, distinct orbit, rank test, lattice cosets and translated degrees. |
| [Finding](#finding) | [Equations of the torus](../../claims/Yin_C_G0901_v622.md#basis) | I checked the covolume, induction on projections, integral completion and finite intersection. |
| [Finding](#finding) | [Proper sections](../../claims/Yin_C_G0901_v622.md#cuts) | I checked descent, component dimensions, the branch weights and the unused index including rank two. |
| [Finding](#finding) | [Edge coordinates](../../claims/Yin_C_G0901_v622.md#polygon) | I checked the vertex count, integral map, ordinary divisibility and all possible edge normals. |
| [Finding](#finding) | [Pentagon](../../claims/Yin_C_G0901_v622.md#pentagon) | I checked both axis roots, quotient values, leading orders and the rational square obstruction. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_G0901_v622.md#rectangle) | I checked the edge and interior cases, cancellations, original rows and injectivity on specialization. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_G0901_v622.md#center) | I checked both gcd conditions, minimality, simplicity, the generated field and the degree comparisons. |
| [Finding](#finding) | [Shorter difference](../../claims/Yin_C_G0901_v622.md#slope) | I checked the house at the compressed unit, the factor of $g$ and all height scales in (3). |
| [Finding](#finding) | [Field discriminant](../../claims/Yin_C_G0901_v622.md#field) | I checked descent to the actual field, the integral index, normalization and the error in (4). |
| [Finding](#finding) | [Logarithmic derivative](../../claims/Yin_C_G0901_v622.md#notation) | I checked the two signs, extreme coefficients, quartic degree and positive content. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0901_v622.md#limits) | I checked the external evidence limits and the remaining centered case. |
| [Finding](#finding) | [C901 v620 four-term gap](../../claims/Yin_C_G0901_v620.md#statement) | I checked uniform independence at both original and compressed roots and the exclusion of the specialized remainder. |
| [Finding](#finding) | [C901 v620 three degrees](../../claims/Yin_C_G0901_v620.md#compression) | I checked the tower comparison when the chosen power loses rational degree. |
| [Finding](#finding) | [C944 v6 coefficient bound](../../claims/Yin_C_G0944_v6.md#statement) | I used (1) with five terms, rational ratios and the primitive integer coefficient vector. |
| [Finding](#finding) | [C944 v6 least relative degree](../../claims/Yin_C_G0944_v6.md#compression) | I checked the minimizing power, preserved measure and degree of every remaining power. |
| [Finding](#finding) | [C944 v6 evaluation minors](../../claims/Yin_C_G0944_v6.md#dependence) | I checked the rank and local determinant cost over the rational base for the actual list. |
| [Finding](#finding) | [C944 v6 ordered gaps](../../claims/Yin_C_G0944_v6.md#coefficients) | I checked each nonzero translated upper sum and the finite maxima of the primitive vector. |
| [Finding](#finding) | [C944 v7 upper span bound](../../claims/Yin_C_G0944_v7.md#statement) | I checked (1) for the original span $lW$ with no proper vanishing subsum and every fixed positive exponent. |
| [Finding](#finding) | [C944 v7 embedding determinant](../../claims/Yin_C_G0944_v7.md#units) | I checked the single-generator specialization to the full power basis of $z$. |
| [Finding](#finding) | [C944 v4 coordinate reduction](../../claims/Yin_C_G0944_v4.md#coordinates) | I checked (6) at span $W$ and the strict power saving in the shortest annihilator. |
| [Finding](#finding) | [C944 v4 cosets](../../claims/Yin_C_G0944_v4.md#component) | I checked the support difference lattice and the Newton product rule for the rational divisor. |
| [Finding](#finding) | [C901 v619 perpendicular lattice](../../claims/Yin_C_G0901_v619.md#shape) | I checked the shortest-vector reduction and its extension to the ranks used here. |
| [Finding](#finding) | [C345 v1000 section bound](../../claims/Yin_C_G0345_v1000.md#cuts) | I checked the proper section degree calculation on projective closures after clearing monomials. |
| [Finding](#finding) | [C901 v620 gap decision](../../claims/Yin_C_G0901_v620.md#decision-four-term-factor-gap) | I checked the selected uniform factor bound and its source limits. |
| [Finding](#finding) | [C944 v6 coefficient decision](../../claims/Yin_C_G0944_v6.md#decision-relations-over-the-abelian-closure) | I checked the selection of the projective bound for the given dependence. |
| [Finding](#finding) | [C944 v7 span decision](../../claims/Yin_C_G0944_v7.md#decision-spans-from-conjugate-rows) | I checked that the upper bound is selected independently of the separate lower comparison. |
| [Finding](#finding) | [C944 v4 coordinates decision](../../claims/Yin_C_G0944_v4.md#decision-factor-width-and-records) | I checked the separate coverage of the geometric construction. |
| [Finding](#finding) | [C901 v619 lattice context](../../claims/Yin_C_G0901_v619.md#decision-primitive-span-on-records) | I distinguished the elementary lattice calculation from the record theorem. |
| [Finding](#finding) | [C345 v1000 section attribution](../../claims/Yin_C_G0345_v1000.md#decision-width-and-prescribed-residue) | I checked the recorded statement inspection for the specified Vakil exercise. |
| [Finding](#finding) | [Smy08 measure and height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimum, multiplicities, leading coefficient, place weights and natural logarithms. |
| [Finding](#finding) | [Smy71 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the hypotheses and multiplicative threshold in the theorem on p. 169. |
| [Finding](#finding) | [AD07 relative height](../literature/AD07/Yin_U001.md#theorem-1-3) | I checked the base discriminant restriction and the logarithmic factors in Theorem 1.3. |
| [Finding](#finding) | [AD07 abelian extension](../literature/AD07/Yin_U001.md#rational-base) | I checked the fixed quadratic base and preservation of $D$ in the finite subextension. |
| [Finding](#finding) | [Vak25 draft edition](../literature/Vak25/readme.md#edition) | I checked the draft and page identification for Exercise 18.6.J. |
| [Finding](#finding) | [Smy08 Dim19 v1](../literature/Smy08/Yin_U001.md#smy08-house) | I checked the recorded Theorem 1 bound at degree $eD$ and its statement-only scope. |
| [Finding](#finding) | [ND26 tower formula](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the direction and normalization of the root discriminant inequality. |
| [Finding](#finding) | [Ope26u Jacobian statement](../literature/Ope26u/Yin_U001.md#jacobian) | I checked the fixed positive rate and the order of the place choices in the underlying source input. |
| [Finding](#finding) | [Ope26u Jacobian evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the stated limits of the external comparison supporting the upper bound. |
| [Finding](#finding) | [ND26 factorization evidence](../literature/ND26/readme.md#independent) | I checked which source inspections underlie the coefficient and four-term bounds. |
| [Finding](#finding) | [Ser26 Witt evidence](../literature/Ser26/Yin_U001.md#verification) | I checked the distinction between release correspondence, export traversal and reported external verification. |
| [Finding](#finding) | [R2366](Yin_R_G2366_v1.md#finding) | I matched the reviewed four-term theorem and its uniformity over all rational Laurent relations. |
| [Finding](#finding) | [R2359](Yin_R_G2359_v1.md#finding) | I matched the synthesis of the coefficient bound and its reliance on the separate input reviews. |
| [Finding](#finding) | [R2365](Yin_R_G2365_v1.md#finding) | I matched the reviewed span estimate for fixed term count and bounded ratio degree. |
| [Finding](#finding) | [R2356](Yin_R_G2356_v1.md#finding) | I matched the coverage of the coset argument and coordinate elimination. |
| [Finding](#finding) | [R2364](Yin_R_G2364_v1.md#finding) | I matched the rank two lattice calculation used in the induction. |
| [Finding](#finding) | [R2343](Yin_R_G2343_v1.md#finding) | I matched the direct section calculation and its original attribution limit. |
