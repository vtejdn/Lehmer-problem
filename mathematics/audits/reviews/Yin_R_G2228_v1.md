---
author: Yin
---

# Independent review of sparse multiples at coefficient rank two and the integer determinant gap

## Finding

At 2026-12-26T20:26 UTC I found **no mathematical gap** in [C904 v289](../../claims/Yin_C_G0904_v289.md#statement).
This finding covers the whole 23,149-byte working candidate, lines 1–398, SHA-256 `2BBD6FA53CA381F7A272ABA9BC6AA886CF932F06809D5FECD4E091A7F44C6DC3`, including the final assertion and converse in [the integer gap section](../../claims/Yin_C_G0904_v289.md#integer-gap).
The support bound is uniform over the stated fields and dimensions.
The translation bound allows common factors, while the classification requires coprimality.
The four-rotation conclusion is conditional on a shrinking sequence of strict records.
This is an intermediate proof review and makes no Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context with no role in proof development or repair.
I received the fixed input, scope, questions to test, human requirements and startup facts from the main agent.
I formed my initial findings from the candidate and the relevant mathematical passages of its local inputs with assessment histories withheld.
I then compared the applicable fixed decisions, source evidence and earlier findings at the exact uses listed below.
I used no development dialogue, author defense or prior verdict to form the initial findings.

### Measure conventions and the first coefficient

I checked the notation and formulas (1)–(12), including the coefficient extractions, orders, positive and negative logarithms, event indicators, conjugation and real part.
The local \(m_0\) always uses the polynomial **after** the indicated scaling.
At each embedding, scaling adds the logarithm of the scalar modulus to the local integral.
For \(\mathfrak m\) and \(T\), both members of a complex pair count, and a prime of ramification index \(e\) and residue degree \(f\) over \(p\) contributes \(ef(-\operatorname{ord}_{\mathfrak p}(x)/e)\log p\) on a nonzero scalar \(x\).
This is precisely the negative order times \(\log\mathrm N\mathfrak p\).
The product formula cancels the scalar after a single division of the sum by \(D\).
Monomial shifts preserve every local quantity.
Reduction of each factor after division by a maximal coefficient proves multiplicativity of the finite maxima in the residue Laurent domain.
At infinity successive applications of Jensen after reversing slices bound the integral below by the log modulus of one fixed extreme coefficient.
The product formula applied to that coefficient gives nonnegativity, and integrability of the logarithms gives additivity of \(\mathfrak m\) on products.
Removing a factor in one group preserves rank by injectivity on the corresponding column or row space.

For the use of v276 (5), the mean overlap of a sublevel set of mass \(\delta\) with its translates is \(\delta^2\).
Bad translates contribute at most \(\delta^2/4\), so a difference eliminating one term retains the designated coefficient and costs at most \(8t/\delta\) on a set of mass at least \(\delta^2/2\).
Induction gives an integrable exponential lower tail for each fixed term cap, after scaling one coefficient to modulus one if necessary.
This handles null zero sets, repeated circle roots, shared zeros and logarithms of quotients by subtraction.
For (4) adding the same nonzero \(\epsilon z^L\) preserves the first difference and fixes equal degrees.
The constant coefficients stay one and the positive parts stay bounded for small \(\epsilon\).
The tail estimate and convergence off the limiting zeros give \(L^1\) convergence of each logarithm and hence convergence of the absolute difference integral.
No coefficient-count constant from this limit enters (4).

I checked the first inequality of C917 v5 directly.
In its reflected factorization the factors \(B_f,B_g\) have boundary moduli \(e^{m(f)},e^{m(g)}\) and value one at zero.
For \(c\ne0\) the coefficient at degree \(j\) in \(zB_fB_g(\log(g/f))'\) is \(jc\).
The contribution from differentiating the rational factors, divided by \(j\), has weights \(1-2i/j\) and is bounded by \(\|B_f\|_2\|B_g\|_2=e^{m(f)+m(g)}\).
The other contribution uses the analytic Fejér mean with weights \(1-i/j\) for \(0\le i<j\), bounded by the same product.
The positive Fourier coefficients of the real log difference are half the corresponding analytic coefficients, also at circle roots by the square summability of \(1/n\).
This gives the factor two in (4), equivalently \(1+4H-2M\) in the notation of v5.
Identical slices contribute zero to the positive logarithm of their coefficient difference.

### One algebraic minor for all embeddings

The common denominator at each embedding uses the real boundary log maximum of the changed pair.
An invertible change cannot kill both members.
A zero member has zero normalized column, and common boundary zeros are allowed by the preceding integrability check.
For an interior root \(a\), the difference of the squared moduli of the reflected and original linear factors is \((1-|a|^2)(1-|z|^2)\).
Circle factors have the Poisson extension of their logarithms by the radial \(L^2\) limit.
Thus the exponential of the analytic Poisson integral has value \(e^{L_\sigma}\) at zero and bounds each polynomial in modulus in the disk.
Integration on radii gives squared coefficient mass at most one per column, with no reality condition on its coefficients.

Averaging these two masses gives total at most two.
In the translate construction a failed box captures more than \(\epsilon\) disjointly from the earlier sets.
With \(\epsilon=e^{-16(H+2)}\) there are at most \(d_0=\lceil2/\epsilon\rceil\) enlargements.
Set \(J=2d_0+2\).
The doubled box is covered by at most \(2^{d_0}\) translates, so \((3/2)^J>2^{d_0}\) gives a successive ratio at most \(3/2\).
The terminal radius bound gives \(|S|\le(4J(2J+1)^{d_0}+1)^{d_0}=N(H)/2\).
A common translation makes the shifts nonnegative.
In particular \(\log N(H)=O(d_0^2\log(2d_0))\), of size at most \(\exp(O(1+H))\).

Suppose all \(p=2|S|\) original columns are independent.
The right action on each pair of translates has determinant one, preserves every prefix rank and leaves the full retained determinant unchanged.
At retained index \(i\), convolution by the reciprocal denominator adds only earlier rows to \(e^{-L_\sigma}\) times the changed row.
Those earlier rows lie in the span of the earlier retained ones, including when some intervening minors vanish.
For the original nonzero minor \(\Delta\in K\) the resulting mean log modulus is
\[
 -\frac{p}{D}\sum_\sigma L_\sigma
 -\frac1D\sum_{\mathfrak p}\log|\Delta|_{\mathfrak p}
 \ \ge\ -pH,
\]
since \(|\Delta|_{\mathfrak p}\le C_{\mathfrak p}(P,Q)^p\), even for a maximum below one.
At least \(p/4\) retained rows have mean squared norm at most \(\epsilon\), and all have mean at most two.
The row determinant bound and concavity give an upper bound per row of \(-2(H+2)+(\log2)/2<-H\).
This contradiction only uses the full square determinant.
It gives a kernel vector over \(K\) without asserting any height estimate on its coefficients.
Writing the relation as \(P Q_1-Q P_1=0\) fixes the sign.
Distinct shifts and the domain property force both members nonzero, even for proportional original inputs.
Every component joined by overlaps of individual contributions separately cancels and meets both sides.
A simple path from a base term gives at most \(N(H)-1\) differences, padded by zeros after shifting that term to exponent zero.

### The two normalized corners

After separate lowest-exponent shifts, each coordinate slice is nonzero.
At a nonzero corner, scaling to one and subtracting \(PQ\) leaves a rank-one block with zero initial row and column.
The first occupied row and column intersect at a nonzero entry \(\lambda=[z^b w^c]\,(F-PQ)\), so dividing those sections by this entry gives \(C,D_1\) with the required initial coefficients.
Jensen at the two slices gives \(0\le m(P),m(Q)\le m_0\).
Removing initial powers gives \(m(C),m(D_1)\ge0\).
For \(t=\lambda S\), \(g=P+tC\) has constant one and
\[
 \int|\log|g/P||=2\int\log^+|1+tR|-m(g)+m(P).
\]
Its mean measure in \(w\) is \(m_0-m(Q)\).
These signs give the stated \(I_2\) inequality by (4) and concavity, including \(|t|<1\) since the logarithm of the right side of (4) is nonnegative.
Interchanging the variables gives the other inequality.
Using \(H_i\le I_i+l_-\) in their sum leaves only a logarithm of \(1+I_1+I_2+m_0+l_-\) to absorb.
Also \(I_1\ge\log|\lambda|+m(C)-m(P)\), giving (6).

At a zero corner the constant terms of the rows \(B,V\) are zero and one.
The coefficient of \(V\) in each row is therefore the corresponding coefficient of \(C\).
Extracting the coefficient of \(w^c\) after subtracting \(CV\) gives \(\lambda U\), with \(U(0)=1\).
Here \(m(B)\) can be negative, as for \(F=z+\lambda w\) with \(0<|\lambda|<1\).
The correct inequalities are \(\log|\lambda|\le m(B)\le m_0\) and \(0\le m(C)\le m_0\).
Dividing \(U+tC\) by \(C\) and \(V+tB\) by \(B\) gives (8) with both minus signs.
Factoring \(CB\) gives the mean in (9) between \(-m_0\) and \(m_0+l_-\), so the absolute first moment is at most \(2Q_++m_0\).

In the \(z\)-comparison the difference coefficient is \(S'-S\) and the two mean measures sum to \(2(m_0-m(B))\).
In the \(w\)-comparison the coefficient is \(\lambda(R'-R)\) and the sum is \(2(m_0-m(C))\).
In each difference of logarithms the common denominator cancels and two copies of (9) cost at most \(4Q_++2m_0\).
Thus the logarithmic error is \(\log(1+8Q_++4m_0)\), and only the estimate for \(D_R\) needs the additional \(l_-\) on removing \(\lambda\).
The positive parts defining the dispersions are integrable by the sum bound applied to the two copies.

For fixed centers chosen by averaging, Markov gives both exceptional probabilities at most \(1/4\).
On \(E\) integrate in \(w\) to obtain the lower bound \(-m(B)\Pr(E)\), and on \(G\) integrate in \(z\) to obtain \(-m(C)\Pr(G)\).
Each is at least \(-m_0\).
The intersection is subtracted, so only its positive part needs an upper bound.
Independence gives \(\Pr(E^c\cap G^c)\) at least \(9/16\) and intersection mass at most \(1/16\).
For \(d_1>4L\) this leaves coefficient at least \(1/2\) on \(\log d_1\) in the lower bound for the mean.
For smaller \(d_1\) the choice of \(L\) suffices directly, including \(d_1=0\).
The global positive-part bound now gives \(Q_+\ll1+m_0+l_-+D_*\), while (10) and the \(D_S\) bound give \(D_*\le4m_0+3l_-+2\log(1+8Q_++4m_0)\).
Logarithmic absorption proves (11).
Taking \(t=s_1\) controls \(R+t=(R-r_1)+(r_1+s_1)\) and \(S-t\).
The two shears preserve (7) since the terms \(tCB\) cancel.

### Finite costs and the two lifts

In either normalization \(M_{\mathfrak p}\ge1\).
Write \(L_\pm^{\mathrm{fin}}=D^{-1}\sum_{\mathfrak p}\log^\pm|\lambda|_{\mathfrak p}\).
The exact identity is
\[
 \mathbb E_\sigma l_-+L_-^{\mathrm{fin}}
   =\mathbb E_\sigma l_++L_+^{\mathrm{fin}}.
\]
In (5) the difference entries have local modulus at most \(M_{\mathfrak p}^2\), including \(\lambda\).
On the embeddings with \(l_+>0\), (6) already bounds \(l_+\) absolutely in terms of \(1+m_0\) because \(l_-=0\).
This order avoids circularity.
In (7) the coefficient \(\lambda\) itself costs at most \(M_{\mathfrak p}\), and \(l_+\le m_0\), so the whole right side is at most \(\mathfrak m(F)\).
The numerator defining \(U\) costs at most \(M_{\mathfrak p}^2\).
Consequently the finite log maxima of both original pairs in either case are bounded by \(2\log M_{\mathfrak p}+\log^-|\lambda|_{\mathfrak p}\).
At infinity one adds \(m(P),m(Q)\) to the two positive-part means in (5), or \(m(C),m(B)\) to the translated ones in (7).
This proves the required bounds by \(O(1+\mathfrak m(F))\) without applying the complex changes at finite primes.

In two variables the basis pairs span their respective projected coefficient spaces.
A reduced denominator of a proportionality multiplier divides both members in the Laurent unique factorization domain and is a unit by the excluded-factor hypothesis.
There are two products in (5) or (7).
In several variables the bound \(N_1\) is fixed using the height allowance of one before either projection.
For each nonzero character at least one of the two integer frequency polynomials is eventually nonzero.
Independence of the two circle parameters thus gives product Haar convergence on continuous tests.
Truncating from below gives a continuous **upper** bound for the logarithm even on its zero set.
For this fixed input and the finitely many embeddings the cutoff and then the specialization can make the total normalized excess less than one.
Each second injectivity set contains the corresponding projected support itself, so coefficients, finite maxima and rank are preserved.
Neither the cutoff nor the size of the specializing integer enters the count.

The specialized bases differ from the projected original bases by invertible constant matrices over \(K\) and a common shift on each side.
The scalar normalization can be absorbed in those matrices.
The common shift cancels both in exponent differences and in the proportionality identity.
Injectivity on \(N_1(\mathcal E-\mathcal E)\) permits each short exponent to be lifted unambiguously.
Injectivity on \(\mathcal E+N_1(\mathcal E-\mathcal E)\) forces the lifted cross product to vanish coefficient by coefficient.
Only the original pairs need to be coprime, a property preserved by the inverse constant transformations.
For example \(X_1-1,X_2-1\) acquire a common factor under \(X_1=z,X_2=z^n\), which would defeat an argument using specialized coprimality.
The four possible products upstairs give at most \(4N_1^2\) terms, absorbed in (1) with an absolute constant.
The support conclusion makes no assertion about multiplier heights.

### Integer translation and shrinking records

For \(v=[z^b]V\), the slices of \(-W/v\) are \(V(z)/v\) and \(-V(w)/v\).
Taking the two constant-one polynomials in (7) equal to \(U\) gives \(\lambda=-1\), \(R=vU/V\) and \(S=-vU/V\) in the separate variables.
The analytic estimates only used constants and initial coefficients, so a nonzero coefficient of \(U\) at \(b\) is allowed.
Jensen gives \(0\le m(V)-\log|v|\le m(W)-\log|v|\).
As \(|v|\ge1\), both \(m_0\) and \(m(V)\) are at most \(m(W)\).
Conjugating the circle parameter preserves probability and conjugates the ratio.
The modulus at the midpoint of \(t,\bar t\) is at most the larger of the two moduli, so the positive log integral at that midpoint is at most the sum of the two bounds.
Dividing by the signed \(v\) gives the shift \((\Re t)/v\).
Rounding adds at most \(\log(3/2)\) to the positive log bound.
Adding \(m(V)\) gives (2) since the constant one makes every finite maximum one.
For instance \(U=1-z,\ V=z(1-z)\) have a shared boundary zero and \(W=(1-z)(1-w)(w-z)\).
This is covered by (2), and the common factor would prevent the unimodular classification without its coprimality hypothesis.

In C345 v953 (9) the infimum uses the circle height over all nonsingular integral changes.
For the translations in (2) this height equals \(T\).
I also checked the bounded-height branch there for the two source values.
On the record tail, strict minimality rules out degree loss under fourth powers by the relative norm argument, and reciprocity gives even degree.
For \(\zeta=e^{\pi i/4}\), the sum \(\zeta^{i-j}+\zeta^{j-i}\) for opposite ordered indices is integral at even differences and \(\pm\sqrt2\) at odd ones.
The diagonal contributes integer coefficients of even degree.
Thus the half sum and the difference divided by \(2\sqrt2\) give the integral even and odd polynomials with \(U(0)=1\).
A common root of the rotated products would produce a quotient \(-1\) or \(\pm i\) of distinct conjugates.
Thus the pair is coprime and \(V\ne0\).
If the infima stayed bounded along a subsequence, we could choose combinations with height at most the corresponding infimum plus one.
Their first column is bounded by the constant-term estimate, so the finite choice of row operations in v953 and rounding give a uniformly bounded translated pair.
Let \(L\) bound the two lengths after the common cyclotomic completion of v953 (4).
Translation by \(-kV\) of the first generator shifts both source values \(\pm\sqrt2\) by \(-k\) and preserves both fibers.
The completed product is integral with at most \((2L)^2\) terms and positive measure \(4m(P)\to0\), contrary to the univariate support gap.
Hence (2) forces \(m(W)\to\infty\), without assuming attainment of the infimum or existence of the sequence.

### The absolute gap and the classification

A coprime pair with nonconstant ratio cannot have both constant coefficients zero.
An integral unimodular change takes the constant column to \((g,0)^t\), with \(g>0\), and preserves coprimality and \(W\) up to sign.
The new second member is nonzero by independence.
Jensen in \(z\) gives \(m(W)\ge\log g+m(V)\ge\log g\).
Below \(\log2\) we have \(g=1\), so (2) gives an absolute joint bound \(H_0\) after one more unimodular change.

I checked the scope of C345 v953 (4) independently of its pencil application.
The reduced series \(V/U\) is integral and has normalized denominator \(U\) since \(U(0)=1\).
The truncations of \(O(0)U/O\) have constant one and multiplication by \(V/U\) gives those of \(O(0)V/O\) through each order.
Their combined squared norm is at most \(2e^{2H_0}\), giving the half-log minimum bound \(H_0+(\log2)/2\) even at order zero.
C934 v12 (2) applies with no coefficient variables and supplies a **single** multiplier for both members.
In this scalar case the short integral pair from v7 uses separation at the first surviving integer coefficient and the entropy deficit on the common shifts.
In v12 the residuals after removing their Laurent gcd have no common geometric divisor.
A primitive common image factor of positive measure would supply a nontorsion root and hence a bounded character on one of finitely many components of codimension at least two.
Factoring through its primitive relation drops the rank while preserving both original images.
Finite branching from bounded integral length and bounded depth give a uniform terminal length.
Dividing the common multiplier by its content leaves only measure-zero factors.
A signed monomial shift converts the resulting scalar cyclotomic product into an ordinary integral polynomial without changing either length or measure.

Thus \(C(z)C(w)W\) is nonzero, integral and has at most \(K_0=2L^2\) terms for an absolute integer \(L\) bounding both lengths.
Its measure equals \(m(W)\).
C345 v163 (1) applies to this **whole bivariate polynomial**, with arbitrary content and multiplicities.
In particular one may take
\[
 \delta=\min\{\log 2,\ c/(K_0^4\log(2K_0))\}.
\]
The one-variable selection of DS17 for a different application does not restrict v163.
I checked the full-support argument there.
Adjoining \(\mathbb Q(\sqrt5)\) changes the relative degree \(d\) to \(d'\) with \(d/2\le d'\le d\), so the height estimate keeps an absolute constant.
For a fixed curve other than a torsion translate, sufficiently large primitive prime grids avoid the finite set of torsion projections and exceptional end coefficients.
All conjugates over the cyclotomic base occur in the fiber, and the negative finite logs of its leading coefficient pay for the finite heights by the Gauss norm.
Clipping bounds the grid limsup from above.
The grid primes can grow after the compression prime \(p\) is fixed.
For the latter, \(1\le R<2p/B<p\) and the cyclic estimate costs \(O(Rk\log(2p)/p)\).
The derivative bound at reflected distance \(u<1/(4R)\) costs \(O(R)\) times coefficient length since the true root is within \(2u\).
The measurable-set bound and regularization at scale \((C_0R\sqrt{k})^{-1}p^{-(k-1)}\) cost \(O(k/p)\) per root for \(k\ge3\), with equality of the measures for binomials.
For \(B=\lceil(D_0 k)^8\rceil\) the error relative to the preliminary lower bound is \(O(D_0^{-8}k^{-2}\log^5(D_0k))\), uniformly absorbable.
In the torsion case \(0<j\le R<p\) prevents a horizontal character from becoming constant, and the top row retains the measure with strictly fewer terms.
Finally the univariate specializations preserve each fixed support eventually, and the negative logarithmic tail integral is \(O((k-1)e^{-T/(k-1)})\) below \(-T\).
These facts justify the positive-limit step in two variables.

The initial equality in v953 (8) follows directly by factoring out \(V(w)\) and integrating in \(z\), which gives
\[
 m(W)=m(V)+\int \Phi(y)\,d\nu(y),\qquad
 \Phi(y)=m(U-yV)\ge0,\quad \nu=(U/V)_*\omega .
\]
Here poles are ignored on a null set and the logarithms are integrable.
The completed \(CU-yCV\) has at most \(2L\) terms and constant of modulus one.
The sublevel bound gives continuity of \(\Phi\) by truncation on compact parameter sets.
Equation (5) of v953 gives growth at infinity since the supremum is at least \(|y|-L\).
Thus at zero measure \(m(V)=0\) and \(\Phi\) vanishes throughout the bounded support of \(\nu\).
A genuine circle pole would give open arcs of positive mass with arbitrarily large image modulus.
Coprimality excludes removable poles, and the integer leading and first nonzero coefficients force all nonzero roots of \(V\) onto the circle.
Hence \(V=\epsilon z^b\).
No estimate involving auxiliary source roots or a positive lower bound on the relative pole order is used.

For \(\deg U\le b\), the coefficient \(u_b-\epsilon y\) is zero or leading of modulus at most one for every image value.
Substitution and Parseval leave \(U=1+u_bz^b\).
For \(n=\deg U>b\) the leading coefficient is a nonzero integer, so zero measure forces \(s=\pm1\) and all fiber roots into the closed disk.
The constant one places them all on the circle.
Subtracting the conjugate reversal identities at two different image values forces \(n-b=b\).
The middle coefficient is real for \(s=1\) and purely imaginary for \(s=-1\).
Thus \(\gamma=1,i\), respectively, makes the centered trigonometric polynomial real with extreme coefficients \(\gamma,\bar\gamma\).
Every \(t\) in its image interval gives \(\int\log|L(z)-t|=0\) by the corresponding fiber, using the notation \(L(z)\) of v953.
For interval midpoint \(c_0\) and length \(l>0\), average over \(t=c_0+(l/4)(w+w^{-1})\).
The average in \(w\) for each fixed \(z\) is \(\log(l/4)\) by the quadratic with root product one and sum \(4(L(z)-c_0)/l\in[-2,2]\), including double roots at the endpoints.
The bounded positive part and finite iterated integral justify interchange, so \(l=4\).
The \(2b\) alternating residuals have one weak sign after weighting and sum to zero.
After multiplication by \(z^{b-1}\) their polynomial has degree at most \(2b-2\), so vanishes identically, including for \(b=1\).
The missing constant frequency forces the interval midpoint to be zero.
This proves (12), and direct expansion gives \(\epsilon(w^b-z^b)(1-sz^bw^b)\) of measure zero also for \(s=0\).

### Evidence and limits

I found the source identifications and applicability checks sufficient for these uses.
I used the local source inspections and the specific earlier checks below at statement and application depth, without a new audit of original external proofs or formal verification.
For Jensen I used Hay59, Part I, §1.2, (1.2), with real log modulus after removing powers at zero, including boundary zeros.
The misprint in the electronic theorem display does not affect the centered corollary.
For the gap I distinguished the full mathematical statements from the earlier restricted uses of DS17 and of the intermediate steps of C345 v953.
The only part of v953 (8) needed for classification is its integral identity and lower bound.

Comparing UTF-8 bodies before assessment history with LF and one final newline recovers the reviewed digests for C904 v284 and v285, C345 v953 and C934 v12.
For C904 v276 the earlier digest is recovered on excluding the two later citation lines 337–338, outside the sublevel argument.
I checked the present C147 denominator and translate arguments directly, and their body digests agree with those reported in R2221.
For C917 v5 and C345 v163 I compared the actual mathematical passages with their recorded checks.
No previous finding covers the new changes at infinity, local estimates or assembly merely by covering an input.
A sparse multiple with uncontrolled multiplier height does not by itself transfer a measure gap to the original input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v289 introduction](../../claims/Yin_C_G0904_v289.md#sparse-multiples-of-polynomials-of-coefficient-rank-two-and-bounded-absolute-mahler-height) | Fixed candidate identified above, rank versus projection and the alternating example. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0904_v289.md#statement) | Both estimates, field, quantifiers, removal of factors, normalization and conditional divergence. |
| [Finding](#finding) | [Independent changes](../../claims/Yin_C_G0904_v289.md#minor) | Full determinant, rank prefixes, zero columns, common translates, finite bound and exponent control under (3). |
| [Finding](#finding) | [First difference](../../claims/Yin_C_G0904_v289.md#difference) | Equation (4), equalization, circle zeros, logarithmic integrability and absorption. |
| [Finding](#finding) | [Nonzero corner](../../claims/Yin_C_G0904_v289.md#corner) | Elimination, two slices, (5)–(6), signs and both adelic height bounds. |
| [Finding](#finding) | [Zero corner](../../claims/Yin_C_G0904_v289.md#zero) | Normalized generators, conditional means, coefficient signs and (7)–(10). |
| [Finding](#finding) | [Centers](../../claims/Yin_C_G0904_v289.md#centers) | Exceptional sets, intersection subtraction, (11), opposite translations and finite inverse costs. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0904_v289.md#many) | Heights, ranks, two separate projections, shifts, both injectivity sets, coprimality and term counts. |
| [Finding](#finding) | [Integer change](../../claims/Yin_C_G0904_v289.md#determinant) | Signed normalization, midpoint, rounding, singular pairs, joint height and the four-rotation consequence. |
| [Finding](#finding) | [Integer gap](../../claims/Yin_C_G0904_v289.md#integer-gap) | Unimodular reduction, uniform threshold, all hypotheses of the equality argument, (12), converse and limits. |
| [Finding](#finding) | [C904 v285](../../claims/Yin_C_G0904_v285.md#statement) | Absolute height (1), products, scalars, Laurent shifts and nonnegativity only. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | Joint maximum (1) without cancellation, proportionality, term and difference bounds (2)–(3). |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | Outer denominator, initial rows and finite determinant inequality. |
| [Finding](#finding) | [C904 v284 translates](../../claims/Yin_C_G0904_v284.md#translates) | Averaged mass, explicit set size, exceptional rows and kernel over the given field. |
| [Finding](#finding) | [C904 v284 lifting](../../claims/Yin_C_G0904_v284.md#lifting) | Connected contributions, zero padding, continuous caps and both injectivity domains. |
| [Finding](#finding) | [C917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | First bound in (1), equation (2), reflection, Fejér weights and boundary Fourier identity. |
| [Finding](#finding) | [C904 v276](../../claims/Yin_C_G0904_v276.md#sublevel) | Equation (5) for complex coefficients and integrated lower tails at fixed term count. |
| [Finding](#finding) | [C345 v953](../../claims/Yin_C_G0345_v953.md#statement) | Circle height and conditions of Theorem 1 and its second test. |
| [Finding](#finding) | [C345 v953 multiplier](../../claims/Yin_C_G0345_v953.md#short) | Equation (4) for a coprime normalized integer pair and the separate univariate support gap. |
| [Finding](#finding) | [C345 v953 translation](../../claims/Yin_C_G0345_v953.md#translate) | Constant column, bounded row operation and translation in the second test. |
| [Finding](#finding) | [C345 v953 image](../../claims/Yin_C_G0345_v953.md#measure) | Equations (5)–(6), bounded source degree, growth, poles and continuity. |
| [Finding](#finding) | [C345 v953 determinant](../../claims/Yin_C_G0345_v953.md#energy) | Definition of the alternating polynomial, first identity and lower bound in (8) only. |
| [Finding](#finding) | [C345 v953 classification](../../claims/Yin_C_G0345_v953.md#equality) | Zero-measure implications, pole exclusion, reversal, signs, interval length and alternation. |
| [Finding](#finding) | [C345 v953 rotations](../../claims/Yin_C_G0345_v953.md#rotations) | Record pair, integrality, coprimality, two source values and the infimum in (9). |
| [Finding](#finding) | [C345 v163](../../claims/Yin_C_G0345_v163.md#statement) | Equation (1) for the full integral Laurent polynomial in arbitrary finite dimension. |
| [Finding](#finding) | [C345 v163 fibers](../../claims/Yin_C_G0345_v163.md#fiber) | Relative height and the entire conjugate orbit, including nonmonic fibers. |
| [Finding](#finding) | [C345 v163 compression](../../claims/Yin_C_G0345_v163.md#compression) | Residues, prime choice and reverse error. |
| [Finding](#finding) | [C345 v163 induction](../../claims/Yin_C_G0345_v163.md#induction) | Absolute constants, torsion character survival and exact descent. |
| [Finding](#finding) | [C345 v163 several variables](../../claims/Yin_C_G0345_v163.md#variables) | Distinct frequencies and logarithmic tails for a fixed positive limit. |
| [Finding](#finding) | [C147 v199 majorant](../../claims/Yin_C_G0147_v199.md#separation) | Interior reflection, circle roots and radial coefficient estimates. |
| [Finding](#finding) | [C147 v199 moments](../../claims/Yin_C_G0147_v199.md#entropy) | Digit moments and comparison with discrete Gaussian weights in the scalar short-pair input. |
| [Finding](#finding) | [C147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | Entropy subadditivity and separation of two different input lists. |
| [Finding](#finding) | [C147 v203 shifts](../../claims/Yin_C_G0147_v203.md#shifts) | Cover, disjoint increments, terminal radius and common translation in (2). |
| [Finding](#finding) | [C147 v203 rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Entropy bounds (3) and uniform parameter choices used in the scalar input. |
| [Finding](#finding) | [C934 v12](../../claims/Yin_C_G0934_v12.md#statement) | Half-log minimum, no coefficient variables and common product (2) before specialization. |
| [Finding](#finding) | [C934 v12 pair](../../claims/Yin_C_G0934_v12.md#proof) | Integral presentation, Laurent gcd and common-factor removal. |
| [Finding](#finding) | [C934 v12 detection](../../claims/Yin_C_G0934_v12.md#projection) | Identity projection for the scalar case and nontorsion root of a primitive factor. |
| [Finding](#finding) | [C934 v12 character](../../claims/Yin_C_G0934_v12.md#relation) | Geometric codimension, untwisted character and primitive relation. |
| [Finding](#finding) | [C934 v12 termination](../../claims/Yin_C_G0934_v12.md#termination) | Finite branching, original images, scalar content and common cyclotomic completion. |
| [Finding](#finding) | [C934 v7 minima](../../claims/Yin_C_G0934_v7.md#statement) | Point torus and short-pair conclusion (2). |
| [Finding](#finding) | [C934 v7 arrays](../../claims/Yin_C_G0934_v7.md#energy) | Scalar case of the initial coefficient and combined square sum. |
| [Finding](#finding) | [C934 v7 separation](../../claims/Yin_C_G0934_v7.md#separation) | First surviving integral coefficient. |
| [Finding](#finding) | [C934 v7 digits](../../claims/Yin_C_G0934_v7.md#digits) | Translate and rounding estimates giving bounded integral length. |
| [Finding](#finding) | [C934 v7 reduction](../../claims/Yin_C_G0934_v7.md#reduction) | Reduced denominator with unit at zero. |
| [Finding](#finding) | [C345 v236](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 Theorem 4.1, pp. 20–21, bounded character with trivial twists on a fixed geometric component. |
| [Finding](#finding) | [C934 v1](../../claims/Yin_C_G0934_v1.md#identity) | Hun74 III.6, pp. 162–164, polynomial unique factorization and inversion of Laurent variables. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict record tail, reciprocity and norm descent under fourth powers. |
| [Finding](#finding) | [C345 v156 grid](../../claims/Yin_C_G0345_v156.md#grid) | Conjugate-grid mean, finite Gauss norm and upper limit. |
| [Finding](#finding) | [C345 v156 components](../../claims/Yin_C_G0345_v156.md#horizontal) | Torsion projections, nonzero end coefficients and rational character factors. |
| [Finding](#finding) | [C345 v159](../../claims/Yin_C_G0345_v159.md#series) | Folded root factorization and integrable fiber mean. |
| [Finding](#finding) | [C345 v161](../../claims/Yin_C_G0345_v161.md#statement) | Lower comparison in (1) without a base degree restriction. |
| [Finding](#finding) | [C345 v161 norm](../../claims/Yin_C_G0345_v161.md#norm) | Averaging all preimages and the binomial endpoint. |
| [Finding](#finding) | [C345 v161 layers](../../claims/Yin_C_G0345_v161.md#layers) | True-root distance, linear dependence on width and regularization cost. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | Projective normalization of finite orders and embedding weights only. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, §1.2, pp. 1–4, centered (1.2), including boundary zeros. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, total logarithmic measure, Haar probability and singularities. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, total logarithm, field weights and nonmonic finite contribution. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Version 5, §2, integral prime orders and absolute norms. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1, p. 556, measurable sublevels with imaginary frequencies in the image and support estimates. |
| [Finding](#finding) | [DS17 U001](../literature/DS17/Yin_U001.md#ds17-u001) | Preprint v2, Theorem 2, p. 2, whole support and the one-variable use for the quadratic product. |
| [Finding](#finding) | [DS17 application scope](../literature/DS17/Yin_U001.md#bivariate-factor) | Distinction between the source theorem and its earlier restricted use. |
| [Finding](#finding) | [AD07 U001](../literature/AD07/Yin_U001.md#ad07-u001) | Unconditional relative-height input to the support bound. |
| [Finding](#finding) | [AD07 Theorem 1.3](../literature/AD07/Yin_U001.md#theorem-1-3) | ESI preprint, degree factor and the reported display qualification. |
| [Finding](#finding) | [AD07 rational base](../literature/AD07/Yin_U001.md#rational-base) | Fixed quadratic base and comparison of the two relative degrees. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#bil97-u001) | Published pp. 474–475, Theorem 5.1(a) at a fixed curve. |
| [Finding](#finding) | [Bil97 torsion subvarieties](../literature/Bil97/Yin_U001.md#torus-bogomolov-complement) | Finiteness of maximal torsion translates including isolated points. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition and scope of the recorded theorem check. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, reciprocity for a small monic irreducible record. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic definition, integrality and irreducibility for the common multiplier. |
| [Finding](#finding) | [C904 v284 decision](../../claims/Yin_C_G0904_v284.md#decision-first-independent-rows) | Normalization, rows, translates and lifting. |
| [Finding](#finding) | [C904 v285 decision](../../claims/Yin_C_G0904_v285.md#decision-absolute-projected-support) | Height convention and product rules. |
| [Finding](#finding) | [C917 v5 decision](../../claims/Yin_C_G0917_v5.md#decision-linear-first-coefficient) | The first-coefficient statement contains the proof used here. |
| [Finding](#finding) | [C904 v276 decision](../../claims/Yin_C_G0904_v276.md#decision-sparse-valuation-and-height-limits) | Sublevel argument and later citation qualification. |
| [Finding](#finding) | [C345 v953 decision](../../claims/Yin_C_G0345_v953.md#decision-joint-height-and-pole-order) | Multiplier, image estimates, equality argument and record application. |
| [Finding](#finding) | [C345 v163 decision](../../claims/Yin_C_G0345_v163.md#decision-polynomial-support-lower-bound-reviewed) | Reviewed all-dimensional support bound and both findings. |
| [Finding](#finding) | [C147 v199 decision](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Denominator and scalar estimates. |
| [Finding](#finding) | [C147 v203 decision](../../claims/Yin_C_G0147_v203.md#decision-quantitative-pair) | Haar convention and shift selection. |
| [Finding](#finding) | [C934 v12 decision](../../claims/Yin_C_G0934_v12.md#decision-specialized-denominators) | Simultaneous completion before substitution. |
| [Finding](#finding) | [C934 v7 decision](../../claims/Yin_C_G0934_v7.md#decision-finite-quadratic-minima) | Integral short pair and normalized denominator. |
| [Finding](#finding) | [C345 v236 decision](../../claims/Yin_C_G0345_v236.md#decision-sparse-reciprocal-templates-reviewed) | Untwisted character input. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Record reduction only. |
| [Finding](#finding) | [C345 v156 decision](../../claims/Yin_C_G0345_v156.md#decision-monic-fiber-mahler-gap-reviewed) | Scope including nonmonic components. |
| [Finding](#finding) | [C345 v161 decision](../../claims/Yin_C_G0345_v161.md#decision-residue-progression-measure-reviewed) | Specialization bound independent of base exponents. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | Ordinary pair, common mass, row bounds, lifting and the two earlier denominator and shift bodies. |
| [Finding](#finding) | [R2222](Yin_R_G2222_v1.md#finding) | C904 v285 local degree weights and finite products. |
| [Finding](#finding) | [R2223](Yin_R_G2223_v1.md#finding) | C904 v285 nonnegativity and scalar and monomial invariance. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | Reflection, first coefficient and Fejér normalization for C917 v5. |
| [Finding](#finding) | [R2209](Yin_R_G2209_v1.md#finding) | Overlap induction and integrable tails in C904 v276. |
| [Finding](#finding) | [R2210](Yin_R_G2210_v1.md#finding) | Same sublevel estimate and distinct attribution issue outside it. |
| [Finding](#finding) | [R2112](Yin_R_G2112_v1.md#finding) | C345 v953 (4), second height test, (5)–(6), identity in (8), classification and four rotations. |
| [Finding](#finding) | [R562 v163 first finding](Yin_R_G0562_v163.md#whole-proof) | Full support theorem, relative orbit, specialization error, torsion descent and multivariate limit. |
| [Finding](#finding) | [R562 v163 second finding](Yin_R_G0562_v163.md#second-whole-proof) | Separate checks on prime choices, constants, multiplicities and limiting measure. |
| [Finding](#finding) | [R1948](Yin_R_G1948_v1.md#finding) | C934 v12 common product, scalar content, and recorded checks of BMZ07, Hun74 and Boy81 §5, p. 459. |
