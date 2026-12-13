---
author: Yin
---

# Independent review of short presentations at bounded pair height

<a id="finding"></a>
## Uniform length and the scope of the return estimates

At 2026-12-12T12:58 UTC I found the full argument of [G0147 v199](../../claims/Yin_C_G0147_v199.md#height) valid, including the irreducible criterion and the applications to both signs of the returns.
I checked the undecided working file with SHA256 `6167A2777FE2D512041EE5EF176DD9DF9E3FF400A01DCFB5CFA72A7E2F564C0E`.
I was the separate reviewing agent for Yin and took no part in developing the proof.
I received the fixed candidate, review instructions and the question about the Pisot application without development discussion, author defenses or prior findings on this candidate.
I checked the argument and its necessary mathematical inputs directly, then consulted the earlier reviews of those inputs at the scopes indicated below.

### Analytic normalization and exact separation

For each polynomial the boundary logarithm belongs to \(L^2\), since even a multiple circle zero gives only a logarithmic singularity.
Taking the maximum of the two logarithms gives (1) almost everywhere, including when there are common zeros.
The means are the total logarithmic measures with the leading coefficients included.
For coprime primitive \(P,Q\), cross multiplication gives \(U=DP,\ V=DQ\) over the rationals.
Clearing a least denominator of \(D\) and reducing modulo any prime dividing it would give a product of two nonzero polynomials equal to zero modulo that prime.
Thus \(D\) is integral and \(h(U,V)=h(P,Q)+m(D)\ge h(P,Q)\), giving the converse by the circle supremum bound.
The restriction matters, since \(P=Q=2^k\) has quotient one and height \(k\log 2\).

For the even real boundary maximum \(f\) of the logarithms the analytic extension used in the exponential is
\(\widehat f(0)+2\sum_{n\ge1}\widehat f(n)z^n\).
Its real part is the Poisson extension and its coefficients are real.
For an interior root \(\alpha\), the reflected factor \(1-\bar\alpha z\) has the same boundary modulus as \(z-\alpha\) and majorizes its modulus inside, since the difference of squared moduli is \((1-|\alpha|^2)(1-|z|^2)\).
This includes \(\alpha=0\).
An exterior factor has harmonic logarithm in a neighborhood of the closed disk.
For a circle root the radial logarithm series converges in \(L^2\) by square summability of \(1/n\), with the required pointwise limit away from that root.
Positivity of the Poisson kernel therefore gives the two disk bounds with the same zero-free \(O\).
Orthogonality on circles of radius \(r<1\) bounds \(\sum_n(a_n^2+b_n^2)r^{2n}\) by two, and monotone convergence gives the claimed energy.
At the first surviving degree of \(PX+QY\), all lower terms vanish and the coefficient after division is a nonzero integer times \(e^{-h(P,Q)}\).
This gives (3) even for arbitrarily large common orders at zero.

### Entropy, shifts and quantifiers

For positive comparison masses \(p_j\) summing to one and actual masses \(r_j\), the expectation of \(p_J/r_J\) is at most one.
Concavity of the logarithm gives the claimed entropy comparison.
For weights \(u_i\), the fourth moment is bounded by
\(M^4(\sum_i u_i^4+6\sum_{i<k}u_i^2u_k^2)\le3M^4v^2\)
by independence and centering.
Rounding gives both \(J^2\le4Z^2/q^2\) and \(J^2\le16Z^4/q^4\), including ties.
The first choice of \(t\) thus permits \(C_q=8/q^2+\log(1+\sqrt\pi)\).
For \(v>0\) the second choice gives
\[
 \mathcal H(J)\le 48M^4q^{-4}v^2\log(1+1/v)+\log(1+2v)
 \le (48M^4q^{-4}+2)v .
\]
Zero variance gives the constant output zero.
In particular the small-coordinate cost is linear in the energy even with arbitrarily many such coordinates.
The difference \(2\log(2M+1)-\tfrac32(\log M+C_q)\) tends to infinity for fixed \(q\), so (5) permits choosing \(M\) first and then \(\epsilon\).

The product of the first \(k\) sumset growth ratios is at most \((k+1)^D\), including when \(\Lambda=\{0\}\).
Taking the sumset just before a ratio at most \(3/2\) gives (6) without any diameter constraint.
One can now fix the entire finite threshold sequence using (7) before seeing either polynomial.
The disjoint half-open bands have total energy at most two, and the added zero in \(\Lambda\) is covered by the extra one in \(D_j\).
All retained indices outside \(\Lambda\) belong to the selected low-energy band.
Positive cutoffs guarantee finite support even though its position is unrestricted.

At fixed \(n\), the indices \(n-s\) are distinct and the two digits at each shift are independent, giving \(v_n\le2\).
Outside \(S+\Lambda\), each shift contributes at most \(\epsilon\) to the sum of these energies.
The finite output list may have dependent coordinates, since the same digits recur.
Comparison with the product of its marginals bounds its entropy by their sum, strictly below the entropy of the uniform input by (5) and (6).
A collision therefore occurs, with absolute coefficient differences of the unrounded truncated outputs before scaling at most \(q\).
Each coefficient of the restored difference uses at most \(2|S|\) discarded entries, each multiplied by a digit difference of modulus at most \(2M\).
The full supremum is at most \(q+4M|S|t_{j+1}<3c/4\), forcing the exact relation by (3).
Neither difference can vanish alone in the polynomial domain.
The sign and order \(U=-Y',\ V=X'\) are correct, and \(2M\max_{j<J_0}N(D_j)\) bounds each length solely in terms of \(H\), also for \(H=0\).

### Reduction and the whole torsion divisor

Since \(P\) is monic irreducible with \(P(0)\ne0\), the exclusion \(P\nmid Q\) leaves precisely \(P\) as primitive monic numerator after reduction, even over the Laurent ring.
A short pair can still share nontorsion factors.
I checked the descent in v154 and its [independent review](Yin_R_G1408_v1.md#finding) for this point.
Bounded integer length gives finitely many initial coefficient patterns.
At each node the coprime residuals share no geometric hypersurface, since multiplying the distinct conjugates of a normalized common factor would contradict rational coprimality.
A common nontorsion root after specialization therefore gives a point on a component of codimension at least two.
The bounded character at that point gives \(b\cdot u=0\) by infinite order.
Passing both original forms through the quotient by the primitive relation preserves their specializations and lowers the rank with finite branching.
In rank one a Laurent Bézout identity survives substitution.
At termination the residual gcd away from zero consists only of cyclotomic factors with their common multiplicities.
After shifting and removing content the numerator residual is consequently \(\pm CP\).
Its length is bounded by the maximum over the finite list of integral residuals.
This verifies the uniform implication without estimating the cost of division by an arbitrary univariate gcd.

For \(CP\), the full torsion divisor is \(C\).
I checked v126 and its [multiplicity review](Yin_R_G1379_v1.md#finding).
The bordered determinants there are nonzero by their pivot coefficients.
The rational minimal-relation bound applies to each signed block even with repeated root parts, so only boundedly many ratio patterns occur for fixed support.
A consistent pattern forces at least one nonzero exponent difference, giving a translated root group.
Intersecting these sets for the Euler derivatives and summing the multiplicity layers through support size minus one accounts for every multiplicity by the Vandermonde bound.
Thus inclusion–exclusion gives a bounded signed binomial count.
The change from constant-one to monic normalization has modulus one.
Each binomial contributes at most \(\|\log|1-z|\|_1\) by rotation and power invariance, including with a negative sign.
The empty divisor causes no exception.
This proves the positive-logarithm bound, and \(Q=1\) recovers the first condition exactly.
Since \(P(0)\ne0\) and \(P\) has no torsion root, Kronecker's characterization gives \(m(P)>0\).
The integer polynomial \(CP\) has at most \(\ell(CP)\) terms and \(m(CP)=m(P)\), so the fixed-support gap applies.

### Nonreciprocal inputs, traces and returns

With reciprocity understood up to sign, an irreducible nonreciprocal \(P\) cannot divide \(P^*\).
The degrees agree and proportionality would force the scalar to square to one.
This also excludes the possible exception \(z-1\).
Thus reversal gives a valid comparison of height \(m(P)\).
For a Pisot seed this is \(\log\theta\le\log\Theta\).
For each sign and \(h\ge1\) the return \(R\) is monic of degree \(h+\deg P\) with constant term \(\pm1\).
The same \(C\) works at every delay because \(CP^*=\pm(CP)^*\).
Hence \(m(R)=m(CR)\) has a uniform gap when positive.
Writing \(CR=DS\) with \(D\) its full monic torsion divisor includes all overlaps between \(C\) and the torsion part of \(R\).
The preceding divisor estimate applies again to \(CR\), giving
\[
 \|\log|S|\|_1=2\int\log^+|S|\,d\nu-m(S)
 \le 2\big(\log\ell(CR)+\|\log|D|\|_1\big).
\]
This covers \(S=1\) and repeated factors.
Taking logarithms of moduli in the identity
\(\prod_{\xi^a=1}S(\xi z)=\pm S_{[a]}(z^a)\)
and using the triangle inequality gives the stated factor \(a\) with full multiplicities.

For a real monic polynomial \(F\) with sole simple exterior root \(\lambda>1\), the linear-factor expansion and conjugation symmetry give
\[
 -2j\,\widehat{\log|F|}(j)=T_j(F)-\lambda^j+\lambda^{-j}\qquad(j\ge1).
\]
The same circle-root limit as above justifies the formula for Salem minima.
Only this identity is needed from v149, independently of its sparse-return hypothesis.
For the seed, \(m(P)\ge0\) gives the same conversion from positive integral to absolute norm.
In particular \(|T_2(P)-T_1(P)|\le \Theta^2+\Theta+6\|\log|P|\|_1\) uniformly over the indicated seeds.
For a Salem minimum \(S\) the exterior root is bounded by \(e^{m(CR)}\le\ell(CR)\).
If two distinct conjugates had equal powers, a Galois automorphism sending one to the sole exterior root would send both outside the circle, a contradiction.
Thus \(F=S_{[a]}\) remains a reciprocal minimum of the same degree, and \(j=1,2\) give uniform bounds for each fixed \(a\).

For \(G=F_{[2]}\), the two reciprocal polynomials become real on removing the same phase.
Their root sets are disjoint by irreducibility and \(m(G)=2m(F)>m(F)\).
The integral from v58 is bounded on both sides by
\[
 0<\tfrac32 m(F)
 \le \frac12\int\log\frac{|F|^2+|G|^2}{2}\,d\nu
 \le \|\log|F|\|_1+\|\log|G|\|_1
 \le 3a\|\log|S|\|_1 .
\]
The lower estimate uses the arithmetic and geometric means almost everywhere.
On the [reviewed progressions](Yin_R_G1395_v1.md#finding) of v141 the entire remaining factor is the Salem minimum, so the bounds require no common starting delay across seeds.
They give no uniformity in a growing power, no estimate for a selected factor with uncontrolled noncyclotomic complement and no comparison for general reciprocal minima.
This review makes no Task completion judgment.

### Source coverage

I checked [Bombieri, Masser and Zannier, Theorem 4.1](../../literature/pdf/BMZ07.pdf#page=20), published pp. 20–21 with the field convention on p. 2, and [Dobrowolski and Smyth, Theorem 2](../../literature/pdf/DS17.pdf#page=2), arXiv:1606.04376v2, p. 2.
The first applies to each irreducible component of codimension at least two over the algebraic numbers in ambient rank at least two, with trivial torsion twists here and a bound depending only on that component.
The second isolates zero for total logarithmic measure at fixed support, covering both complete integer multiples \(CP\) and \(CR\).
I accept both at statement and applicability depth without re-auditing their proofs.
For the rational relation bound I checked the local prime-power and square-free grouping argument in G0262 v2, which requires no appeal to an original proof by Mann.
I used the earlier progression and doubling results only to identify the specified family, trace test and integral.
I found no missing substantive source input or unresolved applicability issue for this proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Pair estimate](../../claims/Yin_C_G0147_v199.md#height) | Identity (1), all quantifiers of (2) and the coprime primitive converse. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0147_v199.md#separation) | Real coefficients, disk bounds, energy and first surviving integer coefficient in (3). |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Both bounds in (4), rounding, moments, zero variance and the order of choices in (5). |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Degree-independent growth, threshold recursion (6)–(7), band endpoints and retained energy. |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0147_v199.md#collision) | Joint entropy, finite support, restoration in every coordinate, signs, nonvanishing and uniform length. |
| [Finding](#finding) | [Irreducible criterion](../../claims/Yin_C_G0147_v199.md#criterion) | All three implications and the positive measure gap. |
| [Finding](#finding) | [Returns](../../claims/Yin_C_G0147_v199.md#returns) | Reversal, Pisot estimate, both signs at all delays, entire noncyclotomic part, full powers, Salem traces and doubling integral. |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G0147_v154.md#descent) | Uniform bound for a cyclotomic multiple of the primitive monic reduced numerator. |
| [Finding](#finding) | [Bounded character](../../claims/Yin_C_G0345_v236.md#source) | Theorem 4.1 on a geometric component, with twists equal to one. |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_G0345_v236.md#descent) | Primitive lattice quotient, preserved specialization and finite branching as used for the pair. |
| [Finding](#finding) | [Torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Signed rotated binomials with full multiplicities for both short products. |
| [Finding](#finding) | [Rational blocks](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | Ratio orders for minimal signed blocks with repetitions. |
| [Finding](#finding) | [Fixed-support gap](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 for nonzero integer polynomials with bounded numbers of terms. |
| [Finding](#finding) | [Measure convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, multiplicativity and the zero-measure classification. |
| [Finding](#finding) | [Reciprocity](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Both signs in the reversal convention. |
| [Finding](#finding) | [Pisot trace formula](../../claims/Yin_C_G0147_v149.md#boundary) | Sole exterior root correction and factor \(2j\) only. |
| [Finding](#finding) | [Circle coefficients](../../claims/Yin_C_G0147_v145.md#regular-fourier) | Interior, exterior and circle factors on the probability circle. |
| [Finding](#finding) | [Salem progressions](../../claims/Yin_C_G0147_v141.md#progression) | Identification of the entire noncyclotomic part on the eventual progression for each seed. |
| [Finding](#finding) | [Initial trace test](../../claims/Yin_C_G0147_v141.md#traces) | Bounded-seed index-one test and the choice of a fixed power. |
| [Finding](#finding) | [Doubling integral](../../claims/Yin_C_G0147_v58.md#limit) | Equal reciprocal phases and the normalized integral for each fixed powered Salem minimum. |
