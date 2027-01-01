---
author: Yin
---
# Independent review of the two inverse images at an irrational limiting ratio

## Finding

At 2027-01-01T09:28 UTC I independently reviewed the entire working [C1024 v2](../../claims/Yin_C_G1024_v2.md#statement) for Sheng Yin, the human record author.
The SHA-256 of the reviewed file was `48BD41103D4F63A723035983F084F33E70EF0B061EEC4A0B774E70AA9FC1D6B1`.
I worked in a separate context and took no part in developing or repairing the proof.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then compared the selected C904 decisions, the relevant passages of their reviews and the source evidence with those findings.
I used no proposer discussion or defense.

I find both inequalities in (2) justified for nontorsion $u$ on a neighborhood of each fixed irrational $\rho$ in $(0,1)$, with one implicit choice in (5) explained below.
The assertion about all selected embeddings in lines 177–178 needs that choice if the compact set uses a single value of $\xi$.
The closing summary on line 331 also needs the nontorsion hypothesis of (2).
This review concerns an intermediate result and makes no Task decision.

### Equations, units and heights

For a nonzero pair with $f(z)=w$ and $f(w)=z$, substitution gives (1), including a fixed point.
Conversely $z^r=x$ and $w=u/z$ give $w^r=u^r/x=y$ and both evaluations are defined under the stated denominator condition.
Since $B^*(X)=X^b B(1/X)$ and $u\ne0$, both numerator values are nonzero and inversion preserves the conditions even if the polynomials have a common factor.

At a finite place with $|u|>1$ the leading terms at the larger modulus $R$ give $|u|=R^{b+1}\ge |u|^{r(b+1)/2}$, an impossibility.
Inversion excludes $|u|<1$, and the same comparison followed by the product condition gives $|x|=|y|=1$.
At an infinite place orient by inversion so that $|u|\ge1$.
For $a/b\le1-\eta$ and large $R^b$, the ratio of the two polynomial moduli is at least $1/6$, since $R^a/R^b\le(R^b)^{-\eta}$.
Hence $(b+1-2/r)\log R\le\log 6$, with $b+1-2/r\ge b-1$.
Bounded $R^b$ gives the other case directly.
The smaller modulus is at least $1/R$ and $r\log|u|\le2\log R$, yielding (3) uniformly in $r$.

Failure of the height bound in every neighborhood permits radii and proposed constants tending to zero together.
Irrationality forces $b\to\infty$ and $5/3\le N/(br)\le 7/3$ gives $brh(u)\to0$.
Thus $T,S$ have vanishing heights, and (3) and integrality give $h(x),h(y)=O(1/b)$, enough for $U,V,A$.
Dividing the cleared first equation by $xZ$ gives $Z-W-1=U/Z-U/W-U$, and the second uses $y^b=T/Z$ and $y^a=S/W$.

If $h(Z)\to0$ on a subsequence, all pairwise quotient heights in each six-term relation tend to zero.
Every minimal vanishing block has length $2\le l\le6$ and eventually meets the threshold $1/(16l^2)$ of C904 v271.
Its (2) bounds the degree of the field of ratios over $\mathbb Q$, including degree one for two terms.
For bounded degree and bounded height the elementary symmetric functions bound every primitive polynomial coefficient by a binomial coefficient times the multiplicative measure.
Finiteness and the zero-height characterization therefore force all these ratios to be torsion on a tail.
A nontorsion unit has an embedding with $|u|\ne1$.
In the weight given by division by $\log|u|$ there, signs have weight zero and the weights of $x,y$ sum to $r$.
For the argument of weight $s\ge r/2$, the term of weight $bs$ strictly exceeds $as$, $0$ and all three remaining weights, which are at most $1-s$.
This contradicts equality of weights inside its block.
Consequently $h(Z)$ stays bounded below by a positive constant, as does $h(T/Z)\ge h(Z)-h(T)$.

### Phase averages and the embedding issue in (5)

I checked C904 v271 (3) with equal extension multiplicities and both embeddings of a complex pair counted.
The finite orders of a difference dominate the sum of the negative parts in the convention $\min(0,\operatorname{ord})$, giving the normalized log-distance lower bound $-2h$.
At degree $m\ge2$ the reflected mean square at $t=1-1/m$ costs at most $2h+(2\log m+1)/m$, and replacing reflected points by phases costs at most $4h$.
In the rank estimate each unordered pair contributes twice to the Gram error and at most $2h_{ij}$ to the squared row error before its factor of two.
This gives the coefficient $16$ in (1) of that input.
The threshold there forces a pair of small relative degree, and merging it over its quotient field preserves nonvanishing of every proper subsum.
The tower law then supplies the bound used above.

For each fixed nontrivial character with degree tending to infinity, (3) of v271 applied over $\mathbb Q$ makes its mean tend to zero.
Products of the normalized Fejér kernels approximate continuous functions uniformly since each factor has integral one and mass tending to zero away from the origin.
This proves the asserted Haar convergence for the chosen base.
For $P$ the exponent divided by $br$ tends to $i+\rho j$ if $(i,j)\ne(0,0)$, uniformly as regards the error from fixed $k$ since $|2-r|/r\le1$.
A pure $A$ power is nontorsion when $r\ne2$, and $A$ is omitted when $r=2$.
Small height and bounded-degree finiteness thus give the required divergence for every nonzero character of $P$.

Failure of degree divergence on $(P,U)$ gives one fixed character of bounded degree along a subsequence.
Its exponent on $U$ is nonzero and its values eventually lie in a finite set of roots of unity.
There is a qualification to lines 169 and 177–178.
An embedding $\tau$ carries (5) to a relation with $\tau(\xi)$, so an arbitrary fixed nonrational $\xi$ need not persist across those embeddings.
The existential choice of character in lines 135–144 allows the character raised to $d=\operatorname{ord}(\xi)$ after extraction.
It is still a fixed nontrivial character of bounded degree, now with value one, and (5) holds with $(dq,di,dj,dk)$ and constant one at every embedding.
All subsequent uses allow this choice because they require only a fixed positive exponent on $U$ and finitely many lifts.
I read the single-constant compact set with this choice.
No equidistribution of the lifts over a given base point is required.

Torsion of $U$ or $V$ infinitely often would give $h(Z)=bh(u)$ or $h(T/Z)=bh(u)$ there.
Thus their individual phase limits follow by the same argument on each fixed nonzero power, and $T/S$ is already a character of $P$.
The uniform upper bound and positive mean of $\log^+|Z|$ give a fixed positive fraction above a fixed positive threshold.
Removing three short arcs uses only marginal convergence.
For each of the five units the mean absolute log modulus equals twice its height, so the common shrinking threshold in line 161 discards a fraction tending to zero.
Every convergent subsequence of retained entries has its limit in (4)–(6), since $|W|=|Z|^{a/b}$ and the moduli stay in compact annuli.
Compactness gives uniform approach to the projected set, and continuous cutoffs followed by shrinking neighborhoods give it Haar mass at least $\sigma/3$.

### Elimination and specialization on a circle

The two discriminant levels differ by $4\sqrt{-U}$ and sum to $2(U-1)$.
They cannot both be the two critical values of $W-U/W$, whose sum is zero.
A noncritical level gives simple nonzero roots disjoint from the other level, so the discriminant has a simple zero over the algebraic closure of the coefficient field.
The leading and mixed coefficients of the two quadratics in $Z$ are $(1,-1)$ and $(-V/T,V/S)$ respectively.
Proportionality would force $S=T$.
Interchanging variables changes the sign of the constant shift in the discriminant test and again forces $S=T$ under proportionality.
Bézout identities over the respective rational function fields therefore give nonzero eliminants upon clearing denominators.
The cleared identities apply at nonzero coordinates even where an intermediate rational coefficient has a pole.
This proves finiteness for fixed parameters.

On a coordinate circle the free parameters are Laurent monomials times constants.
Under (5), replacing the varying coordinate by $v^q$ and using all $q$ roots of the constant factor covers every lift, including negative and zero exponents.
A branch on which $U=1$ or $S=T$ identically contributes nothing by (6).
On every other branch the same argument works over $\mathbb C(v)$.
Nonzero denominators and leading coefficients exclude only finitely many parameter values, and an eliminant of degree zero in its coordinate permits only finitely many values of $v$.
Each exceptional parameter has finite fibres by the preceding check.

Conjugation on the circle replaces $v$ by $v^{-1}$ and conjugates the constants.
The four separate monic equations give a finite-dimensional algebra over $\mathbb C(v)$ by successive division, even with repeated roots.
For products of length at most $m$, one common denominator raised to $m$ leaves vectors with polynomial entries of degree $O(m)$.
Their complex span has dimension $O(m)$, below the quadratic number of formal monomials in the two products for large $m$.
The resulting nonzero constant-coefficient polynomial identity specializes off finitely many poles because monic reduction uses finitely many rational operations.
For $M>0$ the exponents $i+\rho j$ are distinct, and a nonzero real or imaginary part after substitution has finitely many zeros by division by the smallest power and induction using Rolle's theorem.
Taking the finite union over lifts and exceptional parameters gives finitely many values of $M$ on the whole circle.

### A common modulus and the field of definition

The graph of $K$ and each event $E_j$ are compact projections with the common modulus in a fixed compact interval.
Positive probability for $E_j$ gives positive conditional measure in the next coordinate on a positive measure set of the remaining choices.
One corner bounds all possible common values along that circle by a finite set.
For each such choice a single member works on a positive measure section, since each fixed-member section is closed.
Two independent draws hit that section with positive conditional probability.
Integration of the measurable event $E_{j+1}$ suffices without selecting the member measurably.
At the last stage opposite corners are independent, so fixing one by integration and taking the finite union over its members gives a single $M>1$ on a positive measure set.

With $c=\sqrt M$ and $e'=c^\rho$ now fixed, conjugation and multiplication by $-U$ give exactly (8).
Over $K_0(U)$ the leading coefficient ratio of the quadratics is $1/c^2\ne1$, and the constant terms in their coefficients of $Z$ both equal $U-1\ne0$.
Irreducibility and elimination make $W$ and then $Z$ algebraic over that field.
The reciprocal moduli and $V\ne1$ give the same conclusion for $T/Z,S/W$ over $K_0(V)$.
Hence $T,S,A$ are algebraic over $K_0(U,V)$.
For $r\ne2$ this field has at most two generators over $K_0$, forcing dependence of three entries.
For $r=2$, $V=1/U$ leaves only one generator for the two entries $T,S$.
The matrix count remains valid for dependent generators since evaluation can only reduce the dimension of polynomials of degree $O(m)$ and the denominators are nonzero at the actual generators.
The field $\mathbb Q(c,e')$ is countable even for transcendental moduli.
Each nonzero polynomial cuts out a Haar null set by excluding the null set of a nonzero coefficient and integrating over the final circle.
Countable union and any extra free $U$ coordinate preserve nullity, contradicting positive measure.

### Total measure, examples and source limits

I checked the statement and exponent in Dimitrov, arXiv:1912.12545v1, Theorem 1 on page 1, against the cited source record.
I accept that theorem at statement scope and did not audit its proof.
The nontorsion unit has a monic irreducible noncyclotomic minimal polynomial of degree $d_u>1$ since rational units are $\pm1$.
Thus $(\log 2)/(4d_u)\le\log\operatorname{house}(u)\le3C_\eta/N$ on a suitably smaller neighborhood.
It follows that $d_u/N\ge(\log 2)/(12C_\eta)$, so multiplying the height bound by this ratio and taking the smaller constant proves both bounds.
The convention $m(P_u)=d_u h(u)$ includes the logarithm of the positive leading coefficient, which vanishes here by integrality.
The cited local records support the other source uses at the scopes below.
I found no unresolved external input affecting (2).

At one both polynomials equal $-1$ and $G(1)=1$.
Thus a literal exclusion of all sequences in (1) on line 331 would fail for $x=y=u=1$ along any rational approximants to $\rho$.
For odd $a,b,r$ the stated signs at $-s$ make $v$ positive and continuous for $s\ge1$.
After the last crossing $x(s)=1$ the denominator at $x(s)$ stays negative, and the difference $-G(x(s))-v(s)$ changes from negative to positive by the exponent comparison in line 324.
Its rational numerator is nonzero as a polynomial, so the resulting root is algebraic.
At that root $s>1$, $xy=-v^r=u^r$ and $|u|^r=sx>1$.
Nearest odd numerators at growing odd denominators give the asserted interior limits.
The argument leaves rational limits, endpoints and the general Lehmer problem undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1024 v2 context](../../claims/Yin_C_G1024_v2.md#origin) | The motivating value $\sqrt2-1$ is an interior irrational ratio. |
| [Finding](#finding) | [C1024 v2 statement](../../claims/Yin_C_G1024_v2.md#statement) | I checked the two evaluations, permitted coincidences, denominator conditions and both local uniform bounds for nontorsion products. |
| [Finding](#finding) | [Radial bounds](../../claims/Yin_C_G1024_v2.md#radial) | Inversion and dominance give units and the uniform three bounds in (3). |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G1024_v2.md#powers) | I checked the shrinking sequence, (4), the minimal subsums and the two positive height lower bounds. |
| [Finding](#finding) | [Phases](../../claims/Yin_C_G1024_v2.md#angles) | I checked the base dichotomy, the choice of character in (5), the marginal limits and the simultaneous positive fraction. |
| [Finding](#finding) | [Compact projection](../../claims/Yin_C_G1024_v2.md#compact) | I checked (6) and positive Haar mass with the embedding-invariant choice in (5). |
| [Finding](#finding) | [Finite fibres](../../claims/Yin_C_G1024_v2.md#finite) | I checked both irreducibility tests, coefficient comparison and elimination over fields. |
| [Finding](#finding) | [Coordinate circles](../../claims/Yin_C_G1024_v2.md#slices) | I checked all lifts, exceptional values, monic specialization, dimension growth and the finite union of positive zeros. |
| [Finding](#finding) | [One modulus](../../claims/Yin_C_G1024_v2.md#constant) | I checked compact events, conditional integration and independence of opposite corners. |
| [Finding](#finding) | [Algebraic dependence](../../claims/Yin_C_G1024_v2.md#rank) | I checked conjugation, the field of definition, both generator counts and the countable null union. |
| [Finding](#finding) | [Total measure](../../claims/Yin_C_G1024_v2.md#total) | I checked the degree comparison, both examples and the scope qualification on line 331. |
| [Finding](#finding) | [C904 v271 (2)](../../claims/Yin_C_G0904_v271.md#statement) | I used the uniform bound on the full ratio field for minimal blocks of two through six terms over the rationals. |
| [Finding](#finding) | [C904 v271 (3)](../../claims/Yin_C_G0904_v271.md#phases) | I checked the embedding weights and the phase estimate for a fixed character of small height and diverging degree. |
| [Finding](#finding) | [C904 v271 rank estimate](../../claims/Yin_C_G0904_v271.md#rank) | I checked the relation projection and both error terms in the bound used for descent. |
| [Finding](#finding) | [C904 v271 descent](../../claims/Yin_C_G0904_v271.md#descent) | I checked the threshold, preservation of minimality and the degree tower for (2). |
| [Finding](#finding) | [C904 v279 torus argument](../../claims/Yin_C_G0904_v279.md#relative) | I checked the continuous phase test at lines 337–340, independent of the sparse height comparison. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Section 2 on page 4 gives the local weights and the absolute height under field extension. |
| [Finding](#finding) | [Smy08 U001 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient, complex multiplicities, bounded-degree finiteness and the nonzero height-zero case. |
| [Finding](#finding) | [Smy08 U001 house](../literature/Smy08/Yin_U001.md#smy08-house) | I checked the definition of house and the recorded scope of the Dim19 statement. |
| [Finding](#finding) | [Dim19 Theorem 1](../../literature/pdf/Dim19.pdf#page=1) | I verified the hypotheses and the exponent on page 1 of the 2019 first arXiv version. |
| [Finding](#finding) | [DTU17 source note](../literature/DTU17/readme.md#edition) | The kernel on page 15 of arXiv:1601.03978v3 has the normalization used for uniform approximation. |
| [Finding](#finding) | [Hun74 U007](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | I checked the field hypothesis for the polynomial Euclidean algorithm and the resulting Bézout identity. |
| [Finding](#finding) | [Hun74 III.3.9 and III.3.11](../literature/Hun74/Yin_U007.md#exact-retained-statement-and-proof-inspection-depth) | The recorded polynomial example and greatest common divisor representation on pages 139–140 supply the elimination step. |
| [Finding](#finding) | [C904 v271 decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | I confirmed the selection of (2) and (3) and their supporting arguments after the initial review. |
| [Finding](#finding) | [R2177 v1](Yin_R_G2177_v1.md#finding) | I compared the prior checks of the relative phase estimate, projection and descent with the actual v271 proof. |
| [Finding](#finding) | [C904 v279 decision](../../claims/Yin_C_G0904_v279.md#decision-height-from-conjugate-equations) | I checked which proof of the phase comparison the decision selects. |
| [Finding](#finding) | [R2213 v1](Yin_R_G2213_v1.md#finding) | I compared the equal multiplicities in the v279 phase argument at lines 199–201. |
| [Finding](#finding) | [R2214 v1](Yin_R_G2214_v1.md#finding) | I compared the character means and bounded continuous tests at lines 185–187. |
