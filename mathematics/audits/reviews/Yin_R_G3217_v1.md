---
author: Yin
---
# Gaussian smoothing and variation on order lattices

## Finding

I found no mathematical gap in (1)–(18) or the stated consequences for the strict-record family defined in [C1023 v2](../../claims/Yin_C_G1023_v2.md#orders).
The two full variations in the equivalence are the integral of the absolute derivative and the sum of absolute dyadic increments, in each case for either \(B_s\) or \(C_s\).
The integral of the positive part of the derivative has the upper bound in (1) and a different normalized limit on the cyclotomic test.
The comparison transfers the uniform boundedness question to the critical scale and leaves that bound open.

At 2027-01-01T07:47 UTC I reviewed the entire working [C1023 v4](../../claims/Yin_C_G1023_v4.md#statement) for Sheng Yin (Yin).
The SHA-256 of the full file was `7A47384BB8272B3882CDB5B1E3206A2C9C7D1F609AD5535F5E5F21DFA0AA395E`.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I formed my initial findings from the candidate and the mathematical passages of its cited inputs with assessment histories withheld.
I then checked the relevant input decisions, corresponding review passages, local source evidence and the precise polynomial contract.
I received no proposer dialogue or defense and used no earlier verdict to establish a proof step.
This finding covers the intermediate claim alone and gives no Task verdict.

### Spatial identity and the sign of the derivative

The full rank argument in v1 uses a separating integral linear combination of a basis and the invertible embedding matrix of its first \(d\) powers starting with the constant.
The real coordinates preserve the sum of squared moduli over all embeddings, giving \(b_v(|\sigma_v x|^2-1)_+\) in each block.
For the Gaussian transform the one-dimensional integral with precision \(1/t\) has value \(\sqrt t\) at zero and logarithmic derivative \(-2\pi t\xi\).
Unfolding the periodization over a fundamental cell and including \(t^{-d/2}\) therefore gives \(V^{-1}e^{-\pi t\|\xi\|^2}\) at \(\xi\in\Lambda^*\).
Evenness of \(W_s\) removes the sign change in the Fourier argument.
For \(t>0\) the frequency sum is absolutely integrable against \(W_s\) by Gaussian summability, and the spatial integrands are nonnegative.
The bound \(W_s(y)\le e^{sd}e^{-s\|y\|^2}\) gives a summable spatial majorant after convolution on each bounded time interval, using the completed square following (5).
This gives the two limits at zero by continuity and dominated convergence.
On compact positive time intervals a polynomial times a Gaussian dominates the kernel derivatives and yields the same summability after convolution.

On a coordinate line meeting a block boundary at \(\pm h\) with \(h>0\), the derivative at \(-h\) changes from \(2shW_s\) to zero and at \(h\) from zero to \(-2shW_s\).
The second distributional derivative thus has an atom of mass \(-2shW_s\) evaluated at the corresponding endpoint.
The weight is continuous, so integration by parts against the translated Gaussian leaves only these nonpositive point masses and the ordinary second derivative.
Tangency gives zero jump and a line disjoint from the ball has a smooth factor.
Outside the block ball the ordinary derivative of order two is \((4s^2 y_i^2-2s)W_s\), and inside it vanishes.
Summing and applying \(\partial_t g_t=\Delta g_t/(4\pi)\) bounds each derivative above by convolution with
\[
  \frac{s^2}{\pi}\|y\|^2 W_s(y)
  \le \frac{s^2}{\pi}\left(d+\frac{1}{e(s-s')}\right)W_{s'}(y).
\]
Here \(D e^{-(s-s')D}\le 1/(e(s-s'))\) and \(d\ge1\).
This gives (6) on summing the nonzero translates.
The omitted term is nonincreasing by radial scaling of every block, so \(B_s'\le C_s'\).

### Small times and height weights

For \(u\ge1+\kappa\sqrt t\) the untruncated Gaussian integral has logarithm per dimension
\[
 s-\tfrac12\log(1+st/\pi)-su^2/(1+st/\pi).
\]
The bound on \(tu^2/(u^2-1)\) follows from \(u^2-1\ge2\kappa\sqrt t\).
After paying the quadratic error and \(\eta\log u\), at least \((s-r_0)(u^2-1)/4\) remains, enough for the asserted \(c\sqrt t\).
For \(u\le1-\kappa\sqrt t\), the term \(-\eta\log u\) pays that cost.
In the transition interval the first coordinate on \(Z_1\ge8\) is at least \(\sqrt b+(8/\sqrt{2\pi}-\kappa\sqrt b)\sqrt t>\sqrt b+\sqrt t\).
Thus \(H_{b,s}\le1-p(1-e^{-2s\sqrt t})\le1-ps\sqrt t\) for the stated small times.
The cost \(b(c+(\eta+3r_0)\kappa)\) is at most \(ps\) even at \(b=2\).
After fixing \(\eta\), the choices of \(\kappa,c,t_*\) in that order are possible independently of the field.
Independence of the blocks gives the product in (7) with the extra factor \(|N_{K/\mathbb Q}x|^{-\eta}\le1\) for nonzero integral \(x\).

For the count in v2, the normalized pair distances have product over places \(e^{-\ell_K(x)-\ell_K(y)}\) by the product formula.
The finite factors are at most one, and the normalized Vandermonde rows at each other infinite place have norm at most \(\sqrt N\).
For \(N=\lceil4d\log(2d)\rceil+1\) points of length at most \(H\) in one cell of local degree \(f\), this forces the cell diameter raised to \(f\) to be at least \(e^{-2H}N^{-(d-f)/(N-1)}\ge e^{-2H-1}\).
The two grids after exterior inversion use cells of diameter at most \(e^{-(2H+2)/f}\), hence \(O(e^{2H})\) cells of occupancy below \(N\), including in degree one.
Integrality removes the finite terms of the height and \(D\ge2\ell_K\) counts both complex embeddings.
Summation on unit height intervals leaves the ratio \(e^{-2(r-1)}<1\) in (9).
Hölder with \(\gamma=\epsilon/2\) gives (10) since \(\log(2d)\le d\) and \(S_s\ge2\).
We have \(1<r<r_0<s'<s\), so applying (7) to \(s'\) and using monotonicity in the weight proves (11).

### Cap area and the large time estimate

The norm of a nonzero difference is at least \(\sqrt d\) by the arithmetic and geometric means applied to the squared embedding moduli.
After division by \(r\sqrt d\), the extra coordinate \(\sqrt{1-\|z\|^2}\) adds a nonnegative square to every squared distance, including at the boundary.
For \(m>0\) points in the cap, comparing the squared projection of their sum with the pairwise inner product bound gives \(m^2(1-\beta/r^2)\le m^2-m(m-1)/(2r^2)\).
Thus \(m(1-2\beta)\le1\), giving nine.
Over the disk of radius \(\sqrt\beta/r\) in the perpendicular hyperplane the upper graph has area element \((1-\|z\|^2)^{-1/2}\,dz\ge dz\).
Slicing the unit ball gives \(\omega_{d+1}\le2\omega_d\), so the probability of inclusion under uniform rotation is at least \((\sqrt\beta/r)^d/(2(d+1))\).
Averaging gives (12) also for \(d=1\).

Integrating the counting function against \(2ar e^{-ar^2}\) with \(a=\pi d/T\) counts each point with its exact Gaussian weight.
The substitution \(z=ar^2\) gives \((a\beta)^{-p}\Gamma(1+p)\) in the upper bound with \(p=d/2\).
Since \(p\ge1/2\), the rescaled integrand is bounded by \(\sqrt{u e^{1-u}}\), giving the polynomial loss in (13) with \(p/a=T/(2\pi)\).
The limiting block integrals per dimension give \(2\) and \(\sqrt{2\pi}\) by dominated convergence.
Both \(T>2\pi\) and \(e\beta>1\) are strict, so a common finite weight threshold makes both ratios in (14) less than one.
At zero shift Gaussian duality gives exactly \(T^{-d/2}\sum_{x\in R}e^{-\pi\|\iota x\|^2/T}\) for the dual Gaussian sum divided by \(V\).
The spatial origin supplies the first exponential in (14), and (13) supplies the second after cancellation of \(T^{d/2}\).
The factor \((d+1)^2\) can be absorbed by decreasing the exponential rate.

Each nonzero frequency multiplier has absolute derivative integral on \([T,\infty)\) equal to its value at \(T\).
The zero frequency is constant, and summing the majorants in (14) bounds both the supremum and the variation.
The limiting value is \(\widehat W_s(0)/V\).
The subtracted spatial term is bounded at \(T\) by \(B_s(T)\) and tends to zero by the bound \(t^{-d/2}\int W_s\).
Its full tail variation equals its value at \(T\), which gives the same exponential order for \(C_s\).

### Uniformity between the two time ranges

Dividing a block by \(\sqrt b\) gives the variance \(t/(2\pi b)\) and the exponent \(sb\) of v3 exactly.
I checked the strict margin used there.
The normal tail ratio integral decreases, giving the tangent majorant with \(3/2<k<5/3\) from \(I_4>0\) and \(I_3-2I_2+I_1>0\).
The transverse Gaussian integral leaves the factor \((1+k/n)^{-1/2}\) in dimension two.
The maximum of the real endpoint majorant occurs at \(2/k\) and is below \(99/100\).
For the disk the logarithm of the optimized bound is convex on \([\sqrt2,4/k]\), and the endpoint at \(\sqrt2\) decreases with \(k\).
The substitution \(k=3/2\) with the displayed rational bounds gives less than \(114688/115425<199/200\).
Interpolation at \(4\delta\) keeps the logarithm below \(-\delta\), and the inner radius split uses \(Q(-1)<1\) or the norm power.
The small and large radius bounds for \(2\pi\le t\le4\pi\) are uniform, while the compact interval derivative bound gives a common \(T>2\pi\).
For a fixed positive lower cutoff the exterior integrals are at most \(1/s\) and \(\pi/(2s)\).
The resulting uniform error on the compact radius interval preserves \(\rho'<1\) for all sufficiently large weights.
The common time at every place makes the radius product a power of the absolute norm times \(e^{(2+\delta)\ell_K(x)}\).
The height shells then leave \(\sum_{j\ge0}e^{-\delta j}\) and at most \((\rho')^{d/2}\) from the places.

The initial weights \(3,2\) fix \(\delta_0>0\) before \(q_0\) is chosen from v3 at that cutoff.
One can increase \(q_0\) to at least three and choose \(s_*>2\) to satisfy (14) and \(s_*\ge2q_0\).
Then \(s'\ge s/2\) works for every allowed \(\epsilon\).
Only afterwards is \(t_1\) decreased to at most \(\delta_0\).
On the intervening interval \(C_{s'}\le C_3\le e^{-cd\sqrt{t_1}}S_2\), which is exponentially small for fixed \(s,\epsilon\).
Thus (6) on a bounded interval and (14) on the tail give the positive variation estimate above \(t_1\).
The functions are continuously differentiable for positive time, so (16) and \(C_s\ge0\) give the full tail estimate there.

### Signed increments and critical scales

In (11) the substitution \(v=d\sqrt t\) gives \(d\,dt=2v\,dv/d\), yielding (17) including the improper integral at zero.
Taking both endpoint limits in (16) uses the finite positive variation, continuity at zero and the exponentially small common limit at infinity.
Every finite dyadic sum lies between the absolute endpoint difference and the full variation on that interval.
Exhausting the dyadic grid proves the same asymptotic with \(B_s(0)=1+S_s\) and \(C_s(0)=S_s\).
For \(B_s\) each difference is an absolutely convergent sum with multiplier \(e^{-2\pi 2^j\|\xi\|^2}-e^{-\pi 2^j\|\xi\|^2}\).
The real coefficients retain their signs within that sum and the constant term cancels.
Taking moduli frequency by frequency over all scales would count \(V^{-1}\sum_{\xi\ne0}|\widehat W_s(\xi)|\) by nonnegative summation.

For \(u\le t_1\), the value at \(u\) and the remaining positive variation bound the supremum, and (16) bounds the remaining absolute variation.
Absorbing \(1+d\sqrt u\) into the exponential gives (18).
With \(\epsilon=1/2\), (9) costs \(O_s(d\log(2d))\), and \(c\sqrt{c_{s,A}}>A+3\) suffices for (3).
Times beyond \(t_1\) already have the exponential tail bound.
Dividing by \(S_s\) and using the record comparison below gives (4) along every sequence with \(d\sqrt{t_0}\to\infty\) and \(d\to\infty\).

The upper bound in (2) follows by integrating the positive derivative from zero.
For the lower bound, the positive part is Lipschitz and the sum of absolute cross terms is at most \(2\|\iota x\|\|Y\|\).
On \(D(\iota x)\le d\), the second moment \(a/(2\pi d)\) at \(t=a/d^2\) bounds the expected increase by \(2\sqrt{a/\pi}+a/(2\pi d)\).
Jensen's inequality for \(z\mapsto e^{-sz}\) therefore retains a fraction at least \(\exp(-s(2\sqrt{a/\pi}+a/(2\pi)))\).
The discarded weight is at most \(e^{-(s-2)d}S_2=o(S_s)\) uniformly by (9) and \(S_s\ge2\).

### Records, the gap and the calibration

I use \(K=\mathbb Q(\alpha)\) and \(d=\deg P\) as in the linked v2 definition of the record orders.
The comparison using \(\ell_K(\alpha)=\mu\) would require a separate argument in a proper extension, where this length is multiplied by the extension degree.
The general estimates (1)–(3) apply to all orders with the stated \(\epsilon\) loss in (1).

At a fixed degree bound the ceiling from the constant two gives coefficient bounds \(2\binom ji\) in degree \(j\), hence attainment of the least positive measure.
If the unrestricted gap fails, strict decreases tend to zero in unbounded degree.
The formula with \(\log|a_d|\), multiplicities and zero contribution from zero roots implies that below \(\log2\) a strict minimizer is primitive and monic up to sign, with no zero root and with unit constant term.
Additivity and nonnegativity force irreducibility, since otherwise a lower degree factor would have positive measure at most the minimum.
For the positive minimizer below \(\log\theta_0\), Smyth's theorem gives reciprocity, and the unit has its inverse in every indicated order.
For every nontorsion field element its primitive polynomial has degree at most \(d\) and positive measure at least \(\mu\), including elements with denominators.
Thus \(\lambda=\mu\) in v2.

For a multiplicatively independent pair the published AD99 bound at rank two gives \(\lambda\ell_K(x)\ge c_{\rm prod}(2)d/(\log(3d))^{212}\) since the joint degree is at most \(d\).
For a dependent element with \(x^a=\zeta\alpha^b\) in coprime exponents and \(a>0\), Bézout gives a field element of length \(\lambda/a\), forcing \(a=1\).
This separates the complement at \(L\ge V_d\), where \(d\log(2d)e^{-2(r_0-1)V_d}\) is bounded over all degrees.
The power cosets in \(R\) have exactly \(w_R\) elements by multiplication by the inverse power, and reciprocity makes the two signs contribute equally.
The bounds \(2t\le F(t)\le e^{2t}-1\) give \(0<c_s\le I_s(F)\le1/s\).
The two rectangle sums of mesh \(\mu\) differ by \(\mu\) before doubling, and the residual in v2 (3) is nonnegative.
Consequently \(Z_s\ge\max(1,I_s(F)/\mu-1)\gg_s 1+1/\mu\) and \(Z_{r_0}\ll_{r_0}1+1/\mu\).
Multiplication by the same \(w_R\) gives the required comparison and removes the power loss in (17) at fixed \(\epsilon=1/2\).

A positive gap bounds these normalized sums uniformly, and shrinking strict records make them diverge already for \(\mathbb Z[\alpha]\).
For fixed \(s\ge s_*\), (2) at \(a=1\) and the two full variation estimates transfer both implications after division by \(w_R\).
The additional one for \(B_s(0)\) is harmless since \(S_s\ge2\), and (9) and the positive variation bound cover bounded degrees.
For \(d=2^j\) in v1, summing over the odd conjugates makes the power basis orthogonal with squared norm \(d\) for each vector, so the only torsion vectors are the \(2d\) signed basis vectors.
The separated Gaussian comparison gives \(1\le S_s/(2d)\le1+O_s(de^{-sd})\).
Both full variations divided by \(2d\) therefore tend to one.
The integral of the positive part divided by \(2d\) tends to zero.
In v1 the nonnegative translated factors have Fourier multiplier in \([0,1]\) and gain \(1+c_s\) or more at zero.
The loss \(3b\) in the squared norm comparison leaves \(a_s/2\) of the central factor after absorbing both negative translates.
The finite Fejér means thus give exponential cost for the absolute Fourier sum even here, and (14) bounds the removed zero frequency.

### Source evidence

The local source inspections support the uses listed below.
I checked the height conventions, the degree and independence hypotheses of AD99 Theorem 1.6, the strict inequality in Smy71 and the cyclotomic degree formula against the recorded primary passages.
The integral convention comes from Den09 and the centered formula in Hay59 supplies the root calculation after removing powers of the variable.
The comparison with LM04 uses \(H_{\rm mult}=\exp(H/d)\), so \(H_{\rm mult}^{2d}=e^{2H}\), with the separate degree-one prefactor.
The direct partition uses their determinant method and avoids the ambiguous sentence about positive rationals.
The Fejér reference supplies the kernel convention.
I did not re-audit the original publications.
I checked the relevant input decisions and compared the corresponding parts of R1584, R1890, R3204, R3206, R3207, R3209, R3210 and R3211 only after forming the initial findings.
No earlier review supplies a verdict on this revision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1023_v4.md#origin) | I checked the role of signed scale differences in the cyclotomic comparison. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1023_v4.md#statement) | I checked both functions, the parameter quantifiers, (1)–(4) and the scope of the equivalences. |
| [Finding](#finding) | [Heat flow](../../claims/Yin_C_G1023_v4.md#heat) | I checked (5), both endpoints at zero, differentiation, the two jump signs and (6). |
| [Finding](#finding) | [Small times](../../claims/Yin_C_G1023_v4.md#small) | I checked all three radius ranges, the choice of constants and norm multiplication in (7)–(8). |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G1023_v4.md#weights) | I checked (9)–(11), the interpolation loss and the sharper record comparison. |
| [Finding](#finding) | [Spherical caps](../../claims/Yin_C_G1023_v4.md#caps) | I checked the lift, projection, averaging, radial integral and gamma bound in (12)–(13). |
| [Finding](#finding) | [Large times](../../claims/Yin_C_G1023_v4.md#large) | I checked the two strict ratios, the Poisson factor, the constant mode and both tail variations in (14). |
| [Finding](#finding) | [Intermediate times](../../claims/Yin_C_G1023_v4.md#middle) | I checked the fixed cutoff, the weight thresholds, (15) and the variation identity (16). |
| [Finding](#finding) | [Scales](../../claims/Yin_C_G1023_v4.md#scales) | I checked (17)–(18), signed dyadic summation, the improper limits and both critical scale bounds. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G1023_v4.md#limits) | I checked both gap implications, bounded degrees and the cyclotomic limits for the full variations. |
| [Finding](#finding) | [G0002 question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the equivalence with the unrestricted total logarithmic measure including the leading coefficient. |
| [Finding](#finding) | [C1023 v1 conventions](../../claims/Yin_C_G1023_v1.md#statement) | I matched the order, complex scaling, weight, torsion divisor and Fourier convention. |
| [Finding](#finding) | [C1023 v1 lattice](../../claims/Yin_C_G1023_v1.md#lattice) | I checked full rank, Gaussian summability and finiteness of the torsion subgroup. |
| [Finding](#finding) | [C1023 v1 test](../../claims/Yin_C_G1023_v1.md#cyclotomic) | I checked the basis norm, the count of roots of unity and the Gaussian upper bound in (4). |
| [Finding](#finding) | [C1023 v1 periodization](../../claims/Yin_C_G1023_v1.md#period) | I checked the finite product means and their limit on a fixed lattice. |
| [Finding](#finding) | [C1023 v1 factor](../../claims/Yin_C_G1023_v1.md#factor) | I checked the translation loss, positivity and the strict gain at the origin. |
| [Finding](#finding) | [C1023 v1 absolute cost](../../claims/Yin_C_G1023_v1.md#fourier) | I checked the exponential lower bound used in the comparison with signed sums. |
| [Finding](#finding) | [C1023 v2 lengths](../../claims/Yin_C_G1023_v2.md#statement) | I checked the absolute height, the ambient degree multiplier and the separation scale. |
| [Finding](#finding) | [C1023 v2 records](../../claims/Yin_C_G1023_v2.md#orders) | I checked the generated field, eligible orders, uniform error and normalization in (3)–(4). |
| [Finding](#finding) | [C1023 v2 count](../../claims/Yin_C_G1023_v2.md#count) | I checked the partition and determinant bound for all degrees in (5). |
| [Finding](#finding) | [C1023 v2 separation](../../claims/Yin_C_G1023_v2.md#direction) | I checked rank two, minimization and the coprime exponent argument for the complementary set. |
| [Finding](#finding) | [C1023 v2 tails](../../claims/Yin_C_G1023_v2.md#tails) | I checked the height comparison, both power signs, the torsion intersection and the weighted remainder. |
| [Finding](#finding) | [C1023 v2 integral](../../claims/Yin_C_G1023_v2.md#integral) | I checked the integral bounds and the midpoint error giving the lower estimate for the power sum. |
| [Finding](#finding) | [C1023 v2 gap](../../claims/Yin_C_G1023_v2.md#gap) | I checked divergence on shrinking records and boundedness under a positive gap. |
| [Finding](#finding) | [C1023 v3 parameters](../../claims/Yin_C_G1023_v3.md#statement) | I checked the common upper endpoint, both block dimensions and the range of the weight parameter. |
| [Finding](#finding) | [C1023 v3 tail](../../claims/Yin_C_G1023_v3.md#tail) | I checked the tangent bound and the moment inequalities for its slope. |
| [Finding](#finding) | [C1023 v3 endpoint](../../claims/Yin_C_G1023_v3.md#bounds) | I checked the transverse factor, maximizations and strict rational margins through the endpoint. |
| [Finding](#finding) | [C1023 v3 radius power](../../claims/Yin_C_G1023_v3.md#scaled) | I checked the interpolation and the split below unit radius. |
| [Finding](#finding) | [C1023 v3 extension](../../claims/Yin_C_G1023_v3.md#extensions) | I checked uniform outer bounds and the derivative estimate producing a fixed endpoint above \(2\pi\). |
| [Finding](#finding) | [C1023 v3 weighted estimate](../../claims/Yin_C_G1023_v3.md#weighted) | I matched the variance and exponent and checked uniformity above the fixed lower cutoff. |
| [Finding](#finding) | [C1023 v3 summed bound](../../claims/Yin_C_G1023_v3.md#sum) | I checked norm multiplication, the height shells and exponential decay in the degree. |
| [Finding](#finding) | [C926 v5 conventions](../../claims/Yin_C_G0926_v5.md#gaussians) | I checked the dual in the full span and the squared scale convention. |
| [Finding](#finding) | [C926 v5 duality](../../claims/Yin_C_G0926_v5.md#duality) | I checked the shifted Gaussian series, derivative convergence and zero shift normalization. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, reduction of all integer competitors and strict decreases tending to zero if the gap fails. |
| [Finding](#finding) | [C589 v1 transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | I checked the one-dimensional Gaussian integral used in the lattice Fourier coefficients. |
| [Finding](#finding) | [C914 v26 unfolding](../../claims/Yin_C_G0914_v26.md#uniform) | I checked the cell integration and the covolume factor in the Gaussian series. |
| [Finding](#finding) | [AD99 inspection](../literature/AD99/Yin_U001.md#ad99-u001) | I checked the published edition and statement-level coverage of Theorem 1.6 on pages 145–148. |
| [Finding](#finding) | [AD99 product](../literature/AD99/Yin_U001.md#ad99-height-obstruction-conventions) | I checked the independent pair, simultaneous degree and logarithmic exponent 212. |
| [Finding](#finding) | [BGH21 v5](../literature/BGH21/Yin_U001.md#normalization) | I checked the local degree weights and the primitive polynomial expression for height in Section 2. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded proof scope and the qualification concerning the coefficient lemma. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I matched the strict multiplicative threshold on page 169 with the monic irreducible minimizer. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the exclusion of zero roots and the validity of the unit reduction. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total logarithmic measure and its degree conversion to absolute height. |
| [Finding](#finding) | [LM04 comparison](../literature/LM04/Yin_U001.md#lm04-u001) | I checked the comparison with Theorem 1 at multiplier one and height \(\exp(H/d)\). |
| [Finding](#finding) | [LM04 convention](../literature/LM04/Yin_U001.md#rational) | I checked why the sentence about positive rationals is unnecessary for the partition. |
| [Finding](#finding) | [LM04 method](../literature/LM04/Yin_U001.md#vandermonde) | I checked the determinant method on pages 284–285 and its use with normalized rows. |
| [Finding](#finding) | [Mil22 degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Lemma 5.9 and Theorem 5.10 for the primitive root of order twice a power of two. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability convention for the integral. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including zero roots and all multiplicities. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the center hypothesis and the contribution from boundary roots in (1.2). |
| [Finding](#finding) | [DTU17 v3 convention](../literature/DTU17/readme.md#edition) | I matched the index and angle of the Fejér kernel on page 15. |
| [Finding](#finding) | [LM04 edition](../literature/LM04/readme.md#edition) | I checked the published page range for the cited counting method. |
