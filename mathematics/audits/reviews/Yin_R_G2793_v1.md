---
author: Yin
---

# Independent review of small residue classes at primes of a trace denominator

<a id="finding"></a>
## The weighted bounds and the limiting probability

At 2026-12-30T00:04 UTC an isolated reviewing agent for Yin found the full argument of [G0904 v305](../../claims/Yin_C_G0904_v305.md#statement) valid at its stated scope.
The submitted file had SHA-256 `0B9C3C99061E1F41F5AF034CD57C66AD61AB88A5EF251EC97B2D4D455EEDEE58`.
The reviewer took no part in development and received the fixed claim without prior findings, development discussions or author defenses.
The reviewer examined the proof and the relevant mathematical passages of the cited inputs and reported an initial judgment before consulting assessments and earlier reviews.
The constants in (1) and (2) are absolute, with (1) valid for every subset of the prime divisors and every simultaneous choice of the permitted real thresholds.
The limit assumes \(N=d\), \(\mu\to0\) and a uniform upper bound on the actual ratio \(S/d\).

### From the correction to local multiplicities

Multiplication by the unit is invertible on \(\mathbb Z[\alpha]\) and has finite order modulo \(N\).
Its power traces extend to a bilateral sequence of integers periodic modulo \(N\).
The general atomic reduction in G0147 v190 applies to this sequence even though the correction is assumed only at nonnegative indices.
The normalized geometric kernel is bounded by one and tends to zero off the diagonal, which has zero mass for the product of the atomless variation measures.
Thus the atomless moments have vanishing mean square, while uniform almost periods of the atomic moments have bounded gaps among multiples of the residue period.
Thus each fixed index admits nonnegative translates preserving the residue with arbitrarily small atomless moment and arbitrarily small change in the atomic moment.
Integrality passes to the atomic correction, whose moments in \(N^{-1}\mathbb Z\) then have an exact period.
Fourier inversion on that period and Galois conjugacy give a finite union of full primitive orbits, with no equality of weights required.
Applying the integral polynomial \(Q\) of those atoms in the shift gives the trace congruence of G0904 v304.

The local estimate there requires neither small \(\mu\) nor a prescribed bound on the number of atoms.
Over the unramified base the factors above distinct residues are coprime, so polynomial multipliers isolate each class in the congruence.
For a missed class \(Q\) is invertible on that factor and the isolated sum of ones gives \(p^e\mid m_z\).
For an occupied class the local factor of \(Q\) divides \(X^s-[z]^s\) at the highest level \(s=p^{k_z}\).
The resulting normalized powers have all power sums congruent to \(m_z\) modulo \(p^e\).
The logarithmic derivative in v304 therefore loses at most \(\lfloor\log_p m_z\rfloor\) in the first \(m_z\) coefficients, yielding the lower bound for the valuation of the product over the completed class.
For \(m_z\le L_p<p^{\lceil e/2\rceil}\) a missed class is impossible and the remaining precision is at least \(e/2\).
Dividing by \(m_z\) gives (3), including \(e=1\) and \(p=2\).
If \(S=0\) every selected count vanishes.

### Powers and the full discriminant

At each occupied order \(a\), the highest level \(k\) occurs over every residue of order \(a\) because its entire primitive orbit occurs.
The original cost is at least \(\varphi(a)\varphi(p^k)\), and completion costs \(\varphi(a)p^k\le2S_{p,a}\), including \(k=0\).
For \(q\mid a\) and \(j=q\ell\) the resulting prime-to-\(p\) order is \((a/q)/\gcd(a/q,\ell)\).
Supermultiplicativity of the totient bounds the sum of the possible totients by \(\varphi(a)D_t(a)/\varphi(q)\).
Multiplying by \(p^k\) gives the claimed bound for \(V\) with the factor two charged only once.
For each fixed \(j\), every member of \(Y_{p,a}\) is a root of a factor \(X^j-\eta\) in characteristic zero.
Coalescing images retain all these linear factors, and all other roots are units, so the contact sum at \(u^j\) is at least \(R_p\) even if \(p\mid j\).

Full powered degree gives injectivity within each exponent.
The distinct positive logarithmic measures \(j\mu\) separate the irreducible polynomials across exponents.
Hence the powered sets for different \(a\) at a fixed prime are disjoint, and the product defining \(D_J\) is monic, integral and separable.
In the valuation balls of v303 the cumulative target count integrated along every path reaches \(R_p\) by depth \(R_p\), using the diagonal on target paths.
Stopping at that value gives squared norm \(R_p|V|\) and pairing \(R_p|U|\) with the counts from \(U\).
Cauchy–Schwarz gives the truncated ordered pair bound, and removing exactly \(R_p|U|\) leaves the off-diagonal contribution.
The full discriminant contains both orientations of each distinct pair, also within one exponent, and all omitted valuations are nonnegative.
This proves (4) without any derivative restriction.

The Vandermonde row bound at degree \(md\) uses total logarithmic measure \(\mu\sum_{j\in J}j\), where \(qm(m+1)/2\le t^2\).
For fixed \(q,t\) the same integer \(D_J\) works at every chosen prime.
Dividing by \(md\) leaves diagonal cost at most \(H\) and the quadratic coefficient \(m\varphi(q)/(4d)\) in the displayed weighted sum.
The multiplier reduces the divisor weight to \(1/\varphi(q)\), so the sum over \(q\mid a,\ q\le t\) cancels \(D_t(a)\) exactly.
The floor gives \(m\ge t/(2\sqrt q)\), and \(\varphi(q)\gg q^{7/8}\) makes the multiplier sum \(O(1/t)\), also for \(t=1\).
At each prime Cauchy–Schwarz uses the original total \(S\) and the root count \(d f_p(L_p)\), leaving the square at that prime.
Writing \(B=H+\log d>1\), the chosen ceiling gives \(t^2\mu\le4B\).
The parameter in G0219 v10 is at most \(\max(2,\log d)\) since the discriminant is a nonzero integer.
Its bound gives \(\log(1/\mu)=O(1+\sqrt{\log d})\), hence \(\log t=O(B)\), proving (1).

### Exceptional primes and the limit

If \(L\ge p^{\lceil e/2\rceil}\), then \(p\le L\) and \(e\log p\le2\log L\).
There are no such primes for \(1\le L<2\), and the dyadic binomial estimate in v304 bounds their total weight by \(O(L)\) for \(L\ge2\).
For the other primes weighted Cauchy–Schwarz and (1) bound the square of their contribution after division by \(H\) by \(O(A L\sqrt{\mu B}/H)\).
This proves (2) with the stated endpoint convention.

As \(\mu\to0\), G0219 v10 forces \(d\to\infty\).
At \(N=d\) the bound (4) of G0904 v303 gives \(\mu H\gg(\log H)^{3/2}\) for bounded \(A\).
Thus \(L=o(\sqrt{H/\mu})\) implies both \(L/H=o(1)\) and \(AL\sqrt{\mu B}/H=o(1)\) since \(B=2H\).
The weights \(e\log p/H\) sum to one and each residue of multiplicity \(m_z\) has conditional probability \(m_z/d\).
This identifies the left side of (2) with the claimed probability.

### Inputs and limits of the finding

The selected decisions for the cited claims cover the passages used, including the local lemma in v304.
The [review of v304](Yin_R_G2792_v1.md#finding) covers that lemma and the elementary prime count.
The [review of v303](Yin_R_G2791_v1.md#finding) covers the integrated derivative deficit and the degree endpoint, including the use of the determinant bound at the actual deficit.
The strict record comparison holds because a collision of powered conjugates yields a nonsingleton torsion class whose product has smaller degree and the same positive logarithmic measure.
The comparison in the origin is accurate since v303 weights a root by its remaining derivative deficit whereas v305 counts each selected root fully.

The reviewer found no unresolved source requirement for this argument.
The [recorded identification of Wiener's lemma](Yin_R_G1940_v1.md#wiener-source) matches the complex measure and moment convention and serves as attribution for the local kernel calculation.
The review checked the applicable input arguments and prior evidence without repeating all earlier proofs or inspecting external originals anew.
The Task links establish the setting only.
This finding excludes the history of the strategy discussions and establishes neither the existence of corrections on shrinking records nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0904_v305.md#origin) | Comparison with the derivative deficit and the local estimate, and the role of the original discriminant. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0904_v305.md#statement) | Units of full powered degree, arbitrary finite complex corrections, all admissible prime subsets and real thresholds, (1)–(2) and the degree limit. |
| [Finding](#finding) | [Contacts](../../claims/Yin_C_G0904_v305.md#contacts) | Periodicity, occupied orders, completion, missed residues, (3) and empty support. |
| [Finding](#finding) | [Discriminant](../../claims/Yin_C_G0904_v305.md#index) | All \(t,q\), powered images, contact sums, truncated pairs, (4), normalization, divisor weights, separate squares and optimization. |
| [Finding](#finding) | [Exceptional primes](../../claims/Yin_C_G0904_v305.md#exception) | Equality at the cutoff, total exceptional weight, (2), limiting hypotheses and sampling by conjugate. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identity and scope of the cited continuation only. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | Original question and total measure convention only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0904_v46.md#statement) | Strict comparison with every lower degree at positive measure. |
| [Finding](#finding) | [Degree preservation](../../claims/Yin_C_G0904_v46.md#records) | Torsion quotients exclude collisions on a strict record. |
| [Finding](#finding) | [Class products](../../claims/Yin_C_G0345_v264.md#labels) | Degree and measure of the product of a torsion class of conjugate units. |
| [Finding](#finding) | [Periodic reduction](../../claims/Yin_C_G0147_v190.md#atomic) | General bilateral periodic residues, arbitrary modulus, full primitive orbits and the annihilator congruence. |
| [Finding](#finding) | [Local hypotheses](../../claims/Yin_C_G0904_v304.md#statement) | Scope of the local estimate without a prescribed atom bound or a restriction on the measure. |
| [Finding](#finding) | [Local estimate](../../claims/Yin_C_G0904_v304.md#newton) | Isolated power sums, valuation at the highest level, missed residues and completion at every prime. |
| [Finding](#finding) | [Prime count](../../claims/Yin_C_G0904_v304.md#degree) | Elementary estimate for the number of primes through a real cutoff. |
| [Finding](#finding) | [Divisor notation](../../claims/Yin_C_G0904_v302.md#statement) | Positive integer parameter and the absolute series bounding the multiplier sum. |
| [Finding](#finding) | [Divisor average](../../claims/Yin_C_G0904_v302.md#divisors) | Totient comparison, truncated divisors, floor bound and absolute convergence. |
| [Finding](#finding) | [Derivative hypotheses](../../claims/Yin_C_G0904_v303.md#statement) | Normalizations of \(A,H,D\) and the degree endpoint of (4). |
| [Finding](#finding) | [Valuation balls](../../claims/Yin_C_G0904_v303.md#balls) | Two nonempty finite unit sets and arbitrary positive real radius with ordered pairs and diagonals. |
| [Finding](#finding) | [Powered contact](../../claims/Yin_C_G0904_v303.md#powers) | Factor inclusion under arbitrary positive exponents and the cost of the powered targets. |
| [Finding](#finding) | [Integration](../../claims/Yin_C_G0904_v303.md#integration) | Comparison with the derivative deficit and its integrated bound at \(N=d\). |
| [Finding](#finding) | [Degree endpoint](../../claims/Yin_C_G0904_v303.md#boundary) | Growth of \(\mu H\) for \(N=d\), bounded \(A\) and \(\mu\to0\). |
| [Finding](#finding) | [Power hypotheses](../../claims/Yin_C_G0904_v55.md#statement) | Full powered degree excludes torsion quotients. |
| [Finding](#finding) | [Vandermonde estimate](../../claims/Yin_C_G0904_v55.md#index) | Row norm bound (4) for a monic separable product of degree \(md\). |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G0219_v10.md#bound) | Absolute lower bound on total logarithmic measure and its dependence on the discriminant. |
| [Finding](#finding) | [Determinant statements](../../claims/Yin_C_G0147_v280.md#statement) | Lower half of Theorem 1 and Theorem 2 at the actual deficit in the degree endpoint of v303. |
| [Finding](#finding) | [Determinant limit](../../claims/Yin_C_G0147_v280.md#limit) | Positive lower constant at a fixed cap as degree and deficit diverge. |
| [Finding](#finding) | [Wiener attribution](Yin_R_G1940_v1.md#wiener-source) | Recorded source identification for the atomless mean square. |
| [Finding](#finding) | [Review of v303](Yin_R_G2791_v1.md#finding) | Truncated count, powered contact, integrated deficit and limiting estimate at the degree denominator. |
| [Finding](#finding) | [Review of v304](Yin_R_G2792_v1.md#finding) | Local congruences and completion without global size restrictions, and elementary prime counting. |
