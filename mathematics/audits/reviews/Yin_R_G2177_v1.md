---
author: Yin
---
# Linear rank over varying fields and sparse expressions on reciprocal records

## Finding

At 2026-12-26T14:55 UTC I found the full argument of [C904 v271](../../claims/Yin_C_G0904_v271.md#statement) sound at its stated scope.
I found no mathematical gap or unresolved citation affecting (1)–(12).
The rank bound holds over arbitrary number fields, and the applications retain the specified height, span and relative degree restrictions.
This intermediate review makes no Task decision.
Neither a degree-independent positive gap in total logarithmic Mahler measure nor a family with arbitrarily small positive total measure follows.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0904_v271.md` with SHA-256 `39D7F53A206688C6AC1CA4C9A78D9F1D20ED8C7DBA1B7E152074E54FA36E6C70` before any assessment append.
I received its locator, digest, review scope, human requirements and startup facts.
I formed my initial findings from the candidate and the cited mathematical passages before consulting the selected input decisions and earlier proof verdicts.
I then compared the relevant source evidence and the scope of the earlier reviews with the hypotheses used here.
I received no proof-development discussion or defense.
The checks below concern this revision and the indicated interfaces of its inputs.

### Relative averaging and the height in (3)–(4)

With integer ideal orders, the product formula for the nonzero difference gives
\[
 \sum_\sigma\log|\sigma(u-w)|
 =\sum_{\mathfrak p}\operatorname{ord}_{\mathfrak p}(u-w)\log N\mathfrak p.
\]
At each prime the order is bounded below by \(\min(0,\operatorname{ord}_{\mathfrak p}u)+\min(0,\operatorname{ord}_{\mathfrak p}w)\).
Subtracting the two archimedean sums of \(\log^+\) thus gives a lower bound of \(-D(h(u)+h(w))=-2Dh(a)\), since both numbers are conjugates of \(a\).
This sign is essential even over \(\mathbb Q\).
For \(a=\sqrt{2}/4\) both archimedean positive parts vanish while the distance between its two conjugates is less than one.

Each embedding of \(L\) has \([E:L]\) extensions by counting the distinct roots at each simple adjunction.
Each extension transports the entire ordered-pair sum to the corresponding sum over that embedding.
Dividing by \(D\) gives (4) with exactly \(m(m-1)\) terms and equal weights on the embeddings of \(L\), without assuming transitivity on pairs.
Both embeddings of each complex pair count.
Averaging over \(v,i\) assigns weight \(1/[L(a):\mathbb Q]\) per embedding of \(L(a)\).

Outside the disk reflection sends \(z\) to \(1/\bar z\).
If only one point is outside the disk, \(|1-w_i\overline{w_j}|\) equals the normalized distance between the original points.
If both or neither are outside, that normalized distance is \(|w_i-w_j|\), bounded above by \(|1-w_i\overline{w_j}|\) by the disk identity.
For distinct roots the normalized distance stays positive even if their reflected points coincide.
At \(0<t<1\) the logarithm series converges absolutely, and taking real parts after summation gives the nonnegative squared moments.
The diagonal costs at most \(-\log(1-t)/m\), and the factor \(\sqrt t\) in the off-diagonal lower bound costs \(-(m-1)\log t/(2m)\).
At \(t=(m-1)/m\), division by \(t\) bounds the averaged squared reflected mean by
\[
 \frac{\log m}{m-1}+\frac12\log\frac m{m-1}+2h(a)
 \le \frac{2\log m+1}{m}+2h(a) \qquad(m\ge2).
\]
The two means lie in the closed disk, so the change of squared modulus is at most twice the mean of \(1-\exp(-|\log|a_{v,i}||)\).
Averaging costs at most \(2(h(a)+h(a^{-1}))=4h(a)\).
Now \(2\log m+1\le3\log(2m)\), and \(m=1\) separately gives \(1\le3\log2\).

### The rank loss and the descent

The embedded relation basis has a nonzero minor at each \(v\) and lies in the right kernel of \(W_v\).
In \(G_v\) the \(i,j\) quotient is \(y_j/y_i\), with the same degree and height as its inverse.
Every embedding of the quotient field above \(v\) occurs \([K:L(y_j/y_i)]\) times.
Each unordered pair contributes twice to (5).
For (6) the maximizing index may depend on the row.
The nonzero costs in that row involve distinct unordered pairs, so the sum of all absolute pairwise log ratios bounds them even at ties.
The squared row normalization and the base average give weight \(1/[K:\mathbb Q]\) per embedding.
Each pair therefore costs at most \(h_{ij}+h_{ji}=2h_{ij}\), with no need for a second moment of the modulus.

Cyclicity gives \(\operatorname{tr}(P_vG_v)=\|U_vP_v\|_{\rm HS}^2\).
Since \(W_vP_v=0\), orthogonal projection bounds this by \(\|U_v-W_v\|_{\rm HS}^2\).
Using \(\|P_v\|_{\rm HS}=\sqrt{k}\), Hilbert–Schmidt Cauchy–Schwarz and \(2\sqrt{k}\,a\le k+a^2\) give
\[
 k\le\mathbb E_v\|I-G_v\|_{\rm HS}^2
       +2\mathbb E_v\|U_v-W_v\|_{\rm HS}^2.
\]
This includes \(k=0\) and gives the coefficients \(12+4=16\) and \(6\) in (1).

For \(B(r)=64r^2\log(2r)\), one has \(2B(r)\le(2r)^7\) and \(\log(2x)/x\) decreases on \(x\ge2\).
If all degrees are at least \(B(r)\) and all heights at most \(H(r)=1/(16r^2)\), (1) gives \(k\le(53/64)(1-1/r)<1\).
Thus dependence forces a quotient of relative degree strictly below \(B(r)\).
For \(r\ge3\) the merged coefficient is nonzero and a vanishing proper subsum after merging would lift to one before merging.
The remaining entries retain their original height bounds, now at most \(H(r-1)\).
Over \(L'=L(y_i/y_j)\) their ratios generate the full original ratio field, even when the deleted entry was \(y_1\).
The tower law gives (2), ending with degree one for two terms.
No constant depends on the successive bases or on the heights of the new coefficients.

### Varying subfields and sparse expressions

If two distinct conjugates of \(x\) had a torsion quotient, a positive power would identify them and have smaller degree.
Thus the field theorem of C345 v277 applies with the original \(d\) and fixed \(M\).
The inverse pairs label the trace conjugates, and \([A:F]=2\) by reciprocity and \(x\ne x^{-1}\).
In the cited lattice argument every nonsingleton label block through the base point contains the unique minimal one.
A nonsingleton block of roots containing a full pair is inverse-stable by transitivity of its stabilizer.
In the independent inversion case every nonsingleton root block must contain a pair, since a double flip can invert the first root while fixing a second root on a different label.
In the oriented case the supported alternating actions force the whole selected half for points in different blocks or in the same half.
Opposite halves at different labels would force a full pair at a third label.
This accounts for both possible small fields \(J\), including \(u=1\).

For \(a\in A\setminus J\), the classification gives \(\mathbb Q(a)=F\) or \(A\).
If \(J=E\), then \([FJ:J]=[F:E]=b\).
Otherwise a generator of \(J/E\) lies outside \(F\) and still has degree two over \(F\), giving \(FJ=A\) and \([FJ:J]=d/(2u)=b\).
This proves (7) without a disjointness assumption for general extensions.
For \(s\) distinct lines in (8), \(2\le s\le r\), representatives have pairwise quotients outside \(J\), \(B(s)\le B(r)\) and \(H(s)\ge H(r)\).
The one-line case is immediate.
Grouping a relation in the resulting direct sum forces separate cancellation on every line.
For Laurent monomials the differences in each exponent have absolute value at most \(W_l\), giving the stated height sum and excluding singleton parts in a zero evaluation with nonzero coefficients.

Every nonzero power, including a negative one, generates \(A\), so distinct powers lie on different \(J\)-lines.
This proves nonvanishing within each polynomial in (9), including the monomial case.
For the combined list the count is the sum of the two support sizes even at shared exponents.
Every cross quotient has height at most \(Wh(x)+h(y)\le H(r)\).
Multiplication by \(y\ne0\) preserves distinctness within the second list.
Thus each occupied line matches exactly one term from each list, with \(y=(U_a/V_{a'})x^{a-a'}\) for the corresponding coefficients.
Two different shifts would put a nonzero power of \(x\) in \(J\).
The common shift forces a common coefficient ratio, proving equality of Laurent polynomials, also when the union has diameter zero.

Failure of that identity gives the strict inequality \(h(y)>1/(32r^2)\).
For a prime of \(A\) over a prime of \(\mathbb Q(y)\), the order of \(y\) is multiplied by \(e\) and the log norm of the prime by \(f\).
Summing over the primes above it multiplies the contribution by \([A:\mathbb Q(y)]\), just as for archimedean embeddings.
Hence the total is \(d h(y)\) even for a proper subfield.
For example, whenever the hypotheses on \(x\) hold for \(r=3,W=1\), taking \(U=X+1\) and a sufficiently large positive integer \(V\) makes the archimedean sum zero while the two support sizes differ.

### Powers, records and references

For (11) every difference of distinct support exponents is nonzero.
The corresponding power has relative degree at least \(B(r)\), so \(Wh(x)\le H(r)\) would contradict the linear dependence.
This argument needs no reciprocal hypothesis.
In the reciprocal application \([A:J]\) is \(2b\) or \(b\), and \([A:E]=2b\).
For fixed \(M\), the bound on \(u\) gives \(b\gg_M d/(\log(3d))^{212}\to\infty\).
For growing \(r\) the separate condition \(r^2\log(2r)=o(b)\) ensures \(b\ge B(r)\) eventually.
With \(W=O(d)\) and \(r=o(1/\sqrt\mu)\), one has \(r^2Wh(x)=O(r^2\mu)\to0\), contradicting (11) uniformly for the varying \(J\).

At multiplicative measure at most two the coefficient bounds give finiteness at each bounded degree, so failure of the gap forces infinitely many strict decreases of the positive minimum.
Below \(\log 2\) the minimizer is monic up to sign, has no zero root, has unit constant term and is irreducible by additivity.
Smyth's strict threshold gives reciprocity eventually.
If \(L=\mathbb Q(x^j)\subsetneq A\) for \(j>0\), all extensions of an embedding of \(L\) give the same modulus on \(x\).
Thus the unit \(\gamma=N_{A/L}x\) has positive total log measure \(\mu/[L:\mathbb Q(\gamma)]\le\mu\) at smaller degree, contradicting strict decrease even at equality.
This proves the required power condition at each such record.

For (12), vanishing of the numerator or denominator would give \(x^{n+1}=-\eta\) or \(x^{n-1}=-\eta\), impossible for \(n\ge2\) by nontorsion.
Inversion transforms the quotient to \((1+\eta x^{n+1})/(x+\eta x^n)\), equal to the original for either sign.
If \(T=T_{n,\eta}\) generated a proper subfield of \(F\), the classification would put \(T\) in \(E\).
Then \(X^{n+1}-TX^n-\eta TX+\eta\) vanishes at \(x\) and has four distinct nonzero terms even at \(n=2\).
Every nonzero power has degree \(2b\) over \(E\), eventually at least \(B(4)\) independently of \(n\).
Equation (11) forces \((n+1)h(x)>1/256\), verifying the inclusive endpoint of (12).
For \(2\le n\le Cd\) the left side is at most \((C+1/d)\mu\), uniformly tending to zero on shrinking records for each fixed \(C\).
The trace field called \(E\) in C904 v115 is \(F\) here.

I found the terminology and references appropriate at these scopes.
The reflected-root calculation supplies the method, while the candidate proves the relative estimate itself.
Mil22 supplies splitting and separability facts, with the embedding count justified locally.
Mann's order restriction concerns nondegenerate rational sums of roots of unity and is cited for comparison through the recorded Evertse attribution.
C345 v163 concerns total measure of the integral polynomial, whereas (11) uses the height of the chosen zero.
I used the existing source inspections and the cited field and record results at the interfaces below.
I did not re-audit the original external proofs or the entire earlier chain of group-theoretic results.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v271 statement](../../claims/Yin_C_G0904_v271.md#statement) | All base fields, quotients, rank deficiency, (1)–(2), both thresholds and the two-term endpoint. |
| [Finding](#finding) | [Relative phase means](../../claims/Yin_C_G0904_v271.md#phases) | (3)–(4), signed finite terms, extension weights, reflection, convergence, diagonal and phase costs. |
| [Finding](#finding) | [Rank comparison](../../claims/Yin_C_G0904_v271.md#rank) | Relation subspace, quotient multiplicities, (5)–(6), changing maxima and both constants of (1). |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0904_v271.md#descent) | Strict degree threshold, merging, proper subsums and the whole projective field in (2). |
| [Finding](#finding) | [Independent lines](../../claims/Yin_C_G0904_v271.md#lines) | Field hypotheses, (7)–(8), distinct representatives and cancellation for several Laurent variables. |
| [Finding](#finding) | [Rational substitutions](../../claims/Yin_C_G0904_v271.md#sparse) | Nonvanishing, matching of terms, common shift, strict bound and denominator ideal in (9)–(10). |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0904_v271.md#powers) | (11) over arbitrary fields, record ranges, both signs and the endpoint and uniformity of (12). |
| [Finding](#finding) | [Smy08 inspection](../literature/Smy08/Yin_U001.md#smy08-u001) | arXiv:math/0701397v2, printed pp. 322–327, recorded scope for the height conventions. |
| [Finding](#finding) | [Smy08 heights](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height, finite contributions, conjugate multiplicities and total measure. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | Kea Books 2022 and printed pagination. |
| [Finding](#finding) | [Mil22 field facts](../literature/Mil22/readme.md#finite-splitting-field) | Chapter 2, Proposition 2.7 and Definitions 2.22–2.23 and Proposition 2.24, splitting fields and separability in characteristic zero. |
| [Finding](#finding) | [C933 v4](../../claims/Yin_C_G0933_v4.md#weights) | Place formulas, field extension, product formula, products, powers and inversion only. |
| [Finding](#finding) | [C933 v4 decision](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | Selection of the place conventions and norm inputs. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Independent coverage of those weights and recorded norm and height source checks. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Section 2, p. 4, absolute prime norms and integral ideal orders versus valuations normalized at the rational prime. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | Stacks Project Tag 09E8, sum of ramification indices times residue degrees for finite separable extensions. |
| [Finding](#finding) | [C345 v277](../../claims/Yin_C_G0345_v277.md#statement) | Reciprocal unit hypotheses, block parameter bound, small fields and intermediate fields only. |
| [Finding](#finding) | [C345 v277 lattice](../../claims/Yin_C_G0345_v277.md#lattice) | Inverse pairs, blocks of roots and subfield inclusions used in (7) and (12). |
| [Finding](#finding) | [C345 v277 decision](../../claims/Yin_C_G0345_v277.md#decision-reciprocal-root-field-spectrum-reviewed) | Selected field classification and its review. |
| [Finding](#finding) | [R562 v277](Yin_R_G0562_v277.md#finding) | Independent inspection of the lattice, including the two inversion alternatives. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | Bounded measure and the uniform block and action assertions when the compression classes are singletons. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Uniqueness, block size and separate alternating actions used by the lattice theorem. |
| [Finding](#finding) | [C345 v270 decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Selection of the partition argument. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Uniform size and independent action checks, conditional there on the cited primitive action inputs. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#statement) | Dichotomy at fixed measure bound and the field degrees in the oriented case. |
| [Finding](#finding) | [C345 v274 lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Double flips or natural alternating actions supported on one block. |
| [Finding](#finding) | [C345 v274 fields](../../claims/Yin_C_G0345_v274.md#fields) | Stabilizers, inclusion in the root field and the index-two step. |
| [Finding](#finding) | [C345 v274 decision](../../claims/Yin_C_G0345_v274.md#decision-signed-orientations-relative-gap-reviewed) | Selection of the lifts and field construction. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | Independent check of the sign alternatives, canonical halves and their stabilizers. |
| [Finding](#finding) | [C345 v275](../../claims/Yin_C_G0345_v275.md#quadratic) | Initial field argument for the intersection and compositum only. |
| [Finding](#finding) | [C345 v275 decision](../../claims/Yin_C_G0345_v275.md#decision-quadratic-trace-ramification-reviewed) | Selection of the orientation tower. |
| [Finding](#finding) | [R562 v275](Yin_R_G0562_v275.md#finding) | Action of inversion on the orientation field and the quadratic base change. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict decreases, unit and reciprocal reductions, and all-power preservation on shrinking records. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record reduction in (9) of that version. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent verification of strict records and the exact norm multiplicity. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published 1971 edition, pp. 169–175, recorded proof scope and constant-function qualification. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict threshold in multiplicative measure for the irreducible monic minimizer. |
| [Finding](#finding) | [Smy71 applicability](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | The coefficient lemma endpoint does not affect the threshold used here. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), degree loss and positive measure of the norm at a degree-lowering power. |
| [Finding](#finding) | [C231 v1 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Retained norm argument and the actual relationship of its selected review. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the norm step, checked directly here for the strict-record application. |
| [Finding](#finding) | [L462 v70](../../ledger/Yin_L_G0462_v70.md#energy) | Provenance of reflection and the logarithmic kernel only. |
| [Finding](#finding) | [C345 v204](../../claims/Yin_C_G0345_v204.md#orders) | Rational, nondegenerate root-of-unity order comparison and attribution to Mann via Eve99. |
| [Finding](#finding) | [C345 v204 decision](../../claims/Yin_C_G0345_v204.md#decision-cyclotomic-resultants-reviewed) | Selected order argument for the comparison. |
| [Finding](#finding) | [R562 v204](Yin_R_G0562_v204.md#cyclotomic-resultants) | Recorded check of the attribution on Eve99 p. 3 and of the local order argument. |
| [Finding](#finding) | [C345 v163](../../claims/Yin_C_G0345_v163.md#statement) | Comparison with the support bound on the entire integral Laurent polynomial. |
| [Finding](#finding) | [C345 v163 decision](../../claims/Yin_C_G0345_v163.md#decision-polynomial-support-lower-bound-reviewed) | Scope of the selected statement for comparison only. |
| [Finding](#finding) | [C904 v115](../../claims/Yin_C_G0904_v115.md#statement) | Signed quotient, trace field notation and possible exception in a fixed linear window. |
| [Finding](#finding) | [C904 v115 decision](../../claims/Yin_C_G0904_v115.md#decision-two-quotient-fields-reviewed) | Selected scope of the earlier count, used for comparison only. |
