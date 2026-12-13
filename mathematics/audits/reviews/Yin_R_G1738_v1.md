---
author: Yin
---

# Finite interpolation, changes of factors and shifted differences in C0917 v145

<a id="finding"></a>
## Independent whole-proof finding

**I recommend acceptance of the mathematics of [v145](../../claims/Yin_C_G0917_v145.md#statement), including (1)–(5), at the stated prime and degree ranges.**
I found no missing mathematical premise or loss of uniformity.
The display in (1) has a typesetting defect.
The Ford locator in the initial v144 input was corrected during this review, as verified below.
This finding makes no adoption decision.

At 2026-12-13T11:35 UTC I recorded this mathematical assessment as a separate Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received the fixed input and review assignment without proposer discussion, defense or a prior verdict on it.
I checked lines 1–185 of the 10,072-byte working candidate, SHA-256 `DF313313AF690DC4E9C3B766B8EB3840DF3822831FFD338D889F697D8CB27297`.
The supplied integration base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`, separately from the working text identified by that digest.
I formed my findings on the proof and its necessary premises from the mathematical texts before consulting the earlier project review findings.
I checked the varying-prime argument itself before reading the separate review of v144.

### Parameters and the lift, lines 10–43 and 80–89

The full root list is conjugation invariant and contains no zero.
For positive \(j\), symmetry over the integers gives \(F_j\in 1+z\mathbb Z[z]\), with leading coefficient of modulus one.
Repeated roots and coincidences after powering contribute with their full multiplicities.
By the circle root formula, \(0<g\le\mu=\sum_i\log^+|\beta_i|\le M_0\) eventually and \(m(F_j)=j\mu\).
Both ordinary and substituted cyclotomic products have measure zero.

With \(Y>0\) as in [v144](../../claims/Yin_C_G0917_v144.md#data), \(\log Y=L+\log G\sim L\) and \(N\to\infty\).
For \(G<1\) we have \(H=L\) and \(\log M=O(1)+\log L+\log(1/G)=o(H)\).
For \(G\ge1\) we have \(H=N\) and \(M=2H+O(1)\), so again \(\log M=o(H)\).
Thus \(H\to\infty\), \(M<Y\le p\) eventually and
\[
  \frac M H=2\max(1,1/G)+O(1/H),\qquad
  \log 4\le\log(2M/H)=o(H),\qquad V\to\infty .
\]
In particular \(V\ll\sqrt M\) always and \(V\asymp_b\sqrt M\) whenever \(G\ge b>0\) for fixed \(b\).
When \(Y\asymp1/g\), \(V\asymp\sqrt L\) with constants depending on the comparison.
For \(1\le G=o(L)\), \(V\sim\sqrt{L/(G\log4)}\), even if \(N\) diverges arbitrarily slowly.

Let \(a_r=\sum_i\beta_i^r\) and \(s_r=\sum_i(\beta_i^\flat)^r\).
Removing successive binomials from \(F_1\) as in [v22](../../claims/Yin_C_G0917_v22.md#euler) leaves an integral constant-one series at every step.
Negating the next residual coefficient gives the integral exponent \(e_l\).
Comparing \(-zF_1'/F_1\) gives \(a_r=\sum_{l\mid r}l e_l\), hence \(e_l=f_l\) by Möbius inversion.
This proves the full integrality condition at \(pn\).

For a single linear factor, taking the real part of the logarithm series inside the disk gives the coefficient \(-\gamma^n/(2n)\) against \(z^{-n}\).
The radial series converges in \(L^2\) for a unit base by square summability, with the pointwise limit off its zero.
Outside, the modulus on the circle is \(|\gamma||1-z/\bar\gamma|\).
Thus [v130 (5)](../../claims/Yin_C_G0917_v130.md#linear) uses \(\gamma^\flat\), which commutes with positive integral powers.
All logarithms of nonzero rational functions here are integrable, including at the finitely many singularities.
Conjugation invariance makes the unmodified \(x\) real.
For the part before cyclotomic correction,
\[
 x_n^{(0)}=\frac{s_{pn}-s_n}{pn},\qquad
 (Kx^{(0)})_n=\frac1{pn}\sum_{d\mid n}\mu_{\rm M}(d)
                  (s_{pn/d}-s_{n/d})=y_{pn}.
\]
Indeed \(p\nmid n\), so \(d,pd\) exhaust the divisors with opposite Möbius weights.
This is the coefficient identity of [v122 (7)](../../claims/Yin_C_G0917_v122.md#products) and [v120 (3)](../../claims/Yin_C_G0917_v120.md#consequences), independent of their earlier exponent and exterior-count restrictions.
Only the reflected convention from [v120](../../claims/Yin_C_G0917_v120.md#statement) enters v144, consistent with the check of (3) in [R1709](Yin_R_G1709_v1.md#finding).

With \(1-z\) at order one, inversion of the factorization of \(1-z^s\) gives \(A/B=\prod_s(1-z^s)^{c_s}\) for finitely supported signed integers \(c_s\), also for products with common factors.
The power \(p\) cancels the division by \(p\) in \(x\).
The added entry is \(\sum_{d\mid n}c_{n/d}/d\), whose \(K\)-transform is \(c_n\) by \(\sum_{d\mid r}\mu_{\rm M}(d)=\mathbf1_{r=1}\).
The two independently substituted factors have frequencies only at multiples of \(p\).
Consequently every permitted choice gives exactly \((Kx)_n-y_{pn}=c_n\) through \(M\).

### The common exceptional set in lines 43–55 and 89

I checked [v144 (1)–(4)](../../claims/Yin_C_G0917_v144.md#statement) through line 262, SHA-256 `CC07E4549F49F23B2B79250CBCDABB07508907044F0A05C3869F31B69B6E0E60`, and both nets of [v143 (1)](../../claims/Yin_C_G0917_v143.md#statement) through line 138, SHA-256 `5CFE18434BAA85C903A3B42BD0717E79B72918F7A6D7D6CC3BA435B5A175BFBF`.
The following checks establish the simultaneous conclusion used here.

* The exterior integral \(E\) increases strictly for positive arguments by pairing opposite depths.
  At \(T=L/5\) its value at \(T/g\) is at most \(2M_0e^{L/5}\), and at \(T=7L/5\) the deepest occurrence alone contributes \(\asymp e^{2L/5}/L\).
  These straddle \(e^{L/4}\).
  On a piece \(J\subset[Z,1.005Z]\), \(Y\le Z\le2Y\), the indicated even band has length \(\gg N\) within \([N/10,1.5N]\) and \((1.005^2-1)T<0.02L\).
  Hence \(e^{L/4}\le E(nw)\le e^{0.27L}\) by \(|E'|\le gE\).
  Depths below \(g/10\) contribute at most \(2M_0e^{0.15L}\) even with normalized derivative weights of orders one through three in absolute value.
  The remaining depths give \(E'/E\ge g/20\) and \(E^{(a)}\asymp g^a E\) for \(a=1,2,3\) throughout the band.
* At odd \(p>M\), the term of exponent \(pn/d\) has sign \((\operatorname{sgn}\beta_i)^{n/d}\) for every exterior root.
  Splitting the divisors again and integrating the exterior displacement gives \(f_{pn}-y_{pn}=P_n(p)\) with the subtraction \(F_n(1)/p\) in v144's notation.
  The principal term has positive sign since \(n\) is even.
  For \(a=2,3\) the other divisors cost \(O((ng)^a E(nw/2))\), negligible by \(E(nw/2)^2\le2M_0 E(nw)\).
  The subtraction costs \(O_{M_0}((1+\log M)Y^{-1-a})\) since \(ng\asymp L/Y\).
  These estimates prove the derivative comparison with no bound on the number of roots.
* Summing \(\sum_{d\mid n}1/d\) through \(M\) costs \(O(M)\).
  A sufficiently large absolute threshold leaves \(\gg N\) usable indices in the band.
  Greedy spacing by \(D_0\max(1,1/G)\) permits \(k=\lfloor\kappa H\rfloor\) after fixing \(D_0\) large and \(\kappa\le1/1000\) sufficiently small.
  For the largest active index \(m\), earlier derivative ratios are \(O(e^{-G(m-n)/20})\).
  Their sum is at most \(1/2\) for both orders by this spacing.
  After an overall sign choice every nonzero signed phase has positive increasing second derivative between constant multiples of \((L/Y)^2e^{L/4}\) and \((L/Y)^2e^{0.27L}\).
* Restricting to multiples of \(q\le e^{L/100}\) scales the curvature by \(q^2\).
  Its \(O(L)\) dyadic levels are intervals and tend uniformly to zero.
  On a level \([\lambda,2\lambda]\) of length \(u\), the [v134 increment estimate](../../claims/Yin_C_G0917_v134.md#cancellation) costs \(O((1+u)\sqrt\lambda+\lambda^{-1/2})\).
  Indeed increments spaced by \(\lambda\) to \(2\lambda\) meet \(O(1+u\lambda)\) integer neighborhoods of radius \(\sqrt\lambda\), each with \(O(1/\sqrt\lambda)\) terms.
  Between them the reciprocal difference multiplier has supremum and total variation \(O(1/\sqrt\lambda)\), giving the same order per piece by summation by parts.
  The total is \(O((Y/q+L)(qL/Y)e^{0.135L}+(Y/q)e^{-L/8})=O((Y/q)e^{-L/10})\).
  No individual-exponent conclusion of v134 is used.
* Write \(D_0'\) for the sieve cutoff \(\lfloor e^{L/1000}\rfloor\) of v144.
  The nonsquarefree count is at most \(x\sum_{j\ge2}j^{-2}\), so partial summation gives \(R\gg\log D_0'\asymp\log Y\).
  Inversion over multiples gives \(\sum_{d\le D_0',\,l\mid d}\lambda_d/d=\mu_{\rm M}(l)/(R\varphi(l))\) for \(l\le D_0'\).
  Expanding the gcd by totients therefore gives the quadratic sum \(1/R\) in (12).
  The squared weight is one on these primes, since \(\lambda_1=1\) and \(D_0'<Y\).
  The bounds \(|\lambda_d|\le d\) and \([d,e]\le(D_0')^2\) give total rounding error \(O((D_0')^4)\) and allow the preceding cancellation for every nonconstant term.
  Even after multiplication by \((3/2)^k\), the error relative to \(Y\) is \(O(\exp((-0.1+0.004+0.001\log(3/2))L))\).
  This proves (13) uniformly in the center, retaining the factor \(1/\log Y\) when \(H\) grows slowly.
* In v143 the \(5M\)-point grid reproduces each positive frequency through \(M\) without aliasing, since the cutoff is supported through \(2M\).
  The second-difference bound gives a uniformly bounded absolute grid average by summing \(O((1+j^2/25)^{-1})\) over distance cells.
  Splitting the complex grid weights into signed real and imaginary parts thus puts the real data of the unit ball in the convex hull of \(O(M)\) vectors with uniformly bounded coordinates, including zero.
  Sampling \(s\) times at twice the cost threshold \(B\) gives root mean square error at most \(2BR_*/\sqrt s\) for atom norm \(R_*\), by independence, with at most \([e(1+O(M)/s)]^s\) unordered means.
  The common enlargement handles infima without attainment.
* Here \(I\) lies above \(M/40\), \(Q=\log(2M/k)=o(k)\) and \(\sqrt{k/Q}\asymp V\).
  The bounded divisor sums bound the transformed atom norms in \(d_I\).
  At \(B=c\sqrt{k/Q}\) and \(s=\lfloor\delta k/Q\rfloor\) the error is \(O(c/\sqrt\delta)\) and the log count is \(O(\delta\log(2/\delta)k)\).
  For \(G\ge b>0\), \(M/k=O_b(1)\).
  At \(B=c_b\sqrt k\) sample the weighted data on all \(M\) indices with \(s=\lfloor\delta k\rfloor\).
  This gives Euclidean error \(r\sqrt k\) with \(r=O_b(c_b/\sqrt\delta)\) and the same log count up to a constant depending on \(b\).
  Undoing the weight and applying \(K\) gives entries \((M/n)\mu_{\rm M}(n/l)\) for \(l\mid n\), zero otherwise.
  Pairing with the singular-vector partial isometry bounds the singular value sum by the column norm sum \(\le40\sum_{l\le M}\sqrt{M/l}\le80M\).
  In normalized coordinates the error ellipsoid has axes \(r s_i\) for singular values \(s_i\).
  Discarding all axes \(\le\epsilon/2\) costs at most \(\epsilon/2\) in total.
  On the rest, disjoint balls of radius \(\epsilon/4\) at a maximal \(\epsilon/2\)-separated set lie in the \(3/2\) dilate.
  Its log count is at most \(\sum_{rs_i>\epsilon/2}\log(6rs_i/\epsilon)\le480rM/\epsilon\).
  Thus for \(\epsilon=1/100\), first taking \(\delta\) small and then the cost constants small gives each required net with at most \(e^{\epsilon k}\) centers and radius \(\epsilon\).
  The weighted threshold is comparable up to fixed constants to \(c_b\sqrt M\) only under the indicated restriction.
* If an eligible lift has too small a cost, a corresponding center \(b_n'\) is within \(\epsilon\) of \((Kx)|_I\) in \(d_I\).
  Since \(P_n(p)+(Kx)_n=f_{pn}+c_n\) is integral, the mean square distance of \(P_n(p)+b_n'\) to the integers is at most \(\epsilon^2\).
  The logarithmic test gives at least \(k(\log(3/2)-2\pi^2\epsilon^2)>k/3\).
  Positivity and (13) therefore give at most \(O(e^{-k/3}Y/\log Y)\) primes per center.
  Summing over at most \(2e^{\epsilon k}\) centers and a bounded number of pieces permits, for example, \(c'=\kappa/4\) in (2) of v144.

The set can thus be fixed for the input exterior data and parameters, with \(b\) fixed when invoked, before choosing any correction, reduction, sign, shift, power or change of factors.
This proves both lower bounds on the infima in their respective ranges, eventually along every admissible sequence.
The general constants depend at most on \(M_0\), the constants for the weighted estimate and enlarged degree budget may also depend on \(b\), and the starting point may depend on the convergence rates.
There is no assertion of a single set for all polynomials or a guarantee for a prescribed prime inside the exceptional set.

### Upper bounds and changes of factors, lines 46–75 and 91–120

Starting with \(A_p=B_p=1\), adding a signed binomial exponent at \(s\) adds exactly \(c_s\) to \(x_s\), zero below \(s\), and \(c_s/d\) at \(sd\).
Successive nearest-integer choices put every coordinate in \([-1/2,1/2]\), with either choice at a tie.
Positive exponents go into \(A\), negative ones with reversed sign into \(B\).
The same choice works for both weights.
The complex density \(P_a(z)=\sum_{n=1}^M(n/M)^a x_n z^n\) has exactly the required coefficients and norm
\[
  \|P_a\|_1\le\|P_a\|_2
   =\left(\sum_{n=1}^M(n/M)^{2a}|x_n|^2\right)^{1/2}\le\sqrt M/2 .
\]
The absence of prescribed negative frequencies matters for this constant.
Thus the orders match for \(G\ge b\), also with only the ordinary products to the power \(p\).
For \(G\to0\) the two bounds for \(B_0\) need not match.

For complex lists the same density ensures finite cost.
Adding near minimizers gives the product inequality for \(I_a\), and scaling in both directions gives exact absolute homogeneity under nonzero integral powers.
The zero power, nonzero constants and monomials cost zero.
A linear factor has unweighted data \((\gamma^\flat)^n/n\), with density norm at most \((\sum n^{-2})^{1/2}<2\).
Its weighted data are \((\gamma^\flat)^n/M\), supplied by \(1/M\) times the Poisson probability centered at \(\overline{\gamma^\flat}\), or the atom there on the boundary.
Geometric expansion gives the stated phase under the negative Fourier convention.

Let \(\alpha_0 V,\alpha_b\sqrt M\) denote the two positive lower bounds already obtained, and put \(d=\deg C+\deg D\).
Before the changes the exact cost is \(tpB_a(x)\).
Applying subadditivity to \((U/W)^t=(X/Z)(D/C)\) gives, in the respective ranges,
\[
 I_0(X/Z)\ge\alpha_0tpV-2d,\qquad
 I_1(X/Z)\ge\alpha_btp\sqrt M-d/M .
\]
For \(d\le ctpV\) take \(c\le\alpha_0/4\).
For \(d\le ctpM^{3/2}\) take \(c\le\alpha_b/2\).
Both retain at least half the appropriate lower bound, even with repetitions or cancellations.
The weighted estimate implies a lower bound of order \(tpV\) since \(V\ll\sqrt M\).
This proves (4) and excludes a constant quotient.
Only \(C,D\) pay this degree cost, and the real-lift theorem was applied before introducing them.

### Radial transfer and the complex difference, lines 122–162

For \(s=1/M\) write \(f_s=\log|(X/Z)(e^{-s}z)|\) and \(m_s\) for the corresponding individual mean.
The maximum identity and the two constant terms give
\[
 \|f_s\|_1=2h_s-m_s(X)-m_s(Z)\le2h_s .
\]
For \(a=0,1\) the symbols \(u^a e^{\rho|u|}\chi(u)\), \(0\le\rho\le1\), have common compact support, bounded supremum and uniformly bounded variation of the derivative, allowing its jump at zero.
Integration of translated first differences gives an absolute second-difference sum \(O(1/M)\) at scale \(M\).
Multiplication by \((1-z)^2\) and the coefficient sum give a kernel bounded by \(O(\min(M,1/(M\|x\|^2)))\) at \(z=\mathrm e(x)\), hence bounded integral norm.
Applying the \(\rho=1\) kernel to \(-2f_s\) gives the weighted, undamped scaled entries at cost \(O(h_s)\).

For a numerator base \(e^{v+i\theta}\), the two real exponents per frequency after undamping and before scaling are \(s-|v-s|\) and \(-|v|\).
They agree for \(v\le0\).
For \(v>0\) the first is \(v\) up to \(v=s\) and \(2s-v\) thereafter.
The undamped entry minus the required entry is therefore
\[
  (n/M)^a e^{in\theta}\int_{-v}^{-v+2\min(v,s)}e^{nw}\,dw .
\]
Subtract it for a numerator and add it for a denominator.
Translation by \(-\theta/(2\pi)\) gives the phase.
For \(w\le0\) use the probability of radius \(e^w\), including the atom at radius one, with the \(\rho=0\) multiplier for the weight.
For \(0<w\le s\) use the atom with \(\rho=Mw\le1\).
The cutoffs give finite kernels that may be integrated coefficientwise.
The summed lengths are at most \(2M'\) by the root formula with both signs charged positively, where \(M'=m(X)+m(Z)\).
This proves (5) without symmetry, even at a crossing on either circle.
For \(a=1\) this is precisely [v135 (5)](../../claims/Yin_C_G0917_v135.md#transfer) divided by \(M\).
Its proof uses arbitrary constant-one complex inputs and \(s=1/M\), independently of the exponent restriction in that claim.
For \(a=0\) the factor calculation of [v26](../../claims/Yin_C_G0917_v26.md#reflection) survives without its even-measure requirement.

For [v27 (2)](../../claims/Yin_C_G0917_v27.md#statement) take \(N=M\), measure parameter \(M'\), \(r=1\) and \(F=z(X/Z)'/(X/Z)\).
This is a regular germ with zero constant.
Its Taylor polynomial through \(M\) agrees modulo \(z^{M+1}\) and has degree at most \(M\), possibly zero.
The sole term of \(\mathcal B\) is at most \(\log(M+1)\), and the last term is \(\log(2+M'+\log3)=O(1+M')\).
The true degrees of \(X,Z\) need no bound.
After removing the initial monomial from \(X-Z\), Jensen gives \(Z_{X-Z}\) as the sum of depths of its nonzero interior zeros with multiplicity.
This remains valid for an arbitrarily small first nonzero coefficient.
For an integral difference that coefficient has modulus at least one, so \(Z_{X-Z}\le m(X-Z)\).

I checked the degree uniformity in the proof of v27 against [R1547](Yin_R_G1547_v1.md#finding).
The power substitution at depth \(s/l\) preserves the height and zero weights, inserts a zero model and leaves the other degree ratios unchanged.
By bounded overlap the weighted counts of zeros of \(X,Z,X-Z\) away from zero cost \(O(M'+Z_{X-Z})\) in the rectangle estimates.
In the comparison on a slab the normalized difference vanishes through order \(J-1\).
The loss at the selected point of each retained rectangle is at most \(aJ/100\) in the slab notation there, and its growth by at most \((5/3)^2\) leaves the exponent \(aJ/2\) in (12).
The square-root mean estimate for the logarithmic derivative of the model charges \(O(\sqrt{aD_j})\) for the discarded directions and remaining variation.
A zero model uses the zero field.
Boundary integrals cancel on shared sides in each band, and the dyadic sum in (15) is bounded by an absolute multiple of the log length since a contributing interval has endpoint ratio at least \(64\).
The extra interval and the logarithmic dependence on the height are absorbed uniformly.
Thus the single-interval consequence used here also covers very long initial agreement.

Combining (4), (5) and this comparison gives
\[
 tpV\ll 1+\log(M+1)+Z_{X-Z}+m(C)+m(D)+t(p+1)\mu .
\]
Indeed \(M'=m(C)+m(D)+t(m(U)+m(W))\) and \(m(U)+m(W)\le(p+1)\mu\), including reduction.
The two errors divided by \(tpV\) are bounded by \((1+\log(M+1))/(YV)\) and \(2M_0/V\), respectively.
Both vanish uniformly in \(t\ge1\) and \(p\in[Y,2Y]\).
Taking \(c\) smaller than the retained lower constants and the corresponding degree thresholds proves (3) with the same \(c\) for assumption and conclusion.

### Moving targets, shifts and common factors, lines 164–185

Use the unweighted lower bound and (5) on \(U,W\) before any shift.
Their measure difference is \((p-1)\mu>0\), unchanged by multiplication of \(W\) by \(\delta z^l\) with \(\delta=\pm1\).
Thus \(U-W\ne0\) and the desired form never vanishes.
The [upper estimate following v25 (19)](../../claims/Yin_C_G0917_v25.md#targets) applies at every endpoint \(N=M\) to distinct integral products.
Its proof needs neither the formal root and smallness assumptions of v25 (1) nor a first discrepancy within the cutoff.

Put \(q=\operatorname{ord}_0(U-W)\ge1\).
The two triples are
\[
 (U,\delta z^l W,U+\delta z^lW),\qquad (1,\delta z^l,1+\delta z^l).
\]
Their minors are \(\Delta,\Delta,-\Delta\), with \(\Delta=\delta z^l(U-W)\) of order \(J=l+q\).
The multipliers cost zero and have no common monomial to remove.
For \(l>0\) the last entry of the second row has measure zero.
At \(l=0\) the plus sign costs \(\log2\), and the minus sign has zero cost by the zero-form convention, with no logarithm taken.

I checked the two order cases of v25 against the variable-radius estimate [v20 (12)](../../claims/Yin_C_G0917_v20.md#radial) and [R1544](Yin_R_G1544_v1.md#finding).
For \(l\ge q\) column two has order at least \(J/2\).
For \(l=0,\delta=-1\) column three has orders \(q,\infty\).
In these cases the other entry supplies the third target for each nonzero pair, and a zero entry leaves just a single radial mean.
Otherwise the common orders are \(0,l,0\), all below \(J/2\).
Removing the corresponding monomials from each cross pair leaves equal nonzero integer constants and difference order greater than \(J/2\).
In [v20 (9)](../../claims/Yin_C_G0917_v20.md#local) harmonic normalization and the disk Green bound control one of the three areas without a determinant count, leaving coefficient two.
For \(0<\sigma\le1/J\), averaging Jensen over the three differences at depth \(\sigma/2\) gives the factor \(1/3\), with error at most \(\log2+1/2\) since the initial coefficient is a nonzero integer and \(J\sigma\le1\).
The enlargement loss tends to one, so the coefficient can be taken below \(3/4\) before absorbing one eighth of the sum of pair heights.
The resulting contraction is below \(6/7\) and the logarithmic increments sum geometrically.
Finiteness at depth zero for each fixed tuple suffices to discard the remainder.
This gives a uniform constant for (19), including arbitrarily large orders.

Take \(\sigma=\min(1/M,1/J)\).
Monotonicity gives \(h_{1/M}(U,W)\le h_\sigma(U,W)\).
Removing the common multiplier from the pair in (19) costs exactly \(l\sigma\le1\).
The spacing term is \(\log^+(M/J)\le\log^+(M/q)\le\log M\), valid even for \(q>M\).
Consequently
\[
 pV\ll 1+(p+1)\mu+\log M+m(U+\delta z^lW).
\]
The preceding absorption with \(t=1\) proves (1) for both signs and all shifts.
There is no degree charge for \(z^l\) in this assertion.
The complex-change assertion (3) concerns the unshifted difference.

Both \(U,W\) have leading coefficients of modulus one and constant term one.
Up to leading signs their monic rational gcd and the complementary monic factors are integral.
The constants must be units, so the common factor can be normalized to constant one with integral quotients.
It has nonnegative measure, hence removing it preserves the measure difference and decreases the sum by twice its measure.
The ratio and \(x\) are unchanged for each choice, including the construction for the upper bounds.
The two radial arguments apply afresh to the reduced representatives with the same bounds.

### Source completeness and limits

I used the recorded [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure), [Hay59, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) after initial monomial removal, and the [ABR01 disk kernel](../literature/ABR01/readme.md#selected-poisson-attribution), pp. 12–15.
[Bel17, p. 3 and Theorem 7](../literature/Bel17/Yin_U001.md#bel17-u001) supplies the cyclotomic factorization and integrality, and [Con26d, Theorem 2.1](../literature/Con26d/Yin_U001.md#con26d-u001) applies after adjusting leading signs.
I accept these inputs at the indicated statement and application scopes.
The locally proved Euler transform and second derivative estimate agree with the source identifications of BGW21 v4, §2.2, (2) and Lemma 2.6 in [R1501](Yin_R_G1501_v1.md#finding) and GK91, Theorem 2.2, p. 8 in [R1502](Yin_R_G1502_v1.md#finding).
The sampling method is attributed to Tro21, corrected March 2023, Proposition 9.15 and proof, pp. 76–77, as checked in [R1736](Yin_R_G1736_v1.md#finding).
The unordered count and the required variance bound are local.
[Ked07, Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) with modulus one and \(A=2\) gives the comparison \(\#\{p\in[Y,2Y]\}\sim Y/\log Y\) by subtraction, without entering the absolute exceptional count.

For the radial inputs I accept the Ahlfors disk inequality at the scope of [R1514](Yin_R_G1514_v1.md#finding) and [R1543](Yin_R_G1543_v1.md#finding), Ahl35, §21 (B₁), p. 181 and §26, pp. 188–189.
The meromorphic maps extend past the closed disks, have finite fibers there when nonconstant and have finite spherical boundary length.
Normalized area counts multiplicity and the interior count is simple for the fixed triples \(0,\infty,\pm1\) with one sign at a time.
The length estimate \(L(r)^2\le8\pi^2 r S'(r)\) and integration on a fixed enlargement preserve coefficient one on that count.
The disk potential uses the recorded Cherry–Eremenko v2, §3, Theorems 3.1–3.2 normalization \(\Delta/(2\pi)\), including common-zero atoms.
I did not re-audit the original external proofs.

**Locator in v144, line 185.**
I checked [Ford, Spring 2023, §4, (4.1)–(4.4) and Theorem 4.1, pp. 43–45](https://ford126.web.illinois.edu/sieve2023.pdf#page=43).
The weights are in §4 before the theorem, while §4.1 starts the subsequent Brun–Titchmarsh application.
With Ford's density \(1/p\), prime cutoff \(D\) and level \(D^2\) for v144's \(D\), his \(h(l)=1/\varphi(l)\) on squarefree \(l\le D\) and his \(J=R\).
For \(d\mid l\) in that sum, \(\mu_{\rm M}(l/d)\mu_{\rm M}(l)=\mu_{\rm M}(d)\), giving exactly (4.4).
The link, pages and theorem identify the source, and v144 proves the estimate locally.
I then compared [R1737](Yin_R_G1737_v1.md#finding) on the initial v144 digest, including the common set and this locator.
The [v144 decision](../../claims/Yin_C_G0917_v144.md#decision-typical-real-powers) appeared during this review with the corrected locator in line 185.
Lines 1–262 now have SHA-256 `E84F04B980DB7C50C125F95873CA87D176E9BF663E742311A9CD324A0DDEB34E`.
Reverting just the citation label in memory reproduces the initial proof digest above.
The appended assessment and this locator change leave every mathematical use in v145 intact.

The proof texts before their assessments in v20, v24–v27, v122, v130, v134, v135 and v143 reproduce the corresponding digests in R1514, R1543, R1544, [R1545](Yin_R_G1545_v1.md#finding), R1547, [R1713](Yin_R_G1713_v1.md#finding), [R1728](Yin_R_G1728_v1.md#finding), [R1730](Yin_R_G1730_v1.md#finding), [R1731](Yin_R_G1731_v1.md#finding) and R1736.
I used these checks only for the indicated interfaces.
The v22 and v113 proof texts differ in digest from the candidates in [R1522](Yin_R_G1522_v1.md#finding) and [R1702](Yin_R_G1702_v1.md#finding).
I checked the present recursion and second-difference argument directly and compared those passages with the findings.
The qualifications concerning the last example of v22 and the closing upper-bound remark of v113 play no role here.
I found no circular use or unresolved source premise.

**Display in v145, line 47.**
The alignment tab `&` inside `\boxed{...}` is misplaced for standard TeX.
The intended inequality \(m(U\pm z^l W)\ge cpV\) is unambiguous in the source and proof.
This is a typesetting issue only.

The finite upper bounds prescribe frequencies through \(M\asymp L/(Yg)\) and leave all others free.
They give no matching upper estimate for the full polynomial difference on a shrinking family.
This review covers the fixed mathematics and its inputs at the uses below, with no proof-assistant verification, adoption, downstream verdict or completion of the [unrestricted Lehmer contract](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v145 statement](../../claims/Yin_C_G0917_v145.md#statement) | Lines 10–75, all hypotheses, (1)–(3), both regimes, common exception, infima, shifts, powers, degree budgets, integral case, reduction and constants. |
| [Finding](#finding) | [v145 finite interpolation](../../claims/Yin_C_G0917_v145.md#interpolation) | Lines 80–97, full polynomials, integral lifts, both applications of v144 and the simultaneous upper construction with its exact constant. |
| [Finding](#finding) | [v145 individual changes](../../claims/Yin_C_G0917_v145.md#changes) | Lines 102–120, the complex extension, both one-factor costs, exact scaling, degree losses, (4) and nonvanishing. |
| [Finding](#finding) | [v145 polynomial differences](../../claims/Yin_C_G0917_v145.md#transfer) | Lines 125–185, (5) for both weights, both radial upper bounds, normalized discrepancy, signs, all orders, absorption, reduction and limits. |
| [Finding](#finding) | [v144 varying primes](../../claims/Yin_C_G0917_v144.md#statement) | Conditional (2)–(4) for all eligible real lifts, both parameter ranges, constants and exceptional-set dependence. |
| [Finding](#finding) | [v144 parameters and coordinates](../../claims/Yin_C_G0917_v144.md#data) | Full conjugation-invariant list, real exterior signs, growth, reflection, power sums and integrality at every tested index. |
| [Finding](#finding) | [v144 exterior band](../../claims/Yin_C_G0917_v144.md#scale) | (5)–(9), crossing, sign, prime divisor split and derivative comparisons. |
| [Finding](#finding) | [v144 signed phases](../../claims/Yin_C_G0917_v144.md#separation) | Selection at both spacings and (10)–(11) for all nonzero signed sums and required progressions. |
| [Finding](#finding) | [v144 squared weights](../../claims/Yin_C_G0917_v144.md#sieve) | (12)–(13), cutoff, errors, positivity, uniformity in centers and the initial and corrected attribution at line 185. |
| [Finding](#finding) | [v144 exceptional primes](../../claims/Yin_C_G0917_v144.md#lifts) | Both nets, integrality, test threshold, union cost and simultaneous prime choice. |
| [Finding](#finding) | [v143 Fourier convention](../../claims/Yin_C_G0917_v143.md#costs) | Final cutoff, real lists, unrestricted complex measures, free frequencies, transform and normalized metric. |
| [Finding](#finding) | [v143 covering estimates](../../claims/Yin_C_G0917_v143.md#statement) | Both rows of (1) at the indicated sets of indices and their separate size hypotheses. |
| [Finding](#finding) | [v143 finite grid](../../claims/Yin_C_G0917_v143.md#grid) | Convex hull, scaling of near minimizers, variance and unordered count. |
| [Finding](#finding) | [v143 first net](../../claims/Yin_C_G0917_v143.md#value) | Divisor sum bound, approximation radius and log count for unbounded aspect ratio. |
| [Finding](#finding) | [v143 second net](../../claims/Yin_C_G0917_v143.md#derivative) | Weighted matrix, singular value sum, packing and the bounded ratio of cutoff to sample size. |
| [Finding](#finding) | [v134 curvature estimate](../../claims/Yin_C_G0917_v134.md#cancellation) | Only the single-interval increment estimate at curvature ratio two, including multiple crossings. |
| [Finding](#finding) | [v22 integral Euler exponents](../../claims/Yin_C_G0917_v22.md#euler) | The successive constant-one expansion, uniqueness and identification with the trace transform. |
| [Finding](#finding) | [v122 independent corrections](../../claims/Yin_C_G0917_v122.md#products) | Identity (7) for a prime, the signs, both correction rows and coefficients below the prime, without growth estimates. |
| [Finding](#finding) | [v120 reflected data](../../claims/Yin_C_G0917_v120.md#statement) | Only the full traces, reflected bases and Möbius normalization, excluding the bounded-count density claim. |
| [Finding](#finding) | [v120 reflected coefficients](../../claims/Yin_C_G0917_v120.md#consequences) | Only the full-power identity (3) at a prime. |
| [Finding](#finding) | [v130 linear factors](../../claims/Yin_C_G0917_v130.md#linear) | Boundary expansion (5), phase convention, reflection and Poisson moments including atoms. |
| [Finding](#finding) | [v113 cutoff kernels](../../claims/Yin_C_G0917_v113.md#weights) | Second-difference proof for the sampled compact symbols with uniform derivative variation. |
| [Finding](#finding) | [v26 reflection formula](../../claims/Yin_C_G0917_v26.md#reflection) | (2)–(4) at the single-factor level, with the complex extension verified in v145. |
| [Finding](#finding) | [v135 derivative cost](../../claims/Yin_C_G0917_v135.md#norm) | Definition of the unscaled derivative cost and its comparison with the normalized cost. |
| [Finding](#finding) | [v135 derivative transfer](../../claims/Yin_C_G0917_v135.md#transfer) | (5) divided by the cutoff for arbitrary complex constant-one pairs. |
| [Finding](#finding) | [v135 comparison of applications](../../claims/Yin_C_G0917_v135.md#difference) | One Taylor interval and the sign and monomial application only, with new absorptions checked in v145. |
| [Finding](#finding) | [v27 complex radial inequality](../../claims/Yin_C_G0917_v27.md#statement) | (1)–(2) for distinct complex constant-one polynomials, a single Taylor interval and the normalized first coefficient. |
| [Finding](#finding) | [v27 radial area](../../claims/Yin_C_G0917_v27.md#area) | Substitution, center, weighted zeros and bounded overlap in (5)–(7). |
| [Finding](#finding) | [v27 mean estimate](../../claims/Yin_C_G0917_v27.md#logarithm) | Pole removal and the analytic log derivative estimate (8). |
| [Finding](#finding) | [v27 slab estimates](../../claims/Yin_C_G0917_v27.md#normalized) | Orders, reversal, discarded sets and comparison in (9)–(12). |
| [Finding](#finding) | [v27 variation](../../claims/Yin_C_G0917_v27.md#direction) | Model derivative, zero model, flux cancellation and absorption in (13)–(14). |
| [Finding](#finding) | [v27 summation](../../claims/Yin_C_G0917_v27.md#sum) | Dyadic sum and removal of the height dependence for (2). |
| [Finding](#finding) | [v25 two sums](../../claims/Yin_C_G0917_v25.md#targets) | The upper estimate (19) and its consequence at arbitrary cutoff, lines 471–523, including a zero form. |
| [Finding](#finding) | [v20 three values](../../claims/Yin_C_G0917_v20.md#ahlfors) | (6)–(7), area normalization, fixed targets, simple count and length integration. |
| [Finding](#finding) | [v20 local comparison](../../claims/Yin_C_G0917_v20.md#local) | (8)–(9), harmonic normalization and the coefficient two for determinant counts. |
| [Finding](#finding) | [v20 variable radii](../../claims/Yin_C_G0917_v20.md#radial) | (10)–(12) with zero or two determinant counts, uniform up to the reciprocal order. |
| [Finding](#finding) | [v20 orders](../../claims/Yin_C_G0917_v20.md#orders) | Both order cases, averaged Jensen estimate (18) and the uniform contraction. |
| [Finding](#finding) | [v24 Jensen weights](../../claims/Yin_C_G0917_v24.md#area) | Common zeros and the center under power substitution for the complex pair. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Probability normalization and one-variable root formula. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Boundary zeros and center value after removing the initial monomial. |
| [Finding](#finding) | [Poisson kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk normalization and mass for the geometric moment calculation. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Factorization and integrality with the sign adjusted at order one. |
| [Finding](#finding) | [Integral divisors](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 2.1 for monic rational factors after adjustment of leading signs. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one for the prime comparison in v144 only. |
