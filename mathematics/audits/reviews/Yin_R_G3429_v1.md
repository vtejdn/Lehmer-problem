---
author: Yin
---

# Independent review of cubic phase cancellation on a reciprocal order

## Finding

I found no mathematical gap in the full statement and proof of [C926 v63](../../claims/Yin_C_G0926_v63.md#statement) at the stated input scopes.
The common scale controls unsigned masses, and the lower bound on differences of masses required for the conditional gap argument remains open.
This finding covers the intermediate Claim alone and makes no adoption or Task decision.

I reviewed the entire 562-line working candidate for Sheng Yin at 2027-01-01T19:31 UTC as an isolated agent with no role in developing the proof.
The SHA-256 of the file bytes was `CF40F512A38E07E3039F30058D5095F276BCC1422BB7B4FDBFBDC18C6978D54D`.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld.
I then checked the input selections, applicable review findings and local source evidence.
I used no development dialogue or author defense and supplied no repair.
The strategy and delegation references in the introduction serve only as context.

### Strict records and the lattice

Removing zeros at the origin leaves the circle integral unchanged.
The centered Jensen formula adds $\log(1/|z_i|)$ for each remaining interior zero to the logarithm of the absolute constant term.
This gives the full $\log|a|$ and the exterior contributions with multiplicities, with integrable logarithmic singularities at boundary zeros.
At each degree $j$ the ceiling $M\le2$ bounds the coefficients by $2\binom ji$ and the constant two ensures a nonempty finite comparison for each degree bound.
Failure of the unrestricted gap would therefore force strict decreases tending to zero at unbounded degrees.
Below the stated threshold the extreme coefficients have modulus one after exclusion of a removable zero root.
By additivity a proper factorization would give a positive factor of lower degree and measure at most $\mu$, contradicting strict decrease even at equality.
Smy71 applies to the monic irreducible minimizer with root different from zero and one and $e^\mu<\theta_0$.
Reciprocity gives constant term one, the involution of the order and $\sum_\sigma|\ell_\sigma|=2\mu$, so $0<h\le\mu$.

For an integral element of positive measure the sum of positive logarithms over the $d$ embeddings is at least $\mu$, since it counts the minimal polynomial measure with multiplicity.
A cube root in the field would be integral and have sum $\mu/3$.
Thus the cubic over the field is irreducible, and a cube root generates a field of degree $3d$ over the rationals.
This verifies the irreducibility of $P(X^3)$ needed for the action of $D$ in the volume estimate.
After scaling each slot by the embedding factors $e^{j\ell_\sigma/3}$, the cyclic permutation with the phase of $\sigma\alpha$ on the returning coordinate is orthogonal and commutes with the stretch $e^{\ell_\sigma/3}$.
The real dimension counts both embeddings of a complex pair.
Both signs of the logarithmic stretch have total magnitude $\mu$ over the three slots.
The replacement of the metric at real $r$ preserves its product constraint since $\sum_\sigma\ell_\sigma=0$.

### Finite orbits and the contour estimate

The quotient uses distinct reciprocal factors, so repeated factors of the reduction cause no nilpotents in $V$.
Inversion preserves the quotient, cubing is bijective on each field and $\tau c=c^{-1}$.
Lifting $y-z$ and $c^{-1}z$ with third slot zero gives every label pair.
The transformation $(cy,c(z+y))$ adds exactly $N$ to $T$ in characteristic three.
Thus an optimizing function on the finite set pulls back with multiplier $\omega$ under the simultaneous action.

At a fixed point the weight vanishes.
Each other orbit permits an independent rotation of its complex sum, so taking the maximum gives the sum of moduli with no orbit count loss.
For ordered masses after subtracting their minimum, write the three values as $0,v,R$.
Half the cyclic absolute difference sum is $R$ and the squared Fourier modulus is $R^2-v(R-v)$, between $3R^2/4$ and $R^2$.
Fourier inversion bounds each centered mass by two thirds of the modulus, which suffices since the three deviations sum to zero and their largest absolute value equals half their absolute sum.
This verifies (3)–(4) even for zero mass orbits.

Periodization in C926 v5 follows by unfolding the cell integrals with the Gaussian transform at reciprocal width.
Gaussian decay dominates fixed derivatives locally.
The two logarithmic Hessians at the center give $C(\Lambda)+C(\Lambda^*)=I$ on the span, hence the covariance bound used in the real mass derivative.
The absolute derivative of $\log\Theta$ is at most $\mu$ by the two trace bounds above.
Period one puts a maximum within distance $1/2$ of any real argument, giving $1\le\Theta_*/\Theta(r)\le e^{\mu/2}$.
Integrating the same derivative for a positive contraction gives the inverse determinant bound.

Keep a maximizing weight fixed throughout the complex displacement.
The real quadratic form on the displaced line has the extra factors $\cos(2a\ell_\sigma/3)$, positive on the stated open strip with uniform domination on compact subsets.
Applying the contraction estimate to their square roots gives the power $-3k/2$ in $C_k$ after division by $\Theta_*^k$.
Reindexing the lattice sum at $r+1$ multiplies it by $\omega^{-1}$, so the frequencies are $2\pi(n-1/3)$.
The vertical sides cancel in each coefficient integral, and displacing down for positive frequency and up for negative frequency gives the factor $e^{-2\pi a|n-1/3|}$.
The two geometric series start at distances $1/3$ and $2/3$ and have common ratio $e^{-2\pi a}$.
Absolute convergence and restoration of $\Theta(0)^k$ give (5).
For $a=A/h$ with fixed $0<A<3\pi/4$, the bounded quadratic ratio for $-\log\cos$ gives $h\log C_k=O_{A,k}(\sum_\sigma\ell_\sigma^2/h)=O_{A,k}(\mu)$.
The resulting upper rate is $-2\pi A/3$ uniformly over all choices for fixed $k$.
Taking the upper limit first and then increasing $A$ to $3\pi/4$ gives (6) by (4).

### Pairings and averages

Since $c^3$ generates the algebra, the adjoint rule for $c$ extends to every element with adjoint given by $\tau$.
It follows that $B(v,w)=B(v\tau w,1)$, and invariance lets us replace $v\tau w$ by its symmetric part.
Restriction to $H$ recovers $L$ uniquely.
Conversely the formula has both invariances and gives value one against a suitable partner of every nonzero vector.
In a field choose $\tau w=v^{-1}$, including the linear case.
In the product choose twice the inverse on one nonzero coordinate and zero on the other, so symmetrization gives $(1,1)$.

Averaging the character at $t+j(n-1)$ imposes $L(n)=1$.
Grouping by cosets gives the first identity in (7).
For distinct representatives a functional zero on $1$ and one on their difference translates the affine family and forces the cross term to vanish.
This gives the second identity with the uniform average, including the one-coset case.
There are $|H|/3$ functionals since $1$ is nonzero, so the orthogonal columns give a basis on the representatives.
Averaging takes each character to its corresponding weight and contracts the supremum norm of every linear combination.
Equality follows from $W_\eta(1,t)=\eta(t)$ since $(N,T)=(1,t)$ occurs for every $t\in H$ using $(y,z)=(1,t)$ on one triple.
Shifting $T$ by $N$ reindexes the average and adds one, proving the multiplier and the two maxima in (8).
The product with one conjugated weight has multiplier one and the conjugate of a product of two has multiplier $\omega^{-2}=\omega$.
A nonnegative weight with the latter multiplier vanishes.

### Independent copies and the varying denominator

On a three-cycle $\Pi_U m$ has entries $\omega^{-i}\sum_j\omega^j m(U^jx)/3$.
It contracts the absolute sum norm, preserves integrals of functions with multiplier $\omega$ and kills invariant measures.
Independence gives convolution powers and (4) gives $\|\Delta\|_1\le4\mathcal O_1/3$.
The segment from $\nu^\circ$ to $\nu$ consists of probability measures, so the second derivative integrated against $1-x$ on $[0,1]$ has norm at most $k(k-1)(4\mathcal O_1/3)^2/2=e_k$.
The constant term disappears after projection and invariance of $\gamma$ gives (14).
For one copy the remainder is zero and the zeroth convolution power is the mass at the origin.

The shift identity intertwines $K$ with translation by one.
In $K(\gamma*m)$ the first summand contributes $t+jn$ with unchanged law $\pi_*\gamma$ for every $j$.
The second contributes the entire affine offset $-j$.
Thus applying the contraction $K$ proves the estimate for $\mathcal P_k$.
The character integral on $\pi_*\nu^\circ$ averages $\omega^{L(T+jN)}$, which selects $L(N)=0$ and gives $a_{0,L}$.
Multiplication of character integrals yields the first line of (9), while taking norms in (14) gives the bound for $\mathcal O_k$.
Squaring the one-copy bound doubles its limiting exponent for the error.

In (10) the term $n=0$ cancels and the remaining tails start at distances $2/3$ and $4/3$, giving $2B_k$ for two evaluations.
For $u(r)=\Theta(r)/\Theta_*$ the nonzero integer frequencies start at distance one in both directions, giving $D_1$ after two evaluations.
As $0<u\le1$, the change in its $k$th power is at most $kD_1$.
The exact relation $G_W(r)=u(r)^k\mathbb E_r W$ requires adding the correction $e^{-2\pi\mathrm i r/3}(u(0)^k-u(r)^k)\mathbb E W$ to the first difference and dividing by $u(r)^k$.
This verifies the stated denominator for every real $r$.
The two rates for $B_k$ and $D_1$ before taking the strip limit are at most $-4\pi A/3$ and $-2\pi A$.
The factor $u(r)^{-k}$ is at most $e^{k\mu/2}$, so the resulting rate is at most $-\pi^2$.
Taking absolute values before comparing suprema over the same classes proves the three uniform conclusions for maxima.

### One scale for all quotients

Summation in $z$ forces $y=v$ and leaves $3^{-b}\mathbf1_{\{q(v)=1\}}\omega^{-B(u,v)}$.
The positive character in the inversion formula gives the three arguments $u,u+v,u-v$ since $2=-1$ in the residue field.
Independence produces their product with denominator $\Theta(0)$.
A real lift on a basis represents each character, and periodization on the dual gives a positive coset mass divided by the centered mass at width $1/s$.
Only the zero argument represents the trivial character.
This makes every $M_l$ nonnegative, and inversion gives $3M_l-U=2\Re(\omega^{-l}F_{1,L})$.

Compact interval domination gives continuity.
At zero width each primal ratio tends to one and the sum over $u$ cancels $3^{-b}$.
The remaining count is at least two by $v=\pm1$.
At infinite width every product has a nontrivial argument since $q(v)=1$, so dual domination gives limit zero.
The family of quotients and forms is finite and nonempty.
Its minimum crosses one, and at every such crossing all sums are at least one with equality for some pair.
This argument fixes the record and metric and requires no monotonicity.

For the volume comparison I checked the present arguments in C926 v1, v5 and v8.
The primitive volume minima and submodularity give the nested filtration, and the graded factors are semistable by the polygon bound.
In the common bases of the two flags, selecting all strictly positive increases gives the unique maximizing exterior entry.
Triangular factors cannot raise the weight, so its component survives passage to orthogonal representatives.
The primitive decomposable factors have an integral nonzero scalar in the original lifts, and the primal and dual quotient bounds give the exponential of the sum of the crossed jumps as a lower norm bound.
Irreducibility crosses every proper cut, so the slope range is at most $\mu$ and the least slope is at least $\log v-\mu$ for volume radius $v$.

For the determinant bound the trace penalty and upper semicontinuity ensure a maximum.
At a nonzero maximizer stationarity on its image forces the lattice intersection to span that image.
The parity decomposition of two Gaussian sums and Cauchy–Schwarz give the shifted covariance comparison by differentiation at equality.
Consequently the normalized density $g$ in v8 has $\nabla^2(-\log g)$ bounded below by $2\pi((I+W)^{-1}+2\varepsilon I)$ on the image.
Integrating the bound from its center and then sending the penalty to zero gives the determinant bound on a lattice with all sublattice volumes at least one.
The zero maximizer also satisfies it.
Rescaling by $(ve^{-\mu})^{-1}$ and using squared width times the identity gives (13) of v62.

The conjugate row pairs in the power basis give the real embedding determinant with both complex coordinates counted, and all metric factors together have product one.
Each slot therefore has volume radius $\sqrt{\mathcal D}$.
Surjectivity gives index $3^{2b}$ for the kernel, so its dual has volume radius $3^{-2b/(3d)}\mathcal D^{-1/2}$.
The inverse transpose preserves this dual by invariance of the kernel and acts irreducibly by taking annihilators.
Its expansion is $\mu$ by the opposite logarithmic stretches.
All label characters exhaust the dual cosets, so including the omitted positive terms and bounding the centered dual denominator below by one gives
$$
  1\le U_{f,B}(s_0)\le
  3^{-b}(1+3^{4b/(3d)}e^{2\mu}\mathcal D/s_0^2)^{3d/2}.
$$
Taking the power $2/(3d)$ gives a positive divisor $3^{2b/(3d)}-1$ for every $f$, allowing the minimum in (12).

For an attaining pair each character expectation is at least $1-2p_+$ by its real part on and off the zero triple.
Thus $1\ge\#\{v:q(v)=1\}(1-2p_+)$ implies $p_+\ge1/4$.
In each slot the product of the embedding weights is one and the nonzero integral norm has modulus at least one, so every nonzero slot costs at least $d$ for every metric.
Splitting its exponent in half, using the slot denominator at least one and applying the mass estimate at $\sqrt2s$ gives the union bound $3\exp(-\pi d/(2s^2)+d e^{2\mu}s^2/\mathcal D)$.
The exponent increases with $s^2$.
At $s^2=c_0\sqrt{\mathcal D}$ it equals $-(d/\sqrt{\mathcal D})(\pi/(2c_0)-c_0e^{2\mu})$.
The bracket stays positive and bounded away from zero for each stated $c_0$, and the squared Vandermonde row bound gives $\mathcal D\le d e^{(2-2/d)\mu}$.
This contradicts $p_+\ge1/4$ uniformly below that threshold and proves (13).

### The example and the lower test

For the degree-ten polynomial the trace polynomial $t^5+t^4-5t^3-5t^2+4t+3$ has signs $-,+,-,+,-$ at $-2,-3/2,-1,0,1$.
The original polynomial has opposite signs at $1.176$ and $1.177$ by rational evaluation.
This accounts for eight circle roots and the remaining inverse pair.
The degree-eight comparator has trace polynomial $t^4-4t^2-t+1$ with alternating signs at $-2,-1,0,1$ and an exterior root between $1.280$ and $1.281$.
The recorded coefficient comparison leaves only the displayed degree-ten row below $6/5$ among the seven degree-ten rows and just the degree-eight comparator up to degree nine.
Sign and power substitutions preserve measure, and factorization reduces any smaller positive competitor to an irreducible one.
This checks the strict record use under the reported exhaustion.

Reduction modulo $X^2+1$ gives $3X$ and the quadratic has no root in $\mathbb F_3$.
Inversion on its root is cubing, so $H=\mathbb F_3$ and only one functional occurs.
The inequality $1+0.164+0.164^2/2>1.177$ gives $h=\mu<0.164$.
The two nonzero logarithms give $C_1(12)=\cos(8h)^{-3}$ with $8h<1.312<\pi/2$.
The sine estimate gives $\cos(8h)>1/4$ and the degree-twelve partial sum for $e^5$ is $2837864809/19160064>148$.
With $e^{-8\pi}<1.3\cdot10^{-11}$ and $e^{\mu/2}<1.09$ the bound is below $9.1\cdot10^{-10}$.
The two limits for this quotient alone leave its crossing scale unspecified relative to a crossing of the minimum.

At equal weights the reflection preserves the energy and sends $(y,z)$ to $(\tau y,-\tau z)$.
Equality in the shortest slot bound forces $x^3\alpha^j$ to have all moduli one, hence finite order by boundedness of its powers in the lattice.
Slots one and two would give positive logarithmic sums $j\mu/3<\mu$.
Only torsion in slot zero contributes at energy $d$, with phase one on the support and at least the two signs of one.
Discreteness and Gaussian domination separate this leading term, and holomorphy in the right half-plane of the inverse squared scale gives isolated zeros.
Here the unique functional gives $\mathcal P_k=|b_{1,k}|$.
The two moving orbits in the example contribute $|b_{1,k}|$ and $|b_{2,k}|$, the second with reversed orientation.
If $b_{1,1}\ne0$ and $b_{2,1}=0$, convolution gives $b_{2,2}=b_{1,1}^2\ne0$.
This proves the stated strict comparison without asserting nonvanishing at a crossing.

Reflection on all copies and negation of the independent shift make $\beta_k$ even at equal weights.
Then $\delta_0=\beta_k(0)-\beta_k(1)$ and (7) bounds its modulus by the maximum over $L$.
At $N=1$ the shift vanishes, and otherwise its three values give precisely the two subgroup probabilities with coefficient $1/3$.
For fixed $k$ both error estimates are $o(e^{-C/h})$ for $0<C<\pi^2/2$.
Using $|a_{0,L}|\le1$ in (9) yields the stated factor $1/(2k)$, and (10) permits the indicated real change of metric.
A lower bound of this size on a subsequence of every shrinking sequence would contradict the uniform upper rate, since all three quantities are bounded by $\mathcal O_k$.
The proof gives no such estimate from the unsigned masses.

### Source evidence and limits

I found adequate identification and hypothesis matches for the substantive inputs at the scopes bound below.
I used the local inspections for Den09 and Hay59 separately for normalization and the centered formula, and accepted Smy71 at its strict threshold.
The coefficient lemma endpoint mentioned in its audit does not occur in that use.
I checked the discriminant estimate directly and used Mil22 for the finite field conventions.
For the example I accepted the Mos26 full list at its reported scope through degree ten within the MRW08 enumeration range.
I inspected the relevant J194 comparison and used the recorded row check in R562 v1494.
I did not rerun the catalogue search or the native verifier, reopen the original papers or audit their proofs independently.

With UTF-8, LF and one final newline, the C926 v62 text before assessment history has SHA-256 `7A8E0D4D0C476E328B49BEF9696583D886C5A46CDE0FBA9D82DB4929D45A7492`, matching R3409 and R3415.
The corresponding current prefixes for C926 v5, v8 and v54 are `67FD4CEFA0D9`, `D00EBCC71C04` and `B07FBC383BC3`, as in R3415.
The historical differences recorded in the v62 decision remain unresolved.
I checked the present arguments at their uses without assuming identity with the earlier texts.
The height separation for (9) of v62 plays no role here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0926_v63.md#origin) | I distinguished the orbit optimization from the proposed arithmetic lower bound. |
| [Finding](#finding) | [Residue laws](../../claims/Yin_C_G0926_v63.md#statement) | I checked the hypotheses, all normalizations, the quantifiers of (1)–(13) and both scale restrictions. |
| [Finding](#finding) | [Orbit optimization](../../claims/Yin_C_G0926_v63.md#orbits) | I checked the maximum, both variation comparisons, the multiplier and the uniform exponent. |
| [Finding](#finding) | [Invariant forms](../../claims/Yin_C_G0926_v63.md#pairing) | I checked both algebra types, the affine character average, the norm on triples and (7)–(8). |
| [Finding](#finding) | [Convolution](../../claims/Yin_C_G0926_v63.md#copies) | I checked the projection sign, the remainder in (14), the affine image and all three bounds in (9). |
| [Finding](#finding) | [Varying metric](../../claims/Yin_C_G0926_v63.md#metric) | I checked both frequency tails, the actual denominator in (10) and the uniform statements for maxima. |
| [Finding](#finding) | [Common scale](../../claims/Yin_C_G0926_v63.md#scale) | I checked positivity, inversion, the common crossing and both bounds for every crossing of the minimum. |
| [Finding](#finding) | [Degree ten](../../claims/Yin_C_G0926_v63.md#example) | I checked the record input, the quadratic quotient, the numerical estimate and the strict comparison. |
| [Finding](#finding) | [Lower test](../../claims/Yin_C_G0926_v63.md#limits) | I checked the zero coset, the transfer of hypothetical lower bounds and the conditional implication. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the conditional conclusion with the unrestricted total measure including constants and leading coefficients. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, irreducibility, reciprocity and the shrinking sequence under failure of the gap. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selection of the strict minimum argument in (9). |
| [Finding](#finding) | [C926 v62 inputs](../../claims/Yin_C_G0926_v62.md#statement) | I matched the lattice, labels, weight, scale and denominators in (1)–(7) to the current uses. |
| [Finding](#finding) | [C926 v62 quotient](../../claims/Yin_C_G0926_v62.md#forms) | I checked inversion, the reciprocal pair and cube roots including repeated and linear factors. |
| [Finding](#finding) | [C926 v62 action](../../claims/Yin_C_G0926_v62.md#action) | I checked cubic irreducibility, singular values, surjectivity and the action on the two labels. |
| [Finding](#finding) | [C926 v62 contour](../../claims/Yin_C_G0926_v62.md#strip) | I checked the bound for every fixed weight of modulus at most one with the prescribed multiplier and the mass ratio in (11). |
| [Finding](#finding) | [C926 v62 dual lattice](../../claims/Yin_C_G0926_v62.md#dual) | I checked (12), all dual cosets, the inverse transpose and the reciprocal width. |
| [Finding](#finding) | [C926 v62 volumes](../../claims/Yin_C_G0926_v62.md#volumes) | I checked (13) on the dual kernel lattice and on each weighted slot. |
| [Finding](#finding) | [C926 v62 reflection](../../claims/Yin_C_G0926_v62.md#symmetry) | I checked the label involution and the leading shell giving isolated zeros in (7). |
| [Finding](#finding) | [C926 v62 selection](../../claims/Yin_C_G0926_v62.md#decision-aggregate-phase-and-the-scale-of-nonvanishing) | I checked the selected Gaussian and residue arguments and the limits of their historical evidence. |
| [Finding](#finding) | [C926 v5 Gaussian laws](../../claims/Yin_C_G0926_v5.md#gaussians) | I matched the dual, width and probability conventions. |
| [Finding](#finding) | [C926 v5 variation](../../claims/Yin_C_G0926_v5.md#probabilities) | I checked the factor of one half in total variation. |
| [Finding](#finding) | [C926 v5 periodization](../../claims/Yin_C_G0926_v5.md#duality) | I checked Gaussian transforms, differentiability, centered covariance and the comparison under translation. |
| [Finding](#finding) | [C926 v5 matrix law](../../claims/Yin_C_G0926_v5.md#slope) | I checked the least slope and the support of a singular matrix Gaussian. |
| [Finding](#finding) | [C926 v5 optimization](../../claims/Yin_C_G0926_v5.md#optimization) | I checked upper semicontinuity and the density used in the determinant argument. |
| [Finding](#finding) | [C926 v1 slope range](../../claims/Yin_C_G0926_v1.md#statement) | I checked irreducibility and the normalization of expansion in (2). |
| [Finding](#finding) | [C926 v1 filtration](../../claims/Yin_C_G0926_v1.md#filtration) | I checked the minimum slope and the graded volume estimates. |
| [Finding](#finding) | [C926 v1 exterior power](../../claims/Yin_C_G0926_v1.md#crossings) | I checked the integral component that bounds the sum of slope jumps. |
| [Finding](#finding) | [C926 v8 comparison](../../claims/Yin_C_G0926_v8.md#determinant) | I checked the scalar specialization of (B) at the required least slope. |
| [Finding](#finding) | [C926 v8 proof](../../claims/Yin_C_G0926_v8.md#optimization) | I checked the support, stationarity, Hessian estimate, integration and rescaling. |
| [Finding](#finding) | [C926 v54 deformation](../../claims/Yin_C_G0926_v54.md#proof) | I checked the mass derivative and real part used in the scalar adaptation. |
| [Finding](#finding) | [C926 v54 coefficients](../../claims/Yin_C_G0926_v54.md#contour) | I checked the displacement signs and recovery by a Laurent series. |
| [Finding](#finding) | [C926 v54 torsion](../../claims/Yin_C_G0926_v54.md#angles) | I checked the bounded powers argument for elements of the order. |
| [Finding](#finding) | [C901 v377 records](../../claims/Yin_C_G0901_v377.md#records) | I checked the degree cutoff, coefficient comparison and exterior root used in the example. |
| [Finding](#finding) | [C901 v377 selection](../../claims/Yin_C_G0901_v377.md#decision-exact-quotients-on-two-consecutive-degree-records) | I checked the selection of the finite record comparison under reported exhaustion. |
| [Finding](#finding) | [C901 v163 reduction](../../claims/Yin_C_G0901_v163.md#rows) | I checked the reduction to reciprocal unit minima below the plastic number. |
| [Finding](#finding) | [J194 coefficient test](../../computations/programs/Yin_J_G0194/readme.md#records) | I inspected the degree filter, rational comparisons and trace test for the two records. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability convention of arXiv v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the monomial, leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of Part I, §1.2, pp. 3–4, (1.2), including boundary zeros. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative inequality and the reciprocal conclusion on p. 169. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded scope and the coefficient lemma qualification. |
| [Finding](#finding) | [Smy08 heights](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked embedding multiplicities for the integral elements used in C926 v62. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked §9.1, (33), and its exponent after taking the absolute root discriminant of the polynomial. |
| [Finding](#finding) | [Mil22 fields](../literature/Mil22/readme.md#finite-fields) | I checked the Frobenius conventions on printed pp. 65–66 for the residue fields. |
| [Finding](#finding) | [Mos26 full list](../literature/Mos26/readme.md#complete-small-cores) | I checked the stated primitivity, sign choice and reported exhaustion below 1.3 through degree ten. |
| [Finding](#finding) | [MRW08 enumeration](../literature/MRW08/Yin_U001.md#mrw08-u001) | I checked the range in the November 2007 author manuscript, §3, p. 9, and the substitution convention. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | I used the recorded check of the coefficient rows and exact cutoff for C901 v377. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the scope of the strict record and threshold review. |
| [Finding](#finding) | [R3409](Yin_R_G3409_v1.md#finding) | I compared the reviewed C926 v62 body and the scope of its Gaussian and residue checks. |
| [Finding](#finding) | [R3415](Yin_R_G3415_v1.md#finding) | I compared the C926 v62 body and the stated digest limitations for the earlier inputs. |
