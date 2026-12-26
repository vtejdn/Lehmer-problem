---
author: Yin
---

# Independent review of the initial coefficient comparison and its integer consequence

## Finding

At 2026-12-26T12:36 UTC I found no gap in (2) of [C345 v956](../../claims/Yin_C_G0345_v956.md#statement) or in its stated consequence for integer polynomials.
The constants can depend on the fixed fraction and, for the gap, on the height bound.
The proof gives no rate.
Two scope qualifications below concern the introductory description of the radius and the integrality of constructed inputs.
This is an intermediate proof review and makes no Task decision.

Sheng Yin is the human author of this record.
I was the separate Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I received the fixed file, digest, scope, suggested falsification tests and governing instructions.
I checked the entire 309-line, 16,674-byte working candidate with SHA-256 `36BFDCA49476FDAE8F4B32B25B5D507B0E14A498685B66B6EE21C03C4115AAB4`.
I formed my initial findings from the mathematics of the candidate and the needed inputs, including the theorem statements in the cited source units.
I then compared the fixed input decisions, source evidence and the parts of the earlier dependency findings identified below.
I used no development dialogue, author defense or other review of v956.

### Concentration and the radius

For a single atom of mass \(M\) at \(u\), \(b_\tau(t)=\sqrt{(M/\tau-D(t,u)^2)_+}\).
Its probability integral is \(M/(4\tau)\) when \(\sqrt{M/\tau}\le\pi\), and at most that for larger radii.
For general finite positive measures, continuity and monotonicity at positive radii give \(\{b_\tau\ge r\}=\{J_\sigma(\cdot,r)\ge\tau\}\) for \(r>0\), including the zero measure.
At a positive crossing \(s=b_\tau(t)\) the annular bound uses \(D>2^{j-1}s\) for \(j\ge1\) and the bound \(s^{-2}\) in the central ball.
Failure of (4) at all scales would give \(\tau\le(\tau/4)\sum_{j\ge0}(j+1)^{-2}<\tau\).
For each fixed \(j\), a permanently unselected and undiscarded ball of radius \(r>0\) would force infinitely many disjoint balls of radius at least \(r/2\).
A discarded radius is at most twice the selected radius \(r_i\), and the center lies within \(3r_i\).
Even for a ball covering the circle its probability is at most \(3r_i/\pi\) after enlargement.
Thus the integrated majorant costs at most \((6/\pi)2^{-j}\sum_i r_i^2\).
Disjointness and (4) bound the sum of squares by \(16(j+1)^2\sigma(\mathbb T)/\tau\).
The resulting series converges independently of the widths, locations and number of spikes.

I tested shrinking arcs on exact finite inputs.
Take \(P=1+iX^d\), \(q=d\), \(w=\bar\zeta X^d\) with \(|\zeta|=1\), and \(a\) fixed in \((0,H(1+iX))\).
For \(\ell=a/N\) take
\[
 A=(1-w)^{2N},\qquad B=((1-e^{-\ell}w)(1-e^\ell w))^N.
\]
The agreement holds and, for \(w=e^{ix}\),
\[
 -L_R=N\log\left(1+\frac{\cosh\ell-1}{1-\cos x}\right)\ge0 .
\]
Thus \(m(P)=m(A)=0\) and \(h(A,B)=m(B)=\|L_R\|_1=a<H(P)\).
Outside \(D(x,0)<\sqrt\ell\) the integral is \(O(N\ell^{3/2})\) by integrating \(O(N\ell^2/x^2)\) in principal angles.
The preimage of \(D(x,0)<\sqrt\ell\) has probability \(O(\sqrt\ell)\), uniformly in \(d\).
Almost the entire mass concentrates, yet (3) still bounds the integral for the full measure, with no factor depending on \(N\) or \(d\).

### Reflection, poles and Taylor agreement

All circle means here use probability measure.
Hayman's centered formula gives the interior mass since the constant is one, and the leading coefficient formula follows by the root product.
Boundary zeros have integrable logarithms.
Integrating the pointwise maximum of the two real logarithms gives (1), even at shared factors after discarding the finite zero set.
It gives \(\|\log|A/B|\|_1=2h-m(A)-m(B)\), so in fact \(\lambda(\mathbb T)=m(P)+2h\) in (11), writing \(h=h(A,B)\).

The coefficients \(-w^k/k\) of the analytic logarithm for \(|w|\le1\) give the boundary real part in \(L^2\) by radial convergence.
Poisson convolution multiplies its frequencies by \(e^{-y|k|}\).
For \(\alpha=e^{-\ell+i\phi}\) the squared moduli of \(1-\bar\alpha z\) and \(z-\alpha\) are respectively \(2e^{-y-\ell}(\cosh(y\pm\ell)-\cos(t-\phi))\), with the plus sign first.
This verifies the sign, conjugation and factor \(1/2\) in (5) without pairing conjugate roots.
A zero at the origin contributes \(-y\) per copy inside and zero on the boundary.
For (7), constants in reflected factors cancel, and the displayed squared-modulus inequality costs \(y/2\) per factor of \(P\).

For (6) at \(x=D(t,\phi)\) and \(\ell\le4S+1\), the numerator increment is \(2\sinh(sv)\sinh\ell=O_S(s\ell)\).
If \(x\ge s\) or \(\ell\notin[s/2,4s]\), the denominator controls \(s^2+x^2\) since either \(x^2\ge s^2\) or \(|sv-\ell|\ge s/2\).
In the other case \(s\ell/(s^2+x^2)\ge1/4\).
Translation by \(\ell/s\) bounds the singular integral by the integral of \(\log(1+C_S/u^2)\) over \([-3,3]\), including an exact hit at either endpoint.
For \(\ell>4S+1\) the derivative in the proof is bounded by \(\coth(1/2)\), and \(\ell/(s^2+x^2)\ge(4S+1)/(S^2+\pi^2)\).
Summation is finite with multiplicities and costs no minimum separation.

On the boundary \(|PB-A|\le 2|B|e^f\) almost everywhere.
For a nonzero difference, removing \(X^q\) preserves the boundary logarithm and restoring it costs \(-qy\) inside.
Subtracting the logarithm of \(B\) cancels \(U_{L_B}\) exactly and leaves \(+G_B\) in (8).
Applying (5) separately gives \(-G_A+G_B\) for \(R\).
These calculations allow common factors and arbitrarily large individual boundary logarithms.
For each fixed angle the omitted zeros and poles occur at finitely many radii per input.
An identically zero difference satisfies the upper bound directly.

### Uniformity of the continuation and absorption

The root product gives \(\sup|P|\le2^d e^{m(P)}\), disposing of \(m(P)>d\), and \(h>H(P)\) is immediate.
Otherwise \(\gamma(\mathbb T)\le 2H(P)+2h\le4(1+\log2)d<8d\).
For \(s\le1\) the real kernel bound uses \(\sinh(sv)\le s\sinh2\) and a denominator at least \(2(s^2+x^2)/\pi^2\).
For \(s>1\), \(K_{sv}\le\coth(1/2)\) and \((1+s)s/(s^2+x^2)\ge1/(1+\pi^2)\).
Hence \(C_0\) is absolute before choosing \(\tau\).
Since \(\tau(1+S)\to0\), (9) follows from (3), the mass bound and monotonicity at \(s=\max(1/d,b_{\tau d})\).
Using \(v=1\) in (7) gives \(L^+\le(1/2+\delta/8)ds\), sufficient for (10).

I also tested many near coincidences of zeros and poles in the regime \(ds\to\infty\).
Fix \(\delta=1/2\), let \(F=(1+iX/2)^n\), \(P=F(1+\xi X^D)\), \(D\ge n\), \(q=D\), \(d=n+D\).
For every \(D\) a unit phase \(\xi\) gives \(H(P)\ge H(F)+\Delta_n\) for some \(\Delta_n>0\) independent of \(D\).
Indeed averaging over \(\xi\) adds a mean-zero logarithm to \(L_F\) before taking the positive part.
The gain is strictly positive wherever \(L_F>0\) since the added logarithm takes arbitrarily negative values on sets of positive measure.
Choose \(t\) inside a fixed arc with \(L_F\gg n\) and \(\xi e^{iDt}=1\), possible for large \(D\).

Let \(s_0\) be the scale at \(t\) for the initial pair \(F,1\).
Then \(ds_0\asymp_\tau n\).
The lower bound follows from (10).
For the upper bound use \(|L_F|\le n\log2\) and periodicity of the last factor, whose absolute logarithm has mass \(O(r+1/D)\) on balls of radius \(r\).
The same annular summation as in (3) gives \(J_\gamma(t,s)\ll n/s\) for \(s\ge1/d\).
Put \(N=n^2\) distinct roots of \(B\) on this ray with depths arbitrarily close to \(3s_0/2\), normalize \(B(0)=1\), and set \(A=F(B+\rho X^D)\).
We may take \(D\) so large that \(m(B)<\min(\Delta_n/2,1/n)\).
Now \(PB-A=X^D F(\xi B-\rho)\).
For fixed finite data and sufficiently small nonzero \(\rho\), \(A\) has zeros arbitrarily close to those poles by continuity of the simple roots of \(B\), with no cancellation there.
Since \(B\) has no circle zeros, \(L_R-L_F\to0\) uniformly as \(\rho\to0\).
Thus \(h=m(B)+H(F)+o(1)<H(P)\), and \(s(t)\to s_0\) by the strict crossing at positive radius and the floor in (9).
Here \(J_{\sigma_B}(t,s)/d\asymp N/(ds)\gg_\tau n\) despite the small mass.
The poles make \(G_B\) unbounded on the radial interval, and the second case of the integration argument charges their contribution.

For the complementary case, failure of (11) for fixed \(\epsilon,\delta\) permits \(T=j,\eta=1/j\) and varying finite inputs and angles.
The integral of the four nonnegative terms preceding (12) is at most \(C_S sJ_\lambda(t,s)=o(ds)\).
For \(z=e^{-sv+it}\), this gives \(\log|R(z)|/(ds)\to0\) in measure on \(1\le v\le2\).
Off a set of length tending to zero, \(G_B\le\delta ds/8\) and \(\big|\log|R(z)|\big|\le\delta ds/4\).
Using \(qsv\ge\delta ds\), (8) gives at most \(\log2-3\delta ds/4\) for the error logarithm.
Eventually \(|P/R-1|\le e^{-\delta ds/4}\) on this good set, regardless of phase.
The log modulus of \(P(z)/R(z)\) tends uniformly to zero there.
Adding back \(G_P/(ds)\to0\) in measure gives (12).

The holomorphic functions are the kernel integrals of the fixed boundary logarithm at each scale.
On \(\Re v\ge a>0,\ |v|\le D\), each denominator factor has modulus at least \(1-e^{-sa}\gg_{a,S}s\).
For \(|x|\ge2Ds\), distance modulo \(2\pi\) from \(\pm x-s\Im v\) to zero is at least \(|x|/2\), so the squared modulus also controls \(e^{-SD}x^2\).
For \(|x|<2Ds\) the first bound suffices.
The numerator is \(O_{S,D}(s)\), giving a common bound \(C_{a,D,S}J_\gamma(t,s)/d\) after normalization.
The geometric series gives holomorphy for each fixed input.
The disk in the proof stays in \(\Re v\ge\epsilon/2\), with \([1,2]\) and \(\epsilon\) strictly inside.
The Cauchy bounds therefore allow diagonal extraction and uniform convergence on a smaller disk containing both.
Convergence in measure forces the continuous limit to vanish on the segment, and uniqueness forces its value at \(\epsilon\) to vanish.
Equation (7) then gives a limiting upper bound \(\epsilon/2\) at the violating angles, a contradiction.
This uses no convergence at \(v=0\) and no exchange of an angle limit with a circle integral.

The small-scale contribution is at most \(2T\).
On \(J_\lambda>\eta d\), \(s\le b_{\eta d}\) for \(\lambda\), so the contribution is at most \(2C\lambda(\mathbb T)/\eta\) even if this set contains all the largest spikes.
The remainder costs \(\epsilon\int ds(t)\,d\omega(t)\), where \(ds(t)\) denotes the product of degree and scale.
After fixing \(\delta,\tau\), choosing \(2C\epsilon/\tau\le1/2\) before taking \(T,\eta\) absorbs the sole remaining multiple of \(H(P)\).
This proves (2) uniformly in both approximant degrees.

### The arithmetic implication for \(P,1\)

For positive measures tending to zero, bounded \(h\) and fixed \(\delta>0\), (2) with \(\min(\delta,1)\) bounds \(\|\log|P|\|_1=2H(P)-m(P)\) by a single finite number.
Both inputs \(P,1\) are integral with constant one, and their total measure is eventually strictly below the threshold for that number in C147 v198.
A finite signed binomial product has mean log modulus zero, by adding the integrable logarithms even for negative powers.
Hence a countersequence would have infinite formal expansions throughout.
Only termination is needed here, independently of v197's further bound on total absolute exponent.

I checked the following steps of v198, allowing its second polynomial to change after prefix removal.

* Formal division by integral series with constant one preserves integrality.
  The first discrepancy determines the next signed exponent uniquely.
  Dividing both polynomials by the common exponential of the analytic Poisson integral of their maximum logarithm gives unit bounds by reflection and the same positive constant \(e^{-(\mu_i+\|G_i\|_1)/2}\), uniformly separated from zero.
  The coefficient of the cleared discrepancy is \(-B_i(0)a_{i,j}\), bounded in modulus by \(2^{1+\sum_{l<j}|a_{i,l}|}\).
  Thus fixed ranks stabilize after subselection, as can the signs of all countably many integral combinations.
* On the countable product torus each monomial tests exactly one eventual relation, giving Haar convergence on the compact dual.
  The bounded analytic functions have boundary representatives by radial \(L^2\) convergence.
  Domination of their pushed measures by the pushed probabilities passes to continuous tests in the weak limit, giving bounded densities with the retained constants and no negative frequencies.
  Prefix identities pass by finite convolution.
  For a new generator a character of the cyclic quotient subgroup separates its value from one by at least one, also for finite order, and extends by taking roots in the circle.
  The resulting translations tend to the identity.
  Coefficient convolution of two \(L^2\) functions is absolutely convergent at each frequency.
  For either sign of the last exponent the translated cross difference after clearing denominators first contributes \(-a_J(\chi_{\gamma_J}(y)-1)\widehat B(0)^2\) at \(\gamma_J\).
  The regularized inverses preserve this coefficient and lower vanishing by their nonnegative spectra and constant one.
  Each paired ratio is bounded by two and tends to one almost everywhere since its nonzero frequency in the original ordered group has infinite order.
  Taking this limit for fixed \(J\) avoids any recursion through infinitely many lower frequencies.
  Translation continuity in \(L^2\) forces the uncleared cross difference to tend to zero in \(L^1\), contradicting that coefficient.
  This yields a finitely generated torsion-free lattice.
* In v198 (4), the logarithm of the quotient is needed only near zero, and the two reflected rational factors clear the poles of its derivative.
  The outer logarithm has Taylor coefficients \(2\widehat G_i(n)\) at frequencies \(n>0\), regardless of the degrees.
  The cutoff derivatives divided by \(M\) use the symbols \(u\eta(u)\) and \(u_+\eta(u)\).
  Even the latter has sampled second differences of absolute sum \(O(1/M)\) by bounded variation of its derivative.
  Two summations by parts give bounded integral kernel norms, and \(\phi(u)/u\) restores the divisor \(n\).
  Through \(N=n_{i,J}\le L n_{i,1}\) the error in \(\ell^2\) is at most \((e^{2\mu_i}-1)^{1/2}\sum_{j\le J}|a_j|\sum_{h\le L}1/h\), using \(k/n\le1\) in the convolution and \(\|D-1\|_2^2=e^{2\mu_i}-1\) from \(D(0)=1\) and its constant boundary modulus.
  It tends to zero for fixed \(J,L\).
  The dyadic sum equals one on the required interval and the Parseval correction costs \(o(1)\).
  Every omitted dilation \(h>L\) would sample below \(n_{i,1}\) through degree \(N\).
  Inversion leaves exactly the occupied ranks since \(\sum_{h\mid m}\mu_{\rm Mob}(h)\) vanishes for \(m>1\).
  The dyadic sum costs \(O((1+H)\log(2L))\), and dilation preserves the integral norm, so the weights \(1/h\) cost only a further harmonic sum.
  JKS24 applies to the whole finite polynomial with arbitrary later coefficients, so retaining the first \(J\) summands of its lower bound gives (3) after the limit.
* Deleting the first \(s-1\) factors changes the norm by at most their fixed total multiplicity times \(\|\log|1-X|\|_1\) and preserves both the constant terms and the measure sum.
  Dividing the generating indices by \(n_{i,s}\) gives a bounded sequence for every fixed combination, hence the additive limit on a subsequence.
  Every fixed prefix with \(\lambda_j\le L\) eventually satisfies the scale bound with \(\lceil2L\rceil\).
  The harmonic sum in (3) bounds its length independently of the prefix, giving (6) by multiplication by one plus this length.
  Each tail step costs at least one in \(\lambda\), so coefficientwise inversion against an analytic factor is finite even if \(\ker\lambda\ne0\).
  The bound (6) makes \(\sum |a_j|e^{-t\lambda_j}/(1-e^{-t})\) finite for \(t>0\).
  Cauchy averaging preserves unit bounds and the damping multiplier is multiplicative on the positive cone.
  This gives \(A'_t=B'_tW_t\) by coefficient equality.
* For every product Fejér mean, eventual signs on its finite spectrum provide an integer functional strictly positive on all occupied nonzero frequencies.
  Jensen on translated circles and Fatou applied to \(-\log|p|\ge0\) for the approximating polynomials \(p\) give \(\int-\log|B'_t|\le-\log\widehat B'(0)\).
  The log modulus of \(W_t\) has zero mean and positive part at most \(-\log|B'_t|\).
  Hence the real measures with densities \(-2\log|W_t|\) have uniformly bounded variation.
  At \(v\ne0\) the coefficient is \(e^{-t|\lambda(v)|}\sum_{h:\,v\in h\Gamma}a(v/h)/h\), with both signs supplied by taking real parts and only finitely many divisors.
  A weak limit therefore satisfies exactly the symmetric integer array hypothesis of v197.

### Why the limiting array has finite support

For each \(k\ne0\), the row \(kb(k,\cdot)\) is integral by divisibility and is represented by a weighted projection of variation at most \(|k|\|\sigma\|\).
San20 gives a finite coset decomposition.
An infinite nonzero membership cell would contain infinitely many points along a line, since multiples of a common period through a retained point avoid all excluded residue classes and only finitely many singletons remain.
Taking the primitive direction \(v\) and dividing the nonzero transverse class by its content \(s\) gives the basis pair \(u,v\) of v197.
In rank one each row is already finite.

On each line the same theorem applied to \(l c_l\) gives a periodic part and finitely many exceptions.
The latter give a polynomial density, so the former represents precisely the torsion atoms.
Infinite support on the chosen line forces \(\nu_s^{\rm at}\ne0\).
For primes \(p\nmid s\), separating divisors divisible by \(p\) gives v197 (7), including \(j=0\), first away from the finite exceptions and then everywhere by periodicity.
In particular \(d_{ps}(j)-p^{-1}\mathbf1_{p\mid j}d_s(j/p)\in s^{-1}\mathbb Z\), with the second term zero when \(p\nmid j\).
Since the defining character weights have modulus one, \((\chi_v)_*|\sigma|=\eta\) dominates all \(|\nu_l|\).
Choose \(R\) so the \(R\)-th roots include all atoms of \(\nu_s\) and leave less than \(1/(8s)\) of the torsion mass of \(\eta\) outside.
Shifting by \(R\) then changes the difference by at most \(1/(4s)+2\|\eta\|/p<1/s\) for large \(p\).
Discreteness forces period \(R\).
Fourier inversion gives equality of the two atomic measures off the \(R\)-th roots.
For \(p\nmid R\), lifting each atom of \(\nu_s\) of weight \(c\) equally to its \(p\)-th roots and dividing by \(p\) forces weight \(c/p^2\) at each of the \(p-1\) preimages outside the \(R\)-th roots.
The preimages of different atoms are disjoint, and the sets for different primes meet only inside the excluded roots.
This contradicts finiteness of \(\eta\) by divergence of \(\sum_p1/p\).
Divisor inversion transfers noncentral row finiteness to \(a\).

The product in v197 (8) now has integral Laurent polynomial coefficients by finite expansion at each degree.
Disintegrating the variation and retaining the sign gives real circle measures after multiplication by the projected density \(V\).
The singular projected part stays singular under weighting, whereas each positive-frequency projection has polynomial density \(b_l\).
Thus the required coefficient identification holds for all positive frequencies simultaneously almost everywhere, with fiber variation at most \(V\in L^1\).
The exponent is half the fiber mass minus half its analytic Poisson integral.
Splitting into Jordan parts gives the analytic quotient with \(B(0)\ge e^{-V}\).
Substituting \(F_{21}B_{11}=A_{21}-F_{22}B_{21}\) and \(B_{22}F_{22}=A_{22}\) gives the Toeplitz identity.
Its diagonal blocks contribute \(B(0)^{2N}\) and column reversal gives \(F_{i+j+1}\).
For \(A,B\) the off-diagonal squared Hilbert–Schmidt norms divided by \(N\) tend to zero by the weights \(\min(j/N,1)\) on summable coefficient squares.
The two diagonal blocks on the right are contractions.
Bounding the geometric mean of singular values by the quadratic mean gives \(|D_N|^{1/N}\to0\) almost everywhere with bound \(2e^{2V}\).
Successive Jensen inequalities on the integral Laurent determinant before specialization give nonnegative mean logarithm whenever it is nonzero.
Fatou on \(\log2+2V-N^{-1}\log|D_N|\) rules out infinitely many such determinants using only integrability of \(V\).

A first recurrence discrepancy \(c\ne0\) at \(M\) after last nonzero size \(q\) gives determinant \(\pm D_q c^{M+1-q}\) by the indicated column operations, including \(D_0=1\).
The recurrence thus gives a uniform degree bound \(D\) outside the null sets of the parameter denominators.
After cancellation no zero or pole is in the open disk.
Factoring gives \(|b_l(x)|\le2D/l\), and Fourier extraction and divisor inversion give \(|a(l,w)|\le(2D/l)\sum_{h\mid l}1\le4D/\sqrt l\).
Integrality, symmetry and repetition in each coordinate confine the support to a finite box.
This contradicts the infinite tail required for \(P,1\).

### Consequences and limits

Taking \(A=B=1\) covers the initial zeros.
Taking \(B=1\) and truncating through \(q-1\) bounds \(h\) by \(\log\sum_{j<q}|[X^j]P|\), since the sum of absolute values includes the constant one.
Reversal preserves degree for a nonzero constant term and inverts the boundary parameter, and changing sign preserves moduli.
For shrinking strict monic records, an eventual constant term of modulus one follows from strict minimality and \(e^{m(P)}<2\).
A proper factorization would give a smaller-degree positive competitor.
Below Smyth's strict multiplicative threshold the irreducible monic polynomial is reciprocal, hence has constant one.
An infimum bounded on a subsequence would give representatives within one of it, contradicting the gap.
The pair \(P,1\) makes that infimum finite and attainment is unnecessary.

I read line 307 within the integer scope of the section, with the fraction measured against the constructed degree.
Extending the divergence test to arbitrary complex inputs would be false even over the rationals, since \(1-(1+1/n)X^n\) admits \(A=B=1,\ q=n\) and has measure \(\log(1+1/n)\).
The proof provides no approximants for unrestricted records and no inference from a gap between unspecified blocks.

The introductory sentence at line 14 needs qualification if read literally.
The initial agreement supplies the decay in (8), while the scale in (9) uses the full boundary data.
For example \(P=1+cX^d,\ A=B=1,\ q=d\) has the same initial data for \(0<c\le1\).
For \(c\) small the scale at \(t=0\) is \(1/d\), whereas for \(c=1\) integration on \(|u|\le1/d\) gives \(J_\gamma(0,1/d)\ge d\log(2\cos(1/2))/4>\tau d\) for the small threshold used in (9).
Indeed the small-\(s\) limit at \(x=0,v=1\) requires \(C_0\ge2\), so \(\tau\le1/32\).
The exceptional measure also includes \(|L_R|\omega\).
With \(P=A=(1+X)^d,\ B=1\) there are no interior roots, yet at \(t=0\) \(ds\ge d\log2/2\) by (10) and \(L^+/(ds)\ge\log2/S\).
Thus (11) would fail for a measure counting only interior roots.
The actual estimates retain both sources of information.

### Input evidence

I accepted Hay59, Part I, (1.2), with the recorded boundary-zero convention, and Smy71, p. 169, at the strict threshold.
I accepted JKS24 v2, Theorem 1.1(i), pp. 3–4, for increasing distinct frequencies and arbitrary coefficients.
Its long average is the normalized period integral at integer frequencies.
I accepted San20, §12, (12.2) and Corollary 12.4, for discrete lattices and lines, where summable integer coset weights have finite support.
Can63 identifies the determinant method only.
I used the local source inspections and checked applicability without a new reading of the original papers or a new audit of their proofs.

The mathematical prefixes through the last line and its newline in C147 v197, C147 v198 and C933 v35 match the digests in R1471, R1472 and R1890 respectively.
The corresponding 10,880-byte prefix of C147 v199 has SHA-256 `4F66D256A5C10EE64A861A1EBF380A75C87D14671735031CC169FAFAA9F34507`, different from the working-file digest in R1473.
I cannot identify the cause from these inputs.
Only the definition of height and its elementary maximum identity are relevant, and I checked both directly in the current text.
No conclusion here requires byte identity with R1473 or the short representation theorem of v199.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v956.md#statement) | Natural logarithms, probability measure, (1)–(2), complex data, unrestricted degrees and integer consequences. |
| [Finding](#finding) | [Radius](../../claims/Yin_C_G0345_v956.md#radius) | Crossing, atoms, closed-ball selection, (3)–(4) and concentration on shrinking arcs. |
| [Finding](#finding) | [Radial estimates](../../claims/Yin_C_G0345_v956.md#radial) | Poisson coefficients, reflection, (5)–(7), singular integrals and large depths. |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0345_v956.md#scale) | Mass bounds, Taylor agreement, cancellation in (8), choice of threshold and (9)–(10). |
| [Finding](#finding) | [Continuation](../../claims/Yin_C_G0345_v956.md#propagation) | Uniform quantifiers, clustered poles, convergence in measure, compact bounds, subsequence and (11)–(12). |
| [Finding](#finding) | [Integration](../../claims/Yin_C_G0345_v956.md#absorption) | Three sets, dependence of constants, exceptional mass and absorption. |
| [Finding](#finding) | [Integer inputs](../../claims/Yin_C_G0345_v956.md#gap) | Application to the whole polynomial, truncation, reversal, signs, record infimum and constructed degrees. |
| [Finding](#finding) | [Introduction](../../claims/Yin_C_G0345_v956.md#a-positive-lehmer-gap-from-a-rational-approximation-to-the-initial-coefficients) | Scope of the synopsis, in particular the two qualifications to line 14. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula, signs and integrability of circle zeros. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#height) | Definition and maximum identity (1), extended directly to complex coefficients. |
| [Finding](#finding) | [C917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | Single-factor reflection, boundary logarithm series and the derivative identity without a degree restriction. |
| [Finding](#finding) | [C147 v198](../../claims/Yin_C_G0147_v198.md#gap) | Integral inputs with constant one, absolute logarithmic norm, small total measure, formal uniqueness and termination. |
| [Finding](#finding) | [Bounded pair](../../claims/Yin_C_G0147_v198.md#pair) | Bounded constants, diagonal compactness, ordered limits, regularized division and finite generation. |
| [Finding](#finding) | [Fixed scales](../../claims/Yin_C_G0147_v198.md#block) | Derivative multipliers, correction through the prefix, inversion and increasing ranks. |
| [Finding](#finding) | [Damped product](../../claims/Yin_C_G0147_v198.md#damping) | Tail removal, growth, kernel of the scale map, Jensen and real measure with divisor coefficients. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict decreases, irreducibility and eventual constant one for shrinking monic records. |
| [Finding](#finding) | [C345 v151](../../claims/Yin_C_G0345_v151.md#statement) | Introductory comparison for minimal polynomials of units only. |
| [Finding](#finding) | [C147 v197](../../claims/Yin_C_G0147_v197.md#endpoint) | Scope of the additional exponent bound, unnecessary for termination in this use. |
| [Finding](#finding) | [Ordered dual](../../claims/Yin_C_G0147_v197.md#limit) | Eventual relations, Haar convergence and bounded densities. |
| [Finding](#finding) | [Translations](../../claims/Yin_C_G0147_v197.md#lattice) | Separation of new generators, translation continuity and lattice coordinates. |
| [Finding](#finding) | [Slices](../../claims/Yin_C_G0147_v197.md#slices) | Integral rows, primitive lines, periodic parts, divisibility, disjoint torsion sets and inversion. |
| [Finding](#finding) | [Determinants](../../claims/Yin_C_G0147_v197.md#hankel) | Real fibers, integral Laurent coefficients, Toeplitz estimate, Fatou, recurrence and finite support. |
| [Finding](#finding) | [JKS24](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i), arbitrary later coefficients, ordered weights and periodic normalization. |
| [Finding](#finding) | [San20](../literature/San20/Yin_U001.md#fourier-stieltjes) | Section 12, finite integer coset representations on both discrete groups. |
| [Finding](#finding) | [Can63](../literature/Can63/Yin_U001.md#cantor-rationality) | Attribution of the scalar determinant method and its integrality restriction. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Edition, scope and recorded qualification of the auxiliary lemma. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold, monic irreducible input and reciprocity. |
| [Finding](#finding) | [Comparison decision](../../claims/Yin_C_G0147_v198.md#decision-small-comparisons) | Selection of v198 (1) and the precise proof and dependency interfaces used here. |
| [Finding](#finding) | [Lattice input decision](../../claims/Yin_C_G0147_v197.md#decision-bounded-signed-products) | Selection of the ordered limit, translations, slices and determinants. |
| [Finding](#finding) | [Height decision](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Scope of the height identity alone. |
| [Finding](#finding) | [Reflection decision](../../claims/Yin_C_G0917_v5.md#decision-linear-first-coefficient) | Locator of the single-factor calculation and its review. |
| [Finding](#finding) | [Records decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record argument and its review. |
| [Finding](#finding) | [R1472](Yin_R_G1472_v1.md#finding) | Comparison with the fixed v198 finding on the comparison theorem, its inputs and source coverage. |
| [Finding](#finding) | [R1471](Yin_R_G1471_v1.md#finding) | Comparison on ordered compactness, translations and the two finite-support arguments. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | Comparison on reflected factors and the boundary Fourier identity. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Comparison on the maximum identity only, with the digest limitation above. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Comparison on the strict record normalization and reciprocity. |
