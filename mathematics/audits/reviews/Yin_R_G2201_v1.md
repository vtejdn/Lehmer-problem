---
author: Yin
---
# Independent review of Kummer descent on one exceptional square

## Finding

At 2026-12-26T17:39 UTC I found the full argument of [C345 v976](../../claims/Yin_C_G0345_v976.md#statement) valid at its stated scope.
For sufficiently late terms in the single exceptional square case of v972 with \(y\) a unit, the decomposition (3), the exchange obstruction (5), the attained minimum (6) and the conditional divisibilities and limit criterion in (7) all hold.
I found no unresolved mathematical gap or source objection affecting these conclusions.

Sheng Yin is the human record author.
I worked as an isolated Codex reviewer in a separate context with no role in developing or repairing the proof.
I checked the entire 24,405-byte working candidate of 26 December 2026, SHA-256 `55165BBA736361D2BF26D495BD95085E6E65C048B06D9B7CB1303E41C8591F63`.
I received the fixed input, the scope and the questions to challenge.
The candidate itself identifies its origins and earlier citations.
I formed my initial findings from its proof and the mathematical passages of its inputs before checking the cited decision, earlier findings and source inspection reports.
I received no proof-development dialogue or separate defense.
This review concerns the intermediate mathematics only.

### The square and the two stabilizers

The exceptional hypothesis supplies the oriented classes with unequal positive magnitudes, including when a representative has to be chosen as an inverse.
Power stability separates the actual roots by class.
A prescribed choice of an actual root when present and the inverse of the opposite root otherwise is therefore \(H\)-equivariant.
One need not identify two opposite actual roots with exact inverses.
The two matching products in v972 have bounded degree and height at most \(bh\), so eventually both are torsion by bounded-degree finiteness.
The determinant \(\delta A^2-C^2\ne0\) then kills both list sums.
Averaging a relation with one row fixed gives \(b(p_i-\bar p)e_i/(b-1)=0\) for its row coefficients, and fixing a column does the same for the other list.
Hence the two sums are the only relations, and for \(b\ge9\) all lines are distinct.
Subadditivity gives \(h\le(A+C)\rho\), while averaging the first type over the columns gives \(A\rho\le h\).

For a preserving element the relative sign in the first type forces the same sign on both axes.
For an exchange the first type goes to the second, so the two signs are \(\epsilon,\epsilon\delta\).
The resulting signed image is abelian, and the independent alternating actions lift into its kernel \(H\).
Correcting any cell image by \(H\) makes the cell stabilizer surject onto \(S\).
Only the trivial signed action fixes an actual root there, since exchange changes the ordered magnitudes and negation changes the class.
The kernel within the cell stabilizer fixes each such root by power stability.
Thus \(q=|S|\) by transitivity.
For \(\delta=1\) either exchange alone gives order two and adjoining negation gives the Klein four-group.
For \(\delta=-1\) each exchange has order four in \(S\) and cannot be complex conjugation.
As \(K=L^H\) is abelian Galois, every embedding commutes with \(\kappa\).
A nontrivial \(\kappa\) excludes a real embedding and fixes a totally real subfield of index two.

The stable derived subgroup of a preimage of either alternating action used in the proof is perfect and still surjects, since the finite image is perfect.
It fixes \(\mu(L)\) pointwise because its action factors through an abelian automorphism group.
If the perfect subgroup fixes the class of \(t\in L^\times\), the ratios \(p(t)/t\) then form a homomorphism to \(\mu(L)\) and equal one.
In particular the column lift makes \(Y_{ij}^A Z_{ij}^{-\delta C}\) independent of \(j\) as a number.
Its class is \((A^2-\delta C^2)e_i\), and the row products give \(b e_i\) by Bézout.
This gives the equivariant \(x_i\) of class \(g e_i\).
For \(t e_i\) in the monomial lattice, the only relations are the two list sums, so comparison with another row makes \(t\) integral and the two coefficient totals are \((t,0)\) modulo \(b\).
Their combination with coefficients \(C,-A\) is divisible by \(A^2-\delta C^2\), which is prime to \(C\), giving \(g\mid t\).
This explains the monomial divisor in the comparison.

Distinct lines and the common preserving sign force the stabilizer of \(g e_i\) to be \(H_i\), which already fixes \(x_i\).
Here the grid stabilizer is all of \(G\).
Thus \(K_i=\mathbb Q(x_i)=L^{H_i}\) has degree \(qb\), and the positive row set has stabilizer \(H\), even for \(q=2\).
This also identifies the coefficient field of the polynomial on the \(x_i\).
For (9), \(t\in K_i^\times\) is fixed by \(H_i\), and an \(H\)-fixed class makes the transitive perfect lift \(P\) fix \(t\).
Since \(H=PH_i\), this places \(t\) in \(K^\times\).
For an \(H\)-equivariant family in \(L^\times\) of one common class indexed by rows, columns or cells, the same \(P\) fixes each member and is transitive on the indices, so the family has a single value fixed by \(H\).

### Exact ratios and the signed action

In v972 (17) the quotients \(Y_{ij}^g/(x_i^A z_j^C)\) and \(Z_{ij}^g/(x_i^C z_j^{\delta A})\) are torsion by their classes.
The perfect lift acts trivially on torsion and transitively on cells, so each quotient is constant separately, and equivariance puts both constants in \(\mu(K)\).
Dividing within each type at the same column cancels its own constant and its column factor.
Thus the two powers are exactly \((x_i/x_l)^A\) and \((x_i/x_l)^C\), so \(R_{il}^g=x_i/x_l\).
The perfect column lift fixes \(R_{il}(j)\) itself because its class is \(e_i-e_l\).
Using one column throughout now gives \(R_{il}R_{lt}=R_{it}\) and \(R_{ii}=1\) without any residual phase.

The distinct \(x_l\) give an invertible Vandermonde matrix, and the first coefficient row is nonzero since \(R_{11}=1\).
One common choice of the exponent works for every row by \(u_i=R_{i1}u_1\).
Reindexing gives actual equivariance, hence \(u_i\in K_i^\times\).
The exact power identity makes \(x_i/u_i^g\) independent of \(i\) and fixed by \(H\).
For a second decomposition, the quotient of the two row factors lies in \(K_i\) and its \(g\)-th power lies in \(K\).
Injectivity of multiplication by \(g\) modulo torsion and (9) put the quotient in \(K\).
The same reasoning gives \(\mu(K_i)=\mu(K)\), accounting for changes of representative within \(K_i\).
Neither \(a\) nor \(u_i\) needs to be a unit.

Conjugating \(H\) by a lift of \(s\) reindexes the transported family on the appropriate axis.
For a preserving sign \(\lambda\), the class of \(u_i/\widetilde u_i\) multiplied by \(g\) is \(\lambda[s(a)]-[a]\).
The quotients therefore have constant class, hence one value \(t\in K^\times\).
It follows that \((s(a))^\lambda/(a t^g)\in\mu(K)\), giving \(s\alpha=\lambda\alpha\).

For an exchange, \(g[v_j]=g f_j-\epsilon[s(a)]\).
Subtracting the denominator classes in the two cell quotients leaves, after multiplication by \(g\),
\[
 A[a]+\epsilon C[s(a)],\qquad C[a]+\epsilon\delta A[s(a)] .
\]
Injectivity and equivariance give two actual constants \(c,c'\in K^\times\).
The torsion factors in (12) belong to \(\mu(K)\) because each is a quotient of elements of \(K^\times\), and (13) has the stated signs.
The column representative \(a_s v_j^g\) and \(z_j\) also differ by a common element of \(\mu(K)\), by the same argument on columns.
Automorphism and inversion preserve both orders in (4).
For \(g>1\), both \(A,C\) are invertible modulo \(g\), and the multiplier \(-\epsilon A C^{-1}\) squares to \(\delta\) there.
For \(g=1\) the two quotients in (4) are trivial.

### Coefficient field, CM condition and Schinzel's bound

The equation \(r_i^g=\xi x_i^n\) gives integrality of both \(r_i\) and its inverse, and \(g[r_i]=ng e_i\) gives \(h(r_i)=n\rho\).
The elementary symmetric functions of the \(u_i^n\) are in \(K\), so the coefficients of \(P_{n,B}\) are in \(\mathcal O_E\).
In a common normal closure each automorphism fixing the coefficients permutes the \(r_i\).
Its restriction to \(L\) preserves the positive row set since the classes are \(n e_i\), determined already by \(n[x_i]/g\).
It lies in \(H\), so the permutation on the \(u_i\) is the very same one.
Taking \(r_i/u_i^n\) shows that it fixes \(B\) as well as \(K\).
The converse follows from coefficient containment, proving generation of \(E\) without assuming normality of \(E\).

For complex conjugation exchanging the axes, \(K\) is CM and \(\delta=1\).
In the first equality of (12) one has \(a_s=\bar a^\epsilon\) and \(\xi_s\bar\xi_s=1\).
Multiplication by the conjugate gives
\[
 N=c\bar c,\qquad N^g=(a\bar a)^{A+\epsilon C}.
\]
In particular the exchange with sign \(-1\) gives \(A-C>0\).
Every embedding of \(K\) sends \(N\) to a positive squared modulus.
For \(k=A+\epsilon C\) and any \(B^g=a^k\), positivity first gives \(B\bar B=N\) in the chosen embedding, hence \(\bar B=N/B\in E\).
At every embedding \(\nu\) of \(E\), both \(|\nu B|^2\) and \(\nu N\) are positive with equal \(g\)-th powers, so they agree regardless of the parity of \(g\).
It follows that \(\nu(\bar B)=\overline{\nu B}\).
This identity on the generators makes the fixed field totally real by extension of embeddings.
Conjugation has order two on \(E\) and \(K\subseteq E\) precludes any real embedding, so this particular radical field is CM.

The inverse conjugate roots have classes \(-\epsilon k f_{\pi i}\), disjoint from the \(k e_i\).
This rules out proportionality to the coefficientwise conjugate reversal.
The polynomial is monic integral of degree \(b\) with nonzero constant term, so both the leading coefficient and content ideals are the unit ideal.
Sch75 Corollary 1′ on printed p. 329 needs no irreducibility.
With \(M\) the common normal closure, each embedding of \(E\) has \([M:E]\) extensions giving the same root multiset.
Counting both embeddings of every complex pair and using zero finite contributions for the units yields
\[
 \frac{1}{[E:\mathbb Q]}\sum_\nu m(P_{n,B}^{\nu})
 =\sum_i h(r_i)=bn\rho .
\]
The source product is bounded below by \(\varphi^{[E:\mathbb Q]/2}\) in this specialization.
Taking natural logarithms and dividing by \([E:\mathbb Q]\) therefore gives
\(\tfrac12\log\varphi\le bk\rho\le b(A+C)h/A\le 2bh\).
This excludes both exchange signs eventually, independently of \([E:K]\), reciprocity and the size of \(g/A\).
The average does not require the norm polynomial to be a minimal polynomial.

### Arbitrary representatives and the principal ideal obstruction

For any \(n\in\mathbb Z\setminus\{0\}\) and \(w\in\overline{\mathbb Q}^{\,\times}\) with \([w]=n e_i\), the quotient \(w^g/x_i^n\) is torsion even when \(w\) lies outside \(L\).
Thus \(w\) is a unit of height \(|n|\rho\).
In a common Galois extension every automorphism fixing \(w\) fixes \(n e_i\), hence \(g e_i\) by torsion freeness, and consequently fixes \(x_i\) by the actual stabilizer equality.
This gives \(K_i\subseteq\mathbb Q(w)\).
Conversely all \(s=[\mathbb Q(w):K_i]\) embeddings over \(K_i\) preserve \(g e_i\), so all images of \(w\) have class \(n e_i\).
For \(T=N_{\mathbb Q(w)/K_i}(w)/u_i^{sn}\) one obtains
\[
 g[T]=gsn e_i-sn(g e_i-[a])=sn[a].
\]
Since \(T\in K_i^\times\), injectivity and (9) give \(T\in K^\times\).
Hence \(T^g/a^{sn}\in\mu(K)\), proving \(d_K\mid sn\).
This retains the degree cost of every radical or torsion twist and gives \(m(w)=qb\,s\,|n|\rho\ge qb\,d_K\rho\).

Writing \(a^{d_K}=\zeta v^g\) in \(K\) gives \((v u_i^{d_K})^g=\zeta^{-1}x_i^{d_K}\).
Thus \(w_i=v u_i^{d_K}\) has class \(d_K e_i\) and lies in \(K_i\), and the field inclusion just proved forces its degree to equal \(qb\).
The lower bound is attained.
An exchange bijects the allowed families because both signs of \(n\) occur, and column transitivity and invariance of measure give the same minimum for every column.

Principal ideals give a quotient of \(\Lambda_g(K)\), hence \(d_f\mid d_K\).
When \(\kappa=-I\), one has \(q=4\) and \(\kappa\alpha=-\alpha\).
Writing \((a^{d_f})=(v)^g\) makes \(\eta=a^{d_f}/v^g\) a unit.
The unit \(\eta/\bar\eta\) has modulus one at all embeddings, so Kronecker gives torsion in \(K\).
Consequently \(d_f\alpha\) is fixed and negated by conjugation, giving \(d_K\mid 2d_f\).
If \((a)=\mathfrak a^g\), then \((a)^n=(v)^g\) is equivalent to \(\mathfrak a^n=(v)\).
Indeed, \((a)^n=(v)^g\) gives \(I^g=\mathcal O_K\) for \(I=v^{-1}\mathfrak a^n\).
Every element of \(I\) has integral \(g\)-th power, so \(I\subseteq\mathcal O_K\) and then \(\mathcal O_K=I^g\subseteq I\).
Thus \(d_f\) in that case equals the order of the ideal class of \(\mathfrak a\).
Using \(A<A+C<2A\) bounds the minimum between \(2bh\,d_f/A\) and \(8bh\,d_f/A\), proving both directions of the limit criterion.

For \(\kappa=I\), with \(v,\zeta\) from the equality case of (16), the attaining choice \(B=v,\ n=d_K\) has \(\xi=\zeta^{-1}\) and \(E=K\) totally real.
The inverse conjugate classes are negative rows, so the same source bound gives \(b d_K\rho\ge\tfrac12\log\varphi\).
This estimate uses \(d_K\) and supplies no bound \(d_K\le A+C\).
The candidate leaves the totally real case and the size of \(d_f\) in the negating case unresolved.
The minimum ranges over integral multiples of the specified vectors.
It supplies neither an algebraic sequence with shrinking positive total measure nor a degree-independent gap for all integer polynomials.
I make no Task completion assessment.

### Source evidence and previous coverage

The first 44,416 bytes of v972 match the digest in [R2196](Yin_R_G2196_v1.md#finding).
I checked the cited decision's selection of that proof and finding and compared its coverage with the single-square inputs above.
The earlier monomial minimum and the formal example with \(g/A=(n^2-\delta)/n\) serve as comparisons.
The example asserts no arithmetic realization.
I used [R562 v274](Yin_R_G0562_v274.md#finding) only to cross-check the earlier Schinzel convention.
The field and averaging arguments for the new polynomial have been checked here.

I accept the height normalization and irreducible Kronecker case recorded for Smy08, arXiv:math/0701397v2, and the monic integral specialization of the published 1975 Addendum recorded for Sch75.
The cited inspections support these exact uses.
I did not re-examine the original scans or independently audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v976 question](../../claims/Yin_C_G0345_v976.md#origin) | Arithmetic comparison with monomials and the formal model. Task and strategy links are provenance only. |
| [Finding](#finding) | [v976 statement](../../claims/Yin_C_G0345_v976.md#statement) | One exceptional square, power-stable unit, \(D=qb^2\), \(b\to\infty\), \(bh\to0\), and all assertions (1)–(7). |
| [Finding](#finding) | [v976 fields](../../claims/Yin_C_G0345_v976.md#fields) | Signed group, cell and row stabilizers, field degrees, coefficient generation, perfect lifts and (8)–(9). |
| [Finding](#finding) | [v976 ratios](../../claims/Yin_C_G0345_v976.md#ratios) | Exact cancellation in (10), simultaneous nonvanishing, common scalar, field of definition and choice independence. |
| [Finding](#finding) | [v976 signs](../../claims/Yin_C_G0345_v976.md#signs) | Both transported families, (11)–(13), exchange square, trivial quotient and column orders. |
| [Finding](#finding) | [v976 polynomial](../../claims/Yin_C_G0345_v976.md#polynomial) | Roots that are algebraic units, exact coefficient field, all embeddings in (14) and source hypotheses. |
| [Finding](#finding) | [v976 exchange](../../claims/Yin_C_G0345_v976.md#exchange) | Both signs in (15), positivity at every embedding, CM extension, disjoint classes and (5). |
| [Finding](#finding) | [v976 minimum](../../claims/Yin_C_G0345_v976.md#minimum) | Arbitrary external representatives, signed exponents, norm divisibility, (16), equality and columns. |
| [Finding](#finding) | [v976 ideals](../../claims/Yin_C_G0345_v976.md#ideals) | Principal quotient, CM unit argument, class group interpretation and two-sided asymptotic comparison. |
| [Finding](#finding) | [v976 limits](../../claims/Yin_C_G0345_v976.md#limits) | Totally real application and remaining scope for integral multiples and the original question. |
| [Finding](#finding) | [v972 statement](../../claims/Yin_C_G0345_v972.md#statement) | Exceptional input at one square and monomial comparison (3). |
| [Finding](#finding) | [v972 labels and height](../../claims/Yin_C_G0345_v972.md#rank) | Injectivity on actual conjugates and the height on rational classes. |
| [Finding](#finding) | [v972 perfect lifts](../../claims/Yin_C_G0345_v972.md#short) | Perfect lifts and passage from fixed classes to fixed elements of \(L^\times\). |
| [Finding](#finding) | [v972 orientation](../../claims/Yin_C_G0345_v972.md#orientation) | Signs, exchange square, group image, fiber size and equivariant representatives. |
| [Finding](#finding) | [v972 matchings](../../claims/Yin_C_G0345_v972.md#matching) | Eventual vanishing, (7), scale and independence modulo the two sums. |
| [Finding](#finding) | [v972 divisor](../../claims/Yin_C_G0345_v972.md#divisor) | Exact integral divisor (8) and coprimality with each weight. |
| [Finding](#finding) | [v972 row products](../../claims/Yin_C_G0345_v972.md#product) | Actual choice of \(x_i\), equivariance, stabilizers and degree in (9). |
| [Finding](#finding) | [v972 arithmetic](../../claims/Yin_C_G0345_v972.md#archimedean) | Field \(F_0\), column representatives and constant torsion in (17). The reciprocal comparison (18) is used only for context. |
| [Finding](#finding) | [v972 monomial costs](../../claims/Yin_C_G0345_v972.md#orbits) | Scope of the one-grid minimum in (3) used in the opening comparison. |
| [Finding](#finding) | [v972 formal example](../../claims/Yin_C_G0345_v972.md#example) | Unbounded formal ratio for both signs, without an assertion of realization. |
| [Finding](#finding) | [v972 decision](../../claims/Yin_C_G0345_v972.md#decision-divisors-on-rectangular-arrays) | Fixed selection of the cited sections and R2196. |
| [Finding](#finding) | [R2196](Yin_R_G2196_v1.md#finding) | Coverage and matching proof body for the one-square inputs and comparison. |
| [Finding](#finding) | [Smy08 inspection](../literature/Smy08/Yin_U001.md#smy08-u001) | Inspected edition and extent of source checks for the height conventions. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural total measure, leading coefficient, embedding weights, finiteness and irreducible Kronecker case. |
| [Finding](#finding) | [Sch75 inspection](../literature/Sch75/Yin_U001.md#sch75-u001) | Published Addendum and accepted statement on printed p. 329. |
| [Finding](#finding) | [Sch75 conventions](../literature/Sch75/Yin_U001.md#sch75-self-inversive) | Totally real or CM field and coefficientwise conjugate reversal. |
| [Finding](#finding) | [Sch75 Corollary 1′](../literature/Sch75/Yin_U001.md#sch75-corollary-one-prime) | Full embedding product, exponent and content term before specialization. |
| [Finding](#finding) | [Sch75 monic case](../literature/Sch75/Yin_U001.md#sch75-monic-integral-gap) | Unit content, nonzero constant term and no irreducibility condition. |
| [Finding](#finding) | [Sch75 normalization](../literature/Sch75/Yin_U001.md#sch75-logarithmic-normalization) | Total sum and division by the field degree for the average. |
| [Finding](#finding) | [Sch75 proof limits](../literature/Sch75/Yin_U001.md#sch75-inspection-scope) | Original statement inspection and limits on source proof coverage. |
| [Finding](#finding) | [v274 earlier application](../../claims/Yin_C_G0345_v274.md#gap) | Comparison of the 1975 bound only. No use of its norm identification. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | Earlier source check of Corollary 1′, conjugation, content and embedding count. |
