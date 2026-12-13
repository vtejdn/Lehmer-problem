---
author: Yin
---

# Independent review of the smooth Fourier prefix and the two prime cutoffs

<a id="finding"></a>
## Whole-proof finding

**Pass for (1)–(3) of [Yin_C_G0147_v210](../../claims/Yin_C_G0147_v210.md#statement), including all intermediate estimates.**
At 2026-12-12T21:03 UTC I found no mathematical gap or unresolved proof input at this scope.
The finding supports adoption of this conditional prefix result.
It makes no Claim decision and supplies no completion finding for [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

Yin is the human record author.
I reviewed as a separate Codex agent with no role in the development or repair and no discussion with the proposer.
I received the fixed target and checking instructions without prior verdicts.
I first reconstructed the mathematics of the available text, the required dependency arguments and the source applications.
Only after forming findings did I compare the relevant portions of [R1162](Yin_R_G1162_v1.md#finding), [R1383](Yin_R_G1383_v1.md#finding), [R1387](Yin_R_G1387_v1.md#finding), [R1472](Yin_R_G1472_v1.md#finding) and [R1517](Yin_R_G1517_v1.md#finding).
No earlier verdict supplies a premise.

The working copy initially read had SHA-256 `07D4C327671DE10FC8137511AC165EC79112A23B3B3B134FB2C2AA821B246402`.
I then isolated the candidate's file changes in the project edit history without viewing proposer dialogue or development summaries.
Reversing the sole wording difference in memory gave the assigned 20,319 bytes with verified SHA-256 `C3572A986B0B40744D9156FFD0F10308999071E3BC726EA1C36733D032FB5CE0`.
I read that exact text through the end.
Line 182 of the assigned text has “(2)'s coefficient formula” where the working copy has “the coefficient formula in (2)”.
The wording change preserves the Parseval step and all mathematical inputs.
The bindings cover the assigned revision and apply equally to this verified wording variant.
They do not extend to subsequent substantive changes.

### Normalization and the analytic primitive

I checked [Den09, p. 1](../../literature/pdf/Den09.pdf#page=1) and the [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure).
The integral uses probability Haar measure and natural logarithms without degree normalization.
For \(T(0)=1\) write \(T=\prod(1-\lambda z)\).
Each factor contributes \(\log^+|\lambda|\), by reflection for \(|\lambda|>1\) and mean zero for the remaining logarithms.
Thus \(0\le m(P),m(Q)\le\mu\).
Repeated and shared circle zeros cause only integrable logarithms in the almost everywhere difference defining \(G\).
Empty products are allowed.

Inverting a unit series of constant one over the integers and matching the coefficient \(-a_n\) of each successive factor gives precisely the formal expansion used from [v198](../../claims/Yin_C_G0147_v198.md#gap).
There are \(t\) positive occupied indices through \(N\ge t\), with no upper bound required on \(N\).
The zero-constant logarithm respects agreement through order \(N\).
Consequently \(\ell=-\log F\) agrees through that order with \(E\), whose full Taylor series has coefficients \(Ja\) by the absolutely convergent logarithm expansions inside the disk.
Every use of \(\ell\) is local at zero.
Real coefficients, the missing constant and real even \(\chi\) give the coefficients in (2) at both signs without an extra factor of two, including exact positive-index agreement through \(N/2\).

In [the reflection argument](../../claims/Yin_C_G0917_v5.md#coefficient) the ratio for \(|\lambda|>1\) has poles outside the closed disk and boundary modulus \(|\lambda|\).
This factorwise argument needs neither equal degrees nor root matching.
The maximum principle and \(D(0)=1\) give (4) since the squared boundary distance to one is \(e^{2\mu}-1\) in mean and the fourth moment is at most \((1+e^\mu)^2(e^{2\mu}-1)\).
The same reasoning applies separately to \(B_P,B_Q\).
For a reflected parameter \(|w_0|\le1\), the logarithm coefficients \(-w_0^k/k\) are square summable, so radial convergence in \(L^2\) identifies the boundary real part even at unit modulus, as in [v130](../../claims/Yin_C_G0147_v130.md#coordinates).
Hence \(\Re g\) extends \(-G+m(P)-m(Q)\) by Poisson integration, with zero mean and first absolute moment at most \(\|G\|_1+\mu\).
Taking positive Fourier coefficients gives \(g_n=2\widehat w(n)\) for \(n>0\).

The two integrals for the positive and negative parts have equal real constants at zero and difference \(g\).
Each nonzero integral lies in the open right half-plane, so the argument of its \(2/3\) power has absolute value at most \(\pi/3\).
The mean value identity gives the factor two in (5) before subadditivity, also valid for a zero part.
Differentiating \(\ell=g+\log B_Q-\log B_P\) near zero verifies both signs in (6).
The middle expression extends analytically and has a unique primitive with zero constant.

For (7) I checked the [v198 block argument](../../claims/Yin_C_G0147_v198.md#block) with the changed sign and wider support.
For sampling at scale \(m\ge1\), the sum of absolute second differences is bounded by the variation of the first derivative divided by \(m\), by integrating its increments over consecutive sampling intervals.
Thus the kernel is \(O(\min(m,1/(m\|x\|_{\mathbb T}^2)))\), of uniformly bounded first absolute moment.
This covers the corner of \(s_+\eta(s)\) and the smooth extension of \(\phi(s)/s\).
The analytic factors of \(zV'/m\) need only coefficients through \(2m\).
The first two products after cutting are uniformly bounded, and the third has \(L^1\) norm \(O(H)\) by applying \(s_+\eta(s)\) to \(2w\) and bounding the cut \(D\) in supremum norm.
The last multiplier cancels \(n/m\).
A fixed test equal to one at \(1\) then bounds every \(|V_n|\) by \(O(H)\).
No fixed-length limiting assertion from v198 is used for a growing prefix.

### Hardy estimates and the whole smooth prefix

I accept the upper estimate (8) from [Pau16](https://doi.org/10.1016/j.jfa.2015.10.009), (1.1), Theorem 1.3 and §5.1, pp. 135–137 and 148–149.
I checked the journal text against [arXiv:1312.0727v1](https://arxiv.org/pdf/1312.0727#page=1), pp. 1–3, the maximal and area statements A and B on pp. 5–6 and [the sufficiency calculation](https://arxiv.org/pdf/1312.0727#page=12) on pp. 12–13.
In dimension one \(RW(tz)\,dt/t=zW'(tz)\,dt\), and the sphere measure has mass one.
The source operator annihilates constant symbols.
Here \(W(0)=0\), as is the primitive at zero, so the area comparisons have the required normalization.
The area function of the primitive is bounded by the admissible maximal function of \(U\) times the area function of \(W\).
Taking the \(q\)-th power and applying Hölder with \(p/q,s/q>1\) gives the upper estimate after taking the \(q\)-th root.
This verifies the uniform constant for \(1/s=1/q-1/p\), including \(q<1\).
I used no converse or lower bound for symbols with nonzero constant.

For (9) the triple \((p,s,q)=(2,2/3,1/2)\) gives Hölder exponents \(4,4/3\).
The primitive of \((D-1)g'\) costs \(O(\sqrt\mu H)\) by (4) and (5).
For \(B_P(B_Q-1)'\) and \(-B_Q(B_P-1)'\) each undifferentiated factor has bounded \(H^2\) norm and each symbol has \(H^{2/3}\) norm \(O(\sqrt\mu)\) by probability normalization.
Adding the three half powers and squaring preserves the order since \(H\ge1\).
For (10), differentiation loses one order of germ agreement, multiplication by \(D\) loses none and integration restores it.
Thus \(V-E\) agrees through \(N\) with the primitive of \((D-1)E'\).
The identity
\[
 |1-r e(x)|^2=(1-r)^2+4r\sin^2(\pi x)
\]
bounds the logarithmic modulus in absolute value by \(O(1+|\log\|x\|_{\mathbb T}|)\) for \(r\ge1/2\).
The argument is bounded, smaller radii pose no singularity and replacing \(z\) by \(z^m\) replaces the radius by \(r^m\) with unchanged angular measure.
This gives \(O(tA)\) in \(H^4\).
The second triple \((4,4,2)\) has Hölder exponents \(2,2\), so (4), (8) and Parseval give (10) on exactly the required coefficients.
Both errors vanish when \(\mu=0\).

The divisor inverse follows by summing \(d^{-1}\sum_{j\mid d}\mu_{\rm M}(j)\) against \(a_{n/d}\).
The full positive sequence \(Ja\) has norm at most \(2tA\) in \(\ell^2\), since \(\sum_{d\ge1}d^{-2}<4\).
For fixed \(n\), the distinct indices \(n/d\) and \(\sum_{d>t^4}d^{-2}\le t^{-4}\) give the inverse tail \(2A/t\).
The short part costs \(O((1+4\log t)(H+\mu^{1/4}tA))\) by (7) and (10).
Since \(e^{L/32}/2\le t\le e^{L/32}\) eventually, the coefficient to absorb is \(O(Le^{-7L/32}+t^{-1})=o(1)\).
This gives \(A\ll HL\) with \(HL\le L^2\) and error \(O(L^2e^{-7L/32})\) in (10).
For (11) a sublist contributes at most \(A\sqrt s(1+4\log t)+sA/t^2\) by summing the short dilations and then individual tails, including \(s=0\).
Parseval now costs at most \(\sqrt2\) for both signs in (2).

I checked and accept [PRW22, §2, (2.4) and Theorem A](https://link.springer.com/article/10.1007/s12220-022-00888-1) at statement scope.
The Hadamard multiplier uses \(k/N\) for every positive integer \(N\).
The shifted symbol has support in \([1,3]\), fixed supremum and third derivative bounds, and \(3/2>1\).
At index \(2N+n\) its value is exactly \(\chi(n/N)\).
Multiplication by \(z^{2N}\) is isometric because the increasing radial means converge to their supremum and the monomial weight tends to one.
Thus (9) survives this cutoff with no dependence on \(N\).

The exceptional set has measure \(O(\mu^{1/4}\sqrt H)\) by integrating the half power at threshold one.
Cauchy–Schwarz with \(2tA\) bounds its contribution by \(O(L^{9/4}e^{-3L/32})\).
Off the set, (10) controls the entire smoothed difference \(S_N(E-V)\) in \(L^2\), and \(\Re S_Ng=S_N w\) by the real even multiplier and zero mean.
Its \(L^1\) cost is \(O(H)\) by the kernel estimate.
This proves the first moment in (2), including \(N/2<|n|\le N\), without an \(L^1\) bound for analytic projection.

### Occupation at every integer scale

For \(m\le N\) each occupied \(n\in(m/2,m]\) contributes just its first harmonic through \(m\), with weight one.
An index exactly at \(m/2\) belongs to the earlier list.
By (10) and (11) the error on the entire half-line through \(m\) costs \(O(A\sqrt s L)+o(1)\), zero at nonpositive indices.
This implies (12) even for \(s=0\) and needs no comparison with \(E\) above \(N\).

I checked the construction in [JKS24, arXiv:2303.10919v2, pp. 11–13](../../literature/pdf/JKS24.pdf#page=11), Notation 2.7 and Lemmas 2.8–2.11.
It supplies the method of damping by later blocks.
The series printed in Lemma 2.11(1) has \(i\pi\) in the phase where Notation 2.7 uses \(2i\pi\).
The local proof uses \(e(nx)\) throughout and establishes its own reversed spectral assertion, so this discrepancy has no effect.

Write \(B_j=b^{(j)}\) for the block size.
The signed averages have supremum at most one and squared norm \(1/B_j\).
Doubling the negative coefficients of their absolute values while keeping the mean gives real part \(|P_j|\) and squared norm at most \(2/B_j\) by conjugate symmetry.
Poisson means preserve nonnegative real part and nonpositive spectrum.
Their absolutely convergent series can be exponentiated with that spectrum, and \(L^2\) convergence passes it to \(T_j\) since the derivative of \(\exp(-z)\) has modulus at most one on the convex right half-plane.
Hence
\[
 \|T_j-1\|_2\le \sqrt{2/B_{j+1}}/(1-D_0^{-1/2})
\]
when there is a later block, and the final difference is zero.
The inequality for \(x\in[0,1]\) follows by concavity of \(1-e^{-x}\), and telescoping gives the stated \(1/(1-e^{-1})\) bound.

Pairing against \(P_j\) averages the integer magnitudes, at least one, up to \(O(L^4/\sqrt{D_0})=O(L^{-2})\).
The spectrum of \(P_j(T_j-1)\) ends at or below \(\max I_j\).
Through that endpoint the number of main terms is at most \(\sum_{k=0}^j B_k\le2B_j\).
By (12) the correction therefore costs
\[
 O(A/\sqrt{D_0}+L^4/D_0)=O(L^{-4}+L^{-8}).
\]
These estimates hold per block uniformly, including \(m=N\), so each full block gives at least \(1/2\) for large \(L\).
Equation (7) bounds \(r\) by \(O(H)\).
Allowing the unfinished block gives \((1+t_m)/(1+s)\le1+2D_0^{r+1}\), hence (1) since \(H\ge1\).
This also covers no full block and the empty octave.
The six integer halvings end at \(\lfloor N/64\rfloor\) and telescope the logarithms exactly.
The resulting lower bound can be vacuous when \(H\log L\) is large compared with \(\log t\).

### First sieve and individual witnesses

I verified [Ked07, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) against [the source unit](../literature/Ked07/Yin_U001.md#siegel-walfisz).
I accept just modulus one, \(A=3\) in the source notation and \(\epsilon=1\).
In \(\pi(Z)/Z+\int_2^Z\pi(x)x^{-2}\,dx\), the integrated error is bounded by a constant times \(\int_2^\infty dx/(x\log^3 x)\).
The logarithmic integral main term gives \(\log\log Z+O(1)\) by parts.
This verifies the [v134 prime sum](../../claims/Yin_C_G0147_v134.md#divisibility) with leading coefficient one.
Since \(\prod_{p\le Z}(1+1/p)\le\exp(\sum_{p\le Z}1/p)\), isometry of integer dilations gives the claimed \(O(\log(2Z))\) bound on both operator norms, enlarging the constant for bounded \(Z\).

Expanding the product in \(K_Z\) uses squarefree \(j\) with weight \(\mu_{\rm M}(j)/j\).
At \(0<|n|\le N/2\) every contributing \(n/j\) is still in the plateau.
For total harmonic order \(d\mid |n|\) the weight is \(d^{-1}\sum_{j\mid\gcd(d,\prod_{p\le Z}p)}\mu_{\rm M}(j)\).
This proves (13) even if \(n/d\) shares small primes with the filter.
The constant remains zero.
For \(Z=t^4\), the second cutoff vanishes beyond \(N/2\), so all its nonzero terms are covered by (13).
The discarded higher harmonics have total \(\ell^2\) norm at most \(\sqrt2\,tA/t^2\) by the individual reciprocal-square tails.
Parseval bounds their first moment by this quantity.
The multiplier at scale \(N/2\) is bounded on \(L^1\) and \(\log(2t^4)=O(L)\), proving (14) with the full taper and exact coefficients through \(N/4\).

For (15) the product of the omitted prime powers tests simultaneous divisibility because the bases are distinct.
Translation averaging is contractive, including the empty product.
The retention probability is \(v^{|C(n)|}\) for \(C(n)\subseteq I\) and zero otherwise, with weight one for no failures.
There are at most \(2t\) nonzero coefficients bounded by \(A\), including those in the taper.
Truncation on \([0,1/2]\) thus costs at most \(2tA(2t)^{-10}=o(1)\) and retains the linear term.
Under the cosine substitution the first derivative of the inner function at zero vanishes and its second derivative is \(1/4\).
Each cosine coefficient has norm at most twice the uniform \(O(HL)\) bound.
Consequently \(4\sum_{k\le D_1} k^2=O(L^3)\) gives \(O(HL^4)\) for every subset sum of the singleton failure polynomials, hence for signed sums by subtraction.
For a signed sum \(S\) at a point let \(B=\sum_i|T_i|^2\).
Sign independence gives second moment \(B\) and fourth moment at most \(3B^2\) by the three pairings.
Hölder gives \(\mathbb E|S|\ge\sqrt{B/3}\), including \(B=0\).
Integrating and using \(\|(\|T_i\|_1)_i\|_2\le\int\sqrt B\) proves the stated sum of squares estimate.
Each witness lies in the plateau and gives \(\|T_i\|_1\ge1\), establishing (15) despite arbitrary other overlaps.

### Interior errors, dependencies and limits

For fixed \(1\le n\le N/4\) the orders \(d>t^3\) in (13) use at most \(t\) distinct occupied indices, costing at most \(A/t^2\).
Among the remaining contributing orders \(d>1\), every prime exceeds \(Z\).
In a maximal pairwise coprime family, division by \(d_i\) lowers the valuation at the chosen \(p_i\) and leaves all other chosen valuations intact.
Thus \(n/d_i\) witnesses precisely one failure for the full powers in \(n\), and remains in \([1,N/4]\).
By (15) the union of **all** primes in the selected orders has size \(O(H^2L^8\log_2(t^3))=O(H^2L^9)\).
Maximality makes this union meet every contributing short order.
If it is empty there is no short contribution.
Each covering prime costs at most \(A(1+3\log t)/p\), so the total error is
\[
 O(HL/t^2+H^3L^{11}/Z)
 =O(L^2e^{-L/16}+L^{14}/Z).
\]
At \(y\) the second term is \(L^{-86}\).
At \(Y\) its ratio to \(e^{-80X}\) is \(L^{14}e^{-20L^{1/4}}\to0\).
Since \(L/16-80L^{1/4}-2\log L\to\infty\), the first term is negligible relative to both targets.
This proves (3) with its unit constants for sufficiently large \(L\).
No comparison of \(N\) with either sieve threshold enters.
Reflection, zero mean and the absence of a requirement that \(a_n\ne0\) cover the remaining indices.

The [finite estimate of v209](../../claims/Yin_C_G0147_v209.md#statement) is contextual.
I checked the harmonic truncation, singleton selection and covering arguments anew with the present \(H,L,t\) and restricted intervals.
Neither the finite-product conclusion nor an estimate on the uncut logarithm of the truncated product is assumed.
The occupancy conclusion bounds how many coordinates survive inside the plateau.
Given \(A\ll HL\) and (2), the sieve uses the upper bound \(t\) on the list size and integrality at the actual witnesses, independently of the occupancy lower bound.
This finding gives no coefficient gap beyond \(N/4\), including in the taper and at new frequencies from dilation.
The existence of the requisite \(t\) indices remains a hypothesis.
There is no uniform positive Mahler lower bound in this finding.

**Source scope.**
The substantive source uses are identified and sufficient for this proof.
I did not reprove the foundational Hardy area and maximal estimates, the PRW22 multiplier theorem or the prime number theorem.
The damping adaptation and all local quantitative deductions were checked directly.
The Pau16 and PRW22 entries in the [shared bibliography](../../literature/references.bib) match the inspected articles.
The result is an independent mathematical reading without proof-assistant certification or an explicit numerical threshold for \(L\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v210 statement](../../claims/Yin_C_G0147_v210.md#statement) | All assumptions, definitions, (1)–(3), operator norms, six halvings, constants and uniformity for the exact revision identified above. |
| [Finding](#finding) | [v210 analytic primitive](../../claims/Yin_C_G0147_v210.md#analytic) | Reflection, boundary values, signs, Hardy means, localized kernels and coefficient bound in (4)–(7). |
| [Finding](#finding) | [v210 Hardy errors](../../claims/Yin_C_G0147_v210.md#hardy) | Pau16 upper estimate, both triples, full disk versus germ, logarithm integrability and (8)–(10). |
| [Finding](#finding) | [v210 smooth prefix](../../claims/Yin_C_G0147_v210.md#prefix) | Inversion, absorption, (11), PRW22 shift, exceptional set and both full norms of (2). |
| [Finding](#finding) | [v210 occupation](../../claims/Yin_C_G0147_v210.md#occupancy) | Half-line error (12), JKS24 adaptation, support direction, all blocks and floors in (1). |
| [Finding](#finding) | [v210 first sieve and witnesses](../../claims/Yin_C_G0147_v210.md#witnesses) | Prime norm, (13), complete taper in (14), projection, truncation, differentiation, moments and (15). |
| [Finding](#finding) | [v210 sieve error](../../claims/Yin_C_G0147_v210.md#sieve) | Full valuations, prime covering, both growth margins, signed and unoccupied interior frequencies, endpoint and exterior limits. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm and probability normalization with unit-circle zeros. |
| [Finding](#finding) | [v198 expansion](../../claims/Yin_C_G0147_v198.md#gap) | Integral formal recursion and uniqueness only. |
| [Finding](#finding) | [v198 localization](../../claims/Yin_C_G0147_v198.md#block) | Derivative identity and sampled kernel proof of (4)–(5) at the scope used in v210. |
| [Finding](#finding) | [G0917 v5 reflection](../../claims/Yin_C_G0917_v5.md#coefficient) | Individual factors and logarithmic derivatives without the matching hypotheses. |
| [Finding](#finding) | [v130 coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Radial logarithms, Fourier normalization and Möbius inversion. |
| [Finding](#finding) | [v134 prime sum](../../claims/Yin_C_G0147_v134.md#divisibility) | Partial summation and leading coefficient of the reciprocal prime sum. |
| [Finding](#finding) | [Ked07 prime input](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4, prime count at modulus one with logarithmic exponent three. |
| [Finding](#finding) | [v209 comparison](../../claims/Yin_C_G0147_v209.md#statement) | Finite support distinction only. |
| [Finding](#finding) | [v209 harmonic lists](../../claims/Yin_C_G0147_v209.md#sizes) | Short dilations and individual tails as used for arbitrary sublists. |
| [Finding](#finding) | [v209 individual witnesses](../../claims/Yin_C_G0147_v209.md#witnesses) | Subset polynomial, endpoint derivative and signed second and fourth moments as adapted to the taper. |
| [Finding](#finding) | [v209 sieve](../../claims/Yin_C_G0147_v209.md#sieve) | Harmonic cancellation and complete prime union adapted to the interior. |
