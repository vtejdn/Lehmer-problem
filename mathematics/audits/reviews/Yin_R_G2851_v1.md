---
author: Yin
---

# Independent review of Szegő composition in a polynomial pencil with missing coefficients

## Finding

I found no unresolved mathematical gap in the [statement](../../claims/Yin_C_G0999_v2.md#statement) or the full argument of Yin_C_G0999_v2 under the stated arithmetic hypotheses.
In the closing test for rational outputs, integrality remains essential.
The conclusions are necessary conditions and conditional comparisons for an intermediate construction.
I give no Task verdict.

I completed this review at 2026-12-30T10:07 UTC for Sheng Yin, the human record author.
I worked as a separate Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I checked the entire 38,231-byte working candidate at SHA-256 `86939657C3BEF5A66791BE591FAE94C26611BC3E7C2C9E84227A631D1E7CCD2C`, including (1)–(17), the examples and the limiting assertions.
I received the fixed input, scope, startup facts and review instructions without development dialogue or author defenses.
I formed my initial findings from this text and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the applicable input decisions, findings, bindings and source evidence.
This finding covers only the identified revision.

### Composition and the two means

The end multipliers equal one, and symmetry of the binomial denominators preserves reciprocity.
Comparing coefficients gives precisely the vanishing of (3) on the support of \(R\).
The constants fix the three scalings, and dividing corresponding coefficients at any nonzero coefficient of \(B_2-R\) recovers \(c\) in the coefficient field.
At each root of \(P\) the two values are proportional by the nonzero scalar \(c\).
Since \(P\) is irreducible of positive measure and the other roots of \(R\) are torsion, survival has exactly the stated meaning.
The identity \((1-c)R=B_1-cB_2\) gives the common divisor assertion.

After dividing out both constants, polarizing \(V\) and evaluating at \(a_iX\) gives the unsigned coefficient product, including zero parameters for missing degrees.
With \(m\) free slots, symmetry gives the derivative \(Q'/m\) in one slot.
For \(|z|<1\) the set of possible summands in the diagonal zero test lies in the disk
\[
 (1-|z|^2)|v|^2+2\Re(zv)\le1 .
\]
Indeed \(zv-1=\gamma v\) at \(v=1/(z-\gamma)\), and a zero used for padding also lies in the disk.
For \(v=1/(z-u)\) with \(|u|<1\) the inequality fails, and \(z=u\) leaves the old value unchanged.
Convexity therefore gives nonvanishing through the last slot when all parameters are unimodular.
The resulting polynomial has constant one and mean log modulus zero.

For a fixed affine slice the cleared disk substitution has center value \(f(u)\) and its clearing factor has measure zero.
The reciprocal slice at \(1/u\) has value \(f(u)/u\), so the exterior charge is exactly \(\log|u|\).
At a zero the upper inequality is automatic, and parameters of modulus one need no averaging.
For each fixed choice of the parameters the polynomial in \(X\) still has constant one.
Its positive logarithmic part is uniformly bounded on the compact parameter sets, and Jensen bounds the integral of the negative part by that of the positive part.
This justifies successive averaging even with circle zeros.
The charges plus the two restored constant logarithms give \(m(U)+m(V)\), proving (10) directly.

For the phase average the positive part is again bounded, and the mean in the phase dominates the integrable \(\log|U|\) almost everywhere.
This controls the negative part on the product space.
The exceptional phase \(-1\) can be discarded even if the combination vanishes identically there.
Linearity and (10) now give (1) and the first bound of (5), since \(m(R)=\mu\).

### Pole normalization and content

For primitive \(S\) with \(P\nmid S\), irreducibility prevents cancellation at any root of \(P\).
All those roots are simple in \(R\).
The entire order-one class is \(P\), and common cyclotomic factors are harmless.
The complex matrix in the proof has determinant one for either square root, so
\[
 H=h(B_1,B_2)-\tfrac12\log|t_1-t_2|\ge0 .
\]
With denominator measure at most one the sharpened pole estimate gives \(24H\ge x+3\log(1+H)-O(1)\).
First \(1+H\gg x\) for large \(x\), then the twelfth root gives \(e^{-2H}\ll\mu^{1/12}x^{-1/4}\).
This yields (12) also when one parameter is zero.

In (4) the quadratic has trace \(t-2\in[-2,2]\), including the repeated roots at the endpoints.
The ratio of the two binomial coefficients gives the multiplier loss \(tj(N-j)/(N(N-1))\).
The coefficient of \(X^j\) in \((N-1)XR'-X^2R''\) is \(j(N-j)r_j\).
Factoring out \(X-\alpha\) at the simple root of maximal modulus yields the displayed logarithmic derivative sum with multiplicities.
Each summand has real part at least \(1/2\), strictly greater for the inverse partner since \(|\alpha|>1\).
Thus the displayed quotient for \(L\) has negative real part, so \(g>0\) and \(P\nmid L/g\).

For \(R_0,R_4\) the distance in the primitive direction is \(4g/(N(N-1))\).
Removing \((1+X)^{N-2}\) from the kernels costs zero and the remaining squared factors have modulus at most four.
This gives (4) by (12), also for odd \(N\) in this calculation.
An integer linear combination of the primitive coefficients recovers the scalar up to sign, giving both directions of the integrality test.
For an integer output it is a rational integer.
For the algebraic version all conjugates of the scalar have modulus at most \(4g/(N(N-1))<1\) eventually, so its norm forces zero without a field degree bound.

### The two estimates for the kernel pair

Pairing inverse roots is valid also at the real endpoints because the constant term forces even multiplicity at \(1\) and the degree then does so at \(-1\).
For \(K\ne K_0\) the sum of the \(u_j\) is positive.
The identity for \(2Q_j-(1+X)Q'_j\) gives the weighted monic reciprocal \(T_K\) with constant one.
The displayed average of the two fractions for each pair has positive real part in the disk, so \(V_K\) and hence \(T_K\) have no interior zero.
Reciprocity puts all roots of \(T_K\) on the circle, with the constant case \(N=2\) allowed.

At regular boundary values, \(|1+1/V|\ge\max(1,|1/V|)\).
The reduced numerator and denominator of \(1+1/V\) have no interior zeros and its value at zero is two.
Jensen on each polynomial gives (13) with integrable boundary singularities.
Writing \(K_i=(1-X^2)T_{K_i}/V_{K_i}\) therefore costs at most \(2\log 2\) in the joint mean.
Distinct outputs exclude the identity kernel before differentiation.

For \(W\ge1\) the linear coefficient gives \(a_1=ca_2\).
The polar operation kills \(K_0\) and reduces the order \(W+1\) by at most one, giving equality modulo \(X^W\) after normalization.
The analytic logarithms based at zero agree to the same order.
The factor expansions converge in \(L^2\) at the boundary by square summability, and their real parts agree with the log moduli almost everywhere.
Thus all frequencies of absolute value below \(W\) agree.
With \(m_0=\lfloor(W+1)/2\rfloor\) the common convolution has degree at most \(2m_0-2<W\).
The two errors in absolute mean are \(O((N-2)/m_0)\), and half the norm of the difference gives the joint mean because both means vanish.
The constant loss is absorbed since \(N/(W+1)\ge1\).
The bound \(2^N\) covers \(W=0\).

In the trace variable the support restriction gives degree at most \(r-1\) for the error when \(r>0\).
The operation \(f\mapsto f'/m\) preserves the required root interval by Rolle's theorem with multiplicities.
Logarithmic differentiation gives the stated average of \((\beta+X)/(\beta-X)\), so (13) costs at most \(2\log2\) per step for the pair.
After \(r\) steps the error vanishes and the identity kernel has the reduced degree.
At exact collinearity both transformed kernels equal the identity if either does, and otherwise their normalized polar derivatives coincide.
This adds at most \(2\log2\), covering both \(r=0\) and the constant end case \(r=n\).

Exponentiating twice the joint bound gives \(16^{r+1}\) in the first estimate and \(\exp(AN/(W+1))\) up to an absolute factor in the second.
Primitivity makes each \(t_i\) integral over \(\mathbb Z\) for integral outputs, and its images are real by the kernel realizations.
The nonzero difference has absolute norm at least one.
A common upper bound over the embeddings must therefore be at least one, giving \(r\log16\ge x/12+(\log x)/4-O(1)\) and \(W+1\ll N/x\).
This verifies both coefficients in (7).

### Absolute and relative field degrees

Write \(R=aB_1+bB_2\) with \(a=1/(1-c)\) and \(b=-c/(1-c)\).
Both scalars are nonzero and \(a+b=1\).
The comparison row of ones in C972 v2 has initial order zero, no zeros and the same relation.
The first discrepancy \(J\) is finite and positive, all three minors are proportional, and the averaged sum of measures is at most \(3\mu\).
Equation (2) there bounds both logarithmic parts of each leading difference in the embedding average.
Taking the indicated ratios and allowing \(\log 2\) for the sum gives \(\mathbb E_\sigma\log^+(|\sigma a|+|\sigma b|)\ll1\).
The pointwise comparison of the two maxima now gives (15).

The embeddings are permuted in a normal closure, so the coefficients of each \(U_j\) are rational algebraic integers.
For a surviving \(\alpha\), exactly \(q\ge1\) embedding indices give a nonzero value of \(B_1^\sigma\) there.
In \(U_q/R^{e-q}\) only the subset consisting of all those indices has nonzero product at \(\alpha\), even if some conjugate polynomials coincide.
Since \(R\) has a simple zero there, \(U_q/R^e\) has order of pole exactly \(q\), also when \(q=e\).
Rationality transports that order to every root of \(P\), and all other finite poles are torsion.
Thus the whole order-\(q\) polynomial is \(P\) counted once.
The subset sum costs at most \(e\log2\) in addition to the sum of the \(e\) joint means in (15).
When \(e\mu\le1\) the denominator \(R^e\) qualifies for (11), giving \(x-O(1)\le24h(U_q,R^e)\ll eN/(W+1)\).
When \(e\mu>1\), already \(e>\exp x\).
This proves (8) with an absolute constant.

For (9) the finite coefficient bounds at each bounded degree force \(d\to\infty\) along shrinking strict records.
The minimum includes competitors of degree \(d\).
If \(F=\mathbb Q(\alpha^j)\) were a proper subfield of \(\mathbb Q(\alpha)\) for some positive integer \(j\), the extensions of each embedding of \(F\) would have a common modulus on \(\alpha\).
The norm \(\gamma\) of \(\alpha\) down to \(F\) would therefore be a lower-degree unit with positive total measure \(\mu/[F:\mathbb Q(\gamma)]\le\mu\), contradicting strict decrease.
Together with the record reduction this gives the required reciprocal units, power degrees and distinct inverse labels.

The monic gcd \(G\) divides \(R\), and the monic factors have coefficients in \(\mathcal O_k\) by integrality of their roots.
Removing \(G^\sigma\) subtracts its nonnegative measure from the joint integral.
Every finite coefficient maximum for the reduced pair is one by monicity and integrality.
The average over all embeddings, counting both members of complex pairs, is thus bounded by \(H_0\) depending only on \(\eta\).
The pair is primitive in the Laurent ring and \(R/G\) is one nonzero scalar combination vanishing at \(\alpha\).

The perfect supported action survives the abelian base change to \(E_\infty\).
A further extension of degree at most \(D_0\) reduces the image by index at most \(D_0\), even for a nonnormal extension.
For large block size \(b_0\) the simple alternating group has order exceeding \(D_0!\), so it acts trivially on these cosets.
It therefore remains available over \(kE_\infty\) and moves the zero through at least \(b_0\) distinct inverse pairs.
The block size tends to infinity by C995 v1.
For the two reduced entries C904 v287 gives \(S=s=N(H_0)\), width \(2sl\) and the eventual threshold \(b_0-s+1\ge64s^2\log(2s)\).
At \(2sl\mu/d\le1/(16s^2)\) the one combination could vanish on at most \(s-1\) labels, a contradiction.
This proves \(l>d/(32s^3\mu)\) using \(h(\alpha)=\mu/d\), with no absolute degree bound on \(k\).

### Endpoint equality and comparison of two indices

The normalized coefficient is a real average of unit products.
Equality in modulus at a strict interior index makes all products equal, and swapping one index while keeping the other \(j-1\) fixed forces a single common parameter.
Reality gives precisely the two kernels with all parameters \(1\) or all \(-1\).
For a unit input coefficient the ratio is an algebraic integer in \([-1,1]\) at every embedding.
A nonzero norm then forces modulus one everywhere.
If either ratio equals one, both do by (2), and at most one possible output differs from \(R\).
Equal ratios different from one force \(c=1\).
The remaining pair of values \(-1,0\) requires odd \(j\), with outputs \(R(-X)\) and the even part of \(R\).
The kernel producing the even part would have normalized coefficient one at an occupied even strict interior index, forcing a normalized coefficient of modulus one at \(j\) where zero is required.

For a signed copy \(U(1+\epsilon X^m)\) with \(m>\deg U\), the lower block ends with \(\epsilon\) and \(U^*=\epsilon U\).
A nontorsion root forces positive degree and an occupied strict interior index of \(U\).
If the degree is odd, reversal supplies the opposite parity, so an even occupied index exists.
This covers the two repeated blocks in the statement.
For the central gap, (7) or (8) with \(W=w\) forces \(w/N\to0\) in the indicated field ranges.
Reciprocity gives the two end intervals, and C345 v337 applies to the whole product with fixed margin \((\log\theta)/2\).
Its shift \(N-\deg U\) exceeds \(\deg U\) eventually, giving exactly the excluded signed copy.

For (17) the probability of choosing one member of a given pair is \(2i(N-i)/(N(N-1))\).
Conditioning on all pair counts leaves independent equal choices on the singletons.
Telescoping their product and using \(\sum_a(1-v_a)=N\delta/2\) gives the factor \(Nq_i/(N-1)\) even for negative real parts.
Since \(\sum_p\epsilon\lambda_p=Nb\), bounding the squared moduli on the extraction circle and taking square roots gives the exponent \(-q_j(1-b\cos t)\).
The mass at the integral mean \(j\) is maximal by adjacent ratios.
Variance \(q_j\ge1/2\) puts at least three quarters of the mass in \(O(\sqrt{q_j})\) positions.
For \(b\ge1/2\), the Gaussian factor from \(1-\cos t\ge2t^2/\pi^2\) cancels the resulting square root loss.
For \(b<1/2\), \(\delta>1/2\) absorbs that loss in half the exponential.
These estimates are uniform up to \(j=1,N-1\).

At the occupied \(j\) the two output coefficients cannot both vanish, so one fixed output has a nonzero coefficient there at all embeddings.
The occupied even index excludes \((1-X)^N\) for either output, and distinctness excludes \(K_0\).
Thus the factors at \(i\) in the norm test are nonzero.
For even \(i\) the loss is \(1-\beta_i\), and for odd \(i\) the loss \(1-\beta_i^2\) is at most \(2(1-\epsilon^i\beta_i)\).
The bound \(\delta\exp(-q_j\delta/2)\ll1/q_j\) at each embedding and the integer norm give (16) with the stated powers and no degree loss.

### Examples and limits

In degree four the coefficients of \(2K_1-K_0-K_2\) vanish except for \(-2\) at the missing middle index.
The weighted products give the two displayed outputs and \(2B_1=R+B_2\).
They have measure zero and a common root would force \(X(1+X^2)=0\) at a root of \(1+X^4\).
The trace roots of \(R\) are \(-1\pm\sqrt3\), giving exactly one exterior root of logarithmic modulus \(\operatorname{arcosh}((1+\sqrt3)/2)\).
The midpoint trace has discriminant \(-1\), excluding a kernel.
For the rational quadratic the positive measure \(\operatorname{arcosh}(1+1/(2q))\) tends to zero.
The two multipliers on the middle term are \(1/2,0\), giving circle roots and differences supported only at \(X\).
The constant terms exclude a common zero there.
The integer coefficients \(q,-(2q+1),q\) have gcd one, so the primitive input costs exactly \(\log q\) more.

Multiplication before the last factor of \(J\) gives the coefficients \(1,2,4,6,8,8,8,6,4,2,1\).
Subtracting their shift by three and adding their shift by six gives the stated list.
The last factor divides \(1+X^9\), and substitution of \(X^M\) preserves torsion of every root.
For the binomial padding the falling factorial identity follows termwise by cancelling factorials.
In the middle the smallest binomial occurs at \(h+1\) or its reflection, giving the lower bound \((m-h)/(h+1)!\) for the prefactor of an integer.
At either end each fixed positive offset through \(h\) has the claimed nonzero leading term with the corresponding end coefficient.

For \(P\) the limiting transformed polynomial is nonzero at both endpoints.
Its interior zeros are simple and irrational by the invertible rational change of variable and irreducibility in degree at least two.
Uniform \(O_P(1/M)\) approximation and a derivative bounded away from zero near each such root give the initial localization.
Taylor expansion gives the displayed correction with the minus sign and error \(O_P(1/M)\) in \(j\).
Two exclusions from the same root in one block would make the distance of some \(2b\rho\) to the integers tend to zero with \(1\le b\le a\).
The finite positive minimum forbids this, so at least one of the \(a+1\) even choices works eventually.
With no such roots compactness alone suffices.
The argument fixes \(P\) before taking \(M\) large.

Interior block boundaries add adjacent coefficients of \(J\), giving three at \(7M\) and \(10M\).
The filled blocks therefore have precisely the stated support and leave \(3M-1\) missing indices in degree \(17M\).
Under (2), full occupancy through \(7M\) forces agreement there and gives a bounded joint mean by (5).
For the second padding the parity of \(a+b\) gives monicity and reciprocity, the linear coefficient cancels, and the cubic coefficient changes by \(\epsilon b\).
The two ends of the odd part after removing \(X^3\) have this same nonzero cubic coefficient by reciprocity.
The separate binomial estimates preserve the exclusion of interior unit coefficients.
At fixed \(U\) the coefficient at two grows with \(k\) and the coefficient at three stays fixed.
The occupied even index \(7M\) has coefficient three and \(q_{7M}=70M/17\).
Taking \(i=3\) in (16) gives \(M\ll|[X^3]U|^2\), including the stated necessary growth for varying inputs.
Both paddings retain the original total measure and sole nontorsion factor.

The monic common divisor has unit constant \(G(0)\), since it and its monic cofactor have algebraic integer coefficients and the constants multiply to one.
Dividing by \(G/G(0)\) preserves integrality and constant one for each entry.
At each embedding the removed factor has nonnegative measure by Jensen.
An embedding taking a surviving root to an interior conjugate extends to the compositum with \(k\), so the reduced input has strictly positive measure at the restricted embedding.
The maximum sum is therefore in \((0,3\mu]\).
Common division preserves the distinct lines and full relation, and the coefficients still lie in \(k\).
This verifies both gap comparisons at the specified field degrees.

In the last paragraph I read “rational outputs” under the preceding integral hypotheses, hence as outputs in \(\mathbb Z[X]\).
For unrestricted rational coefficients the step from (6) to (7) would lack the integer norm bound.
For integral outputs in a rational direction with a surviving root along a shrinking sequence, take the largest common \(W\).
The central exclusion forces \(W<w\) eventually, so at some embedding the first failure at \(W+1\) occurs at an unoccupied index before \(w\), and (7) gives \(W+1\ll N/x\).
For \(j/N\) bounded away from both ends, \(q_j\gg N\) while \(q_i\le i\) for each fixed positive \(i\).
With bounded \(|r_j|\) at the occupied index and an occupied even strict interior index, (16) gives exactly the two stated growth requirements.
The reduced degree bound permits larger degrees, and the examples supply no sequence of simultaneous integral choices on shrinking records.

### Evidence and scope

I found the source evidence adequate for these uses.
I used Smy08, arXiv math/0701397v2, printed pp. 322–327, for the leading coefficient, multiplicities and absolute height, and Hay59, TIFR electronic edition, Part I §1.2, printed pp. 1–4, for centered Jensen including boundary zeros.
The latter use follows the corrected real logarithm in the recorded proof and corollary (1.2).
Pri08, printed pp. 255–256, formula (1.1) and Theorem 1.1, matches the unsigned composition with complex coefficients.
I used the retained original-text inspections for attribution and checked the local proof of (10) separately.
I made no new inspection of the original source proofs.

I checked the selected proved decisions and the relevant findings for the pole estimates in [R2547](Yin_R_G2547_v1.md#finding) and [R2554](Yin_R_G2554_v1.md#finding), smoothing in [R2307](Yin_R_G2307_v1.md#finding) and the embedding averages in [R2634](Yin_R_G2634_v1.md#finding).
For the record and reduced degree arguments I checked [R1890](Yin_R_G1890_v1.md#finding), [R2221](Yin_R_G2221_v1.md#finding), [R2225](Yin_R_G2225_v1.md#finding) and [R2840](Yin_R_G2840_v1.md#finding) at the interfaces below.
I checked the whole-polynomial margin against [R562 v337](Yin_R_G0562_v337.md#sharp-two-band-threshold-review) by its fixed version and scope.
For the closing comparisons I checked [R2619](Yin_R_G2619_v1.md#finding) and [R2671](Yin_R_G2671_v1.md#finding).
The extraction left pending in R2671 now has a selected proved decision in [C978 v7](../../claims/Yin_C_G0978_v7.md#decision-increase) and coverage of rank growth and simultaneous substitutions in [R2670](Yin_R_G2670_v1.md#finding) at the same hash.
For these inputs with recorded candidate hashes the mathematical bodies before appended assessments match the reviewed hashes with one final newline.
R562 v337 supplies no such hash.
I relied on the fixed results at their checked interfaces without recursively reviewing their entire proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0999_v2.md#origin) | I checked the role of the single-output contraction and the extra pencil conditions. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0999_v2.md#statement) | I checked all hypotheses, field quantifiers, survival, (1)–(9) and the two coefficient tests. |
| [Finding](#finding) | [Composition](../../claims/Yin_C_G0999_v2.md#composition) | I checked the polarization, disk argument, parameter charges, phase integration and (10). |
| [Finding](#finding) | [Pole scale](../../claims/Yin_C_G0999_v2.md#poles) | I checked the full pole class, determinant, normalization and (11)–(12). |
| [Finding](#finding) | [Content](../../claims/Yin_C_G0999_v2.md#content) | I checked the quadratic, strict root inequality, primitive scalar, endpoints and odd degree extension. |
| [Finding](#finding) | [Polar derivatives](../../claims/Yin_C_G0999_v2.md#polar) | I checked positivity, (13)–(14), the Fourier cutoff, singularities and the cases of zero width and degree two. |
| [Finding](#finding) | [Central interval](../../claims/Yin_C_G0999_v2.md#width) | I checked the trace derivatives, both limiting widths, (6) and the norm step in (7). |
| [Finding](#finding) | [Absolute degree](../../claims/Yin_C_G0999_v2.md#fields) | I checked the three minors, (15), the coefficient with exact pole order and both denominator ranges. |
| [Finding](#finding) | [Reduced degree](../../claims/Yin_C_G0999_v2.md#degree) | I checked the finite and infinite places, orbit, single combination, thresholds and constant in (9). |
| [Finding](#finding) | [Interior unit](../../claims/Yin_C_G0999_v2.md#endpoint) | I checked equality, parity, signed copies and the uniform central exclusion. |
| [Finding](#finding) | [Occupied indices](../../claims/Yin_C_G0999_v2.md#indices) | I checked pair sampling, the angular integral, binomial mass and the two norm inequalities in (16)–(17). |
| [Finding](#finding) | [Boundary examples](../../claims/Yin_C_G0999_v2.md#models) | I checked both compositions, the midpoint, roots, measures and denominator cost. |
| [Finding](#finding) | [Filled blocks](../../claims/Yin_C_G0999_v2.md#padding) | I checked the coefficients, integer lower bound, choice of even degrees, support and gap size. |
| [Finding](#finding) | [Earlier hole](../../claims/Yin_C_G0999_v2.md#holes) | I checked parity, the two binomial estimates, the surviving indices and the required cubic growth. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0999_v2.md#limits) | I checked unit normalization, positive maximum, both gap comparisons and the remaining necessary conditions. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked total measure with leading coefficient and the division by degree for absolute height. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered Jensen and integrable boundary logarithms, including the rational quotients. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md#composition) | I checked the recorded complex degree convention and Theorem 1.1 at statement level. |
| [Finding](#finding) | [L461 sources](../../ledger/Yin_L_G0461_v1.md#sources-and-scope) | I checked the original chapter identification, printed pages and inspection depth. |
| [Finding](#finding) | [L461 formula](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | I checked the unsigned binomial multipliers before the signed conversion. |
| [Finding](#finding) | [C917 v193](../../claims/Yin_C_G0917_v193.md#transfer) | I checked the earlier contraction as context for the individual outputs. |
| [Finding](#finding) | [C917 v203](../../claims/Yin_C_G0917_v203.md#polarization) | I checked the elementary symmetric polynomial formula used in the direct proof. |
| [Finding](#finding) | [C147 v304](../../claims/Yin_C_G0147_v304.md#models) | I checked the matrix convention, common factors and the primitive polynomial of a whole pole order. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#poles) | I checked the cubic logarithmic gain at denominator measure at most one for both uses. |
| [Finding](#finding) | [C934 v13](../../claims/Yin_C_G0934_v13.md#polar) | I checked the polar derivative convention and verified the boundary calculation locally. |
| [Finding](#finding) | [C933 v183](../../claims/Yin_C_G0933_v183.md#smoothing) | I checked (14) for the common smoothing kernel and the full span of each polar quotient. |
| [Finding](#finding) | [C972 v2](../../claims/Yin_C_G0972_v2.md#statement) | I checked (2) at initial order zero with the constant comparison row and arbitrary field degree. |
| [Finding](#finding) | [C972 v2 minors](../../claims/Yin_C_G0972_v2.md#cross) | I checked proportionality, the discrepancy order and the embedding average. |
| [Finding](#finding) | [C972 v2 logarithms](../../claims/Yin_C_G0972_v2.md#rows) | I checked both signs of the logarithm for each leading minor. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima, reciprocity, unbounded degree and descent by the relative norm. |
| [Finding](#finding) | [C904 v287](../../claims/Yin_C_G0904_v287.md#statement) | I checked the orbit assumptions, labels and all places in (1). |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked the field independence of the support parameter in (3). |
| [Finding](#finding) | [C995 v1](../../claims/Yin_C_G0995_v1.md#statement) | I checked the record and relative base hypotheses for the permutation argument. |
| [Finding](#finding) | [C995 v1 actions](../../claims/Yin_C_G0995_v1.md#actions) | I checked block growth and survival of alternating permutations over the chosen compositum. |
| [Finding](#finding) | [C904 v287 rank](../../claims/Yin_C_G0904_v287.md#rank) | I checked the size threshold in (3) and the quotient degree condition. |
| [Finding](#finding) | [C904 v287 labels](../../claims/Yin_C_G0904_v287.md#determinant) | I checked the width and label count for a single sparse polynomial. |
| [Finding](#finding) | [C904 v287 combinations](../../claims/Yin_C_G0904_v287.md#simultaneous) | I checked (6) for the primitive pair and the specific nonzero combination after division. |
| [Finding](#finding) | [C345 v337](../../claims/Yin_C_G0345_v337.md#statement) | I checked the fixed margin and the end intervals in (2) for the entire padded polynomial. |
| [Finding](#finding) | [C345 v337 rigidity](../../claims/Yin_C_G0345_v337.md#rigidity) | I checked the shift from the true lower degree and the signed conclusion including repeated factors. |
| [Finding](#finding) | [C872 v2](../../claims/Yin_C_G0872_v2.md#concentration) | I checked the coefficient extraction used as a model for the angular estimate. |
| [Finding](#finding) | [C345 v1036](../../claims/Yin_C_G0345_v1036.md#statement) | I checked the rational relation, integer representatives and common divisor condition. |
| [Finding](#finding) | [C978 v8](../../claims/Yin_C_G0978_v8.md#statement) | I checked the maximum over embeddings, relative field bound and the normalized triple in (1). |
| [Finding](#finding) | [C978 v7 extraction](../../claims/Yin_C_G0978_v7.md#statement) | I checked the later decision and matching evidence for the rank increase cited in R2671. |
| [Finding](#finding) | [C978 v7 substitutions](../../claims/Yin_C_G0978_v7.md#cone) | I checked the selected review coverage for simultaneous substitutions required by C978 v8. |
