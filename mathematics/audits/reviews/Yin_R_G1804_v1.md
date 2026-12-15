---
author: Yin
---

# Independent review of prediction from three noisy polynomial images

<a id="finding"></a>
## Whole-proof finding on C0932 v2

**I support the complete statement and argument of [C0932 v2](../../claims/Yin_C_G0932_v2.md#statement) at the stated scopes, including (13)–(24).**
The entropy bound controls the full observation process, and disclosure of clean carry parities is additional information.
On a hypothetical admissible sequence, sustained advantage at the specified exponential precision requires an upper bound on \(R\).
The proof establishes no converse, no removal of the third output and neither alternative of the unrestricted Lehmer problem.

I reached this finding at 2026-12-15T05:59 UTC as a separate Codex reviewer for Yin, the human record author.
I took no part in development or repair and received no collaborator dialogue or proposer defense.
Before inspecting the candidate I verified its working-file SHA-256 `D0FB37D7A8F423DE8E9568526C138F73F22D016C69663A4CDC32129BA75E114D` (40,628 bytes, lines 1–659).
This identifies the text before any decision append, independently of the supplied integrated base `6c612ede108739dbeb6fe668bc5aa6ff27e14834`.
I read the assignment, applicable rules, Task decisions, contracts and allocation, then the candidate, mathematical inputs and relevant source units.
The candidate itself points to the earlier two-output review.
I formed my first findings before opening prior project verdicts, then checked the applicable decisions, review bindings, supporting passages and source comparisons.
This is an independent mathematical review of that fixed claim, without proof-assistant verification, adoption or Task completion review.

### Clean lifts and joint frequencies

In the clean signed pair, division of \(h,k\) by \(c,b\) separates the two initial blocks from the common right hand side.
Independence of the two Haar initial blocks and Haar right hand side gives character expectation one exactly for zero remainders and opposite quotients, and zero otherwise.
For the original input, \(bh+ck=0\) gives the same condition by coprimality and monic division in \(\mathbb Z[z]\).
The quotients have degree below \(N\).
Characters determine the finite laws, and the common block is a measurable function of either output.
At each fixed right hand side the solutions form a translate of the homogeneous group, with Haar law induced by the initial \(d\) coordinates.
With the whole right hand side fixed, each one-step change of these coordinates is an affine torus automorphism since both end coefficients are one.
The two independent Haar initial blocks thus remain independent Haar at every translated start.
The resulting finite laws determine the two-sided law, including its conditional description almost surely.
This uses coprimality of \(b,c\) and conditions on the clean product only.

For the noisy triple the last possible input site is \(N+2d-1\).
Consequently the character condition is actual polynomial equality, with no truncation.
Now \(\gcd(a,b)=1\) gives \(h=bp\) with integral \(p\) of degree below \(N\).
Then \(k=-ap-c\ell\) has the required length for every allowed \(\ell\).
This exhausts the solutions, including zero frequencies, without coprimality of \(b,c\).
The three independent noises give variance \(\sigma^2 E\) before the factor \(2\pi\).
The cross term in (16) is \(2\operatorname{Re}(ap\overline{c\ell})\), leaving \(|a|^2/(1+|c|^2)\) in the coefficient of \(|p|^2\) in addition to \(|b|^2\).
The shift \(v/2\) of the first block acts on the character by \((-1)^{\langle b(S)v,p\rangle}\).
Both unit endpoints let the kernel act transitively on any \(d\) consecutive bits while fixing \(U_I,V_I,W_{J_0}\), also at zero noise.

### Entropy, infinite windows and changes of noise

For positive noise the periodized Gaussian convolution has a positive continuous density on the compact block torus.
Absolute summability follows already on the full integer frequency lattice.
Jensen under that density and Parseval square the Fourier coefficients, giving exponent \(-4\pi^2\sigma^2 E\).
The real weighted Gram forms are positive definite since \(a,b\) share no circle zero.
The component of a shift perpendicular to the polynomial span contributes a factor at most one.
On the span the periodized Gaussian at scale \(1/(2\sqrt\pi\,\sigma)\) has nonnegative Fourier coefficients by unfolding and the Gaussian transform.
This gives the centered maximum even for a nonintegral shift.
Each increasing-degree residual is monic, including the constant at degree zero.
The root formula and Jensen give squared length at least \(e^{2L_w}\).
Summing the triangular expansion in increasing order leaves only later coordinates in each shift.
The scalar bound uses scale \(1/(2\sqrt\pi\,\sigma\lambda_i)\) and gives at most \(\Theta(\sigma e^{L_w})\) per coordinate.
Nonnegativity permits this order, first for \(\ell\) with the bounded shift at fixed \(p\), then for \(p\), proving (17)–(18) for every \(N\ge1\).

Under reference Haar probability the target word has conditional mass \(2^{-N}\), even with the initial bits and undoubled third output supplied.
Conditional Jensen bounds the observed relative entropy, whose marginal term is nonnegative.
Factoring the word law using the true past therefore bounds its entropy deficit by \(N\epsilon_\sigma\).
For a posterior deviation \(s\), the optimal gain is \(s\) pointwise.
The deficit has value and derivative zero at zero, second derivative \(4/(1-4s^2)\) in the interior and endpoint value \(\log 2\).
Integrating the curvature and taking the endpoint chord give the lower quadratic and upper linear bounds respectively.
Averaging the squares over both observations and sites proves (13).

Finite-window events approximate the full observation sigma algebra in probability by closure under complements and finite unions followed by approximation of countable unions from below.
This suffices for arbitrary binary predictors, including ties.
After translation every finite predictor uses a subset of the full observations and true past.
For a fixed radius \(m\), all targets with \(\max(d,m)\le i<N-m\) contain its entire window, including the shorter third block and the \(m\) previous bits.
Their fraction tends to one at fixed \(m,d\).
Taking the lower limit in \(N\) and then increasing \(m\) proves equality of the limiting mean with the infinite optimum and yields the stated single-site bound.
No convergence rate uniform in the pair is needed.

For a real increment \(s\), reducing \(Y_i+s\) changes the doubled representative by an even integer, so \(\lfloor U_i+2s\rfloor\bmod 2\) gives the half-bit change even for negative increments.
The analogous change in the second channel and the direct update of \(W\) are available.
One can transform every supplied true bit and reverse the target change without knowing the target.
Independent increments of the variance difference realize the larger noise law.
Fixing the increments gives measurable predictors on the original data, also on the countable product.
Averaging their success proves monotonicity including the zero endpoint.
The density argument is confined to positive noise.

### Carry information and the torsion example

In the clean bits, the half bits of \(X\) cancel modulo two by \(f\equiv b\) for \(f=a,c\).
The fractional parts of the two compositions coincide, so subtraction gives \(f(S)k_b-b(S)k_f\) with the stated sign.
Modulo two this equals \(b(S)\kappa_f\).
Thus the difference in (19) uses the floors before reduction and cannot be dropped merely because \(bc=a(z^2)\).

Each clean marginal is Haar from its constant coefficient.
The two boundaries of a half circle give flip probability at most \(2|s|\) for translation by \(s\).
Conditioning on the noises and taking a union bound gives \(4\sigma\sqrt{2/\pi}\).
The cap at \(1/2\) is used for the entropy maximum, without asserting a capped error probability.
Subadditivity counts all \(N+d\) error coordinates.
Once the noisy initial bits are fixed, the last coefficient of \(b\) makes the remaining bits bijective with \(b(S)D_I\bmod2\).
Knowledge of \(E\) converts this word into \(J_a\) and back, so both cross-conditional entropies are bounded by \(H(E)\).
Their difference gives the first bound of (15), with the same single error cost.
This includes \(\sigma=0\).

For fixed prime count \(r\), the largest active divisor in a fixed nonzero character dominates the others as separation increases.
Truncating the logarithmic difference costs at most \(2^r\) times the one-variable integrable tail on either law.
This justifies the independent limit for the absolute sum in C0917 v147.
Its second moment is \(2^r v\) and fourth moment is \(2^r w+3\cdot 2^r(2^r-1)v^2\).
The first absolute moment is therefore bounded below by a positive constant times \(2^{r/2}\).
Mean zero halves this for the positive part, with separation chosen for each \(r\) before \(r\) increases.

The odd components are permuted by both powers, and the primitive dyadic components give \(j/2\) occurrences of each prescribed sign in its respective list.
Thus \(a=c\), the roots of \(a,b\) are disjoint and the total logarithmic measure is zero.
Negation and doubling identify the laws of \(x,y,x+y\), including the equal integrals \(T\) of their negative parts.
In particular \(2T\ge(j/2)t_{M_*}\).
The loss in integrating \(\max(x,\min(y,0))\) from \(T\) is \(\int\min(x^-,y^-)\le T/2\), since twice the integrand is bounded by \((x+y)^-\).
Hence both \(L_i/j\) diverge.
The decreasing Gaussian series tends to one by summable domination for arguments at least one.
Its smallest arguments on the allowed range already diverge, so (13) and its full-process bound give (14) uniformly over all the stated windows and scales.

At \(N=d\) and \(\sigma=e^{-Cj}\) the normalized error cost is \(2h_2(p_\sigma)\to0\).
Thus \(J_c\) retains conditional entropy per target tending to \(\log 2\), while disclosure leaves conditional word entropy per target tending to zero.
The upper chord bound forces the new mean advantage to tend to \(1/2\).
A carry computed from the permitted observations adds no information.
The clean disclosure is a different experiment.

### Arithmetic and the residual integral

For an admissible reciprocal unit minimum, inversion pairs the roots without fixed points since the unit is nontorsion.
The complete lists remain monic reciprocal minima with measures \(j\mu,j\mu/2\), hence are coprime.
An opposite pair in \(b\) would collide after squaring, and \(c\) has the measure of \(b\), different from that of \(a\).
Full-list multiplication gives \(a(z^2)=bc\).
The coefficient map for squaring is the componentwise square plus twice an integral polynomial map, even at repeated residues.
The first digit and subsequent contractions give the congruence modulo \(j\).
The largest dyadic choice has strict lower endpoint \(M_0/3<j\mu\) by failure at \(2j\), with equality allowed at the upper endpoint \(2M_0/3\).

All \(d/2\) free coefficients enter the full power construction.
At a denominator prime of exponent \(s\), reducing normalized factors in the sign product gives nonzero product even in characteristic two.
The minimum valuations in \(a^2,b^2\) are distinct at \(-2js,-js\).
The original matrix in v1 reads all coefficients of their sum except the two integral endpoints, so its minimum is \(-2js\).
This verifies the arithmetic observation at issue in C0910 v16 without attributing denominator recovery to a scalar prediction advantage.

I checked the first limit of C0917 v111 (2) at prime two with no corrections.
In its notation \(b=j/2\to\infty\), \(\mathcal Q=\{2\}\), \(\mathcal L=\varnothing\), and the omitted harmonic list is zero.
The unweighted exterior depth is \(3j\mu/2\le M_0<(\log2)/8\) and every negative occurrence squares to a positive one.
Signed depth \(j\mu/2>0\) leaves a nonzero net exterior multiplicity and hence a pole inside the disk in the logarithmic derivative.
The integral list is \(2f^{(j)}-D_2 f^{(j)}\) by inclusion and exclusion on the Euler exponents.
Finite support would bound its harmonic sum and hence the exterior remainder, contrary to that pole.
At its \(T\)-th occupied index \(N\) the quotient exponents are this list times \(b\), with exactly \(T\) occupied entries through \(N\).
Bounded difference cost divided by \(b\) would give a single real even interpolant through \(2N\) of bounded variation by v24 (1) and v26 (2)–(3).
The extra cost is \(O((1+M_0)(1+T)^2/b)\), eventually small for each fixed \(T\).
The common bound can therefore be fixed independently of \(T\).
The trimmed range in v110 (2) covers \(N\) for \(\log b\ge2A\), giving one mass bound contradicted by a larger fixed \(T\).
This uses the single-measure result only and division by the extra fixed factor two preserves divergence.

The doubling identity gives the minus sign on \(h(t+1/2)^-\) in (20).
The logarithm of \(\max(|b|,|a|/\max(1,|c|))\) integrates to \(m(b)+R\).
Replacing \(\max(1,|c|)\) in the denominator by \(\sqrt{1+|c|^2}\) loses at most a factor \(\sqrt2\), and replacing the maximum of the two coordinates by their Euclidean norm gains at most \(\sqrt2\).
Thus the absolute log error in (21) is at most \((\log 2)/2\).
Integrability at all isolated zeros follows from the root formula.
The doubling identity gives \(\int g^+\le2\int h^+\) and negation gives \(L_1\ge\int h^+\).
Thus \(m(a-b)\le\log 2+\int g^++\int h^+\le\log 2+3L_1\), forcing \(L_1/j\to\infty\).
For gain at least \(\delta>0\), (13) requires \(\epsilon_\sigma\ge2\delta^2\), while the first theta logarithm tends uniformly to zero for \(\sigma\ge e^{-Cj}\).
The second must then be at least \(\delta^2\), bounding \(\sigma e^{L_2}\) in terms of \(\delta\) alone.
Using \(m(b)\ge0\) gives \(R\le Cj+O_\delta(1)\).
If \(R/j\to\infty\), both theta logarithms vanish uniformly instead.

### Variation and the two rational families

The difference \(g_n-D_*g_n\) has mean zero, so its positive integral is \(\Delta_n\).
Dropping the nonnegative subtraction in (20) gives \(R_n\le\Delta_n\).
Factoring over all \(m\) preimages gives \(g_{mn}=mP_m g_n\) with multiplicities, even for nonintegral lists.
For odd \(m\), multiplication by two permutes all classes modulo \(m\), giving commutation.
For even \(m\), pairing equal doubled classes gives \(P_mD_*=P_{m/2}\), and splitting preimages by parity gives \(D_*P_m=E_*P_{m/2}\).
Since \(I-E_*\) is contractive and kills \(D_*\), the extra term costs at most \(\|(I-D_*)P_{m/2}g_n\|_1\).
Each halving adds at most \(\|(I-D_*)g_n\|_1\), proving (22) with the initial odd case included.

Both circle lists have degree \(2(2^r-1)L_*\).
For each even \(n\le H_*\), \(L_*/n\) is integral, so \(s\bmod1\) is Haar and \(F(2s)\) is invariant under the half shift of \(t\).
Counting all powered roots gives the factors \(2n,n\) in the two logarithms.
The log maximum integrates after division by \(n\) to \(\|2F-D_*F\|_1/2\), at least \(\|F\|_1/2\) by the isometry of doubling.
For the first list the positive integrand after removing \(2^r-1\) grows near \(1/2\) like \(-f(2s)\) up to a bounded term.
Its integral is positive and finite.
For the second, telescoping costs at most \(2\|f\|_1\) in \(\Delta_n/n\).

For the height of that second list, translation by \(1/2\) reverses \(u\) and fixes \(D_*T_{r-1}\).
Odd mixed powers vanish in the second and fourth moment expansions without independence.
The remaining fourth-moment cross term costs at most \(6\sqrt{wM_{r-1}}\), so \(\sqrt{M_r}\le3r\sqrt w\).
Together with \(\int T_r^2=rv\) this gives \(\|T_r\|_1\gg\sqrt r\) by Hölder.
The difference \(T_r-S_r=f-D_*^rf\) is bounded in \(L^1\), proving the needed divergence in (24).

Adding the real pair costs at most \(n\eta+4\log2\) in each order-\(n\) logarithm by factoring out the exterior modulus and using the zero mean of the remaining single logarithm.
The positive part is Lipschitz with constant one, and changing two log coordinates by at most \(t\) changes the log Euclidean norm by at most \(t\).
The three stated integral error bounds follow, so the normalized cost stays bounded even when \(H_*/j\) grows without bound.

The even multiplicities at both real circle points allow splitting into distinct nonreal inverse pairs.
The trace degree \(m=(2^r-1)L_*+1\) exceeds one.
Disjoint sign-changing intervals preserve the entire trace signature under sufficiently fine rounding and the last perturbation.
At \(x=l/m\), the constant coefficient has valuation \(-l\) and every intermediate weight is at least \(-b_0+l/m>0\).
The least minimizing indices give a unique minimum term at their sum, so the valuation functions add even at ties.
Their slopes can only drop, and reduced denominator \(m\) makes any positive drop there at least \(m\).
Neither proper monic factor could supply it.
An interior real embedding makes the quadratic discriminant negative, proving the lift has degree \(2m\).
Sending either member of a putative power collision to the unique exterior root forces both images there, contradicting injectivity.
This proves degree preservation for every positive exponent, beyond the finite range of estimates.

At each fixed stage, convergence of individual log factors in \(L^1\) follows from uniform convergence of the positive parts, convergence of the means and dominated convergence of the minima of the negative parts with their limit.
The majorant is integrable even at the repeated circle roots.
Only finitely many powers are required before choosing the accuracy, and \(l\) can be arbitrarily large subject to coprimality with \(m\).
The error below one in every log norm adds bounded normalized cost, and the measure tolerance puts \(jm(P)\) between \(5M_0/12\) and \(7M_0/12\), inside the required open interval.
Thus both height divergences and the two different conclusions of (23) hold uniformly over the prescribed finite ranges.

The central coefficient alone receives \(q^{-l}\) in the lift, so the least denominator is \(q^l\) and clearing it is primitive.
Odd \(q\) preserves the initial residue field at two and the coefficient contraction in \(\mathbb Z[1/q]\).
The surviving denominator at \(q\) prevents the filters from descending to the specified tori.
Clearing it costs \(l\log q\) in total logarithmic measure.

### Quantifiers and source scope

For fixed \(C>0\) the maximum is attained at \(e^{-Cj_s}\).
Negation requires one admissible sequence with eventual strict inequality below \(1/100\), without a uniform margin.
For an existential absolute \(C\), the negation puts every \(C>0\) before the sequence choice.
The finite mean at \(N=d\) has the same quantifiers for its own optimum.
Below \(\log 2\), removing zero roots and taking a positive-measure irreducible factor gives a unit since larger content or endpoint modulus would already cost at least \(\log 2\).
In the v1 norm descent, the extensions of any given embedding agree in modulus on \(\alpha\) because they agree on a power.
Multiplying their moduli gives \(m(\gamma)=m(\alpha)/f>0\) with strictly decreasing degree.
Smyth's bound gives reciprocity at the endpoint below \(\log\theta\).
An admissible witness would itself supply shrinking positive integral measures.
The torsion example loses degree for \(j>2\), and the rational tests lose integrality.
Neither produces that witness or decides the three-output assertion on genuine towers.

**I found no unresolved source premise or attribution issue at the inspected scope.**
I used Den09 for the total root formula, including unit-circle zeros, with no division by degree.
I accepted the recorded cyclotomic and nonreciprocal statements within the scopes below.
The binary and lattice comparisons, the characteristic-polynomial congruence, Gauss norm and Newton polygon attributions agree with the recorded checks.
The direct calculations here require no coding or mixing theorem.

I checked the following comparisons at statement depth against the cited editions.

* [Janvresse and de la Rue, v2, pp. 1–3](https://arxiv.org/pdf/0704.3358#page=1) use a finite alphabet, pairwise independence and continuous determination in Definitions 1.1, 1.2 and 1.6 and Theorem 2.1.
  Conditional independence over the common clean image does not invoke that theorem.
* [Baake and Ward, v2, p. 2, (1)](https://arxiv.org/pdf/1003.1536#page=2) and [p. 8, Remark 2](https://arxiv.org/pdf/1003.1536#page=8) concern a planar sign constraint and dyadic three-point correlations.
  Equation (16) uses the integer character relation directly.
* [Aistleitner, Hofer and Larcher, p. 641, Theorem 1.2](https://www.numdam.org/article/AIF_2017__67_2_637_0.pdf#page=6) use the product over \(0\le\ell\le L\) in (1.6)–(1.7).
  Taking \(L=r-1\) gives the logarithm \(S_r\), while their almost-everywhere conclusions supply no moment step here.

I reproduced R1800's input digest by reverting only the documented v1 statement heading in memory.
The current prefixes of C0926 v5 (lines 1–308) and C0917 v111 (lines 1–283) differ in digest from the inputs of R1584 and R1693.
I checked the present Gaussian and fixed-prime arguments above, using prior coverage only for the matching steps.
The earlier-mass qualification in v111 concerns omitted harmonics, which vanish in this specialization.
I used the existing reviews of the radial, reflection and single-measure estimates at their stated scopes without recursively re-auditing every earlier proof.
No current `mathematics/erratum.md` was present.
The torsion-average and tensor issues described in earlier reviews do not enter these circle integrals or the coefficient valuation calculation.
I did not audit original external proofs or make a priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0932 v2 statement](../../claims/Yin_C_G0932_v2.md#statement) | Exact pair assumptions, two coprimality conditions, probability normalization, all assertions and qualifications in lines 18–126. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0932_v2.md#experiment) | Both parity classes, block lengths, starting bits, true past, measurable predictors and full two-sided observations. |
| [Finding](#finding) | [Weights and bounds](../../claims/Yin_C_G0932_v2.md#weights) | Positive weights, scales, entropy in nats, (13)–(14), monotonicity and single-site interpretation. |
| [Finding](#finding) | [Clean carries](../../claims/Yin_C_G0932_v2.md#carries) | Integer representatives, both pairs, (15) including zero noise and both disclosure limits. |
| [Finding](#finding) | [Clean conditional laws](../../claims/Yin_C_G0932_v2.md#joining) | Finite and two-sided conditional independence, uniform parametrization and extra coprimality. |
| [Finding](#finding) | [Three-output characters](../../claims/Yin_C_G0932_v2.md#argument) | Complete lattice, degree constraints, joint Gaussian exponent, (16), half translations and conditional uniformity. |
| [Finding](#finding) | [Gaussian sums](../../claims/Yin_C_G0932_v2.md#gaussian) | Positive-noise density, projected shifts, monic residuals, triangular summation, constants and (17)–(18). |
| [Finding](#finding) | [Bit entropy](../../claims/Yin_C_G0932_v2.md#bits) | Reference word law, conditional Jensen, chain rule, posterior optima, endpoints and both bounds in (13). |
| [Finding](#finding) | [Full past](../../claims/Yin_C_G0932_v2.md#limit) | Event approximation, stationarity, shorter third block, order of limits and all finite subsets. |
| [Finding](#finding) | [Monotonicity](../../claims/Yin_C_G0932_v2.md#noise) | Variance coupling, updates of observations and true past, reversal at the target, infinite product and zero endpoint. |
| [Finding](#finding) | [Parity transfer](../../claims/Yin_C_G0932_v2.md#transfer) | Both compositions in (19), floor signs, error entropy, triangular bijection and (15). |
| [Finding](#finding) | [Cyclotomic inputs](../../claims/Yin_C_G0932_v2.md#collapse) | Power multiplicities, laws of three logarithms, both divergent scales, uniform (14) and disclosure at the specified scale and length. |
| [Finding](#finding) | [Integral towers](../../claims/Yin_C_G0932_v2.md#tower) | Admissibility, strict lower dyadic endpoint, degrees, congruences, coprimalities and use of all coefficients. |
| [Finding](#finding) | [Residual integral](../../claims/Yin_C_G0932_v2.md#residual) | Both formulas in (20), two-sided (21), first weight divergence and necessary estimate for sustained gain. |
| [Finding](#finding) | [Power averaging](../../claims/Yin_C_G0932_v2.md#upper) | Both inequalities in (22), all multiplicities, odd commutation, even recursion and uniformity. |
| [Finding](#finding) | [Rational controls](../../claims/Yin_C_G0932_v2.md#comparison) | Common degrees, arbitrary prescribed finite ranges and odd primes, height limits, (23) and arithmetic restrictions. |
| [Finding](#finding) | [Circle centers](../../claims/Yin_C_G0932_v2.md#centers) | Common multiple, shift invariance, powered lists, (24), positive first integral and telescoping. |
| [Finding](#finding) | [First absolute moment](../../claims/Yin_C_G0932_v2.md#moments) | Translation symmetry, logarithmic singularities, second and fourth moments and lower bound uniform in the number of terms. |
| [Finding](#finding) | [Rational approximation](../../claims/Yin_C_G0932_v2.md#perturbation) | Real pair, splitting, rounding, valuation argument, lift, all powers, simultaneous log errors, dyadic congruences and clearing cost. |
| [Finding](#finding) | [Recovery scope](../../claims/Yin_C_G0932_v2.md#scope) | Necessary versus sufficient estimates, fixed and existential constants, eventual strict failure for both experiments and absence of an admissible witness. |
| [Finding](#finding) | [Sources and comparisons](../../claims/Yin_C_G0932_v2.md#sources) | All proof attributions and the comparison-only passages in JdlR08 v2 pp. 1–3, BW10 v2 pp. 2 and 8 and AHL17 p. 641. |
| [Finding](#finding) | [C0932 v1 pair](../../claims/Yin_C_G0932_v1.md#statement) | Original integer hypotheses, pair height and matrix normalization. |
| [Finding](#finding) | [Two-output data](../../claims/Yin_C_G0932_v1.md#experiment) | Original noise and true-past convention at block length twice the degree and the scope of the comparison. |
| [Finding](#finding) | [Binary bounds](../../claims/Yin_C_G0932_v1.md#bits) | Curvature and chord of the posterior entropy deficit through the fair and deterministic endpoints. |
| [Finding](#finding) | [Monic residuals](../../claims/Yin_C_G0932_v1.md#converse) | Lower bound on Gram lengths and scalar summation order only. |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0932_v1.md#arithmetic) | Definitions, sign identity (8), minimum valuations in (9), matrix entries and torus restriction. |
| [Finding](#finding) | [Dyadic torsion pair](../../claims/Yin_C_G0932_v1.md#torsion) | Primitive components and orbit multiplicities at both powers, coprimality and degree loss. |
| [Finding](#finding) | [Original criterion](../../claims/Yin_C_G0932_v1.md#criterion) | Admissible sequences, largest dyadic choice, (12), two-output implication and its limits. |
| [Finding](#finding) | [Earlier attributions](../../claims/Yin_C_G0932_v1.md#sources) | Gun11 v2 pp. 3–4, MTB+22 v2 p. 12 and LYLW19 v7 p. 7 as comparisons. |
| [Finding](#finding) | [Earlier adoption](../../claims/Yin_C_G0932_v1.md#decision-dyadic-prediction) | Exact two-output proof selected with R1800 and the documented heading change. |
| [Finding](#finding) | [Gaussian conventions](../../claims/Yin_C_G0926_v5.md#gaussians) | Real Euclidean span, lattice, translated mass and scale. |
| [Finding](#finding) | [Centered maximum](../../claims/Yin_C_G0926_v5.md#duality) | Convergence, Fourier coefficients by unfolding and maximum for shifts in and out of the span. |
| [Finding](#finding) | [Gaussian transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | One-dimensional integral at lines 192–202, Fourier sign and exponent. |
| [Finding](#finding) | [Periodization](../../claims/Yin_C_G0914_v26.md#uniform) | Fundamental-cell unfolding and series convergence only. |
| [Finding](#finding) | [Trigonometric approximation](../../claims/Yin_C_G0147_v11.md#sampling) | Product Fejér kernels in fixed dimension only, without an orbit estimate. |
| [Finding](#finding) | [Ratio convention](../../claims/Yin_C_G0917_v147.md#data) | Numerator, denominator, probability measure and positive logarithm. |
| [Finding](#finding) | [Separated divisors](../../claims/Yin_C_G0917_v147.md#obstruction) | Equation (7), character separation, truncation, independent moments and order of choices only. |
| [Finding](#finding) | [Power congruence and descent](../../claims/Yin_C_G0911_v1.md#digits) | Full lists in (3) at two, factor selection and passage to a reciprocal unit minimum preserving every power degree. |
| [Finding](#finding) | [Coefficient map](../../claims/Yin_C_G0904_v244.md#digits) | Universal reduction, one-digit gain and arbitrary root multiplicity at two. |
| [Finding](#finding) | [Congruence attribution](../../claims/Yin_C_G0345_v206.md#congruence) | Mazur and Petrenko, Theorem 1.1(ii), printed p. 184, for the integral companion matrix. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), degree decrease, unit and positive measure preservation in the existence reduction. |
| [Finding](#finding) | [Original degree](../../claims/Yin_C_G0910_v16.md#statement) | Monic reciprocal domain, all-power preservation and rank threshold for rational linear observations. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | All free coefficients and the scope of the rational affine rank obstruction. |
| [Finding](#finding) | [Valuation functions](../../claims/Yin_C_G0910_v16.md#irreducibility) | Least minimizing indices, addition under products and divisibility of slope drops only. |
| [Finding](#finding) | [Local coefficient maximum](../../claims/Yin_C_G0928_v2.md#denominator) | Multiplicativity after nonzero reduction and powering at the denominator prime only. |
| [Finding](#finding) | [Power operation](../../claims/Yin_C_G0917_v7.md#transfer) | Factorization over preimages and the Haar averaging contraction only. |
| [Finding](#finding) | [Trace lift](../../claims/Yin_C_G0917_v174.md#roots) | Interior real embedding, quadratic extension and exclusion of every power collision by the unique exterior root. |
| [Finding](#finding) | [Prime-power difference](../../claims/Yin_C_G0917_v111.md#statement) | First limit of (2) under (1) at prime two without corrections. |
| [Finding](#finding) | [Prime parameters](../../claims/Yin_C_G0917_v111.md#data) | Empty chosen subset, half-exponent normalization, total and signed depth. |
| [Finding](#finding) | [Integral list](../../claims/Yin_C_G0917_v111.md#identity) | Euler coefficients, reflection, power assignment, exterior pole and unbounded support. |
| [Finding](#finding) | [Omitted harmonics](../../claims/Yin_C_G0917_v111.md#missing) | Vanishing for the empty chosen subset. |
| [Finding](#finding) | [Difference argument](../../claims/Yin_C_G0917_v111.md#radial) | Actual occupied count, normalized interpolation bound and choice of fixed rank in the zero-omission case. |
| [Finding](#finding) | [Fixed prime](../../claims/Yin_C_G0917_v111.md#prime) | Conversion of the first limit to normalization by the whole dyadic exponent. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Unique integral exponents of a constant-one integral series by successive coefficient removal. |
| [Finding](#finding) | [Radial bound](../../claims/Yin_C_G0917_v24.md#statement) | Integer case of (1) at an occupied index with absolute constants. |
| [Finding](#finding) | [Radial interpolation](../../claims/Yin_C_G0917_v26.md#reflection) | Fourier sign, exterior correction and one real even measure through twice the endpoint in (2)–(4). |
| [Finding](#finding) | [Single-measure estimate](../../claims/Yin_C_G0917_v110.md#statement) | First implication (2) with bounded unweighted depth and uniform constants. |
| [Finding](#finding) | [Power assignment](../../claims/Yin_C_G0917_v110.md#powers) | Singleton prime set, negative occurrences squaring to positive ones and the trimmed bound. |
| [Finding](#finding) | [Interpolation range](../../claims/Yin_C_G0917_v110.md#single) | Single common measure through twice the occupied index, with empty additional list. |
| [Finding](#finding) | [Total measure](../literature/Den09/Yin_U001.md#mahler-measure) | Den09 v1 §1 pp. 1–2, natural logarithm, probability arclength, integrability and root formula. |
| [Finding](#finding) | [Cyclotomic conventions](../literature/Bel17/Yin_U001.md#bel17-u001) | Bell 2017 pp. 3 and 6–7, primitive roots, degree, factorization, integrality and irreducibility at statement depth. |
| [Finding](#finding) | [Reciprocity convention](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Survey §5.1 (15), inverse conjugacy and total measure threshold in the v1 comparison. |
| [Finding](#finding) | [Nonreciprocal gap](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Primary theorem p. 169 applied below the strict threshold to the nontorsion endpoint. |
| [Finding](#finding) | [Kronecker criterion](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Section 3, nonzero unit roots and positivity for nontorsion integral minima. |
| [Finding](#finding) | [Source identifiers](../../literature/references.bib) | Entries for Gun11, MTB+22, LYLW19, JdlR08, BW10 and AHL17. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active question only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Positive total logarithmic measure, primitive normalization and completion alternatives only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adopted common question only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer domain, leading coefficient and both completion alternatives. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15T05:42 UTC full arithmetic observation requirement and recovery question only. |
| [Finding](#finding) | [R1800 v1](Yin_R_G1800_v1.md#finding) | Two-output result, hypotheses, binary bounds, residuals, arithmetic, examples, admissibility and source checks within v1. |
| [Finding](#finding) | [R1584 v1](Yin_R_G1584_v1.md#finding) | Gaussian normalization, Fourier series and centered maximum only. |
| [Finding](#finding) | [R0786 v1](Yin_R_G0786_v1.md#primitive-model-current-independent) | Gaussian transform within the complete C0589 argument. |
| [Finding](#finding) | [R1462 v1](Yin_R_G1462_v1.md#finding) | Fundamental-cell unfolding in C0914 v26. |
| [Finding](#finding) | [R1263 v1](Yin_R_G1263_v1.md#finding) | Finite-dimensional product Fejér approximation only. |
| [Finding](#finding) | [R1745 v1](Yin_R_G1745_v1.md#finding) | Separated products, truncation and first absolute moment in C0917 v147 (7). |
| [Finding](#finding) | [R1126 v1](Yin_R_G1126_v1.md#finding) | Full-list contraction and unit reduction in C0911 v1. |
| [Finding](#finding) | [R0562 v1967](Yin_R_G0562_v1967.md#finding) | Prime-field coefficient polynomials and iteration in C0904 v244. |
| [Finding](#finding) | [R0515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the all-power norm descent in C0231 v1, checked here directly. |
| [Finding](#finding) | [R1668 v1](Yin_R_G1668_v1.md#finding) | Original observation rank and valuation argument at their stated scopes. |
| [Finding](#finding) | [R1668 v1 sources](Yin_R_G1668_v1.md#dependencies-and-source-completeness) | Rumely, Chapter 3 §11, printed pp. 94–95, Newton polygon interpretation only. |
| [Finding](#finding) | [R1672 v1](Yin_R_G1672_v1.md#finding) | Local coefficient maximum for the full power list in C0928 v2. |
| [Finding](#finding) | [R1672 v1 sources](Yin_R_G1672_v1.md#sources-and-application-limits) | MP10 pp. 184–187 and Fab13b v4 pp. 4–5 for congruence and Gauss norm attribution. |
| [Finding](#finding) | [R1772 v1](Yin_R_G1772_v1.md#finding) | Quadratic lift and all-power injectivity in C0917 v174 only. |
| [Finding](#finding) | [R1214 v1](Yin_R_G1214_v1.md#finding) | Preimage product and averaging contraction at a prime. |
| [Finding](#finding) | [R1693 v1](Yin_R_G1693_v1.md#finding) | Fixed-prime difference divergence, normalization, support and rank qualification in C0917 v111. |
| [Finding](#finding) | [R1522 v1](Yin_R_G1522_v1.md#finding) | Integral Euler recursion in C0917 v22. |
| [Finding](#finding) | [R1543 v1](Yin_R_G1543_v1.md#finding) | Uniform integer estimate in C0917 v24 (1). |
| [Finding](#finding) | [R1545 v1](Yin_R_G1545_v1.md#finding) | Common real even interpolant and cutoff in C0917 v26 (2)–(4). |
| [Finding](#finding) | [R1692 v1](Yin_R_G1692_v1.md#finding) | Single-measure implication of C0917 v110 (2), its power conditions and uniformity. |
| [Finding](#finding) | [R1797 v1](Yin_R_G1797_v1.md#finding) | Earlier objections concerning torsion averages and tensor normalizations, for scope exclusion only. |
