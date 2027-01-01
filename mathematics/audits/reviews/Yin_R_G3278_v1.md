---
author: Yin
---

# Independent review of the central omission in C1027 v1 and the finite checks in J226

## Finding

At 2027-01-01T10:39 UTC I found no mathematical gap in (2) or (3) of C1027 v1, including the finite verification in J226.
The absolute gap holds for the complete normalized symmetric sum.
For an individual noncyclotomic irreducible factor the proved lower bound depends on its degree \(d\) and on \(s=n-k\).
This finding concerns the intermediate claim only.

I performed this initial review as a separate Codex agent for Sheng Yin in a fresh context with no role in developing the proof or program.
I read the candidate first, then the code and its README, and checked the mathematical inputs with assessment histories excluded.
The fixed README displayed the author's additional checks and suggestions for reviewers alongside the results before I finished my initial assessment.
I therefore knew the suggested methods and reported values.
I derived the inequalities and computed the coefficients independently using the inversion procedure below.
I consulted the relevant project decisions and the selected C855 review only after forming my own findings.
I used the cited local source inspections at their recorded depth and received no proposer dialogue or separate defense.

The following SHA-256 values identify the complete working files inspected.

| Input | SHA-256 |
| --- | --- |
| C1027 v1 | `5de9a7d7ae8c3193509dcf537ea5a23e3450d04879f847080d46c2ef9a9a316d` |
| J226 README | `ecfacdd7c0a0282eb39e3c67a917d1af176a6b21ecf6ebeaddb78217f7963776` |
| J226 check.py | `0fc485424e628d3d24673058510f414e1d0ca8718d0854d21b6df6f0ab34560a` |

### Polynomial and measure

For \(1\le k\le n\), the least allowed sum \(l=\binom{k}{2}\) and its reflection \(2nk-l\) each occur once.
Reflection gives reciprocity at degree \(2nk-2l=k(2n-k+1)\), and counting subsets gives nonnegative integer coefficients with both endpoints one.
Complementation subtracts the sum from \(2n^2\), so subtracting the complementary minimum \(2n^2-2nk+l\) gives the reversed normalized exponents.
This includes \(k=n\), where the mean coefficient is at least \(2^n/(n(n+1)+1)\).
The two blocks for \(k=1\) give the claimed cyclotomic product even at \(n=1\).
For \(n=k=2\) the pair sums are \(1,3,4,4,5,7\).
The resulting cubic in \(z+z^{-1}\) has local minimum \(2-(4/3)\sqrt{2/3}>0\) at the positive critical point and a positive local maximum.
Its nonreal roots give reciprocal pairs off the circle.

I used Haar probability and the natural logarithm from Den09.
After stripping zeros at zero, Hay59 gives the interior correction with positive sign and integrable boundary logarithms.
Substitution of the constant coefficient as the leading coefficient times the signed product of the remaining roots gives the exterior sum with \(\log|A|\) and multiplicities.
In particular, each interior root contributes its full \(-\log|\beta|\) in (1) for this family because the constant coefficient is one.
Products add measures, and both \(z^i\) and \(1-z^i\) have zero measure for every positive integer \(i\).

The two ratios in the Gaussian recurrence have numerators \(1-z^{N-k}\) and \(1-z^k\) over \(1-z^N\).
Weighting the second by \(z^{N-k}\) gives sum one, exactly the contribution rule for omitting or including \(N-1\) after normalization.
The endpoint values are one.
Cancelling the omitted factor as a formal series in \(Y\) shifts term \(j\) by \(nj+\binom{k-j}{2}-l=js+j(j+1)/2\).
Successive ratios at \(N=2n+1\) have denominator exponents \(N-k+1+\ell=2s+k+2+\ell\).
This gives (5) with no poles or loss of zeros in the open disk since the polynomial divisor has only roots of unity.

### Annulus and actual factor degree

On \(|z|^{s+1}\le1/5\) each denominator is at least \(24/25\) in modulus and the monomial supplies at least \(j(s+1)\) powers.
The tail is at most \(\sum_{j\ge1}(5/12)^j=5/7<1\).
This excludes equality at the inner radius, and reciprocity excludes equality at the outer radius.
The roots are units, and a monic irreducible noncyclotomic factor has all \(d\) conjugates among these roots with none torsion.
I checked the selected C855 v2 part A at (SC16)–(SC20) against R1086 v1.
For a unit all finite place contributions vanish and a complex place accounts for both embeddings.
In the norm descent the square sum changes by \(e/f\) and the degree by \(1/(ef)\), giving the factor \(1/f^2\) for the square of the raw norm.
The selected finding covers the reciprocal endpoint by (SC15) and the nonreciprocal endpoint by the accepted Smyth bound together with Cauchy–Schwarz.
Writing \(u_i\) for the logarithmic moduli of the conjugates, the input at the original degree is \(d\sum u_i^2\ge1/10\).
The norm gives \(\sum u_i=0\), hence \(\sum |u_i|=2m(Q)\), and the annulus gives \(d\sum u_i^2\le 2d\,m(Q)\log(5)/(s+1)\).
This proves (3) without imposing reciprocity or stability under powers on \(Q\).
I reused the reviewed raw bound at this interface and did not repeat the underlying capacity proof.

### Bounded parameters

For \(k\le K\) the multiplier in the proof leaves \(k-j\) numerator binomials and \(j\) uncancelled multiplier binomials in term \(j\) of (4).
The nonzero integer product has at most \((K+1)2^K\) terms and unchanged measure, exactly within DS17.
Thus any putative positive sequence tending to zero has \(k\to\infty\).

For bounded \(s\) one can fix a nonnegative integer value on a subsequence.
The distinct positive exponents within each list give the product bound \(\prod_{i\ge1}(1+r^i)/(1-r^i)\) on \(|z|\le r<1\), finite since \(\sum r^i<\infty\).
The remaining monomials are summable there and each fixed product tends to one.
If \(F_s\) were zero-free, the primitive of \(F_s'/F_s\) vanishing at zero would be its analytic logarithm \(g\).
On \(|z|=r=e^{-1/(4N)}\), the geometric majorant gives \(\Re g\le M_N\) since \(1/(1-e^{-x})\le1+1/x\).
The \(N\)-th Fourier coefficient of the nonnegative deficit has modulus \(r^N|[z^N]g|/2\) and is bounded by its mean \(M_N\).
I checked the rational exponential tail bound and the degree-eight partial sum in (7), giving \(2e^{1/4}\log101<12\).

For \(N=12(s+1)+5\) the separation from the largest degree with \(j\le11\) is \(s-49\), and the first possible degree with \(j\ge13\) exceeds \(N\) by \(s-4\).
Both are positive from \(s=50\) onward.
The degree bound on products follows by adding the nonnegative cross terms in the binomial coefficient of a sum.
In the logarithm at \(z^5\), five linear terms or two linear terms and a cubic contribute, giving \(\binom64/5-\binom72=-18\) at \(u^{12}\).
The finite calculation below covers \(s=0,\ldots,49\) via \(L_N=N[z^N]g\).
In both ranges (7) fails, forcing an interior zero.
A small closed disk around that zero has maximum modulus \(R<1\) and a positive boundary minimum for \(|F_s|\).
Uniform convergence and the strict disk comparison then yield \(m(P_{n,k})\ge-\log R\) eventually on the subsequence.

### Uniform blocks, phases and disk images

With both parameters tending to infinity, I checked the block multiplier including its sign.
The sign reverses and the triangular exponent changes by \(qj+q(q+1)/2\), divisible by the odd period \(q\), and the complete products give \(1-v^q\) and \(1-w^{2q}v^q\).
The identity also holds for a zero numerator.
The exact slacks \(1-2r_q^q-r_q^{2q}\) are \(396023591/15625000000\) and \(2100551/60466176\) for \(q=3,5\).
Consequently the geometric sum converges and neither denominator factor in (11) vanishes.

For the finite sum, a step \(j\mapsto j+q\le k\) uses polynomial arguments \(z^{k-j}\) and \(z^{2s+k+2+j}\) bounded by one and \(r_q^2\) in modulus.
Convergence of the finitely many coefficients as \(z\to\zeta\) gives uniform convergence for arguments of modulus at most one, even for negative powers of \(z\) since \(\zeta\ne0\).
The strict slacks absorb both errors in the same bound \(\rho<1\).
Bounding the first term of each residue class by \(C_q\) controls the final incomplete block even when \(k-\ell\) stays small.
This supplies a summable majorant independent of the branch and of both growing parameters in the stated neighborhood.

For \(k/s\to\lambda<\infty\), the two powers on a branch tend to \(e^u\) and \(\eta e^{\lambda u}\) uniformly on the fixed disk when the phase pair tends to the chosen pair.
At infinite slope, \(\exp((k/s)\max_K\Re u)\to0\) independently of \(\eta_j\).
The remaining fixed powers tend to the indicated powers of \(\zeta\), so the majorant gives uniform convergence to (10).
The limit tends to one along the negative real axis, including at \(\lambda=0\).
Its zeros are isolated, so the disk can have radius less than \(\pi\), positive boundary minimum and closure in \(\Re u<\log r_q\).
If no fixed neighborhood worked eventually, shrinking the neighborhoods and taking successive later members of the subsequence would give failing branches converging in the required phases.
This would contradict the uniform convergence on that disk.

For a finite slope the character mean is exactly the indicator of \(s\mid A+Bk\).
When \(B=0\) and \(A\ne0\) it eventually vanishes.
For \(B\ne0\) infinitely many hits force eventual constancy of the integers along those hits, hence \(B\lambda\in\mathbb Z\) and \(B(bk-as)=-bA\) there.
This rules out hits persisting for any nonzero character at an irrational slope or a rational slope with divergent absolute discrepancy.
The latter case includes \(\lambda=0\) because \(k\to\infty\).
For continuous tests the product of the two kernels in C904 v276 has integral one and vanishing mass off any neighborhood of the identity by the geometric sum.
Uniform continuity gives uniform approximation, and a nonnegative test bounded by one and supported in the neighborhood with positive integral gives the required lower density.

If the absolute discrepancy fails to diverge at a rational slope, a bounded subsequence of the integer discrepancies has a constant subsequence \(bk-as=c\) with \(a\ge1\).
The identity \(\eta_j^b=\xi_j^c\) passes to limits, giving the necessary relation \(\eta^b=\zeta^c\).
For a fixed argument \(2\pi x\) of \(\zeta\), the residues of \(aj\) modulo \(b\) run over all classes, so one residue of \(j\) realizes any allowed value at \(x\).
Using an interval about \(x\) gives limiting proportion equal to its length divided by \(b\), also with a one-sided interval at zero.
This works for \(b=1\) and either sign of \(c\), including zero.
At infinite slope the equally spaced first coordinates suffice.

The strict comparison gives at least one zero on each selected branch.
Equality of two images first gives \(e^u=e^{u'}\) by taking \(s\)-th powers.
The disk has diameter less than \(2\pi\), forcing \(u=u'\), after which the two indices agree modulo \(s\) and hence agree in the chosen range.
Thus at least \(\kappa s\) distinct roots each contribute more than \(\log(1/r_q)/s\).
The neighborhood, disk and positive \(\kappa\) can be fixed after subsequence extraction, which suffices to contradict convergence to zero.

### Third and fifth roots

Expansion in \(v\) using \(1+\omega+\omega^2=0\) gives (14), with linear coefficient \(\omega w(1+w)^2\) and quadratic coefficient \(\omega^2 w^2 f_2(w)\).
In the lower half of the unit disk, \(\Im(w+w^{-1})>0\), excluding zeros of \(f_2\) there.
The real diameter has none either.
The two solutions of \(w+w^{-1}=\omega\) are reciprocal and off the circle, and the interior solution lies below the real axis.
The decreasing function \(t^{-1}-t\) at \(37/50\) equals \(1131/1850<\sqrt3/2\), placing that solution strictly inside the required radius.
It handles \(V=0\).
With free phases, \(|R(w)|-|w|^p\) changes sign along the segment, and \(\eta=R(w)e^{-pu}\) at an interior crossing has modulus one.

For prescribed phases and finite \(p\ge6\), the branch \(w^p=\exp(p\log w)\) with \(-\pi<\arg w<0\) extends continuously over the diameter including zero.
On the arc, minimizing the squared ratio in (15) over the common nonnegative square gives the stated lower bound because \(0\le y<\sqrt3/2\).
I checked \(247/1473>1/6>(37/50)^6\), while \(|R|=1\) on the diameter.
The homotopy therefore has no boundary zero, compactness gives closedness, and strict comparison on small interior disks gives openness even at a multiple zero.
Only those interior disks require holomorphy across their boundaries.
For \(a=b=c=1\), substitution gives exactly \((1-\omega w^2)(1-\omega w)(1+\omega^2w^3)\), so the fifth-root test must cover this relation.

For \(1<h/b\le6\), the degree in summand \(j\) of (16) is at most \(4(h+b)-bj\), and \(D(0)=1\).
A root with \(|t_0|^b<5/6\) is nonzero and \(u=b\log t_0\) gives \(e^u=t_0^b\) and \(V(u)=\psi t_0^a\) for any logarithm.
If no allowed pair works, each inverse root satisfies \(|\gamma_i|\le(6/5)^{1/b}\), including the equality case.
The negative power sum for \(L_{Jb}\) gives (17) even if the degree drops to zero.
Every monomial in the formal logarithm satisfies \(0\le e\le d\) in the notation of (18), since multiplication preserves this inequality and positive \(w\)-degree makes the expansion locally finite.
Coprimality in \(bd+ae=Jb\) forces \(e=b\ell\) with \(h\ell\le J\).
Thus the coefficient depends on \(\psi\) through \(\zeta^c\) alone.
This justifies reducing even negative \(c\) modulo five and evaluating at one lift \(Q^b=\zeta\) for each primitive root, including when five divides \(b\).
For \(h>10\) and \(J=10\) only \(\ell=0\) survives and differentiating the substitution restores precisely \(b\).
The degree bound is at most \(28b\), so that common scale cancels in the squared comparison.

### Reproduction and independent coefficient verification

After inspecting the script and verifying its hash, I ran the following command at the repository root.

~~~text
python -X utf8 -B mathematics/computations/programs/Yin_J_G0226/check.py
~~~

It exited successfully and reproduced all six output lines in J226.
The script expands each binomial by adding a sign-reversed shifted copy.
Its row at \(n\) adds the degree-\(n\) terms weighted by \(n\) and subtracts the cyclic convolution of \(A_d\) with the row at \(n-d\) for each \(0<d<n\).
This is coefficient comparison in \(A L=tA'\), including collisions of terms.
The constant row of \(L\) is zero.
The increasing exponents in \(F_s\) justify the stopping point, and the loops cover exactly the indicated coprime pairs and residues.
The integer tests are exact and use no numerical root approximation.

I also computed all coefficients in memory by direct multiplication and Newton inversion using Python integers.
For target \(N\) and order \(m\), I stored coefficients by pairs \((i,e)\) for \(t^iQ^e\).
I multiplied by convolution, adding the first indices, discarding degrees at or above the current truncation order and reducing the sum of the second indices modulo \(m\).
For \(F_s\) I used \(m=1\) and exponents \(j(2s+1+j)/2\) through \(N\).
For the reduced large case I used \(m=5\) and \(1-Qt+Q^3t^2-Qt^3+t^4\).
For each small case I multiplied the four binomials of (11) over \(\mathbb Z[Q]/(Q^{5b}-1)\), using powers \(c-bi\) for \(0\le i<j\) and \(c+bi\) for \(j+2\le i\le5\), with respective \(t\)-degrees \(a\) and \(a+2b\).
I included the initial monomial \((-1)^jt^{bj}Q^{b\binom{j+1}2}\) in each product and added the five products.

Starting with \(V=1\) correct modulo \(t\), I replaced \(V\) by \(V(2-AV)\) modulo \(t^{\min(2l,N+1)}\) at precision \(t^l\).
The residual squares since \(1-AV(2-AV)=(1-AV)^2\).
I checked \(AV=1\) through degree \(N\), formed \(L=(tA')V\) by multiplication and checked \(AL=tA'\) through the same degree.
I compared the independent results with the inspected script's functions only after computing the vectors.
All 50 scalar coefficients, the reduced vector and all 135 full cyclic vectors agreed entry by entry.

For \(0\le s<50\) I used \(N=12s+17\) with \(19,44,78,114\) at \(s=0,1,5,8\).
All satisfy \(1\le N\le25(s+1)\), and the minimum of \(|L_N|-12N\) is \(18\) at \(s=0,N=19,L_N=246\).
For the fifth roots I evaluated \(S\) independently as \(\sum_{i<j}(x_i-x_j)^2\), equal to (19) by expansion and character orthogonality.
At \(J=10\) the vector is \((-159,35,-30,95,55)\), with \(S=197264\) and \(5^{20}S-4\cdot28^2\,6^{20}=7346848167118757264>0\).

For \(J=30\) I generated distinct reduced fractions \(a/b\) from positive pairs with \(a+b\le10\) and \(a\le5b\).
The counts for \(h=2,\ldots,10\) were \(1,2,2,4,2,5,3,5,3\), giving 27 pairs.
For each \(c=0,\ldots,4\) I checked zero entries away from multiples of \(b\) at \(N=30b\) and \(5^{60}S>4[4(h+b)]^2\,6^{60}\).
The minimum \(32374516126\) occurs at \((h,b,c)=(2,1,1)\) with vector \((4158348,4136750,4073105,4064465,4107320)\).
I also checked \(5^{60}\cdot32374516126>4\cdot76^2\,6^{60}\).
In both ranges (17) would imply \(5^{2J}S\le4D^2 6^{2J}\) with \(D=28\) after scaling in the large case and \(D=4(h+b)\) in the small case.
Hence at least one allowed pair gives the required strict interior zero, including at the overlap \(h=6b\).

### Source evidence and scope

The cited units support the external inputs at their stated editions.
Den09 supplies the convention, and the one-variable formula follows using Hay59 (1.2) with the boundary treatment recorded there.
The electronic display issue in Hay59 does not affect that centered formula.
I accepted the univariate consequence of DS17 Theorem 2 at the recorded statement and selected proof inspection, including the direct monomial case.
I accepted Sha23 Corollary 7.44 with its multiplicity convention in each of the three strict comparisons.
I used the existing source evidence without a fresh inspection of the original works, the foundations cited by DS17 or the proof of the argument principle.
I checked the finite Gaussian identity and the trigonometric kernel approximation directly against the local passages in L457 and C904.
The supplied passages identify these local derivations and leave external attribution of the finite \(q\)-binomial identity and Fejér approximation unverified here.

The cases exhaust the possible subsequences and prove existence of an absolute gap without an explicit value.
The disjoint disks control the total mass and do not determine the share of a given factor.
By (3), a factor sequence of positive measure tending to zero requires \(d/(s+1)\to\infty\).
This review makes no inference from the family to arbitrary integer polynomials and gives no Task verdict.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1027 v1 context](../../claims/Yin_C_G1027_v1.md#origin) | I checked the support comparison with the adjacent Gaussian calculation as context only. |
| [Finding](#finding) | [C1027 v1 statement](../../claims/Yin_C_G1027_v1.md#statement) | I checked all parameters, the normalization, complementation and both conclusions (2) and (3). |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_G1027_v1.md#quotient) | I verified the extreme exponents, the examples and the two expansions (4) and (5) with their zero multiplicities. |
| [Finding](#finding) | [Factors](../../claims/Yin_C_G1027_v1.md#factors) | I checked strict annular exclusion and the unit estimate at the actual degree of each irreducible factor. |
| [Finding](#finding) | [Bounded parameters](../../claims/Yin_C_G1027_v1.md#fixed) | I checked sparse support, compact convergence, the logarithm bound, both coefficient ranges and the interior zero comparison. |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G1027_v1.md#blocks) | I verified the multiplier, nonvanishing denominators and a uniform bound through the incomplete block. |
| [Finding](#finding) | [Branches](../../claims/Yin_C_G1027_v1.md#branches) | I checked the limit, the fixed neighborhood argument, injectivity across disks and the mass estimate (12). |
| [Finding](#finding) | [Phases](../../claims/Yin_C_G1027_v1.md#phases) | I checked all slope limits, the character averages and the necessary and sufficient relation for a fixed discrepancy. |
| [Finding](#finding) | [Third roots](../../claims/Yin_C_G1027_v1.md#third) | I checked (14), the free phase choice, the prescribed phase homotopy and the exceptional relation. |
| [Finding](#finding) | [Fifth roots](../../claims/Yin_C_G1027_v1.md#fifth) | I verified the lift to the logarithm, the inverse root bound and the support restriction (18). |
| [Finding](#finding) | [Finite inequalities](../../claims/Yin_C_G1027_v1.md#counts) | I checked the four primitive evaluations, both degree bounds, all coefficient tests and the strict contradiction. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G1027_v1.md#conclusion) | I checked subsequence exhaustion, the existential gap and the limits on factor and general conclusions. |
| [Finding](#finding) | [J226 question](../../computations/programs/Yin_J_G0226/readme.md#statement) | I checked both finite ranges, the exceptional indices, orders and target coefficients against the analytic reduction. |
| [Finding](#finding) | [J226 files](../../computations/programs/Yin_J_G0226/readme.md#files) | I verified the triple representation and cyclic interpretation of the native program. |
| [Finding](#finding) | [J226 check.py](../../computations/programs/Yin_J_G0226/check.py) | I inspected and ran the exact hashed program and compared individual scalar and cyclic outputs against direct inversion. |
| [Finding](#finding) | [J226 run](../../computations/programs/Yin_J_G0226/readme.md#run) | I reproduced the stated command from the repository root with all parameters in the script. |
| [Finding](#finding) | [J226 results](../../computations/programs/Yin_J_G0226/readme.md#results) | I verified the six printed lines, the extrema, the reduced vector and the finite limits of the computation. |
| [Finding](#finding) | [L457 v3 recurrence](../../ledger/Yin_L_G0457_v3.md#gaussian-finite-cancellation) | I checked the finite product, recurrence, endpoint values and cyclotomic property used in (4) and (5). |
| [Finding](#finding) | [L457 v3 comparison](../../ledger/Yin_L_G0457_v3.md#gaussian-eight-term-full-cost) | I checked the eight-term identity (5)–(7) for the adjacent difference as background. |
| [Finding](#finding) | [C855 v2 part A](../../claims/Yin_C_G0855_v2.md#statement) | I checked applicability of the universal raw square norm bound to nontorsion units at the actual degree. |
| [Finding](#finding) | [C855 v2 unit normalization](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked (SC16)–(SC17) with both embeddings of every complex place. |
| [Finding](#finding) | [C855 v2 norm descent](../../claims/Yin_C_G0855_v2.md#the-exact-square-norm-change-in-c231s-descent) | I checked the degree and embedding factors in (SC18)–(SC19). |
| [Finding](#finding) | [C855 v2 endpoints](../../claims/Yin_C_G0855_v2.md#reciprocal-and-nonreciprocal-endpoints) | I checked the two endpoint alternatives yielding (SC20) at the reviewed input scope. |
| [Finding](#finding) | [C855 v2 decision](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | I verified the selection of part A and the supporting argument and review at this version. |
| [Finding](#finding) | [R1086 v1 evidence](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the actual review coverage for the raw unit bound and its descent at the original degree. |
| [Finding](#finding) | [C904 v276 approximation](../../claims/Yin_C_G0904_v276.md#moving) | I checked only the positive kernel approximation of continuous functions on the torus. |
| [Finding](#finding) | [Den09 U001 convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm in arXiv 0905.0604v1, section 1, pages 1–2. |
| [Finding](#finding) | [Den09 U001 deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the root sum including the leading coefficient and roots at zero. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula (1.2) and boundary zero treatment in the TIFR electronic edition, Part I, section 1.2, pages 3–4. |
| [Finding](#finding) | [DS17 U001](../literature/DS17/Yin_U001.md#ds17-u001) | I checked Theorem 2 of arXiv 1606.04376v2, page 2, at the univariate fixed support scope with the recorded section 4 limits. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict disk form and multiplicity convention of Corollary 7.44 in the Princeton notes of 14 May 2023, pages 83–84. |
