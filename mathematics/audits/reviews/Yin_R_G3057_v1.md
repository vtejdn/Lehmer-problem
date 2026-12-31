---
author: Yin
---
# Independent review of integral finite free products near the trace interval

## Finding

I found no unresolved mathematical gap in the statement, the complete argument through (18), the rational examples or the consequence for whole reciprocal lifts in C1011 v4.
The concentration conclusion holds for fixed \(\delta>0\) under the stated rank, integrality and upper root bounds.
The classification before the divisibility test assumes the stated decomposition of the limiting output law.
The conclusion allows the input, the positive integer and the exceptional set of \(o(n)\) roots to vary.
This review makes no Task determination and gives no conclusion for a vanishing smaller rank fraction or an isolated integral factor of a rational output.

At 2026-12-31T06:07 UTC I reviewed the working file [Yin_C_G1011_v4](../../claims/Yin_C_G1011_v4.md#statement) for Sheng Yin as a separate Codex agent with no role in developing the proof.
The SHA-256 of the entire file was `A0F1E56A976FBF928906AC7ACD4880C134293FD03F7FFFA94177F9BCCD1F87E9`.
The delegation supplied the mathematical objective, project context, fixed target and requested checks.
I formed my initial findings from the candidate and the cited mathematical passages of C1003 v2 and C904 v341 with assessment histories withheld.
I then checked the relevant input decisions, the cited additive review and the source evidence below.
I used no proposer discussion, defenses or earlier verdict on this candidate.

### Finite lists and exact atoms

A fixed set of \(j\) positions has uniform image under the permutation, which gives the single divisor \(\binom nj\) in (1).
The first signed coefficient is \(n\bar a\bar b\), and \(e_r(a)e_r(b)>0\) while all higher products vanish.
These facts give both normalizations and the exact zero multiplicity in (4).

For upper half-plane \(X\) the initial diagonal has all finite zeros strictly above the real axis.
Zero entries of \(b\) lower its degree and introduce no finite zeros.
In the specialization with \(k\) slots, \(Q(u)\ne0\) makes the degree of \(v^kQ(u+1/v)\) exactly \(k\).
Its zeros away from zero are strictly below the line, so the logarithmic derivative has strictly negative imaginary part on the punctured closed upper half-plane if there is any such zero.
The remaining case gives \(k/v\).
Differentiation gives the stated \(k v^{k-1}Q_1(u+1/v)\), and \(t=u\) is covered by \(Q_1(u)=Q(u)\).
This proves nonvanishing for every real replacement, including negative entries.
For the original lists all summands have sign \((-1)^n\) at negative \(X\), so the \(r\) nonzero roots are positive.

For \(n>1\) the pencil has coefficient \(B_0\) with leading term \(\bar b X^{n-1}\).
Uniform convergence of \(-F_t/t\) on a circle isolating a hypothetical nonreal zero of \(B_0\) gives the strict disk comparison and excludes that zero.
The quotient \(F_0/B_0\) takes no real value in the upper half-plane and has positive imaginary part high on the imaginary axis.
The real derivative of \(F_t/B_0\) is consequently nonnegative to the right of the largest zero of \(B_0\).
If the largest zero of \(B_0\) lay strictly beyond all roots of \(F_t\), the quotient would tend to positive infinity from the right, contradicting monotonicity.
A shared largest root gives \(B_0=0\) there and also permits the comparison.
Increasing one entry therefore leaves the new monic polynomial nonpositive at the old largest root.
Keeping just one entry gives \(X^{n-1}(X-a_i\bar b)\), and exchanging lists gives the other bound in (5).
For \(n=1\) the root is the product.
The positive root products of the inputs are integers at least one, so the two means are at least \(r/n,s/n\), respectively.
This supplies a common compact interval even for initially unrestricted inputs.

For an irreducible factor of degree \(l\) the discriminant estimate gives \(b_0/l\le 1/l+\sqrt{\log C/\log(1/d)}\).
Degree weights count repeated factors correctly.
After choosing a large cutoff, one may shrink an interval about any fixed point to exclude all other roots from the finite set of smaller factors.
Continuous cutoffs then give convergence of the exact multiplicity fraction, even at an atom of a law with other support accumulating there.
Equal conjugate multiplicities pass to the limit.
For rational output the product bound \(2^{-n}\le d^k C^n\) prevents a positive fraction of nonzero roots from collapsing to zero.
Thus (6) holds on simultaneous subsequences, and boundedness justifies passage of the means.

### Integral limits with exceptional roots

The roots of the integral polynomial \(F(X+2)\) lie in \([-2,2+o(1)]\), as required for C1003 v2, (5).
For an input with limit supported on \([0,4]\), compactness and continuity give vanishing mean of the excess \(e\) even if some individual roots stay above four.
An irreducible factor of degree greater than one misses both rational branch values.
Its lift is monic integral with \(2l\) distinct nonzero roots, and each trace contributes two absolute log moduli equal to its excess.

The reflected distance is exact across the circle and the difference of the squared moduli on the same side is \((1-|w_i|^2)(1-|w_j|^2)\).
Smoothing costs at most \(-\tfrac12\log s_0\) per ordered pair in the negative logarithm.
The sum of the off-diagonal log distances before reflection is the log absolute discriminant and is nonnegative.
After division by \(L^2\), the two radial losses sum to \(2(1-1/L)E(W)\), and the diagonal costs at most \(L^{-1}\log(1/(1-s_0))\).
The series is absolutely convergent at fixed \(s_0<1\).
Bounding one nonnegative mode at a time, taking the degree limit with \(E(W)\to0\), then sending \(s_0\) to one gives vanishing of every fixed positive mode.
Compact bounds on radii and reciprocal radii control the replacement by phase powers for either sign of the exponent.
The trace moments therefore converge to those of \(2+2\cos\theta\), giving the stated density and weak convergence by uniform approximation.

For a fixed test function a failure of uniform approximation over \(l>N,\ E(W)\le1/N\) along unbounded cutoffs would contradict that sequential limit.
For each fixed \(N\) the degree weight with \(E(W)>1/N\) is bounded by \(N\) times the total mean excess.
The remaining bounded degrees have limiting weights determined by exact atoms.
Taking the sequence limit before increasing \(N\) proves (7) without uniform decay of the largest excess.
The constant Fourier term in the two geometric series gives (8), with negative sign on the negative axis.

### Coefficients and analytic continuation

For \(0<u<\alpha\), each law has positive mass strictly exceeding \(u\) on the positive half-line.
Strict increase of \(D_\eta(-t)\) in \(t>0\) gives the inverse on the required open interval.
The Bernoulli sum has at least \(3/4\) of its probability within \(\sqrt n\) of its mean, placing a probability at least \(3/(4(n+1))\) within \(o(n)\) indices of \(\lfloor un\rfloor\).
Weak convergence supplies more than \((u+\epsilon)n\) entries above a fixed positive threshold for a suitable \(\epsilon>0\).
The successive coefficient ratio bounds used to prove (10) follow by counting each enlarged subset \(j+1\) times.
Including the fixed multiplier \(t_\eta\), both ratios and their reciprocals stay bounded throughout that index range.
The logarithmic cost of reaching the desired index is \(o(n)\).
Differentiating the resulting equality of limiting functions is valid on the open interval by compact support and the positive inverse derivative.
The terms involving \(t_\eta'\) cancel, and the all-ones list gives \(t_\sigma=t_\lambda t_\rho(1-u)/u\), exactly (9).

For a nonscalar input the strict variance inequality for \(1/(w-t)\) gives \(\Im(1/G_\eta(w))>\Im w\).
Both \(h_\eta\) and \(M_\eta\) take upper half-plane values there, so their product relation with \(w\) gives the strict angular bound without a change by \(2\pi\).
On the negative ray \(h_\eta>0\).
Projection of the reciprocals onto their middle direction gives the stated lower bound for \(|G_\eta|\), controlling \(1/h_\eta\) near zero.
The positive limit \(1/m_1(\eta)\) at infinity completes the lower modulus bound for the maps.
After the inner radius is fixed, continuity away from zero and the same limit supply the outer radius.

One map sends the negative boundary ray to angle \(\theta\), and the next sends that angle strictly inside.
Both radial inclusions are strict.
Every sector fixed point of the composition lies between the chosen radii since the first image already satisfies the lower bound.
The logarithm off the positive ray is single valued on neighborhoods of the compact sector and both images.
In the rectangle the homotopy to an interior constant prevents boundary zeros.
At each parameter the difference from the identity has only finitely many zeros, and the strict disk comparison around them plus compact separation elsewhere preserves their count with multiplicity.
The resulting unique simple zero remains simple in the original coordinates.
Local holomorphic solutions persist in the strict sector as \(z\) varies and agree on overlaps by uniqueness.

The local inverses at infinity have leading terms \(z/m_1(\eta_{3-i})\) by (6).
On the large negative ray real uniqueness and (9) give the product \(zM_\sigma(z)\), hence the identity holds as a germ at infinity.
For \(z=\mathrm i R\) with \(R\) large the two germ values have positive imaginary parts, and the coupled equations give negative real parts.
They therefore coincide with the sector solutions on a ray inside the domain.
The identity theorem gives (11) throughout the upper half-plane.
Both sums of angles lie in \((0,2\pi)\), proving (12).

### Positive mass and the two endpoints

At a positive atom \(x\) of mass \(d\), the common \(D\) diverges and the product tends to \(x\), bounding both arguments above and away from zero in modulus.
The expansion of \(M_\sigma\) gives subsequential angle ratios with sum \(1+1/d\) and each at least one.
The scaled kernel \((\Im\omega_i/|\omega_i|)\omega_i/(\omega_i-t)\) is bounded by one in modulus and vanishes in the limit off \(x_i\).
Its integral has limiting modulus \(ds_i\), so the mass at \(x_i\) is at least \(ds_i\) even for tangential approach.

Distinct products cannot come from disjoint pairs by (13).
Two pairs sharing one coordinate force every other pair to contain it.
The opposite masses exceed the positive deficit of the shared mass, which proves finiteness.
With common first mass \(p_0\) and \(k\ge2\), the sum is at most \(1-k(1-p_0)<p_0\le\alpha\).
For a single pair the opposite mass is strictly below one, giving total mass less than \(p_0\le\alpha\).
With common second mass \(q_0\) the bound is \(\alpha-k(1-q_0)<\alpha\).
The empty case also leaves positive mass since \(\alpha\ge\delta\).
The decomposition of \(\sigma\) now forces \(c>0\).

On compact intervals above four the separation of \(D_\sigma\) from one and the product formula bound both moduli above and away from zero.
The angular bounds give \(\Im\omega_i(x+\mathrm i y)\) between positive multiples of \(y\).
The first Fourier coefficient on the circle of radius \(y/2\) has modulus \(y|\omega_i'|/4\), giving a local derivative bound and continuous real limits.
Reflection and the lower angle bound give \(\omega_i'(x)/\omega_i(x)\ge1/x\), so each image is open and extends to infinity.
The inverse-square integral is locally bounded on the image by Fatou's inequality applied to (11), since compact image intervals have compact inverse intervals.
Integration in the image variable excludes even singular mass in that open interval.
Thus the real branches approach the respective maxima from above when \(D_\sigma\) diverges at four.

The limiting product is \(AB=4\).
In \(D(\omega_1\omega_2/4-1)\) the cross term tends to zero, while \(D(x/4-1)+(x/4)D/(D-1)\to\sigma(\{4\})+1\), giving \(P+Q=1+\sigma(\{4\})\).
Both masses are positive since neither input is scalar.
Each embedding preserves the product four and sends both maxima to nonnegative conjugates bounded by the original maxima.
Equality of the products forces equality in both bounds, so the maxima are positive integers.
For maximum one or two, (7) excludes an arcsine part, and the norm of the atom or of its difference from one gives the stated finite supports.

When both maxima equal two, the bounded remainders at the two simple input poles give \(x-4=4\sigma(\{4\})/D+O(D^{-2})\).
A positive atom there would leave a bounded remainder in \(D\) after subtracting its pole, contradicting the divergent arcsine term.
At zero the positive atoms are finite in number, so \(d_\sigma(y)\sim4(y-1+\alpha)^2/c^2\).
If \(\alpha<\beta\), then \(1-\alpha\) is interior for \(d_\rho\), so only \(d_\lambda\) vanishes in (9) and the product has order one.
If \(\alpha=\beta=1\), two linear factors and a simple pole again give net order one.
For equal rank fractions \(t_0<1\), the masses at one sum to \(2t_0-1<1\), excluding the product one.
The only possible positive atom is now \(2\).
The full mean identity becomes \(2t_0=2t_0+UV\), forcing one law onto zero and two.

### Projection and rational inversion

Reciprocal scaling preserves each coefficient product and the common transform values.
In the rescaled case the other input already has finite support, so integrality after scaling is unnecessary.
Solving the projection equation gives \(w=zD/(D-1+\gamma)\) and \(G_\nu(w)=(D-1+\gamma)/z=Y(z)\).
Since \(\gamma\ge\alpha\), subtracting the indicated atom leaves a positive measure of mass \(\gamma\).
Its finite atomic part and \(c>0\) make \(y(u)\) rational, with divergence of one sign at each exterior endpoint.
Thus \(W\) has a simple pole at zero and the two finite values in (16).

Clearing a common denominator of the monomials in \(W,y\) gives quadratic growth in their number and only linear growth in their degrees.
The resulting polynomial relation involves the second variable because \(W\) is nonconstant.
The simple pole at zero gives \(W\) an inverse defined near infinity, so the relation for \(G_\nu\) holds on an open set and then throughout the upper half-plane.
At each atom the transform diverges vertically, forcing the leading coefficient polynomial to vanish there.
This proves finiteness of the atoms before using rationality of the atomic transform.

Equation (17) follows from \(J(u)-2=u+u^{-1}\) and \(1/G_{\mathcal A}(J(u))=u^{-1}-u\).
If \(c_\nu>0\), the inverse branch of \(1/J\) at zero gives \(v'(0)=\gamma\).
The two recovery formulas and (15) express the forward and inverse germs rationally, with nonzero arcsine coefficients on both sides.
Coprime homogeneous representatives stay free of common projective zeros under substitution, so both degrees are one.
Only rational identities are evaluated at the endpoints.
The unique preimages of four and zero under \(J\) force \(v\) to fix \(1,-1\) as well as zero, contradicting \(\gamma<1\).

For \(c_\nu=0\), (15) and (17) give a rational inverse to \(W\) itself.
The pole and the two values force \(W=2+2/u\), then \(\gamma=1/2\) and \(y=u/(2(1-u^2))\).
The two residues of \(G_\nu\) at zero and four are each \(1/2\).
Uniqueness by compactly supported moments and reversal of the scalings give precisely (3).
For the even-degree examples all paired products lie in \(\{0,4\}\).
Positivity of the average above four and real-rootedness bound the output.
Substitution into (9) gives \(d_\sigma(y)=(2y-1)^2/(y(1-y))\), whose branch \(y>1/2\) recovers the claimed law on every convergent subsequence independently of (7).

### Divisibility and the lift

Exact atoms give the two integral exceptional polynomials of degrees \(h_a,h_b=o(n)\) and constant terms one.
Subtracting the two Dus10 estimates gives \(\log(9/8)+o(1)>0\), ensuring a prime in the stated interval for every sufficiently large \(n\).
For \(n/4\le j\le n/3\), both \(j,n-j\) are less than \(\ell\) and \(n<2\ell\).
Thus the binomial divisor has valuation one.
For each list \(h<j<m\) and \(m+h<\ell\), so all factors divided out in (18) are units, including the power of the positive integer maximum.
The binomial ratio gives the falling product in \(j\) and the complementary factors \(m-j+i\) exactly as written.
The value at zero is nonzero even for \(h=0\).
The two polynomials therefore exclude at most \(h_a+h_b\) of the \(n/12+O(1)\) distinct residues, all eventually within rank.
A surviving index violates integral divisibility.
On any subsequence uniformly failing (2), a scalar limit would be positive by the rank bound and an integer by conjugacy, with exact multiplicity fraction tending to one.
This closes the subsequence argument.

Each quadratic in the lift has constant term one, with unit-circle roots throughout \([0,4]\), including double roots at the endpoints.
Above four the larger log modulus is \(\operatorname{arcosh}((x-2)/2)\).
The omitted zeros contribute only powers of \(Z+1\).
Monicity forces the clearing scalar to be integral, and its cost \(\log|N|\) forces \(|N|=1\) eventually for measure tending to zero.
Descending through the distinct monic leading degrees \(r+j\) then recovers integrality of \(f\).
Nonnegativity of every summand forces the required upper root bound with no division by degree.

### Source scope

I found the recorded sources adequate for the stated uses.
I accepted the disk comparison with multiplicities, the primitive product rule over the integers, compact interval approximation, the weighted prime estimate and the centered boundary formula at their recorded statement and applicability depth.
I checked the local deductions, including the leading coefficient in the total natural logarithmic measure.
I did not independently audit the original source proofs or Dusart's numerical checks.
The local specialization proof establishes the needed nonvanishing implication of disk coincidence and the real-rootedness assertion.
On the rendered fourth page of Zho15 v3, \(1/z=-1/d_\mu(y)\) lies in the left half-plane of the inverse convention, giving \(\Sigma_\mu((y-1)/y)=y/((1-y)d_\mu(y))\).
AFPU24 uses the common finite range through \(r\) and the open limit range \(0<u<\alpha\) here.
Those comparisons supply no premise for the coefficient limit or the sector construction.
The earlier additive review supplies provenance only.
I checked the cited passages directly and used no transfer of its verdict to this product.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G1011_v4.md#origin) | I distinguished the additive precedent from the multiplicative problem for whole lifts. |
| [Finding](#finding) | [C1011 v4 statement](../../claims/Yin_C_G1011_v4.md#statement) | I checked the quantifiers, two ranks, varying integer, conditional classification and rational realizations. |
| [Finding](#finding) | [Input bounds](../../claims/Yin_C_G1011_v4.md#bounds) | I verified the polarization step, real pencil, positive roots, means and uniform compactness. |
| [Finding](#finding) | [Exact atoms](../../claims/Yin_C_G1011_v4.md#atoms) | I checked discriminant separation, exact conjugate masses and the rational output bound at zero. |
| [Finding](#finding) | [Integral limits](../../claims/Yin_C_G1011_v4.md#integral) | I verified (7) with exceptional roots, the two cutoff limits and the signs in (8). |
| [Finding](#finding) | [Coefficient limit](../../claims/Yin_C_G1011_v4.md#inverse) | I checked the interior Bernoulli estimates, differentiation of the limiting identity and the normalization of (9). |
| [Finding](#finding) | [Holomorphic branches](../../claims/Yin_C_G1011_v4.md#sector) | I checked both sector boundaries, the simple fixed point, the germ identification and the angle identity. |
| [Finding](#finding) | [Positive output atoms](../../claims/Yin_C_G1011_v4.md#positive) | I verified the scaled kernel estimate, the finite family of pairs and strict residual mass. |
| [Finding](#finding) | [Upper endpoint](../../claims/Yin_C_G1011_v4.md#upper) | I checked reflection, exclusion of the supports, the product expansion and conjugate rigidity. |
| [Finding](#finding) | [Two maxima equal to two](../../claims/Yin_C_G1011_v4.md#lower) | I checked the pole remainder, all rank cases at zero and the full mean computation. |
| [Finding](#finding) | [Projection input](../../claims/Yin_C_G1011_v4.md#projection) | I checked reciprocal scaling, positivity of the residual measure, the germ equations and both endpoint values. |
| [Finding](#finding) | [Rational inversion](../../claims/Yin_C_G1011_v4.md#mobius) | I checked algebraic dependence, finiteness of atoms, both inverse cases and recovery of the laws. |
| [Finding](#finding) | [Rational examples](../../claims/Yin_C_G1011_v4.md#example) | I verified the root bounds and convergence for all three pairs without assuming the output decomposition. |
| [Finding](#finding) | [Prime obstruction](../../claims/Yin_C_G1011_v4.md#prime) | I checked the available prime, all modular units, the polynomial root counts and the subsequence conclusion. |
| [Finding](#finding) | [Whole lift](../../claims/Yin_C_G1011_v4.md#limits) | I checked the root formula, scalar cost, triangular recovery and scope restrictions. |
| [Finding](#finding) | [C1003 v2 pencil](../../claims/Yin_C_G1003_v2.md#bounds) | I checked the real pencil comparison after division of the varying coefficient by its positive leading coefficient. |
| [Finding](#finding) | [C1003 v2 integral laws](../../claims/Yin_C_G1003_v2.md#integer) | I checked compact extraction, the translation for the full output and the stronger outlier estimate required for inputs. |
| [Finding](#finding) | [C1003 v2 analytic argument](../../claims/Yin_C_G1003_v2.md#analytic) | I compared simplicity and holomorphic dependence with the new sector proof. |
| [Finding](#finding) | [C1003 v2 boundary argument](../../claims/Yin_C_G1003_v2.md#edges) | I checked the Fourier estimate and support exclusion with the multiplicative angle bounds. |
| [Finding](#finding) | [C1003 v2 decision](../../claims/Yin_C_G1003_v2.md#decision-almost-scalar-input) | I confirmed the scope and review selection of the cited additive precedent. |
| [Finding](#finding) | [R2963 finding](Yin_R_G2963_v1.md#finding) | I checked the recorded additive review scope after forming my own findings. |
| [Finding](#finding) | [C904 v341 reflection](../../claims/Yin_C_G0904_v341.md#arcs) | I checked the two pointwise distance cases and smoothing independently of the embedding estimates. |
| [Finding](#finding) | [MSS15 v2 Definition 1.4](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I matched the signed coefficients and the single binomial factor in dimension \(n\). |
| [Finding](#finding) | [MSS15 v2 Theorem 1.6](../literature/MSS15/Yin_U001.md#mss15-u001) | I checked the nonnegative input comparison at statement depth and verified the needed real variations locally. |
| [Finding](#finding) | [BBL09 v2 Theorem 4.6](../literature/BBL09/readme.md#disk-coincidence) | I checked the convex disk hypothesis for symmetric multi-affine polynomials of possibly lower degree. |
| [Finding](#finding) | [Sha23 Corollary 7.44](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked strict boundary separation and multiplicities for the pencil limit and the fixed point count. |
| [Finding](#finding) | [Hun74 Lemma III.6.11](../literature/Hun74/readme.md#primitive-products) | I checked that the primitive integer factors have unit leading coefficients by monicity and the primitive product rule. |
| [Finding](#finding) | [Enc26 approximation](../literature/Enc26/readme.md#uniform) | I checked rescaling to the unit interval for moment convergence and uniqueness. |
| [Finding](#finding) | [AP16 v2 Cauchy convention](../literature/AP16/Yin_U001.md#transforms) | I verified the sign of the kernel for compact real probabilities. |
| [Finding](#finding) | [Zho15 v3 section 2.2](../../literature/pdf/Zho15--arxiv-v3.pdf#page=4) | I checked the inverse domain, the transform substitution and the scope of the comparison with (2.5). |
| [Finding](#finding) | [AFPU24 v2 finite ratios](../literature/AFPU24/Yin_U001.md#ratios) | I checked Definition 6.1 and Proposition 6.7 for both zero multiplicities. |
| [Finding](#finding) | [AFPU24 v2 negative arguments](../literature/AFPU24/Yin_U001.md#negative) | I checked the interior normalization and the scope of Theorem 1.1 and Proposition 7.8. |
| [Finding](#finding) | [Dus10 v1 Theorem 6.11](../literature/Dus10/readme.md#weighted) | I checked both thresholds and the vanishing errors upon subtraction. |
| [Finding](#finding) | [MSS15 coefficient test](../literature/MSS15/Yin_U001.md#rationality-divisibility-and-denominators) | I verified necessity of every divisibility in (3) for the full output and its positive-root factor. |
| [Finding](#finding) | [Den09 integral convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the total natural logarithm. |
| [Finding](#finding) | [Den09 root sum deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derivation from Jensen including the leading coefficient. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the center hypothesis, positive interior correction and logarithmic integrability at circle zeros. |
