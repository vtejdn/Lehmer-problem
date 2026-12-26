---
author: Yin
---

# Independent review of fractional coordinates and small measures on one exceptional square

## Finding

**I find no unresolved mathematical gap in the statement or the five argument sections of [C345 v980](../../claims/Yin_C_G0345_v980.md#statement).**
The rational line has the claimed attained measure progression without a cutoff.
For each of the three larger sets the proof identifies the positive spectrum through \(N_b\) and its minimum for all sufficiently late terms.
The limiting criterion in (5) is conditional on the specified sequence and sign.
This intermediate review makes no Task decision and establishes neither the existence of such a sequence satisfying (5) nor a degree-independent gap.

At 2026-12-26T18:02 UTC I completed this review for Sheng Yin, the human record author.
I checked the entire 17,528-byte working candidate with SHA-256 `A172BEE40C054DC1C6468F9558636804630591CE99C8764C55C1959D93BBCFAC`.
I was the isolated Codex reviewer in a fresh context and had no role in developing or repairing the proof.
The assignment identified the questions to test and disclosed that v979 had been selected after two reviews.
I formed my initial findings from the candidate and the mathematical passages of its inputs before checking selected input decisions, earlier findings and source inspection reports.
I used no development discussion, author defenses, drafts, profiles or global summaries.

### The square and the fields

The imported hypotheses of v976 include the single exceptional grid of v972, power stability of the nontorsion unit \(y\), \(b\ge9\), \(b\to\infty\) and \(bh\to0\).
The \(q\) actual roots per cell give degree \(qb^2\), with two labels per cell.
Power stability separates actual roots modulo torsion.
The equivariant choices of \(Y,Z\) can use inverses, and opposite actual roots need only have torsion product.
In v972 the two matching products have bounded degree and height at most \(bh\), so eventually their classes vanish.
The determinant \(\delta A^2-C^2\ne0\) then kills both list sums.
Averaging a relation with row \(i\) fixed leaves \(b(p_i-\bar p)e_i/(b-1)\) for row coefficients \(p_i\).
The same test on the columns proves that these sums exhaust the relations.
The two cell vectors recover both coordinates, and averaging the first type over columns and applying subadditivity give \(h/(A+C)\le\rho\le h/A\).

In the signed quotient an exchange reverses the unequal magnitudes and negation changes the class.
The cell stabilizer maps onto the signed group by transitivity of \(H\) on cells, and its kernel fixes each actual root at the cell.
The cell stabilizer acts transitively on the actual roots at that cell, and every nonidentity signed action changes the class.
Consequently the abelian signed group has order \(q=2\) or \(4\).
The row products in v972 combine classes \(b e_i\) and \((A^2-\delta C^2)e_i\) to give \(g e_i\).
The stabilizers of \(x_i\) and its class both equal \(H_i\), giving power stability and \(K_i=\mathbb Q(x_i)=L^{H_i}\) of degree \(qb\).
In v976 the constants in (17) of v972 cancel in ratios in the same column, and the common nonzero Vandermonde choice gives \(H\)-equivariant \(u_i\) with \(x_i=a u_i^g\).
This does not require \(a\) or \(u_i\) to be units.

A perfect lift \(P\le H\) of the two alternating factors fixes \(\mu(L)\) pointwise.
If it fixes the class of \(z\in L^\times\), the map \(\gamma\mapsto\gamma(z)/z\) on \(P\) is a homomorphism to \(\mu(L)\), hence trivial.
Since \(H=PH_i\) by row transitivity, an element of \(K_i^\times\) of \(H\)-fixed class belongs to \(K^\times\).
This also proves \(\mu(K_i)=\mu(K)\) and torsion freeness of \(K_i^\times/K^\times\).

### Maximal extraction and the exact measure

The map \(z\mapsto [z^b/N_{K_i/K}(z)]\) kills \(K^\times\) because the relative degree is \(b\).
Vanishing makes \(b[z]\), hence \([z]\), fixed by \(H\), so the preceding descent gives precisely this kernel.
Each of the \(b\) embeddings over \(K\) corresponds to one row, and summing \([u_i]=e_i-[a]/g\) gives \([N_{K_i/K}(u_i)]=-b[a]/g\).
The image of \(u_i\) is therefore \(b e_i\).
A proposed extraction of order \(t'\) gives an image represented in \(K_i\) of height \(b\rho/t'>0\).
At this fixed term, bounded degree and bounded height give finitely many primitive minimal polynomials by the coefficient bound in Smy08.
Thus the positive heights here have a positive lower bound, and \(t'=1\) is available.
No uniform lower bound over the varying fields enters the existence of \(t\).

The stabilizer \(H_1\) fixes \(v_1\), so transport gives (6) with one \(a_0\) and primitive images of all \(v_i\) modulo \(K^\times\).
A further proper power there would increase \(t\).
The product of the \(x_i\) is \(H\)-fixed with zero class.
Consequently \(a_0^b N_{K_1/K}(v_1)^{G_0}\in\mu(K)\), proving \(d_0\mid\gcd(b,G_0)\).

For \(w\in K_i^\times\) of class \(\lambda e_i\), write \(t\lambda=p/s\) in lowest terms with \(s>0\).
Then \(w^s/v_i^p\) has class \(p[a_0]/G_0\) and descends to \(K^\times\).
For \(P_1p+Q_1s=1\), the image of \(v_i\) is the \(s\)-th power of that of \(w^{P_1}v_i^{Q_1}\).
Primitivity forces \(s=1\), also for negative \(p\).
Now \((w/v_i^p)^{G_0}/a_0^p\in\mu(K)\), so \(d_0\mid p\).
Conversely (7) realizes \(d_0/t\), since \(a_0^{d_0}/v^{G_0}\in\mu(K)\) cancels the constant in (6).
For integral \(\lambda=n\), the same descent on \(w/u_i^n\) gives \(d_K\mid n\), and v976 supplies a representative at \(n=d_K\).
Thus the intersection of \((d_0/t)\mathbb Z\) with \(\mathbb Z\) gives \(d_K=d_0/\gcd(d_0,t)\).

For arbitrary algebraic \(w\) on the line with \(\lambda\ne0\), work in a common normal closure.
Fixing \(w\) fixes \(g e_i\) and therefore \(x_i\), giving \(K_i\subseteq\mathbb Q(w)\).
All \(r=[\mathbb Q(w):K_i]\) relative embeddings fix \(e_i=[x_i]/g\).
The norm \(w'\) has class \(r\lambda e_i\ne0\), so the same containment forces \(\mathbb Q(w')=K_i\).
In particular
\[
            m(w')=qb\,|r\lambda|\rho=qb\,r|\lambda|\rho=m(w).
\]
This accounts for arbitrary radicals and torsion twists, including those outside \(L\).
Every positive power \(w_i^j\) in (7) still generates \(K_i\) and has measure \(jM_0\).
Clearing denominators expresses a positive power of any representative as torsion times an integral power of the unit \(x_i\), proving the unit assertion.
An exchange and column transitivity transport the argument to every column with either orientation.

### Joint degree and scale

For \(l\ne i\), the two cell classes span \(e_i,f_j\), while \([v_i/v_l]=(e_i-e_l)/t\) adds a third independent direction by the list relations.
Equivariance fixes the ordered tuple once the two ordered row images and the column image in \(H\) are specified.
Including the \(q\) cosets gives absolute joint degree \(J\le q b^2(b-1)\).
For the three independent numbers AV12 gives exponent \(3^2(3+1)^2=144\).
The first two heights equal \(h\) and the third is at most \(2\rho/t\), giving
\[
  1\le J h^2(2\rho/t)(1050\cdot3^5\log(3J))^{144},
  \qquad At\ll (bh)^3\log^{144}(3b).
\]
Since \(d_0\mid gt\), \(g\le2A^2\), \(q\le4\) and eventually \(bh\le1\), this gives
\(M_0\le m(x_1)=qbg\rho\le2qbAh\ll\log^{144}(3b)\) with an absolute constant.

### Local denominators, principal ideals and signs

BGH21 uses integer prime exponents, with \(\operatorname{ord}_{\mathfrak p}(p)=e(\mathfrak p/p)\) over the rational prime \(p\).
For a relative prime \(\mathfrak P\mid\mathfrak p\), a local unit and its inverse stay integral at \(\mathfrak P\).
Writing \(a_0\) as a local uniformizer to the power \(k=\operatorname{ord}_{\mathfrak p}(a_0)\) times a unit therefore gives
\[
 e(\mathfrak P/\mathfrak p)k=-G_0\operatorname{ord}_{\mathfrak P}(v_1)
\]
by (6) and the unit property of \(x_1\).
This uses the valuation of the lower uniformizer upstairs as the relative ramification index.
Cancelling \(\gcd(G_0,k)\) gives \(G_0/\gcd(G_0,k)\mid e(\mathfrak P/\mathfrak p)\) separately at every prime above \(\mathfrak p\), including when \(k<0\).
For \(k=0\) the denominator is one.

In the stated divisor convention \(d_{\rm val}\mid G_0\), and the extended exponent of \(I\) at \(\mathfrak P\) is \(-d_{\rm val}\operatorname{ord}_{\mathfrak P}(v_1)\).
Hence \(I\mathcal O_{K_1}=(v_1)^{-d_{\rm val}}\).
Downstairs \(I^{G_0/d_{\rm val}}=(a_0)\) proves finite order directly.
For \((a_0)^n=(z)^{G_0}\), the prime exponents first require \(n=d_{\rm val}m\).
The required divisor of \(z\) is then \(I^m\), attainable exactly for \(d_{\rm cl}\mid m\).
This proves the product \(d_f'=d_{\rm val}d_{\rm cl}\) even when the factors share primes.
Passing from elements to principal divisors kills torsion and gives \(d_f'\mid d_0\).
When all valuations vanish, \(I\) is trivial and both factors equal one.

Under simultaneous negation, conjugating the \(H\)-action by complex conjugation reindexes the rows by \(\pi\).
The products \(v_i\overline{v_{\pi^{-1}i}}\) are \(H\)-equivariant with common class \(-([a_0]+[\bar a_0])/G_0\).
The perfect lift fixes each product and is transitive, so they equal one common \(B_0\in K^\times\).
Thus \(B_0^{G_0}a_0\bar a_0\in\mu(K)\), proving inversion on the class of \(a_0\) at the new exponent \(G_0\).
The class of \(a_0^{d_f'}\) is represented by a unit \(\xi\).
Since \(K\) is CM and every embedding intertwines conjugation, \(\xi/\bar\xi\) is a unit of height zero, hence torsion.
Conjugation therefore both fixes and inverts this power, giving \(d_0\mid 2d_f'\).

### The totally real bound and exchange

For totally real \(K\), the \(w_i\) in (7) form an \(H\)-equivariant family of units, so \(F(T)=\prod_i(T-w_i)\) is monic integral over \(K\) with nonzero constant coefficient and unit content.
Complex conjugation permutes the positive row classes.
The inverse conjugate roots have negative row classes disjoint from the original ones by the list relations.
This verifies failure of self-inversiveness for Sch75 without any irreducibility condition.
Each embedding of \(K\) has \([L:K]\) extensions to \(L\) giving the same embedded root multiset.
The roots are units, so the finite contributions vanish.
Summing the positive logarithms over all extensions gives the average over the \(q\) embeddings
\[
     \frac1q\sum_{\nu:K\hookrightarrow\mathbb C}
        m(F^\nu)
     =\sum_i h(w_i)=b(d_0/t)\rho .
\]
Here the embedding acts on the polynomial coefficients.
This uses the averaging argument of v976 (14) directly for the new roots, without assuming \(d_0/t\) integral.
Corollary 1′ gives the average at least \(\tfrac12\log((1+\sqrt5)/2)\), so multiplying by \(q\) gives the claimed bound on \(M_0\).

For an exchange by complex conjugation, v976 uses \(\delta=1\) and \(k=A+\epsilon C>0\) for either sign.
Its positive norm identity (15) makes the radical coefficient field CM and the inverse conjugate classes lie on columns.
The resulting \(\tfrac12\log((1+\sqrt5)/2)\le bk\rho\le2bh\) excludes exchange eventually under exactly the present hypotheses.

### The three spectra

For the single input \(x_1\) in v979, power stability gives \(a(x_1)=x_1\) and compressed degree \(d=qb\).
Its splitting field lies in \(L\).
The conjugates have classes of the form \(\pm g e_i,\pm g f_j\), meeting every line by transitivity and exchange.
Fixing all these conjugates fixes the coordinates, then every class of a conjugate of \(y\), hence every actual conjugate by power stability of \(y\).
This gives \(L_{x_1}=L\).

There are exactly \(2b\) labels, each with \(q/2\) actual conjugates by transitivity.
For \(q=2\) each has a single sign and for \(q=4\) each has both.
The label action preserves the two blocks of size \(b\), contains the independent natural \(A_b\times A_b\) and exchanges the blocks.
Thus v979 (1) holds with \(\eta=1/2\), since \(b\ge\sqrt{qb}\).
Its block field \(B\) is quadratic, even when the signed field has degree four.
Restriction gives \(\mathcal S(\mathbb Q)\subseteq\mathcal S(B)\).
Conversely \(\operatorname{Gal}(B L_w/\mathbb Q)\) is solvable for \(w\in\mathcal S(B)\) by the extension with quotient \(\operatorname{Gal}(B/\mathbb Q)\), so its quotient on \(L_w\) is solvable.

As \(d\to\infty\), (8) gives
\[
  \frac{c_{1/2}d}{m(x_1)\log^{36}(3d)}
       \gg \frac{b}{\log^{180}(3b)}.
\]
Thus one absolute \(c_*>0\) works through the inclusive endpoint in v979 (2).
Also \(M_0/N_b\ll\log^{324}(3b)/b\to0\).
The individual dependence conclusion there applies to every eligible \(w\) outside \(\mathcal S(B)\).
If \(f\) conjugates of \(w\) have torsion quotient with \(w\), their product satisfies \([a(w)]=f[w]\).
Dependence with a conjugate of \(x_1\) therefore puts \([w]\) on a rational coordinate line.
This inference uses no subtraction of overlapping sets of measures in v979 (3).
As a check, an extraction of order \(k\) for \(x_1\) modulo torsion in \(K_1\) requires \(g/k\in(d_0/t)\mathbb Z\), so \(k\mid G_0/d_0\).
Formula (7) gives \([w_1^{G_0/d_0}]=g e_1=[x_1]\), attaining the largest order in \(K_1\).
Thus the step in v979 (3) is \(m(x_1)d_0/G_0=M_0\).

Each \(w_i^j\), \(j\ge1\), generates \(K_i\) with normal closure \(L\).
Its group has a permutation image containing \(A_b\times A_b\), so these powers lie in \(\mathcal S(L)\setminus\mathcal S(\mathbb Q)\).
They also have nonzero class in \(V\).
Conversely, for \([w]\in V\setminus\{0\}\) one has \(w^n\in L\) for some \(n>0\) after clearing denominators and killing torsion.
All conjugate \(n\)-th powers lie in \(L\), so adjoining the \(n\)-th roots of unity and then the conjugate radicals gives solvability over \(L\).
If \(L_w/\mathbb Q\) were solvable, the normal closure of \(w^n\) inside \(L\) would be solvable and \(P\) would fix \(w^n\).
Averaging over \(P\) sends each coordinate to its list mean zero, contradicting invariance of \(n[w]\ne0\).

For the cell \(ij\) of \(y\), the class and actual stabilizers of \(y\) coincide with \(H_{ij}\), the subgroup of \(H\) fixing both indices.
The distinct coordinate lines and unequal magnitudes force both indices and exclude exchange or negation.
Hence \(K\subseteq K_i\subseteq\mathbb Q(y)\subseteq L\).
A member of \(\mathbb Q(y)^\times\) with solvable normal closure is fixed by \(P\) and \(H_{ij}\), which generate \(H\) by transitivity on cells.
It belongs to \(K\), and conversely \(K/\mathbb Q\) is abelian.
The powers on row \(i\) therefore realize every required multiple in \(\mathbb Q(y)^\times\setminus K^\times\) too.
Since \(M_0<N_b\) eventually, the truncated statements determine the unrestricted minima in all three sets.
Under simultaneous negation,
\[
   \frac q2\,\frac{bh\,d_{\rm val}d_{\rm cl}}{At}
     \le M_0 \le
   2q\,\frac{bh\,d_{\rm val}d_{\rm cl}}{At},
\]
so the attained minima prove both implications in (5).

### Evidence and limits

I checked the selections of the relevant argument sections and review findings for v279, v972, v976 and v979 at the uses below.
The first 44,416 bytes of v972, 24,405 of v976 and 19,383 of v979 match the respective working digests in R2196, R2201 and both R2204 and R2205.
Only whitespace separates each such prefix from its assessment history.
I used the earlier findings for those inputs at the specified interfaces, without a new full audit of their antecedents.

I found adequate source evidence for the adopted statements and conventions.
I accept the height normalization, bounded-degree coefficient estimate and irreducible Kronecker case recorded in Smy08, the individual height product in AV12 and the monic integral bound in Sch75 at those scopes.
BGH21 supplies the valuation convention alone.
The relative restriction, extension of divisors and order calculations above need neither a valuation estimate from BGH21 nor finiteness of the entire class group.
I found no missing source affecting these steps.
I used the local source inspections without reopening the publications or independently auditing their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v980 statement](../../claims/Yin_C_G0345_v980.md#statement) | All hypotheses, definitions, sufficiently late quantifier, (1)–(5), the totally real bound and the existence limitation. |
| [Finding](#finding) | [v980 maximal extraction](../../claims/Yin_C_G0345_v980.md#saturation) | Kernel, relative norm multiplicities, finiteness at a fixed term, transport, primitivity, (6) and the two divisibilities. |
| [Finding](#finding) | [v980 rational line](../../claims/Yin_C_G0345_v980.md#minimum) | Bézout descent, (7), reduced numerator, field containment, equality of total measures, all powers, columns and units. |
| [Finding](#finding) | [v980 size bound](../../claims/Yin_C_G0345_v980.md#scale) | Independent triple, absolute tuple degree, exponent 144, (2) and (8) with absolute constants. |
| [Finding](#finding) | [v980 finite primes and signs](../../claims/Yin_C_G0345_v980.md#local) | Restriction of valuations, extension of the ideal, both directions in (9), CM factor two, totally real polynomial and embedding sum. |
| [Finding](#finding) | [v980 three spectra](../../claims/Yin_C_G0345_v980.md#extension) | Splitting field, multiplicities, block field, inclusive cutoff, both inclusions for all three sets, attainment, (5) and exclusion of exchange. |
| [Finding](#finding) | [v279 finiteness](../../claims/Yin_C_G0345_v279.md#progressions) | Finiteness at bounded height in a fixed field, with no uniform bound over the sequence. |
| [Finding](#finding) | [v972 single square](../../claims/Yin_C_G0345_v972.md#statement) | One exceptional grid, power stability, two labels, actual root counts and the asymptotic hypotheses. |
| [Finding](#finding) | [v972 height and labels](../../claims/Yin_C_G0345_v972.md#rank) | Separation by class, opposite signs and height on the rational span. |
| [Finding](#finding) | [v972 signed action](../../claims/Yin_C_G0345_v972.md#orientation) | Common sign, exchange, signed quotient size and actual equivariant choices of the two representatives. |
| [Finding](#finding) | [v972 list relations](../../claims/Yin_C_G0345_v972.md#matching) | Matching products, (7), rank, independence of three coordinates and recovery from the two cell classes. |
| [Finding](#finding) | [v972 one grid](../../claims/Yin_C_G0345_v972.md#divisor) | The integral class generator in (8) and the two Bézout combinations. |
| [Finding](#finding) | [v972 row product](../../claims/Yin_C_G0345_v972.md#product) | Actual stabilizer, degree, height and power stability in (9) for one grid. |
| [Finding](#finding) | [v972 cell identities](../../claims/Yin_C_G0345_v972.md#archimedean) | The two constants in (17) and their cancellation in ratios within each type. |
| [Finding](#finding) | [v976 unit square](../../claims/Yin_C_G0345_v976.md#statement) | Inherited setting, signed field, scale (1)–(2), row factorization (3) and exponent convention (4). |
| [Finding](#finding) | [v976 fields and descent](../../claims/Yin_C_G0345_v976.md#fields) | Cell and row stabilizers, (8)–(9), perfect subgroups, common-class families and real or CM field. |
| [Finding](#finding) | [v976 equivariant row factors](../../claims/Yin_C_G0345_v976.md#ratios) | Exact ratios (10), simultaneous nonvanishing and one common scalar over the signed field. |
| [Finding](#finding) | [v976 signed constants](../../claims/Yin_C_G0345_v976.md#signs) | The exchange identity (12) used in the obstruction for both signs. |
| [Finding](#finding) | [v976 embedding average](../../claims/Yin_C_G0345_v976.md#polynomial) | Embedding extension count and all unit roots in (14), applied to the new polynomial. |
| [Finding](#finding) | [v976 exchange obstruction](../../claims/Yin_C_G0345_v976.md#exchange) | Positivity in (15), CM field and contradiction with the asymptotic hypothesis. |
| [Finding](#finding) | [v976 integral generator](../../claims/Yin_C_G0345_v976.md#minimum) | Representative in the row field at the integral order in (4), for the intersection with the integers. |
| [Finding](#finding) | [v976 CM units](../../claims/Yin_C_G0345_v976.md#ideals) | Unit quotient under conjugation and irreducible Kronecker argument at the new exponent. |
| [Finding](#finding) | [v979 growing spectrum](../../claims/Yin_C_G0345_v979.md#statement) | One power-stable input, class product, (1)–(3), solvability over the block field and individual dependence through the endpoint. |
| [Finding](#finding) | [v979 range](../../claims/Yin_C_G0345_v979.md#reduction) | Uniform dependence of the constant on the fixed exponent and the absolute degree in (2). |
| [Finding](#finding) | [v979 step size](../../claims/Yin_C_G0345_v979.md#spectrum) | Field of extraction, progression step, degree preservation and overlap of measures. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height, leading coefficient, complex weights, coefficient finiteness and the irreducible zero-height case. |
| [Finding](#finding) | [Smy08 inspection](../literature/Smy08/Yin_U001.md#smy08-u001) | arXiv v2, pp. 322–327, normalization scope only. |
| [Finding](#finding) | [AV12 U002](../literature/AV12/Yin_U002.md#product) | Published Corollary 1.6, p. 359, three independent numbers and their absolute joint degree. |
| [Finding](#finding) | [AV12 inspection](../literature/AV12/Yin_U002.md#argument) | Height conventions on pp. 355–356 and scope of the recorded statement check. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Integer principal exponents at finite primes, including denominators and rational-prime normalization. |
| [Finding](#finding) | [BGH21 inspection](../literature/BGH21/Yin_U001.md#bgh21-u001) | arXiv:2108.09857v5, pp. 2–4, convention only. |
| [Finding](#finding) | [Sch75 reversal](../literature/Sch75/Yin_U001.md#sch75-self-inversive) | Field condition and inverse conjugate roots with multiplicities. |
| [Finding](#finding) | [Sch75 Corollary 1′](../literature/Sch75/Yin_U001.md#sch75-corollary-one-prime) | 1975 Addendum, p. 329, all embeddings, coefficient content and nonzero constant term. |
| [Finding](#finding) | [Sch75 monic bound](../literature/Sch75/Yin_U001.md#sch75-monic-integral-gap) | Unit leading and content ideals, no irreducibility condition and the precise exponent. |
| [Finding](#finding) | [Sch75 logarithmic sum](../literature/Sch75/Yin_U001.md#sch75-logarithmic-normalization) | Conversion to the average and multiplication by the signed field degree. |
| [Finding](#finding) | [Sch75 inspection](../literature/Sch75/Yin_U001.md#sch75-inspection-scope) | Extent of the recorded reading of the Addendum and proof limits. |
| [Finding](#finding) | [R562 v279](Yin_R_G0562_v279.md#finding) | Bounded-height finiteness for the fixed-field argument in v279. |
| [Finding](#finding) | [R2196](Yin_R_G2196_v1.md#finding) | Signed action, matching relations and the single-grid row product of v972. |
| [Finding](#finding) | [R2201](Yin_R_G2201_v1.md#finding) | Fields, actual ratios, sign, exchange, averaging, integral representatives and CM units of v976. |
| [Finding](#finding) | [R2204](Yin_R_G2204_v1.md#finding) | Class sizes, uniform cutoff and the individual matching and progression conclusions of v979. |
| [Finding](#finding) | [R2205](Yin_R_G2205_v1.md#finding) | Independent coverage of the v979 endpoint, passage from labels to conjugates and the spectrum with overlaps. |
