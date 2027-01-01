---
author: Yin
---
# Independent review of cubic phase cancellation on a reciprocal order

## Finding

I found no mathematical gap in the full statement and proof of C926 v63 at the stated input scopes.
The common scale controls the unsigned sums and the absolute deviations of their three parts from their respective means.
The argument leaves open the required lower estimate for the actual differences on shrinking sequences.

I reviewed all 562 lines of the working file `mathematics/claims/Yin_C_G0926_v63.md` for Sheng Yin at 2027-01-01T19:41 UTC.
The SHA-256 of the file bytes was `CF40F512A38E07E3039F30058D5095F276BCC1422BB7B4FDBFBDC18C6978D54D`.
I was an isolated agent with no role in developing or repairing the proof.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld.
I then compared the selected input decisions, applicable review evidence and local source inspections with the uses below.
I received no development dialogue or author defense.
This review covers the intermediate claim alone and makes no adoption or Task decision.

### Records, metrics and factors

After removal of a monomial at zero, Jensen's formula at radius one adds the interior corrections to the logarithm of the absolute constant term.
This gives the total natural logarithm with $\log|a|$ and all exterior roots counted with multiplicity.
Circle zeros give integrable logarithmic singularities and zero correction.
The bound $2\binom ji$ for the coefficient of degree $j-i$ at multiplicative measure at most two gives attainment in each bounded degree, with the constant two available.
Failure of a uniform gap would therefore force strict decreases tending to zero in unbounded degrees.
Below the stated threshold both end coefficients have modulus one, since a zero root is removable and each nonzero end coefficient is bounded by the multiplicative measure.
Additivity would give a smaller-degree positive competitor from a proper factorization.
Smyth's strict inequality applies to the monic irreducible minimizer, whose roots exclude zero and both signs of one.
Consequently inversion pairs the embeddings, the constant term is one, $0<h\le\mu$ and $\sum_\sigma\ell_\sigma^2\le 2h\mu$.

The admissible weights are positive, equal on complex conjugates and have product one over all embeddings.
The shift by $r$ preserves these conditions since $\sum_\sigma\ell_\sigma=0$.
The reflection and shortest-vector conclusions assume equal effective weights.
In slot coordinates scaled by $e^{j\ell_\sigma/3}$ the cyclic map is a commuting orthogonal factor times $e^{\ell_\sigma/3}$, with each complex pair giving two real dimensions.
The positive and negative parts of $H_D$ each have trace $\mu$.
A cube root of $\alpha$ in the field would be integral and have total positive logarithm over its embeddings equal to $\mu/3$, impossible by minimality through degree $d$.
Thus the cubic is irreducible over the field and the degree of a cube root over the rationals is $3d$.
This proves irreducibility of $P(X^3)$ and hence of $D$ on the rational lattice.

The nonzero constant term modulo three permits inversion, and reciprocity supplies both factors when they differ.
Taking each selected factor once gives a field or two exchanged fields even when factors repeat.
Cubing is bijective there and $\tau c=c^{-1}$.
For either possible linear factor the involution is trivial.
Lifting $y-z,c^{-1}z,0$ gives every label pair.
The second label after applying $D$ is $c(z+y)$ since the coefficient of the old third entry vanishes in characteristic three.
The first label becomes $cy$, giving exactly $(N,T+N)$ on simultaneous application.

### Orbit optimization and pairings

Fixed points force a multiplier weight to vanish.
On a three-cycle a free unit phase can align the complex contribution with the positive real axis, independently even for cycles of zero mass.
For sorted masses $m,m+v,m+R$ the half sum of absolute cyclic differences is $R$ and the squared Fourier modulus is $R^2-v(R-v)$.
Since $0\le v\le R$, this gives the two constants in (4).
The deviations from the orbit mean are $2\Re(\omega^{-j}z)/3$ for the orbit sum $z$ in cyclic order.
Their sum is zero, so half their total absolute value equals the largest absolute deviation.
This proves the last bound in (4), also when every point is fixed.

Multiplication by $c$ has adjoint multiplication by $\tau c$ for an admissible form.
As $c^3$ generates the algebra, the same statement holds for every element and its involute.
Thus $B(v,w)=B(v\tau w,1)$, and averaging the first argument with its involute determines the unique functional on $H$.
Conversely each normalized functional gives the stated symmetries.
For nonzero $v$ one can make the symmetrized product one by choosing $\tau w=v^{-1}$ in a field, or twice the inverse in a single nonzero component and zero elsewhere in the split case.
This proves nondegeneracy without any restriction on the field degree.

Averaging the character over $J$ selects $L(N)=1$.
Grouping by the chosen cosets gives the first identity in (7).
For distinct representatives the difference is independent of $1$ over $\mathbb F_3$, so translating the affine set of functionals kills the cross term in the mean square.
There are exactly $|H|/3$ characters with the prescribed multiplier and the same number of cosets, including the case of one coset.
The orthogonality therefore also gives the asserted basis.
Averaging contracts the supremum norm, and every $(1,t)$ occurs by taking labels $(1,t)$ in one copy and zeros elsewhere.
Evaluation there recovers $\eta(t)$, proving the converse norm bound on the actual triples.
Reindexing $j$ to $j+1$ after the shear leaves translation by one, so the two maxima in (8) use the required multiplier.
The root mean square supplies the lower bound.
The multipliers of the two products at the end of the pairing argument are respectively $1$ and $\omega^{-2}=\omega$.
A nonnegative real weight with multiplier $\omega$ must vanish.

### Convolution and passage to one copy

At $U^i x$ the projected mass is $\omega^{-i}\sum_j\omega^j m(U^j x)/3$ on a three-cycle.
The projection kills fixed masses, contracts the $\ell^1$ norm and preserves integration against multiplier weights.
The projected law has $\ell^1$ norm (3), and independence gives $\nu_k=\nu_1^{*k}$.
Since $S$ is additive, convolution by the invariant law $\gamma$ commutes with the projection.
The segment from $\nu^\circ$ to $\nu$ consists of probability laws and $\|\Delta\|_1\le4\mathcal O_1/3$ by (4).
Integrating the second derivative in the convolution expansion costs at most
$$
\tfrac12 k(k-1)(4\mathcal O_1/3)^2=e_k.
$$
Projection removes the constant term, giving (14) and the bound for $\mathcal O_k$ by contraction.
For $k=1$ the convolution identity is the point mass at zero.

The averaged pushforward $K$ intertwines the two permutations by the same reindexing used for $W_\eta$.
In $K(\gamma*m)$ the first summand contributes $t+jn$ with law $\pi_*\gamma$ for every $j$ by invariance.
The second contributes $t+j(n-1)$, which accounts for the affine constant exactly once.
Applying the contraction $K$ to (14) proves the bound for $\mathcal P_k$.
The character integral against $\pi_*\nu^\circ$ averages $\omega^{L(T+jN)}$, hence selects $L(N)=0$ and gives $a_{0,L}$.
Multiplication of these integrals under convolution gives the complex approximation in (9) with the same error.
The power of exponent zero is one and $e_1=0$.

### Displacement and the first harmonic

Periodizing the Gaussian and taking the logarithmic Hessian at zero gives complementary covariance matrices for a lattice and its dual at width one after multiplication by $2\pi$.
Gaussian decay permits the derivatives on compact positive definite parameter sets.
Scaling by $1/s$ gives the covariance bound needed for the logarithmic mass derivative, whose absolute value is at most $\mu$ by the two trace bounds.
Period one follows from the commuting orthogonal factor and the lattice automorphism, so a nearest maximizer costs at most $e^{\mu/2}$ at every real starting point.

For (5) the maximizing weight is chosen once at the real metric and held fixed throughout the complex displacement.
The same proof works for every fixed bounded weight in (10).
The real part of the bilinear quadratic form stays uniformly positive on compact subsets of $|\Im\xi|<3\pi/(4h)$.
On either displaced line integration of the mass derivative for the contraction $\cos(2aH_D)^{1/2}$ costs at most its inverse determinant per copy.
The three slots give the exponent $-3k/2$ per embedding after taking the product.
Reindexing gives $G_W(\xi+1)=\omega^{-1}G_W(\xi)$.
Shifting down for positive frequencies and up for negative frequencies yields the coefficient bound $C_k(a)e^{-2\pi a|n-1/3|}$.
The periodic integrands cancel on the vertical sides and the two geometric series converge absolutely.
Summing gives (5) with the original denominator and no orbit count.

The prescribed phase cancels the $n=0$ term in the first difference of (10).
The two remaining tails start at distances $2/3$ and $4/3$ and give $2B_k(a)$ for the two evaluations.
For $u=\Theta/\Theta_*$ the nonzero integer frequencies have two tails starting at one, giving $D_1(a)$ with factor four.
Since $e^{-\mu/2}\le u\le1$, taking powers costs at most $k$ in the difference and dividing costs at most $e^{k\mu/2}$.
This gives the second line of (10) with the stated factor $|\mathbb E W|$.
The change of each modulus is bounded before optimization over the same weight class at both metrics.

With fixed $k$ and $0<A<3\pi/4$, boundedness of $-\log(\cos x)/x^2$ on the resulting compact interval with its value filled in at zero gives $h\log C_k(A/h)=O_{A,k}(\mu)$.
The original denominator costs at most $hk\mu/2$ on this logarithmic scale.
Taking upper limits before increasing $A$ to $3\pi/4$ gives upper bounds of $-\pi^2/2$ for the orbit and variation rates and $-\pi^2$ for the rates of $e_k$ and both differences in (10).
The denominator tail alone has rate at most $-3\pi^2/2$.
These estimates are uniform in the stated choices, including all real shifts, for fixed $k$.

### The common scale

Fourier summation in $z$ imposes $y=v$ and leaves $3^{-b}\omega^{-B(u,v)}$ on $q(v)=1$.
The three slot arguments are $u,u+v,u-v$ because $2=-1$ in characteristic three.
Periodization on the dual at width $1/s$ gives each $r_j$ as a strictly positive ratio with identical volume and width factors canceled.
Nondegeneracy and surjectivity make the character trivial exactly at zero.
Fourier inversion on the three phase classes now gives $3M_l-U_{f,B}=2\Re(\omega^{-l}F_{1,L})$.

Compact width intervals admit summable Gaussian majorants.
At zero width the primal ratios tend to one, and at infinite width every nontrivial dual coset loses all mass.
At least one argument is nonzero for $q(v)=1$.
The endpoint values of each unsigned sum are therefore the number of such $v$, at least two by $\pm1$, and zero.
For each fixed metric the finite nonempty family has a continuous minimum with the same strict inequalities about one at the ends.
At any crossing of this minimum every sum is at least one and some sum equals one.

The kernel of the surjective label map has index $3^{2b}$ and is preserved by $D$ in both directions.
The label characters correspond bijectively to the cosets of $\mathcal L^*$ in $\Gamma=(\ker p)^*$.
Thus dropping the quadratic restriction gives the upper bound by the full dual mass ratio times $3^{-b}$.
The weighted real Vandermonde determinant has absolute value $\sqrt{|\operatorname{disc}P|}$ per slot since each conjugate pair supplies two real rows scaled by $\sqrt2$ and the remaining row factors have product one.
Consequently $\operatorname{vol}(\Gamma)^{1/(3d)}=3^{-2b/(3d)}\mathcal D^{-1/2}$.
The inverse transpose acts normally with the same total expansion and is rationally irreducible by annihilators.

I checked the slope and determinant estimates underlying (13) of v62.
The primitive minima give the first slope as a lower bound for all sublattice slopes.
In v1 the positive increases of the permutation for the two flags select a unique maximal exterior component.
The triangular changes preserve its rank-one form and orthogonal lifts leave this component unchanged.
The primitive integral factors and their dual volume bounds give norm at least the exponential of the sum of positive increases.
Every proper cut is crossed by irreducibility, so the slope range is at most $\mu$.
For $v=\operatorname{vol}(\Lambda)^{1/n}$ the mean slope is $\log v$, giving the lower bound $\log v-\mu$.

In v8 the trace penalty and upper semicontinuity give a maximizer including the possible zero matrix.
On a nonzero image stationarity forces the lattice intersection to span it.
The sum and difference identity of v5 and the Hessian at equality in Cauchy–Schwarz give the shifted covariance lower bound.
It makes the normalized density at most its value at zero times the Gaussian of precision $(I+W)^{-1}+2\varepsilon I$ on that image.
Integration, removal of the penalty at a fixed matrix and rescaling by $(ve^{-\mu})^{-1}$ give the determinant estimate with $W=r^2 I$ at width $r$.
This uses the local proof for arbitrary covolume.

At the crossing, applying that estimate on $\Gamma$ at $r=1/s$ gives $3^{2b/(3d)}\le 1+3^{4b/(3d)}e^{2\mu}\mathcal D/s^2$ since the denominator is at least one.
Solving for every $f$ gives the minimum in (12).
The denominator $3^{2b/(3d)}-1$ is positive even at $b=1$.
For a minimizing pair at a crossing each character expectation is at least $1-2p_+$ by its real part, so $1\ge2(1-2p_+)$ when $p_+\le1/2$.
Thus $p_+\ge1/4$ in all cases.
The product of the slot weights remains one, so the integral field norm gives energy at least $d$ for each nonzero entry.
Splitting its exponent in half and applying the same determinant estimate in each slot at width $\sqrt2s$ gives $p_+\le3\exp(-\pi d/(2s^2)+d e^{2\mu}s^2/\mathcal D)$.
For $s^2\le c_0\sqrt{\mathcal D}$ the bracket $\pi/(2c_0)-c_0 e^{2\mu}$ is eventually bounded away from zero for each fixed $0<c_0<\sqrt{\pi/2}$.
The Vandermonde bound gives $d/\sqrt{\mathcal D}\ge\sqrt d\,e^{-(1-1/d)\mu}$, forcing that probability to zero uniformly in the metric.
This proves (13) for every crossing of the minimum.

### The finite example and the final implication

I checked the degree-ten identification using the reported catalogue exhaustion only through degree ten below $13/10$.
The J194 comparison and the independent review selected in C901 v377 give one row through degree nine and seven in degree ten, with only the displayed degree-ten polynomial below $6/5$ among those seven.
The degree-eight polynomial in C901 v377 takes the value $-386759/390625$ at $6/5$, so its positive exterior root exceeds that cutoff.
Variable sign changes and substitution of a positive power preserve measure, and factorization gives a positive irreducible competitor of no larger measure or degree.
Together these facts give the strict record comparison.

I obtained the trace polynomial $t^5+t^4-5t^3-5t^2+4t+3$ for $t=X+X^{-1}$ by dividing by $X^5$.
Its signs at $-2,-3/2,-1,0,1$ are respectively $-,+,-,+,-$.
These give four distinct interior trace roots and hence eight circle roots.
Direct rational substitution in $P$ gives opposite signs, negative then positive, at $1.176$ and $1.177$.
The remaining pair is that exterior root and its inverse.
The trace constant gives $P\equiv3X\bmod (X^2+1)$.
The quadratic has no root modulo three, and inversion is cubing on its generator of order four.
Thus $H=\mathbb F_3$ and there is one pairing.
Its unsigned sum crosses one by the same two endpoint limits, possibly at a different scale from the minimum.

The quadratic truncation of the exponential at $0.164$ gives $1.177448>1.177$, so $h=\mu<0.164$ and $a=12$ is interior to the strip.
Only the two real roots contribute to $C_1(12)=\cos(8h)^{-3}$.
I checked $0.258-0.258^3/6>1/4$ and $\sum_{j=0}^{12}5^j/j!>148$ by rational arithmetic.
With $\pi>3.14$ these imply $\cos(8h)>1/4$ and $e^{-8\pi}<1.3\cdot10^{-11}$.
Substitution with $e^{\mu/2}<1.09$ gives an upper bound below $9.07\cdot10^{-10}$ at every admissible metric and scale.

At equal weights the reflection preserves energy and induces $(\tau y,-\tau z)$, hence $(N,-T)$.
At energy $d$ a contributing tuple has one nonzero entry.
Equality in the slot estimate makes all conjugates of $x^3\alpha^j$ have modulus one, so bounded powers in the lattice imply torsion.
For $j=1,2$ this would give positive logarithmic sum $j\mu/3$ for $x$, contradicting minimality.
Slot zero contributes with phase one and includes both signs of one.
Discreteness and Gaussian summability isolate this leading term, and holomorphy for $\Re t>0$ gives isolated zeros of $b_{1,1}$ in the scale variable.
The orbit at $N=2$ reverses the order of the three masses and gives modulus $|b_{2,k}|$.
When $b_{1,1}\ne0$ and $b_{2,1}=0$, convolution gives $b_{2,2}=b_{1,1}^2\ne0$.
This proves the claimed strict comparison for at least one of the first two copy counts without requiring nonvanishing at a crossing.

For general $H$ the reflection and negation of $J$ imply symmetry of $\beta_k$ at equal weights.
Conditioning on $N,T$ gives a point mass when $N=1$ and the uniform law on $T+\mathbb F_3(N-1)$ otherwise.
This proves the displayed formula for $\delta_0$ and (7) bounds its modulus by the maximum over $L$.
A lower bound $e^{-C/h}$ with fixed $0<C<\pi^2/2$ dominates the errors in (9) and (10) eventually, giving the factor $1/(2k)$ at one copy and stability up to a constant along the specified shifts.
For fixed $k$, (5) and (8) preclude that lower estimate on any shrinking subsequence.
The implication to a uniform gap requires the stated existence of such choices on every shrinking sequence.
The unsigned crossing supplies no such existence result.

### Source evidence and scope

I found the recorded evidence adequate for these uses.
I used Den09 v1 for the Haar normalization and Hay59 (1.2) with the recorded boundary argument for the root formula.
The height issue in Den09 and the defective electronic display preceding Hay59 (1.2) do not enter these steps.
I accepted the strict theorem of Smy71 at the recorded primary inspection, whose exceptional constant case is outside the proof's application.
I checked the uses of Mil22 for Frobenius and Smy08 (33) for the absolute polynomial discriminant.
For the example I used Mos26 at its reported completeness and MRW08 at the stated enumeration scope.
I checked the comparison method and the recorded low-degree row evidence and independently checked the signs and numerical bounds above.
I did not rerun the catalogue enumeration or the full J194 program.

The mathematical texts of C926 v62, C933 v35 and C926 v1 agree with the digests in their selected findings when taken before assessment history in UTF-8 with LF and one terminal newline.
For C926 v5, v8 and v54 I obtained SHA-256 prefixes `67FD4CEFA0D9`, `D00EBCC71C04` and `B07FBC383BC3` by the same convention.
These agree with R3415 and differ from the historical digests in R1584, R1605 and R1998 respectively.
I checked the current Gaussian arguments at the indicated passages directly and leave the historical differences unresolved.
The stronger height separation for (9) of v62 has no role here.
I used the local source evidence without reopening the original publications or performing formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v63 scope](../../claims/Yin_C_G0926_v63.md#origin) | I checked the introductory mathematical claims about optimization and simultaneous cancellation. |
| [Finding](#finding) | [C926 v63 statement](../../claims/Yin_C_G0926_v63.md#statement) | I checked the complete hypotheses, laws, normalizations, inequalities (1)–(13) and limiting quantifiers. |
| [Finding](#finding) | [C926 v63 orbits](../../claims/Yin_C_G0926_v63.md#orbits) | I checked the optimizing phases, both variation comparisons, transfer to the triples and uniform rate. |
| [Finding](#finding) | [C926 v63 pairings](../../claims/Yin_C_G0926_v63.md#pairing) | I checked all quotient types, the complete family of forms, character orthogonality, norm equality and products. |
| [Finding](#finding) | [C926 v63 copies](../../claims/Yin_C_G0926_v63.md#copies) | I checked the projection, (14), the affine pushforward, the character factor and the uniform remainder including one copy. |
| [Finding](#finding) | [C926 v63 metrics](../../claims/Yin_C_G0926_v63.md#metric) | I checked the frequency signs, omitted harmonic, both geometric tails, varying denominator and changes of optimized moduli. |
| [Finding](#finding) | [C926 v63 scale](../../claims/Yin_C_G0926_v63.md#scale) | I checked the Fourier masses, endpoint limits, minimum over all choices and both bounds for every common crossing. |
| [Finding](#finding) | [C926 v63 example](../../claims/Yin_C_G0926_v63.md#example) | I checked the polynomial, catalogue use, real and circle roots, quotient, constants, isolated zeros and strict comparison. |
| [Finding](#finding) | [C926 v63 limits](../../claims/Yin_C_G0926_v63.md#limits) | I checked reflection, the zero coset, transfer of lower estimates, the conditional contradiction and its missing hypothesis. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked bounded-degree attainment, strict decrease, irreducibility, reciprocity and reduction from all integer polynomials. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I confirmed the selection of the strict record argument in (9). |
| [Finding](#finding) | [C926 v62 statement](../../claims/Yin_C_G0926_v62.md#statement) | I matched the record class, metrics, quotients, scalar weight, Gaussian denominator and equal-weight scope. |
| [Finding](#finding) | [C926 v62 forms](../../claims/Yin_C_G0926_v62.md#forms) | I checked inversion and the reduced quotient for each linear, higher self-reciprocal or paired factor, allowing multiplicities. |
| [Finding](#finding) | [C926 v62 action](../../claims/Yin_C_G0926_v62.md#action) | I checked cubic irreducibility, the weighted normal form, surjectivity and simultaneous action on the labels. |
| [Finding](#finding) | [C926 v62 contour](../../claims/Yin_C_G0926_v62.md#strip) | I checked the covariance derivative, (11), the scalar deformation for arbitrary bounded multiplier weights and the coefficient bound. |
| [Finding](#finding) | [C926 v62 duality](../../claims/Yin_C_G0926_v62.md#dual) | I checked (12), both character signs, the index, the dual cosets and cancellation of the periodization factors. |
| [Finding](#finding) | [C926 v62 volumes](../../claims/Yin_C_G0926_v62.md#volumes) | I checked the slot and dual covolumes, the normal irreducible actions and the hypotheses of (13) on both lattices. |
| [Finding](#finding) | [C926 v62 reflection](../../claims/Yin_C_G0926_v62.md#symmetry) | I checked the equal-weight involution, leading shell and isolated-zero argument of (7). |
| [Finding](#finding) | [C926 v62 decision](../../claims/Yin_C_G0926_v62.md#decision-aggregate-phase-and-the-scale-of-nonvanishing) | I confirmed the selected estimates and their digest qualifications, excluding the height input for its (9). |
| [Finding](#finding) | [C926 v5 Gaussians](../../claims/Yin_C_G0926_v5.md#gaussians) | I checked the translate, dual, width and covariance conventions. |
| [Finding](#finding) | [C926 v5 probabilities](../../claims/Yin_C_G0926_v5.md#probabilities) | I matched the half sum convention for total variation. |
| [Finding](#finding) | [C926 v5 duality](../../claims/Yin_C_G0926_v5.md#duality) | I checked unfolding, convergence, logarithmic Hessians and the shifted covariance inequality. |
| [Finding](#finding) | [C926 v5 slope](../../claims/Yin_C_G0926_v5.md#slope) | I checked the sublattice minimum and the matrix parameter on its image. |
| [Finding](#finding) | [C926 v5 variation](../../claims/Yin_C_G0926_v5.md#optimization) | I checked the supremum formula and the semicontinuity and trace bounds used at v8. |
| [Finding](#finding) | [C926 v5 decision](../../claims/Yin_C_G0926_v5.md#decision-optimized-gaussian-comparison) | I identified the selected Gaussian proof and its historical evidence. |
| [Finding](#finding) | [C926 v1 expansion](../../claims/Yin_C_G0926_v1.md#statement) | I matched (2) to irreducible normal automorphisms and total logarithmic expansion. |
| [Finding](#finding) | [C926 v1 slopes](../../claims/Yin_C_G0926_v1.md#filtration) | I checked primitive minima, nesting and the graded and dual volume bounds. |
| [Finding](#finding) | [C926 v1 exterior power](../../claims/Yin_C_G0926_v1.md#crossings) | I checked the extremal component, its integral scalar and the lower bound for its norm. |
| [Finding](#finding) | [C926 v1 decision](../../claims/Yin_C_G0926_v1.md#decision-current-lattice-argument) | I confirmed the selection of the simultaneous slope bound. |
| [Finding](#finding) | [C926 v8 determinant](../../claims/Yin_C_G0926_v8.md#determinant) | I applied (B) with the lower slope bound and squared scalar width. |
| [Finding](#finding) | [C926 v8 maximizer](../../claims/Yin_C_G0926_v8.md#optimization) | I checked penalized attainment, spanning, integration on the image and scaling to the required volume. |
| [Finding](#finding) | [C926 v8 sources](../../claims/Yin_C_G0926_v8.md#scope) | I checked the attribution of the covariance and density methods. |
| [Finding](#finding) | [C926 v8 decision](../../claims/Yin_C_G0926_v8.md#decision-determinant-and-affinity) | I confirmed the selected determinant proof and the scope of the earlier review. |
| [Finding](#finding) | [C926 v54 deformation](../../claims/Yin_C_G0926_v54.md#proof) | I compared the mass derivative and holomorphic deformation with the scalar proof in v62. |
| [Finding](#finding) | [C926 v54 frequencies](../../claims/Yin_C_G0926_v54.md#contour) | I checked the periodic displacement method as adapted to a single multiplier. |
| [Finding](#finding) | [C926 v54 bounded powers](../../claims/Yin_C_G0926_v54.md#angles) | I checked the torsion criterion used for equality on the leading shell. |
| [Finding](#finding) | [C926 v54 decision](../../claims/Yin_C_G0926_v54.md#decision-angular-moments-and-orbit-markings) | I identified the earlier deformation and contour arguments and their selected review. |
| [Finding](#finding) | [C589 v1 transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | I checked the normalization and exponent of the one-dimensional Gaussian integral. |
| [Finding](#finding) | [C914 v26 periodization](../../claims/Yin_C_G0914_v26.md#uniform) | I checked unfolding over a fundamental cell and the reciprocal volume factor. |
| [Finding](#finding) | [C901 v377 polynomial](../../claims/Yin_C_G0901_v377.md#statement) | I matched the coefficients of the degree-ten polynomial and the convention for its exterior root. |
| [Finding](#finding) | [C901 v377 identification](../../claims/Yin_C_G0901_v377.md#records) | I checked the degree cutoff, sign and power substitutions, strict comparison and root interval. |
| [Finding](#finding) | [C901 v377 decision](../../claims/Yin_C_G0901_v377.md#decision-exact-quotients-on-two-consecutive-degree-records) | I confirmed the selection of the finite record identification under reported exhaustion. |
| [Finding](#finding) | [C901 v163 records](../../claims/Yin_C_G0901_v163.md#rows) | I checked only the reduction to irreducible reciprocal unit records below the plastic number. |
| [Finding](#finding) | [J194 finite comparison](../../computations/programs/Yin_J_G0194/readme.md#records) | I inspected the low-degree verifier, coefficient reconstruction, Graeffe test and trace calculation at the cited scope. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I matched arXiv v1, §1, pp. 1–2, to the logarithm with Haar probability. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient, multiplicities and removed monomials. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, §1.2, pp. 3–4, (1.2), including boundary zeros and the center condition. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed p. 169 and positive reciprocity. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the recorded inspection of printed pp. 169–175. |
| [Finding](#finding) | [Smy71 U001 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the exceptional endpoint and the reduction to the monic irreducible case. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked embedding multiplicities and the degree factor for integral elements of the order. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the polynomial discriminant and the exponent from §9.1, (33), after taking the degree root. |
| [Finding](#finding) | [Mil22 finite fields](../literature/Mil22/readme.md#finite-fields) | I checked the Frobenius conventions on printed pp. 65–66 of the Kea Books edition. |
| [Finding](#finding) | [Mos26 catalogue](../literature/Mos26/readme.md#complete-small-cores) | I used the reported primitive list of 31 May 2026 below 1.3 only through degree ten. |
| [Finding](#finding) | [MRW08 U001](../literature/MRW08/Yin_U001.md#mrw08-u001) | I checked the November 2007 author manuscript's primitivity convention and reported enumeration range in §3, p. 9. |
| [Finding](#finding) | [Gra84 U001](../literature/Gra84/Yin_U001.md#finite-fibres) | I checked the limited use of primitive minima and the finite-fibre qualification of Lemma 1.15. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | I used the reviewed J194 coefficient rows, comparisons against six fifths and degree-ten identification. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I matched the reviewed C933 v35 text and its strict record and threshold checks. |
| [Finding](#finding) | [R3409](Yin_R_G3409_v1.md#finding) | I matched the v62 digest and the reviewed residue, contour, volume and reflection interfaces. |
| [Finding](#finding) | [R3415](Yin_R_G3415_v1.md#finding) | I matched the v62 digest, the Gaussian inputs and the scope of the historical digest warning. |
| [Finding](#finding) | [R2462](Yin_R_G2462_v1.md#finding) | I matched the v1 digest, slope proof coverage and attribution of the flag argument. |
| [Finding](#finding) | [R1584](Yin_R_G1584_v1.md#finding) | I compared the historical digest and the scope of the covariance checks at v5. |
| [Finding](#finding) | [R1605](Yin_R_G1605_v1.md#finding) | I compared the historical v8 digest and checked the recorded RS17 v3 and LRR26 v2 source scopes. |
| [Finding](#finding) | [R1998](Yin_R_G1998_v1.md#finding) | I compared the historical v54 digest and the reviewed deformation and contour locators. |
