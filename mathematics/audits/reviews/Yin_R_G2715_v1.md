---
author: Yin
---

# Signed derivatives and prescribed finite norms on one rational orbit

<a id="finding"></a>
## Independent assessment of the whole argument

At 2026-12-29T17:39 UTC I completed the mathematical check for Sheng Yin as a separate reviewing agent with no role in developing the proof.
I read the statement and argument of [C984 v6](../../claims/Yin_C_G0984_v6.md#statement) at SHA-256 `533CF88DB79167A89BC96664880338FF93C5C1313718DFBA8ABB44B1CAF9E1A8` and reported my first findings before consulting the inputs and their assessments.
I received no development discussion, author defense or prior verdict on this argument.
I find the assertions supported for every orbit furnished by version 5 at sufficiently large admissible degree, with the extra congruences requiring the specified choice of orbit.
The estimates (1)–(2) hold uniformly over \(1\le k\le b\), orientations and nonzero integer weights satisfying \(k\sum_iw_i^2\le CL^2\) for fixed \(C\ge1\).
The directly used project inputs are accepted at the scopes below.
This finding concerns the intermediate claim only.

### Logarithms on the circle

The chosen roots are distinct and nonzero, so evaluation of \(U\) at each pole gives the claimed nonzero value and precludes cancellation even when \(W=0\).
The full signed action makes the permutation uniform after fixing the orientations.
Each label has mean positive log modulus \(t=\sigma/d\) and mean absolute log modulus \(2t\).
Jensen's formula applies after removing any power of \(z\), with integrable logarithms at the finitely many circle zeros and poles.
It gives the contribution \(kt\) for the monic denominator and the lower bound \(\log|W|-kt\) for the mean log modulus of \(F\) when \(W\ne0\).

The circle averages in each sign class have real part \(1/2\) on the boundary and larger real part outside, so the estimate via \(1+H_0\) holds for arbitrary positive mixing weights.
The one real term contributes a bounded positive logarithmic integral uniformly down to \(\sigma=0\) by the angular distance bound.
This suffices for \(k\le n\) since \(nD\asymp1\).
For \(k>n\), centering the permuted weights removes \(W\overline K\) and the fixed sum forces the indicated negative off-diagonal covariance.
Each interval of length \(1/n\) meets only boundedly many enlarged cells per orientation.
The two bounds for the distribution of \(Y\) are summable because \(l=2^h\), including the singleton at angle zero.
Thus the conditional variance divided by \(M^2\) is \(O_C(Y^{-2})\) since \(b-1=nl\) and \(M^2\gg L^2 n/k\).
Averaging the logarithm by concavity before integration avoids any need to integrate \(Y^{-2}\).

For distinct labels the order-one norm inequality for their quotient gives the nonnegative mean log distance by inversion symmetry.
This proves (5) and supplies the discriminant sign needed in the reflected energy inequality.
With damping \(e^{-1/b}\), division by \(b^2\) bounds the expected energy by \(O(t+D)=O(D)\).
The arc averaging multiplier has square \(O(1/(jr))\) at frequency \(j>0\), and the mean Poisson mass missed radially or angularly is \(O((t+1/b)/r)\).
These give the asserted counts at both centers and the near and far kernels differ by \(\gg 1/r\).
No integral discriminant is needed here.

For \(|W|<L/2\), each sign retains mass at least \(L/8\) at or above the cutoff, giving at least \(k/(64C)\) positions by the second moment hypothesis.
Independent swaps after permutation preserve the distribution even with no spare label.
For the disjoint pairs, the stated second moment bound follows by allowing overlap in the numerator of the two-pair count.
On the good event the truncated sum for the conditional sign estimate is at least a constant depending on \(C\) times \(\min(kr,x^2/(kr))\).
Both quantities dominate a constant times \(y\) on the first range, including the capped radius since \(y\le k/\sqrt{1+kD}\).
They dominate a constant times \(k\) on the second range.
The residual terms integrate to \(O_C(1)\) since \(k\le b\).

For (7), factoring the normalized numerator and evaluating at one pole gives the radial loss \(\nu(a)\) and exactly one \(\log\rho\) for each other pole.
The largest normalized weight is at least \(1/k\), which suffices for bounded \(k\).
For \(k\ge256C\) the two negative pools can each have size \(m\gg_C k\).
The minimizing regions contribute \(O_C(1)\) after division by \(m^2\) since their entropy is at most \(2\log m\) and the expected sum of all pair losses is \(O(k^2)\).
Any distinct swap choices differ at a changed pool label by at least \(1/(4k)\) in normalized weight, even if a fixed positive position cancels.
At an isolated such pole the loss is at most \(\log(4k)+6\log2+2+5u/32\le u/2\).
Consequently the six-factor bound costs \(O(k^4e^{-u/12})\), integrable uniformly from \(256\log(k+1)\).
Otherwise, for each minimizer, either the two changed labels form a counted pair or each changed label neighbors one of at most four fixed labels.
Any two neighbors within \(\delta\) of the same label have normalized distance at most \(4\delta\) by comparison with the chordal metric.
This gives \(O(N_u)\) choices even for one change, with none if \(N_u=0\).
Each pair contributes at most \(32(\log4+\log^-\rho)\) to the integral of \(N_u\), so (5) suffices after division by \(m^2\).
Combining (6) with the leading coefficient bound whenever available gives the lower mean at \(\log M-O_C(1)\), also for \(|W|\ge L/2\) by the leading coefficient alone.
Together with (4) this proves (1), and the positive part is Lipschitz for (2) and (8).
The constants use absolute cell parameters and \(0<\sigma<2\), allowing the stated diagonal choice of degrees.

### Finite places and scaling

Gauss multiplicativity gives \(\|F\|_v\le1\) and the denominator contributes exactly \(kH_*\) globally, since \(p^JP\) is primitive with leading coefficient \(p^J\).
Subtracting \(kt\) gives the finite term \(kJ\log p/d\), entirely above \(p\).
The local weights agree with the prime ideal convention for the joint height because the local degree is the ramification index times the residue degree.
The numerator height identity uses its actual degree and counts zeros with multiplicity.
The product formula applied to (8) gives the maximum in (9) as a lower bound up to the uniform error.
The integral ideal of coefficient orders has a principal power, and the inverse root of its generator clears all the finite losses with mean archimedean logarithm \(-c(F)\).
The remaining correction has zero mean and equal coordinates on complex conjugates.
Weighting complex pairs twice puts it in the unit hyperplane, where rational multiples of logarithms of units give the required approximation, also in dimension zero.
All extensions above an embedding have the same modulus on the chosen root of a unit.
Thus the upper error is uniform without any uniform regulator bound.

### Congruences and simultaneous choice

For fixed \(p,s,B\) and odd \(\ell\ne p\), the four auxiliary primes eventually avoid \(p,\ell\) and lie below \(b^5\).
The irreducible reductions exist also in characteristic two by the finite field count, and the degree \(b-1\) reduction at \(p\) can be rescaled to constant one.
For \(a>0\) the linearized polynomial argument forces minimal polynomial \(X^b+1\) on the \(b\)-dimensional space.
The primary components yield a cyclic vector even when \(\ell\mid b\).
Independence and odd characteristic make the \(2b\) signed conjugates distinct.
Substitution at \(1+\ell^aY\) divides out exactly the required power \(\ell^{2ab}\) in (11), leaving a monic polynomial reducing to \(R(Y^2)\) with simple roots.

The bound for \(\log D_0\) is uniform for \(0\le a\le d^4\).
The two Sylvester determinants give the indicated degrees and logarithmic size bound (12).
For characteristic zero or \(q>b^5\), the leading coefficient \((bp^J)^b\) in \(v\) survives and \(G''\ne0\).
For indeterminate \(u\), the derivative polynomial has simple roots, and differentiating each critical value with respect to \(u\) recovers its critical point.
Thus distinct critical points have distinct critical values.
This proves nonvanishing of \(D_2\) in each required characteristic.
A triple root or two multiple roots force both stated vanishings, counting the derivative roots with multiplicity.
The first prime range costs \(O(b^3\sum_{q>b^5}q^{-2})=O(b^{-2})\).
After excluding integer zeros of \(D_2\), the second costs \(O_p(d^{11}b(b^{-20}+b^{-30}))=o(1)\).
The remaining rounding error after division by \(p^J\) beats the trace perturbation threshold even after evaluation on the prescribed intervals.
The denominator, four group reductions, angular errors and heights meet the same hypotheses as in version 5, including both separation regimes, the uniform monomial estimate and the finite range transfer.

At \(p\), reduction of the normalized linear factors gives exactly one nonintegral trace.
Two weights prime to \(p\) therefore leave an isolated unit pole of unit weight.
At other squarefree trace reductions primitivity suffices, and above \(b^5\) all weights are units and at most two labels can collide.
This uses \(3\le k\le b\) also for the general primitive weights bounded by \(b^5\).
For \(v\mid\ell\) and \(a>0\) the coefficient at \(z^{-1}\) of \(F-WK_1\) has norm exactly \(\ell^{-a}\) by independence and primitivity.
The constant coefficient at infinity of \(F\) handles equality as well as dominance of \(|W|_v\).
Thus (10) holds simultaneously without a second moment condition.
Under that condition \(\ell^{-r}\) realizes (9) to bounded error.
At \(k=2\lfloor b/6\rfloor\) with balanced signs, \(W=0\) gives \(r=a\) and \(1+kD\asymp\log b\) gives \(\log M=\log k-\tfrac12\log\log b+O(1)\).
For the balanced example, persistence at \(a=0\) is a lower bound for every scalar, with matching cost at the infimum.
The denominator cost survives even when the logarithmic excess is removed.
These rational examples leave strict integer records outside the conclusion.

### Sources and limits

I checked the cited project arguments at the interfaces below and used their accepted results without repeating their full upstream proofs.
The retained source inspections suffice for Jensen's formula with boundary zeros, the primitive height convention, ideal class finiteness and the weighted unit lattice.
I checked the normal basis attribution directly in Milne's version 4.03 at printed page 67.
For Poonen's fixed-polynomial comparison I used the recorded inspection in C926 v54.
Both serve as comparisons since the cyclic vector and varying-polynomial sieve are proved locally.
I found no unresolved source issue in these uses.
I did not re-audit the original external proofs or assess completion of a research task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Unscaled cost](../../claims/Yin_C_G0984_v6.md#statement) | All choices, weight condition, (1)–(2), balanced signs and uniformity. |
| [Finding](#finding) | [Positive part](../../claims/Yin_C_G0984_v6.md#upper) | Kernel classes, permutation covariance and both cover ranges in (3)–(4). |
| [Finding](#finding) | [Distances](../../claims/Yin_C_G0984_v6.md#arcs) | Norm test, energy and simultaneous near and far counts. |
| [Finding](#finding) | [Moderate tail](../../claims/Yin_C_G0984_v6.md#moderate) | Weight cutoff, disjoint swaps, sign estimate and both integration ranges. |
| [Finding](#finding) | [Deep tail](../../claims/Yin_C_G0984_v6.md#deep) | Bounded support, entropy, six poles, collision count and conclusion of (1). |
| [Finding](#finding) | [Scalar infimum](../../claims/Yin_C_G0984_v6.md#finite) | Local normalization, zeros, all algebraic scalars and (8)–(9). |
| [Finding](#finding) | [Local prescription](../../claims/Yin_C_G0984_v6.md#prescription) | Uniform parameters, primitive weights, cyclic vector and scaled reduction. |
| [Finding](#finding) | [Large primes](../../claims/Yin_C_G0984_v6.md#large-primes) | Resultants, sampling, uniform rounding errors and retention of version 5. |
| [Finding](#finding) | [Exact norms](../../claims/Yin_C_G0984_v6.md#local) | All prime ranges, equality cases, balanced example and limits. |
| [Finding](#finding) | [Rational orbit](../../claims/Yin_C_G0984_v5.md#statement) | Degrees, denominator, covers, simultaneous tests and quantitative ranges. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G0984_v5.md#approximation) | Four specified reductions, finite field count, trace error tolerance and denominator. |
| [Finding](#finding) | [Signed group](../../claims/Yin_C_G0984_v5.md#group) | Frobenius actions, independent inversions, irreducibility and power degrees. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0984_v5.md#separation) | Frequency perturbations and the two exponent ranges with unchanged height bound. |
| [Finding](#finding) | [Large ranges](../../claims/Yin_C_G0984_v5.md#norms) | Embedding averages and distinct-label normalization. |
| [Finding](#finding) | [Finite ranges](../../claims/Yin_C_G0984_v5.md#transfer) | Perturbation margins, order factorization and diagonal terms. |
| [Finding](#finding) | [Clustered list](../../claims/Yin_C_G0984_v3.md#statement) | Absolute choice of cell parameter, lengths, covers and input margins. |
| [Finding](#finding) | [Uniform monomial means](../../claims/Yin_C_G0984_v4.md#statement) | Applicability thresholds used through version 5. |
| [Finding](#finding) | [Partial products](../../claims/Yin_C_G0983_v1.md#derivative) | Identity (5) and evaluation at nonzero distinct poles only. |
| [Finding](#finding) | [Signed estimate](../../claims/Yin_C_G0983_v2.md#bounds) | Comparison of logarithmic losses and exterior half-plane calculation. |
| [Finding](#finding) | [Arc counts](../../claims/Yin_C_G0983_v2.md#arcs) | Poisson averages and separation of near and far kernels. |
| [Finding](#finding) | [Disk probability](../../claims/Yin_C_G0983_v2.md#moderate) | Conditional sign estimate for arbitrary complex coefficients. |
| [Finding](#finding) | [Polynomial estimates](../../claims/Yin_C_G0983_v2.md#deep) | Normalized factors and (11)–(12), including the earlier two-pool comparison. |
| [Finding](#finding) | [Sign sums](../../claims/Yin_C_G0531_v1.md#small-ball-quantile-fixed-scope) | Strict norm threshold for the grouped sums in the disk estimate. |
| [Finding](#finding) | [Random lists](../../claims/Yin_C_G0983_v3.md#statement) | Comparison with tests averaged over lists. |
| [Finding](#finding) | [Variance comparison](../../claims/Yin_C_G0983_v3.md#cost) | Centered permutation and distance-cover method. |
| [Finding](#finding) | [Reflected energy](../../claims/Yin_C_G0345_v628.md#energy) | Local discriminant inequality before any integrality argument. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0904_v282.md#statement) | Equation (1) for a coprime pair in one variable. |
| [Finding](#finding) | [Polynomial height](../../claims/Yin_C_G0975_v2.md#height) | Gauss multiplicativity and (2) for the actual numerator degree. |
| [Finding](#finding) | [Principalization](../../claims/Yin_C_G0933_v221.md#effective) | Clearing an ideal by adjoining a root of a generator of a power. |
| [Finding](#finding) | [Unit approximation](../../claims/Yin_C_G0981_v5.md#attainment) | Conjugate-symmetric mean-zero vectors and arbitrary extensions. |
| [Finding](#finding) | [Large prime comparison](../../claims/Yin_C_G0926_v54.md#sources) | Recorded Poonen Lemma 5.1 for fixed coprime polynomials only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Integer minimality in (9) as a comparison only. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula and integrable boundary zeros. |
| [Finding](#finding) | [Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive polynomial, finite contributions and embedding weights. |
| [Finding](#finding) | [Class group](../literature/Sut18/readme.md#discriminant) | Corollary 14.18 on page 8 for the splitting field. |
| [Finding](#finding) | [Unit lattice](../literature/Con26/Yin_U002.md#con26-u002) | Weighted logarithmic map for the full ring of integers. |
| [Finding](#finding) | [Normal basis](../../literature/pdf/Mil96--v4.03.pdf#page=76) | Chapter II, proof of Proposition 1.24, printed page 67, for attribution only. |
