---
author: Yin
---

# Independent review of quadratic unit interpolation on one trace block

## Finding

At 2026-12-30T12:28 UTC I found **no mathematical gap** in the [statement of C904 v314](../../claims/Yin_C_G0904_v314.md#statement) or its full argument, including (1)–(13) and the stated limitations.
I checked the working file with SHA-256 `5EFCA2CEB49DB7DA4BFE3863E0B86D2BD8B2C098A7CEA98B0DC9CC9C7A3558F9` for Sheng Yin as a separate Codex reviewer in an isolated context.
I took no part in developing or repairing the proof.
I received the fixed input, the review requirements and the Task and delegation context.
I formed my initial findings from the candidate and the necessary mathematical sections of the cited Claims with assessment histories withheld.
Only then did I compare the selected input decisions, the source evidence and the earlier findings with the uses identified below.
This review concerns an intermediate result and makes no Task decision.

### Which fields and values occur

The minimum includes the leading coefficient and all integer competitors through the given degree.
Finiteness at the ceiling $\log 2$ forces $d\to\infty$ on a shrinking sequence.
I used C933 v35 for irreducibility, reciprocity and the unit and power conditions.
In the degree descent to the field of a power, all extensions of a given embedding have equal modulus on the root.
The relative norm therefore has positive total measure at most $\mu$, which contradicts strict decrease if that field is proper.
This excludes torsion quotients of distinct roots and makes the conjugate labels exactly the inverse pairs.
Their traces are distinct integral conjugates because the two roots above $t_i$ solve $X^2-t_iX+1=0$.
There are no fixed roots of inversion and $h=\mu/d$.

At ceiling one C345 v270 supplies the invariant partition and the independent alternating actions on the labels.
C995 v1 with auxiliary degree one gives the sharper $u\ll(\log(3d))^{36}$ and the supported even permutations on suitably chosen representatives.
Thus $b=d/(2u)\ge d^{2/3}$ eventually, including when $u=1$.
In a common finite Galois extension $K/\mathbb Q$ the stabilizer of the block equals $\operatorname{Gal}(K/E)$ because fixing the coefficients of $B$ is equivalent to preserving its set of simple roots.
Its index is $u$, and the stabilizer of a node lies in it since the node determines its block.
Consequently $E\subseteq F_i$, $[F_i:E]=b$ and restriction onto the splitting field $L$ of $B$ over $E$ gives the permutation image.
All required lifts exist by extension of embeddings and normality.

Since $t_i\notin E$, adding any $a\in\mathcal O_E$ avoids both branch values.
The two distinct roots of the monic integral quadratic are mutual inverses and hence units.
Interpolation gives $A^\vee=w-A$ by uniqueness.
The polynomial $AA^\vee-1$ vanishes on the block and cannot vanish identically because two polynomial units would have constant sum.
A degree at most one for either factor would make the product have degree at most two.
The higher terms of the two factors must therefore cancel in their sum, giving equal degrees at least $\lceil b/2\rceil$.
The derivative $1-z^{-2}$ is nonzero at every root in the block and the numerators there are units, giving (1) with exactly $2b$ simple nonzero finite poles for each interpolant.

### Integral interpolation

The polynomial $\prod_{i\in I}(Y-\lambda_i)$ annihilates the tuple $\lambda$ and has unit constant term, so $\lambda^{-1}\in\mathcal O[\lambda]$ and $\tau=\lambda+\lambda^{-1}-a$ belongs to the same algebra.
Distinct traces ensure distinct entries of $\lambda$.
Each list of powers through exponent $b-1$ is linearly independent over $\mathcal O$ by its Vandermonde determinant, and monic division gives spanning.
The columns of $V_\lambda^{-1}V_\tau$ are integral by the inclusion just proved.
The determinant is the product in (8) since $t_j-t_i=(\lambda_j-\lambda_i)(1-(\lambda_i\lambda_j)^{-1})$.
All the factors are integral, so invertibility over $\mathcal O$ is equivalent to each $\lambda_i\lambda_j-1$ being a unit.
The inverse is integral exactly when $\lambda$ belongs to $\mathcal O[\tau]$, as then all its powers do.
Dividing by monic $B$ preserves integrality and gives the unique remainder, which proves the equivalence for arbitrary degree as well.
Simultaneous inversion multiplies each tested difference from one by a unit.
Testing integrality of each element and its inverse over $\mathbb Z$ also shows field independence.

A repeated root at $2\varepsilon-a$ in a reduction of $B$ puts two nodes above that value after extending the prime.
Both branches there reduce to $\varepsilon$ even in characteristic two, violating (2).
A unit node difference forces both factors of its displayed decomposition to be units.
If two integral assignments agree at $j$ and differ at $i$, their tests make both $\lambda_j/\lambda_i-1$ and $\lambda_i\lambda_j-1$ units.
Thus $t_j-t_i$ is a unit, and transitivity on pairs makes every difference a unit.
This proves the alternative of zero or two complementary integral assignments when some difference is a nonunit.

For varying shifts the three distinct-entry tuples give (9) by matrix multiplication.
Membership of $\lambda$ in $\mathcal O[\tau]$ implies membership of $\lambda^{-1}$ and hence of the shifts.
The first matrix on the right of (9) is integral precisely for integral interpolation of the shifts.
Its determinant is the product of the ratios of trace differences to node differences.
When these ratios are units and the shifts interpolate integrally, this matrix is invertible over $\mathcal O$, so (2) is again equivalent to integrality.
Without that determinant hypothesis the two sufficient conditions still imply integrality by (9).
In the two-node example $(1-2T)\lambda_1$ is integral and $\lambda_1^2=3\lambda_1-1$ gives the nonunit $\lambda_1\lambda_2-1=-3\lambda_1$.

### Galois descent and changes of signs

In the kernel of the square class map a nonconstant vector and its translate by a three-cycle on mixed entries sum to a vector of weight two.
Transitivity then gives all weight-two vectors and equality of the classes.
In the unequal case every subset of $b-1$ classes is therefore independent.
The successive quadratic extensions in C933 v27 give every sign pattern on such a subset over $L$.
A possible relation involving all $b$ classes leaves these patterns unrestricted.
After extension to $K$ the two preimages of any trace may interchange.
Equation (1) at both preimages ensures the prescribed residue at the fixed target root for either transported branch.
The branches give two distinct residues there.
C904 v312 (12) applies with $k=b-1$, giving (3) since $\log(2+b)\ll\log(1+b)$.
It allows other poles and common zeros in the presentation.
Varying one specified sign while fixing another also gives the preceding two-assignment unit test.

For equal classes, the ordered pair stabilizer in $A_I$ is generated by three-cycles even for $b=6$, so its action on the chosen square root in $L$ has trivial sign.
The transported ratios have constant defect $r_{ij}r_{jk}/r_{ik}\in\{1,-1\}$ by transitivity on ordered triples.
Multiplying every ratio by that defect gives (10), which also implies $r_{ij}r_{ji}=1$.
Two such equivariant families differ by a constant sign forced to be one by (10).
Normality of $A_I$ in the permutation image now gives equivariance under all of $G$.
Choosing compatible roots $\rho_i$ gives the single character in (11).
Conversely a coherently transported assignment has ratios of its signed square roots fixed by $\operatorname{Gal}(K/L)$, so it recovers this same family and is unique up to inversion.

Invertibility of the transposed Vandermonde matrix gives a nonzero $s=\sum_i t_i^j\rho_i$ with $0\le j<b$.
Then $\sigma s=\chi(\sigma)s$, $s^2\in E^\times$ and $\rho_i/s$ is fixed by $\operatorname{Gal}(K/F_i)$.
These quotients transform equivariantly and prove (4), which in turn gives common classes in $L$.
If a negative lift of the identity on the block exists, it corrects the sign of any lift.
Otherwise the character factors through the permutation image and is trivial on its alternating subgroup.
Every even permutation thus admits a positive lift.
Following a negative element by a positive lift returning its image of $i$ to $i$ produces an automorphism fixing $F_i$ and negating $\rho_i$.
This proves nonsquareness in every $F_i$ for nontrivial $\chi$, and trivial $\chi$ places each root in $F_i$.

Parity can be corrected inside one target sign class since one class has at least two members.
Hence every placement with $r$ minus signs occurs by positive lifts, and every pattern on $r$ specified positions extends because $r\le b-r$.
This gives (5) with $k=r$ for $r>0$, with $r=0$ immediate from nonnegativity of the pair height.
For $r>0$ the number of placements exceeds two, so integrality forces all differences to be units.
A negative element interchanges the counts, after which positive lifts give the exact complement.
With trivial character this is possible exactly at $2r=b$.

### Joint heights and the two exchange bounds

I used both embeddings of every complex pair and the integer orders weighted by $\log\mathrm N\mathfrak p$, divided by the field degree.
Under extension the relative ramification and residue degrees give the same total multiplier as the embedding count.
The product formula cancels common scalars.
The leading coefficient estimate on one row and the finite maxima give nonnegative joint height even before cancellation.
Substitution of $t$ preserves finite coefficient maxima because one can recover successive top coefficients by integral triangular elimination.
Thus $B(t)$ has finite norm one everywhere.
Each $t-t_i$ has mean logarithm $\log^+|\sigma x_i|+\log^+|\sigma x_i^{-1}|$ at an embedding by Jensen, with integrable boundary zeros.
Its average is $2h$, so factoring out $B(t)$ gives exactly (12) with $2bh=\mu/u$.

For a common denominator the two $\log^+$ terms in (12) obey the sum bound for numerators with cost $\log 2$ at infinity and zero at finite places.
The denominator term is nonnegative and need only be counted once.
For each factor $X-z$ of $Xw^\sigma(t)$ the mean negative logarithm is at most $\log(1+|z|)-\log^+|z|\le\log 2$.
The two factors therefore give $H_B\le T(w(t),B(t))+2\log 2\le H+H^\vee+3\log 2$ uniformly in $a$.
For the average the finite contribution is exactly $\log 2$ from the monic coefficient divided by two and the norm of $(2)$.
Multiplying the numerator by two costs at most $\log 2$.
Conjugation giving the complement preserves joint height by uniqueness and permutation of places.
Bounded $H$ first forces equal classes by (3), and diverging $H_B$ then excludes this conjugation, yielding (7).
On the selection in C904 v310 each of $1/B(t),f,f^\vee$ has exactly $b$ actual pole pairs and all its nonzero nontorsion poles in the record orbit.
Both alternatives in its (2) fail at bounded height as $b,d\to\infty$.
This last application has a pole restriction absent from (3) and (5).

The $\xi_i$ are conjugate up to sign by (11), so their absolute heights agree.
A single change adds $\pm\xi_i/(t-t_i)$ by the interpolation formula.
Since $|\sigma t_i|\le2\cosh\mu<3$ eventually, the added pair costs at most $\theta+\log 5$.
Cross multiplication costs another $\log 2$ and removal of the common factor $t-t_i$ subtracts $2h$.
Finite multiplicativity follows by reducing two norm-one polynomials over the residue field after scaling.
The reverse move has the same estimate, giving $|H-H_+|\le r(\theta+\log 10)$.

When $r>0$ the placement argument permits exchanging opposite signs at $i,j$ with every other sign unchanged.
The difference of the two fractions has height at most $2H+\log 2$ over $B(t)$.
Removing the other factors subtracts $2(b-2)h$ and leaves the numerator $N(T)=\xi_i(T-t_j)-\xi_j(T-t_i)=pT+q$ up to sign.
It is nonzero since $N(t_i)=\xi_i(t_i-t_j)$.
The monic denominator gives a nonnegative joint mean at each embedding, which also dominates the logarithmic measure of $pX^2+qX+p$ there.
The root expansion bounds each coefficient by twice the exponential of that measure, including when $p=0$.
The finite maxima are exactly those of $(1,p,q)$.
This gives $h_{\rm coeff}(1,p,q)\le2H+2\log 2$.
Evaluation costs at most $\log 4$ since $t_i$ is integral with conjugates bounded by three.
Division by $t_i-t_j$ costs at most $\log 6$ by the product formula and the same bounds.
Thus $\theta\le2H+\log 96$.

For bounded $H$, (5) bounds $r$ once (3) has forced common classes.
The estimate for $\theta$ is needed only for $r>0$, when any integral assignment already forces all differences to be units.
At $r=0$ the chosen assignment itself is the plus assignment.
The coefficients of $A_+$ are fixed by $\ker\chi=\operatorname{Gal}(K/E(s))$, giving degree at most $2u$ and descent to $E$ under (7).
The reverse existence implication uses the coherent assignments themselves and requires no equality of the old and new bounds.

### Polynomial corrections

For $D=A+BQ$ with $Q\ne0$, the bound $\deg D\le b+M_0$ forces $m_Q=\deg Q\le M_0$ and $D(t)/B(t)=Q(t)+O(X^{-1})$ at infinity.
C904 v284 (2) gives a presentation $U/V$ of bounded joint coefficient height over the given number field.
A common monomial shift and scalar put the highest term of $V$ at exponent zero with coefficient one, preserving that height.
Thus the local coefficient maximum $C_v$ is at least one, and the top exponent of $U$ is $m_Q$.
At exponent $0\le j\le m_Q$ only coefficients of $V$ at $0,-1,\ldots,j-m_Q$ enter the recursion for $[X^j]Q(t)$.
Each downward step costs at most $(M_0+1)C_v$ at infinity and $C_v$ elsewhere.
Symmetry recovers the negative coefficients, so $T(Q(t),1)$ is at most $(M_0+1)(h_{\rm coeff}(U,V)+\log(M_0+1))+\log(2M_0+1)$.
Subtracting over $B(t)$ costs at most this bound plus $\log 2$, also covering constant corrections.
For $Q=0$ the height is already $H$.
This proves the stated extension of (7) for fixed excess degree.
The residue data alone leave the regular correction unrestricted.

### Real traces and rational factors

For $a=1$, rational transport of the shift carries the square conditions to every block.
A real node makes its block invariant under complex conjugation.
At every real node of that block the sign of conjugation on $\rho_i$ is the sign of $(t_i-1)(t_i+3)$.
Equation (11) forces agreement, so opposite signs in one block imply (3) throughout.
Under (7) a real node field lies in $\mathbb R$ and the nonzero discriminant is positive.
Since $|t_i|<3$ eventually, this forces $t_i>1$.

The supported representatives meet the height, unit and nontorsion quotient assumptions of C981 v2.
For a uniform automorphism their transported phase moment has real part equal to the inverse-pair moment of the image block, independent of orientation.
The image block is uniform, so the largest sum $\sum_{j\ge1}|c_j(I)|^2/j^2$ is bounded by $u$ times the average in (4) of that Claim.
The bound tends to zero since $h\le1/d$, $u\ll(\log(3d))^{36}$ and $b\ge d^{2/3}$.
Parseval bounds the mean squared error over starting points of each interval by $2\sum_{j\ge1}|c_j(I)|^2/(\pi^2j^2)$ uniformly in its length.
An excess $\epsilon$ would persist with excess at least $\epsilon/2$ on a set of starts of length $\epsilon/2$ for the interval enlarged by $\epsilon/2$, forcing mean square at least $\epsilon^3/8$.
Complementary intervals handle deficits and endpoints can affect only the extreme starts in this enlargement.
Thus the arc $\operatorname{Re}z>1/2$ has mass $1/3+o(1)$ uniformly, counting both phases of each pair.
For real traces either the radius is one or the phase is real, so membership agrees with $t_i>1$ and equality at one is excluded.
A common sign allows at most $(2/3+o(1))b$ real nodes, and (7) allows at most $(1/3+o(1))b$.
This gives both asserted lower bounds on nonreal nodes, including blocks with no real nodes.

Every root $\lambda_i$ of (13) recovers its trace, so $[\mathbb Q(\lambda_i):\mathbb Q]=n[F_i(\lambda_i):F_i]$ with the last degree one or two.
Distinct traces and nonzero discriminants give $2n$ simple roots.
A nonsquare gives degree $2n$ and irreducibility.
In the square case a branch lies in $F_i$ and its inverse cannot be conjugate to it since such a conjugation would fix $t_i$.
The two orbits give the reciprocal degree-$n$ factors, each selecting one branch per node and restricting to a coherent assignment by uniqueness.
All real embeddings of the branch are positive since $t_i+1>2$ there.
Complex embeddings occur in pairs, so its unit norm is one even in the totally imaginary case.
Taking norms of $(\lambda\mp1)^2/\lambda$ gives the two nonzero squares $(-1)^n\Phi(1)$ and $(-1)^n\Phi(-3)$.
These are necessary tests.
The integral test on one coherent assignment decides existence in the split case with a nonunit difference.
A uniform upper bound for the circle integral remains unproved here, and the unrestricted Mahler measure problem remains open in this argument.

### Source evidence and limits

I found the recorded source identifications and inspection scopes adequate for the uses below.
I used the checked statements of the finite Galois facts and centered Jensen formula, the recorded normalizations, and the stated interpolation and determinant identities at distinct nodes.
I did not re-audit the original source proofs.
I checked the cited earlier findings against their bindings only for the indicated interfaces.
The record reduction, block theorems, residue rank, selected pole count, bounded presentation and angular estimate retain their own prior support.
This review does not certify their complete underlying chains independently.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v314 context](../../claims/Yin_C_G0904_v314.md#origin) | I distinguished the initial interpolation question from the later restriction to selected records. |
| [Finding](#finding) | [C904 v314 statement](../../claims/Yin_C_G0904_v314.md#statement) | I checked the full hypotheses, equivalences, quantifiers, constants and conclusions for the given pairs and general residues. |
| [Finding](#finding) | [Block and node fields](../../claims/Yin_C_G0904_v314.md#fields) | I checked the degrees, branch units, interpolation degrees and actual residues. |
| [Finding](#finding) | [Power bases](../../claims/Yin_C_G0904_v314.md#units) | I checked both inclusions, (2), (8), reduction at branch values and the count of integral assignments. |
| [Finding](#finding) | [Varying shifts](../../claims/Yin_C_G0904_v314.md#shifts) | I checked (9), its two matrix conditions, the unit slope case and the two-node example. |
| [Finding](#finding) | [Square classes](../../claims/Yin_C_G0904_v314.md#classes) | I checked the kernel argument, all required independent signs, transport at both poles and (3). |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0904_v314.md#ratios) | I checked (10), (11), uniqueness, (4), positive lifts and the node field criterion. |
| [Finding](#finding) | [Placements](../../claims/Yin_C_G0904_v314.md#choices) | I checked parity correction, (5), the integral choices and the exact complementary orbit criterion. |
| [Finding](#finding) | [Complementary heights](../../claims/Yin_C_G0904_v314.md#height) | I checked (12), the finite contribution at two, the shift-independent loss in (6), (7) and the separate selection. |
| [Finding](#finding) | [Changing signs](../../claims/Yin_C_G0904_v314.md#exchange) | I checked cancellation, the two costs with constants 10 and 96, integrality and coefficient descent. |
| [Finding](#finding) | [Corrections](../../claims/Yin_C_G0904_v314.md#degree) | I checked division, the normalized Laurent recursion and uniformity for fixed excess degree. |
| [Finding](#finding) | [Real nodes](../../claims/Yin_C_G0904_v314.md#real) | I checked transport across blocks, conjugation, the uniform arc estimate and both nonreal proportions. |
| [Finding](#finding) | [Rational factorization](../../claims/Yin_C_G0904_v314.md#factor) | I checked the equivalence with reducibility of (13), the two orbits and the signed norm tests. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0904_v314.md#limits) | I checked the remaining integral and archimedean requirements and the scope for extra poles. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I used strict minimality among all integer competitors, reciprocity on the tail and degree preservation for every positive power. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | I used the unique partition and independent alternating actions at measure ceiling one and compressed degree equal to the original degree. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked that the minimal blocks form a single invariant partition, including the one-block case. |
| [Finding](#finding) | [C995 v1 hypotheses](../../claims/Yin_C_G0995_v1.md#statement) | I matched the strict record assumptions with auxiliary degree one. |
| [Finding](#finding) | [C995 v1 actions](../../claims/Yin_C_G0995_v1.md#actions) | I used the exponent 36 in the block count and the choice of representatives admitting supported even permutations. |
| [Finding](#finding) | [C933 v27](../../claims/Yin_C_G0933_v27.md#signs) | I used the independent square root argument over the block splitting field, without any local unit condition on the discriminants. |
| [Finding](#finding) | [C904 v312](../../claims/Yin_C_G0904_v312.md#rank) | I applied (12) to binary residues of conjugate rational functions at distinct nonzero points with at most simple poles. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I used the product formula and extension factors of (1) for the finite and infinite weights. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I used the original Laurent pair height in (1) and the coefficient bound for a presentation over the same field in (2). |
| [Finding](#finding) | [C904 v310](../../claims/Yin_C_G0904_v310.md#statement) | I checked selection (1) and the actual pole and field requirements of (2) for the three block fractions. |
| [Finding](#finding) | [C981 v2 hypotheses](../../claims/Yin_C_G0981_v2.md#statement) | I checked the unit, height, quotient and supported permutation assumptions on the chosen representatives. |
| [Finding](#finding) | [C981 v2 moments](../../claims/Yin_C_G0981_v2.md#phases) | I used (4) for a uniform automorphism and passed to the real parts after including the inverse phases. |
| [Finding](#finding) | [C981 v2 intervals](../../claims/Yin_C_G0981_v2.md#matching) | I used the translated interval calculation for probability arclength and allowed repeated phases. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total measure including leading coefficient and multiplicities and its conversion to absolute logarithmic height in the recorded normalization. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I used the characteristic zero splitting field, fixed field and orbit statements in Chapters 2 and 3 at their recorded statement scope. |
| [Finding](#finding) | [Nat26](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | I matched DLMF 3.3.1–3.3.2 at distinct complex nodes with the locally verified interpolation formula. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked Lemma 4 on printed page 417 with multiplicities one and the same ordering for the two determinants. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I used the integer principal ideal exponent and the absolute prime ideal norm of Section 2 for signed orders. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I applied the centered corollary (1.2) to factors with nonzero center value, including boundary zeros. |
| [Finding](#finding) | [R1873](Yin_R_G1873_v1.md#finding) | I used only the basis induction and independent quadratic automorphisms in C933 v27. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked coverage of the unreduced height and the uniform projective coefficient estimate in C904 v284. |
| [Finding](#finding) | [R2697](Yin_R_G2697_v1.md#finding) | I checked coverage of the powers, phase sum and interval Fourier estimate in C981 v2. |
| [Finding](#finding) | [R2866](Yin_R_G2866_v1.md#finding) | I checked coverage of the selected-record alternative in C904 v310 for distinct actual pole pairs. |
| [Finding](#finding) | [R2870](Yin_R_G2870_v1.md#finding) | I checked coverage of C904 v312 (12) with arbitrary other poles and simultaneous zeros of the presenting rows. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the supporting finding for strict decreases and the relative norm argument in C933 v35. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I checked coverage of the partition and independent natural actions in C345 v270 at its stated primitive action inputs. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I checked coverage of the block estimate and pure lifts in C995 v1. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | I checked the signed fractional ideal orders and extension multipliers for C904 v279. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | I checked the same normalization for projective height and common rescaling in C904 v279. |
