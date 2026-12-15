---
author: Yin
---

# Independent review of repeated prime support on a moving dyadic grid

<a id="finding"></a>
## Conditional bounds at the prescribed power

At 2026-12-15T07:00 UTC I found the full numerical implication in [C0917 v186](../../claims/Yin_C_G0917_v186.md#statement) supported, including eventual positivity, (1)–(2), the fixed-curve assertion without a measure cap and the transfer in (18).
The human record author is Sheng Yin.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, proposer discussion, defense or earlier verdict on this candidate.
Before inspecting it I verified SHA-256 `BF506B55553B80AFD49C4B9399A1B8E841AAD9A521F355976D4E99004DBF4AA2` of the 30,182-byte working file.
This finding covers lines 1–506 before any assessment append.

I read the assignment and checked the current rules, contracts and allocation, then read the candidate, its necessary mathematical inputs and the source statements.
The candidate itself points to R1803 for the conjugates.
I formed my first findings before reading the dependency decisions and earlier project reviews, then compared their arguments and bindings and checked the cited height formulas against the published pages.
I found no `mathematics/erratum.md` in this checkout.
This review makes no Claim or Task decision.

### Hypotheses, conjugates and the total weight

I use \(H_3,H_4\) exactly as numerical assumptions, with the constants and the exceptional equation chosen before the field and the tuple.
The displayed equal-field specialization in Ope26u-U001 at \(r=2,3\) permits these choices, even fixing the polynomial before \(u\).
The normalization counts both complex embeddings, charges a prime once for unequal integer valuations and divides both sums by the field degree.
ZY26 §2 and the proof of Proposition 6.2 confirm the conventions and the equal-field example with relative degree bound one, zero relative ramification and radical coefficient two.
That example alone does not give the small positive tolerances used here.
I assume the absence of exceptions for triples and use only a fixed nonzero homogeneous polynomial for quadruples.
I make no finding on the truth of either hypothesis, the smallest exceptional locus, formal code or its correspondence with these inequalities.

Inversion permutes the roots of \(P\), whose product is one.
Degree preservation makes \(F_e\) the monic integral minimal polynomial of \(\alpha^e\) with total logarithmic measure \(e\mu\) and excludes opposite roots by squaring.
Thus \(A,B\) are coprime by their distinct measures.
Neither vanishes at a grid point in characteristic zero, and their common reciprocal phase makes \(x\) totally real.
The translate of \(t^n+1\) by one is Eisenstein at two.
The power basis has absolute discriminant \(n^n\) by the derivative, and the distinct valuation fractions of the translated powers exclude index at two.
Thus the basis is integral, \(\delta_L=\log n\) and the unique dyadic prime has norm two.
The identity \(v_2(5^{2^h}-1)=h+2\) by squaring gives the cyclic real Galois group, with involution induced by exponent \(n+1\).

The degree cutoff and unequal measures exclude both signs of one for \(x\) and the next ratio, since \(d<n/2\).
A signed equality with the involution image would give a polynomial identity by \(2d<n\).
The constant terms force the positive sign and coprimality then forces \(B\) to be even, impossible by separation under squaring.
A signed inverse would make the next ratio a sign by the norm identity.
For any allowed \(q\), equal positive heights force equal absolute exponents in a dependence modulo signs.
The automorphism would then preserve the two signs of \(x\) and of \(x^{-1}\), hence so would the involution in its subgroup.
This verifies independence in precisely the same-level case used here.

For \(z=x^r y^t\) with \((r,t)\ne(0,0)\), the polynomial \(T-z\) over \(K\) satisfies the first case of Sch73 Theorem 2 since \(z\) is real, nonzero and \(z^2\ne1\).
Writing \((z)=\mathfrak a/\mathfrak b\) in lowest terms, its content is \(\mathfrak b^{-1}\).
After multiplication by \(N\mathfrak b\) the corrected exponents in Sch75 give the factor \((N\mathfrak a\,N\mathfrak b)^{(1-1/\sqrt5)/2}\ge1\) in the lower bound for \(\exp([K:\mathbb Q]h(z))\).
This verifies the uniform \(c_0\) in (3) also for fractions.

For v185 take \(T=4\), so \(2M=8n\).
At a prime above an odd \(p\) where \(1+x^M\) has positive valuation, the reduction of \(x\) has order \(2M\) because \(M\) is dyadic.
For the least \(f>0\) with \(p^f\equiv\pm1\bmod 2n\), the automorphism of exponent \(p^f\) fixes \(x\) and reduces to the \(p^f\)-power map even on locally integral fractions.
Thus \(2M\mid p^f-1\).
If \(f>1\) then \(f\) is even and one of \(p^{f/2}\pm1\) has valuation one at two, forcing the other to be divisible by \(M\), contrary to minimality.
Hence \(p\equiv1\bmod 8n\).
The distinct linear factors in the integral basis identify the primes with the individual labels of norm \(p\).

Off \(2A(\zeta)B(\zeta)\) the radical of \((x^M,1,-1-x^M)\) therefore contributes exactly \(W/n\).
The excluded primes, including cancellations, cost at most \(3j\mu/2+(2d+1)\log(2)/n\) by the single-polynomial product bound \(\prod_\beta |1+\beta^n|\le 2^d\exp(nm(Q))\) for the roots of \(Q=A,B\).
The triple height is at least \(Mh(x)\).
The denominator of \(1+x^M\) is the \(M\)-th power of that of \(x\), and the archimedean error per embedding is between zero and \(\log 2\).
At a dyadic unit each factor \(x^4-\zeta^k\) for odd \(k\) has valuation one since \(x^4-1\) vanishes modulo the square of the dyadic prime.
Omitting the dyadic numerator only lowers the upper bound.
These checks give both inequalities used from v185, including finiteness of \(W\).
For each fixed \(\varepsilon>0\), the error after division by \(M\) is \(O_{M_0,\varepsilon}((1+\log n)/\sqrt n)\).
Division by \(h(x)\ge c_0\) preserves uniform decay, so taking the lower limit before sending \(\varepsilon\) to zero proves (4) and eventual positivity.

### Exclusion of an arbitrary fixed curve

Every nontrivial monomial in \(X,Y\) has height at least \(Mc_0\) by (3), since the transformed exponent pair is \((r,2bt)\) and the sign has height zero.
For a factor with collinear exponents, the monomial in the primitive direction would have to be one of finitely many fixed nonzero roots, contradicting this bound for large \(n\).
Laurent units cannot vanish.
For a two-dimensional factor the primitive edge direction extends to an integral basis of determinant \(\pm1\).
After translation the edge contributes at least two distinct powers to \(f_0\), which has a nonzero root \(c\).
An identically zero specialization \(f(c,V)\) would give a factor \(U-c\), incompatible with irreducibility and positive \(V\)-width.
The leading coefficient \(f_s(\xi)\) and \(\xi-c\) are eventually nonzero by the same monomial height bound.

At a root with \(|\eta|>1\), division by \(f_s(\xi)\eta^{s-1}\) gives the coefficient maximum divided by the leading modulus, with factor \(s\) only at infinity.
This ratio before the factor is at least one.
The product formula cancels the leading coefficient in the sum, so fixed polynomial evaluation gives \(h(\eta)\le m_fh(\xi)+O_f(1)\).
The inverse Laurent monomials then bound \(H_*\) as in (8).

At \(U=c\) at least one factor \(V\) drops out in the Laurent quotient, leaving dimension at most \(s-1\).
Multiplication by \((U-c)^i\) surjects from that quotient onto each successive layer through \(i=l-1\).
This yields (9) even for a multiple edge root or a monomial specialization, including \(s=1\).
The excess of available monomials over the dimension bound is \(N+s-(s-1)k_1>0\).
Thus the fixed nonzero \(R\) in (11) exists with \(\deg_V R<s\), and \(k_1>(s-1)m_f\) gives the strict saving \(\rho<1\).

The key point is nonvanishing at the actual moving point.
The Laurent prime \(f\) cannot divide a nonzero polynomial in \(U\) alone by additivity of \(V\)-width.
It remains prime on localization, and \(f_0\ne0\) excludes a lost factor of \(V\).
Consequently \(f,R\) are coprime over \(k(U)\) as polynomials in \(V\).
Clearing a Bézout identity places a fixed nonzero polynomial of \(U\) in their ordinary polynomial ideal.
Its roots have bounded height, whereas \(h(\xi)\ge Mc_0\).
This excludes actual common zeros uniformly, before applying the numerator bound to \(R(\xi,\eta)\).

The field \(k\) and all auxiliary polynomials can be fixed for each factor.
In \(E=Lk\), a rational basis selected from products of integral basis elements of \(k\) and powers of \(\zeta\) consists of algebraic integers with uniformly bounded conjugates.
Its discriminant is a nonzero integral square multiple of the field discriminant in absolute value.
The determinant bound gives \(\delta_E\le 2\log D+O_k(1)\), with \(D\le n[k:\mathbb Q]\), even with nontrivial intersection of the fields.

The places where \(x,y,c\) fail to be units or some coefficient of \(R_2\) fails to be integral have normalized weight at most \(2h(x)+2h(y)+O_f(1)\) by the two valuation signs and absolute heights.
Elsewhere all Laurent monomials in \(\xi,\eta\) are units, so \(R_2(\xi,\eta)\) is integral.
At a prime counted there by the triple radical, (11) gives at least \(l\,v_{\mathfrak p}(\xi-c)\) in the numerator of \(R(\xi,\eta)\).
The bidegree bound (12) and (8) thus give exactly \(\rho h(\xi)\) plus the stated errors in (14).
Keeping the first and last coordinates gives the lower bound \(h(\xi)-h(c)\) for the triple height.
Choose \(\varepsilon'\) after fixing the factor so that \((1+\varepsilon')\rho<1\).
With \(u=1/2\), (8) and \(H_3\) would give
\[
  (1+2b)4n h(x)=H_*\ll_f h(x)+\sqrt n(1+\log n).
\]
Division by \(n h(x)\) leaves a fixed positive left side while the right side tends uniformly to zero by (3).
The maximum of finitely many thresholds works for the entire fixed Laurent polynomial without using \(M_0\).

### The four coordinates and the two losses

For \(a_4=-a_1-a_2-a_3\) the substitution \(Z_1=a_1/a_2,\ Z_2=a_3/a_4\) recovers the given quadruple multiplied by \(-(a_1+a_2)/(a_2a_4)\) on the indicated nonempty open set.
Homogeneity and density therefore make the pullback of every allowed \(\Pi_4\) nonzero as a polynomial.
For each fixed \(\varepsilon>0\) and \(u=1/2\) the preceding exclusion makes its value nonzero for all sufficiently large grids.
Also \(X\) is positive at every embedding and \(Y\ne-1\) since \(y\) is real and different from both signs of one.
Thus all four entries are nonzero and the opposite pair sums give zero.
No description of individual exceptional components is needed.

At a finite prime, the minimum valuation of the first pair is \(m_X+m_Y+t_{\mathfrak p}\), and that of the last pair is \(m_X+m_Y+s_{\mathfrak p}\), including poles.
At infinity the last pair has maximum \((1+|X|)\max(1,|Y|)\).
The height consequently loses at most \(G\).
At a common unit place the radical indicator for \((t,t,s,s)\) is bounded by the integer \(|s-t|=s+t-2\min(s,t)\), also when both valuations are positive.
The other places cost at most \(2h(x)+2h(y)\) in addition.
The positive valuation sums cost at most \(h(1+X)+h(1+Y)\le H_*+2\log2\).
This gives (15), with two copies of \(G\) deducted in the radical bound.

Moving terms in \(H_4\) leaves coefficient \(2(1+\varepsilon)-1=1+2\varepsilon\) on \(G\).
The base heights and the field error in (16), divided by \(H_*=(1+2b)4nh(x)\), tend uniformly to zero for fixed \(b,\varepsilon\).
The upper limit of \(G/H_*\) is at most \(\varepsilon/(1+2\varepsilon)\).
Taking this limit first proves (17) for each fixed \(b\), uniformly in \(P,j,q\), with no degree or coefficient bound on the exceptional polynomials as \(\varepsilon\) varies.

### Counting, squaring and the scope of the result

At \((p,\zeta-a)\) the two values reduce to \(x(a),x(a^q)\) on the specified domain.
The first has order \(2M\), so its \(M\)-th power is \(-1\), and the second has \(2bM\)-th power one.
The minimum of the two positive valuations is therefore at least one.
The bound \(nG\) counts every qualifying label once or more, even over the same \(p\).
Dividing by \(W\sim nMh(x)\) gives (1) for the maximum because the estimates are simultaneous over all the allowed \(q\).

Reciprocity preserves both the domain and value at the distinct inverse point.
The fourth power has order \(2n\), so its unique odd shift changes sign under inversion.
The odd classes enumerate the \(n\) grid points bijectively from any one of them.
Deleting \(1,-1\) leaves exactly \(r_p-2\) other qualifying members for each first label, all included in the test at \(b=1\).
Thus the ordered sum is nonnegative and at most \(n-2\) times the maximum in (1).
Division by \(\lambda n-2>0\) on the indicated tail proves the second assertion of (2).

The allowed class \(n+1\) sends \(a\) to \(-a\).
The factor identities preceding (18) give the denominator \(B(a)B(-a)\), which is nonzero exactly when \(B(-a)\ne0\) at an original label.
The \(8bn\)-th power removes \(x(a)\), even if the remaining factor is zero.
Order \(4n\) on the smaller grid is included, without applying the theorem anew at \(n/2\).
Identifying the two possible lifts cannot increase the weight.
For each \(q\) the removed zeros of either polynomial cost at most its unchanged log norm \(O_{M_0}(n)=o(W)\).
For either nonzero quotient of order \(r\), the test is equivalent to \(r/\gcd(r,8n)\mid b\).
The finite union over \(b\le B_0\) therefore gives the stated simultaneous conclusion.

On the specified hypothetical shrinking inputs, bounded degree would bound all coefficients by the elementary symmetric function estimate and give only finitely many measures.
Hence \(d\to\infty\), the largest allowed dyadic \(j\) eventually exists with \(j\ge2\), and every allowed \(n\) tends to infinity.
An equality up to sign of the ratios at \(\zeta\) clears to degree at most \(2d<n\).
Monicity fixes the sign and coprimality identifies the full powered pair, beyond a deficient linear observation in C0910 v16.
This argument gives no recovery from \(W\) alone, and even powering can identify distinct original polynomials.

For fixed \(b\), a nonvanishing proportion of repeated weight along a sequence with one allowed \(q\) per input would contradict (1).
A bounded list is also excluded by summation.
Sparse companions with \(q\) chosen separately at each prime remain possible.
For fixed \(M_0\) in the shrinking test, the negation of the universal subsequence estimate v185 (6) is the existence of a shrinking sequence on which the infimum of \(W/(n^2j)\) over admissible \(n\) tends to infinity.
Such divergence precludes every bounded subsequence of choices, while bounded infima on a subsequence permit choices below the respective infima plus one.
The repetition bounds neither construct such a sequence nor bound the total weight on the required subsequence.
They settle neither alternative of the unrestricted Task.

### Source and review limits

I found the source identifications and applicability sufficient at this conditional scope.
I checked the cited pages of ZY26, BGH21, Sch73 and Sch75 and used the recorded source inspections below for established statements, without a new full audit of external proofs.
CZ05 Proposition 2 and Xia24 Theorem 1.3 fix the field and the set of places.
[Sur04, arXiv:math/0408168v1, Theorem 1 and (2), p. 3](https://arxiv.org/pdf/math/0408168#page=3) allows field dependence in the additive constant and degree dependence in the discriminant variant.
I checked these three comparisons only for the indicated limits.

The v185 proof through line 294 matches R1810's digest with LF endings and a final newline.
The v184 proof through line 443 matches R1803's digest on restoring only the former heading at line 107 in memory.
I checked the current field, splitting, grid and recovery passages directly and used the earlier findings only for the scopes below.
No fixed-field asymptotic supplies a moving-field estimate here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v186 Whole candidate](../../claims/Yin_C_G0917_v186.md) | Dated working file, lines 1–506 including introduction, provenance and comparison. |
| [Finding](#finding) | [C0917 v186 Numerical hypotheses](../../claims/Yin_C_G0917_v186.md#hypothesis) | Height, radical, discriminant, both quantifier orders and conditional source boundary. |
| [Finding](#finding) | [C0917 v186 Statement](../../claims/Yin_C_G0917_v186.md#statement) | All polynomial and grid restrictions, raw reductions, weights, eventual positivity, (1)–(2) and squaring. |
| [Finding](#finding) | [C0917 v186 Proof](../../claims/Yin_C_G0917_v186.md#proof) | Entire argument from the conjugates and the total mass through all consequences of (18). |
| [Finding](#finding) | [C0917 v186 Conjugates](../../claims/Yin_C_G0917_v186.md#inputs) | Powered pair, dyadic field, independence and (3) for every nonzero exponent pair. |
| [Finding](#finding) | [C0917 v186 Weight](../../claims/Yin_C_G0917_v186.md#grid-mass) | Both explicit estimates at the prescribed power and the uniform limit (4). |
| [Finding](#finding) | [C0917 v186 Fixed curves](../../claims/Yin_C_G0917_v186.md#curves) | Full exclusion for every fixed nonzero algebraic Laurent polynomial, (5) and independence of the measure cap. |
| [Finding](#finding) | [C0917 v186 Edge coordinates](../../claims/Yin_C_G0917_v186.md#coordinates) | Monomial and line cases, (6)–(8), primitive basis, fiber, leading coefficient and inverse monomials. |
| [Finding](#finding) | [C0917 v186 Auxiliary polynomial](../../claims/Yin_C_G0917_v186.md#interpolation) | Dimension, filtration, strict saving, ideal identity, localization, actual nonvanishing and (9)–(12). |
| [Finding](#finding) | [C0917 v186 Triple inequality](../../claims/Yin_C_G0917_v186.md#triple) | Compositum, discriminant, varying places, divisibility, (13)–(14), uniform contradiction and finite union. |
| [Finding](#finding) | [C0917 v186 Four-term substitution](../../claims/Yin_C_G0917_v186.md#intersection) | Zero sum, nonzero entries, projective inverse on the open set and nonvanishing at the moving point. |
| [Finding](#finding) | [C0917 v186 Local estimates](../../claims/Yin_C_G0917_v186.md#local) | Poles, embeddings, unequal valuations, normalization and both limits in (15)–(17). |
| [Finding](#finding) | [C0917 v186 Reductions](../../claims/Yin_C_G0917_v186.md#labels) | Individual split ideals, domains, exact first order, second divisibility test and uniform maximum. |
| [Finding](#finding) | [C0917 v186 Inversion](../../claims/Yin_C_G0917_v186.md#signs) | Distinct inverse labels, opposite shifts, ordered pairs, second moment and every fixed positive fraction. |
| [Finding](#finding) | [C0917 v186 Squaring](../../claims/Yin_C_G0917_v186.md#cascade) | Common domain, zero values, (18), smaller grid, both lifts, removed support and finite union of order tests. |
| [Finding](#finding) | [C0917 v186 Application](../../claims/Yin_C_G0917_v186.md#scope) | Shrinking inputs, full powered pair, bounded lists, sparse repetitions and remaining upper estimate. |
| [Finding](#finding) | [C0917 v186 Comparisons](../../claims/Yin_C_G0917_v186.md#comparison) | Fixed-field restrictions and the linked Sur04 arXiv v1, pp. 2–3, Theorem 1 and (2), for dependence of constants only. |
| [Finding](#finding) | [C0917 v185 Triple convention](../../claims/Yin_C_G0917_v185.md#hypothesis) | The numerical premise with all triples and the same absolute normalizations. |
| [Finding](#finding) | [C0917 v185 Grid labels](../../claims/Yin_C_G0917_v185.md#statement) | Definition and inequality (1) at even power index and shift exponent four. |
| [Finding](#finding) | [C0917 v185 Grid hypotheses](../../claims/Yin_C_G0917_v185.md#proof) | Powered polynomials, real quotient, integral power basis and field terms. |
| [Finding](#finding) | [C0917 v185 Odd factors](../../claims/Yin_C_G0917_v185.md#valuations) | Local units, splitting, omitted cancellations, multiplicity versus labels and finiteness. |
| [Finding](#finding) | [C0917 v185 Norm](../../claims/Yin_C_G0917_v185.md#mass) | Denominator, dyadic correction and upper error in (1). |
| [Finding](#finding) | [C0917 v185 Radical](../../claims/Yin_C_G0917_v185.md#radical) | Triple height, exceptional norm cost and lower bound in (1) only. |
| [Finding](#finding) | [C0917 v185 Residual test](../../claims/Yin_C_G0917_v185.md#residual) | Shrinking window and quantifiers of (6) as an open goal only. |
| [Finding](#finding) | [C0917 v185 Selection](../../claims/Yin_C_G0917_v185.md#decision-distinct-grid-reductions) | Numerical implication and adoption of R1810 for the grid estimate. |
| [Finding](#finding) | [C0917 v184 Tower](../../claims/Yin_C_G0917_v184.md#statement) | Family (II) with one prescribed level, initial exponent half of the power index. |
| [Finding](#finding) | [C0917 v184 Norm conventions](../../claims/Yin_C_G0917_v184.md#labels) | Reduced fractional denominator, product of shifts, (1) and fixed-tower quantifiers. |
| [Finding](#finding) | [C0917 v184 Proof setting](../../claims/Yin_C_G0917_v184.md#proof) | Role of the involution for conjugate independence. |
| [Finding](#finding) | [C0917 v184 Involution](../../claims/Yin_C_G0917_v184.md#norms) | Complete powered orbit, degree cutoffs, both exclusions and identity (6) for the quotient. |
| [Finding](#finding) | [C0917 v184 Independence](../../claims/Yin_C_G0917_v184.md#independence) | Equal heights and exclusion of same-level relations modulo signs. |
| [Finding](#finding) | [C0917 v184 Full product](../../claims/Yin_C_G0917_v184.md#mass) | Odd numerator norm and height error used by v185. |
| [Finding](#finding) | [C0917 v184 Recovery](../../claims/Yin_C_G0917_v184.md#recovery) | Polynomial identity from a signed ratio, degree and monicity, ambiguity of even powering. |
| [Finding](#finding) | [C0917 v184 Order of limits](../../claims/Yin_C_G0917_v184.md#limits) | Power growing after fixing the tower, for comparison only. |
| [Finding](#finding) | [C0917 v184 Selection](../../claims/Yin_C_G0917_v184.md#decision-tower-intersections) | Adopted family and scope of R1803 after the heading change. |
| [Finding](#finding) | [C0917 v183 Shifted ideals](../../claims/Yin_C_G0917_v183.md#statement) | Real input, dyadic grid, ideal and order hypotheses. |
| [Finding](#finding) | [C0917 v183 Local calculation](../../claims/Yin_C_G0917_v183.md#valuations) | Unit fractions, dyadic valuation in (4), minimal exponent modulo signs and complete splitting. |
| [Finding](#finding) | [C0917 v183 Shrinking family](../../claims/Yin_C_G0917_v183.md#pair) | Choice of the powered pair, measure window and dyadic index only. |
| [Finding](#finding) | [C0917 v183 Selection](../../claims/Yin_C_G0917_v183.md#decision-reconstruction-at-split-primes) | Adopted finite-place calculation and conventions after clarification. |
| [Finding](#finding) | [C0917 v42 Field calculation](../../claims/Yin_C_G0917_v42.md#field) | Integral basis, prime above two, discriminant, odd automorphisms, cyclic real quotient and involution. |
| [Finding](#finding) | [C0917 v42 Selection](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Field argument and source attributions covered by R1565. |
| [Finding](#finding) | [C0147 v202 Single grid](../../claims/Yin_C_G0147_v202.md#grid) | Individual root product and the resulting norm bound for nonvanishing integral evaluations. |
| [Finding](#finding) | [C0147 v202 Selection](../../claims/Yin_C_G0147_v202.md#decision-single-grid) | Individual upper estimate in the selected sampling proof. |
| [Finding](#finding) | [C0910 v16 Reciprocal space](../../claims/Yin_C_G0910_v16.md#statement) | Positive reversal and separation of powered roots. |
| [Finding](#finding) | [C0910 v16 Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank, field coordinates, dimension and information lost under deficient observations, for comparison. |
| [Finding](#finding) | [C0910 v16 Selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the adopted comparison with deficient linear data. |
| [Finding](#finding) | [BGH21 conventions](../literature/BGH21/Yin_U001.md#normalization) | Integer valuations, absolute norms and field-independent height. |
| [Finding](#finding) | [BGH21 edition](../literature/BGH21/readme.md#bgh21-v5) | Preprint version and page correspondence. |
| [Finding](#finding) | [BGH21 §2](../../literature/pdf/BGH21.pdf#page=4) | Local degrees, both valuation signs, inversion and (2.1). |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, height, irreducible nontorsion case and bounded-degree finiteness. |
| [Finding](#finding) | [Conrad](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1, pp. 3–4, monic Eisenstein criterion for the translate by one. |
| [Finding](#finding) | [Sutherland](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Lecture 6, Theorem 6.14, p. 9, integral power basis, lifted primes and residue degrees. |
| [Finding](#finding) | [Schinzel](../literature/Sch73/Yin_U001.md#theorem-2) | Field hypotheses, conjugated reciprocal, fractional content and corrected first case. |
| [Finding](#finding) | [Linear specialization](../literature/Sch73/Yin_U001.md#linear-height) | Numerator and denominator factors in the absolute height of a totally real element. |
| [Finding](#finding) | [Sch73 edition](../literature/Sch73/readme.md#yin) | Pagination and identification of the published scans. |
| [Finding](#finding) | [Sch73 p. 385](../../literature/pdf/Sch73.pdf#page=1) | Field, notation and hypothesis of Theorem 2. |
| [Finding](#finding) | [Sch73 p. 386](../../literature/pdf/Sch73.pdf#page=2) | First case of (2) with the subsequent correction. |
| [Finding](#finding) | [Sch75 p. 331](../../literature/pdf/Sch75--published.pdf#page=2) | Corrigenda to both exponents in that case. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383 and revision identification only. |
| [Finding](#finding) | [Ope26u numerical display](../literature/Ope26u/Yin_U001.md#equal-field) | Equation (1) at lengths three and four, equal fields and quantifier order, as assumptions only. |
| [Finding](#finding) | [Ope26u conventions](../literature/Ope26u/Yin_U001.md#normalization) | Mathematical display (2) for heights and radicals only. |
| [Finding](#finding) | [ZY26 edition](../literature/ZY26/readme.md#edition) | Hexagon 2612.01709v1 and pagination. |
| [Finding](#finding) | [ZY26 §2](../../literature/pdf/ZY26.pdf#page=2) | Page 2, embedding weights, finite valuations and projective height. |
| [Finding](#finding) | [ZY26 §2 continued](../../literature/pdf/ZY26.pdf#page=3) | Page 3, radical, field weights and the distinct bounded-degree setting of (2.1). |
| [Finding](#finding) | [ZY26 §6.4](../../literature/pdf/ZY26.pdf#page=11) | Proposition 6.2 proof, equal fields, discriminant, coefficient two and nonvanishing condition. |
| [Finding](#finding) | [ZY26 reference 5](../../literature/pdf/ZY26.pdf#page=12) | Identification of family 383 and the cited revision. |
| [Finding](#finding) | [CZ05 edition](../literature/CZ05/readme.md#arxiv-v2) | Preprint v2 pagination. |
| [Finding](#finding) | [CZ05](../literature/CZ05/Yin_U001.md#s-unit-gcd) | Proposition 2, p. 7, fixed field and places, for comparison. |
| [Finding](#finding) | [Xia24 edition](../literature/Xia24/readme.md#edition) | Preprint v3 pagination. |
| [Finding](#finding) | [Xia24 conventions](../literature/Xia24/Yin_U001.md#almost) | Field and set of places in the almost-unit condition. |
| [Finding](#finding) | [Xia24](../literature/Xia24/Yin_U001.md#all-places) | Theorem 1.3, p. 2, fixed parameters, for comparison. |
| [Finding](#finding) | [Bibliographic identifiers](../../literature/references.bib) | Source keys including Sur04 for the preprint comparison linked in v186 and the published correction Sch75. |
| [Finding](#finding) | [R1810](Yin_R_G1810_v1.md#finding) | Independent coverage of v185 (1), numerical hypothesis, prime labels, and residual quantifiers only. |
| [Finding](#finding) | [R1803](Yin_R_G1803_v1.md#finding) | Family (II), involution, conjugates, whole numerator, recovery and fixed-tower limits. |
| [Finding](#finding) | [R1801](Yin_R_G1801_v1.md#finding) | Dyadic valuation, Frobenius on local fractions, splitting and the pair setting. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Field calculation and Milne v3.08, Propositions 3.53 and 6.2, for attribution. |
| [Finding](#finding) | [R1478](Yin_R_G1478_v1.md#finding) | Upper sampling estimate for one polynomial by its root product. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Rank comparison and the common kernel of the rational observations. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the continued assignment. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted polynomial question only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial alternatives and boundary of the conditional result. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adopted common question only. |
| [Finding](#finding) | [Allocation of 15 December 2026](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic observations and the open upper estimate. |
| [Finding](#finding) | [S8](../../strategies/Yin_S_G0008.md#signed-frobenius) | Identification of the powered pair and the earlier fixed-tower comparison only. |
