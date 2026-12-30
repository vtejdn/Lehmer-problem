---
author: Yin
---

# Independent review of the weight of small primes in the degree

<a id="finding"></a>
## Corrections to the mean trace and the two neighboring powers

At 2026-12-30T00:08 UTC an isolated reviewing agent for Yin found the complete argument of [G0904 v307](../../claims/Yin_C_G0904_v307.md#statement) valid at its stated scope.
The submitted file had SHA-256 `713E5F62B45F2AEBAF9ABC2123F66763C58FA027E6690BF88457D7F9F4EAF015`.
The reviewer had no part in development and received the fixed claim without previous findings, development discussions or author defenses.
The reviewer reported an initial judgment before inspecting the cited inputs, their assessments and earlier reviews.
The bound (1) holds along the stipulated sequences with a fixed atom bound \(Ad\), uniformly in real \(X\ge2\), including choices depending on the polynomial.
The lower bound (2) requires the additional condition \(\Theta(X)\ge cH\) for a fixed \(c>0\).

### Recovering the original displacements

Multiplication by \(\alpha\) on \(\mathbb Z[\alpha]\) is invertible modulo \(d\), so its integral power traces extend to a bilateral sequence periodic modulo \(d\).
The general reduction in G0147 v190 applies to the nonnegative moment condition on an arbitrary finite complex measure.
The vanishing mean square of the atomless moments and the bounded gaps between almost periods of the atomic moments along multiples of the residue period allow the atomic part alone to correct every index.
Its moments lie in \(d^{-1}\mathbb Z\), so a sufficiently accurate uniform almost period is exact.
Finite Fourier inversion then gives full primitive orbits, with no equality of weights required.

Let \(Q\) be the polynomial of the atoms and \(Q_z\) its factor above \(z\).
The annihilator congruence in v304 permits any integral polynomial multiplier over the unramified base containing the residue lifts.
On the factor \(G_z\) one may take
\[
  (X/[z]-1)^r [z]^{-q}\frac{X^q-[z]^q}{Q_z}(Q/Q_z)^{-1}
\]
and extend by zero on the other factors.
Indeed the level condition gives the polynomial quotient, and every root of \(Q/Q_z\) has residue different from \(z\).
This includes the missed class \(Q_z=1\).
In the resulting recurrence at \(n=r+q\), every intermediate moment has index at least \(n-q+1\), so the floor of that index divided by \(q\) is at least \(\lfloor n/q\rfloor-1\).
Its coefficient supplies the missing factor \(p\), proving (4) by induction from integrality for \(0\le n<q\), also for \(p=2\).

The minimum valuation is finite since no conjugate is a root of unity.
After scaling by \(\lambda\), the two factor products for units and nonunits are comaximal over the splitting field's integer ring because all differences across the groups are units.
The variable is invertible modulo the unit factor product, even when some unit roots agree on reduction.
This gives the required integral representative of degree below \(m\), including when all scaled roots are units.
Every summand in the expression for \(b\) has valuation at least \(\min(e,\lfloor m/q\rfloor)-(2m-1)v_p(\lambda)\).
Since \(1\le b\le m\), the loss is at most \(\lfloor\log_p m\rfloor\), proving (3) even for a singleton or a nonpositive right side.
If \(0<v_p(t)<1/q\), the term \(t^q\) in \((1+t)^q-1\) alone has least valuation \(qv_p(t)\).
This verifies the possible factor \(q\) in the comparison with the estimate after powering.

### Selecting at \(pq\) and testing at \(q\)

The degree hypothesis excludes torsion quotients between distinct conjugates.
On a strict record, the product over a nonsingleton torsion class would have smaller degree and the same positive logarithmic measure.
At \(N=d\) the actual ratio \(S/d\) in v303 and v305 is at most the fixed \(A\).
In v303 the bound of G0219 v10 forces \(\Delta\to\infty\), hence \(H\to\infty\) since \(0\le\Delta\le H\).
The integrated estimate gives \(\Delta^3\ll_A\mu H^2\).
The determinant bound in G0147 v280 applies at the actual deficit, now positive and divergent, with all powers of degree \(d\).
The resulting degree bound in v303 gives \(\mu H\gg_A(\log H)^{3/2}\) independently of \(\Theta(X)\).

At exponent \(p\), a residue of multiplicity \(bp+r\), \(0\le r<p\), contributes \(bp(p-1)+r(r-1)\) to the Jordan sum.
Its cost per conjugate is at most \((p-1)\log p\), regardless of \(b\), explaining why this comparison can allow unbounded multiplicities.
At exponent \(R\) the selection in v304 applies eventually since \(\mu\le(\log2)/(2K)\).
Replacing the signed deficit by \(\Delta\) only enlarges the upper bound.
The discarded fractions together are at most \(8/K+\sqrt{10A/K}<1/2\).
Thus \(f_p(L)<1/4\) leaves at least \(d/4\) conjugates in selected classes of size \(m>L\).
If \(R=p\), these classes have \(m<p\) and (5) of v304 implies \((L-1)\log p/4\le2(\Delta+2p\mu)\).
The left side exceeds \(256K(1+\Delta+\mu X)\) by the choice of \(L\) and \(\log p>(\log H)/4\), contradicting \(p\le X\).

Otherwise \(q\ge p>K\) eventually, so minimality of \(R\) gives \(q\log p<K(1+\Delta)\).
Since \(\log p>(\log H)/4\), this proves (6) and gives \(pq\le q^2\le H^3\) for all sufficiently large \(H\), independently of \(X\).
The selected levels satisfy \(k_z\le\log_p q\), including \(k_z=-1\).
For \(e\ge32\), the two losses in (3) together cost at most \(1+12\), less than half of \(\min(e,m/q)\) since \(m/q>1024\).
The ultrametric inequality transfers the resulting lower bound to \(v_p(u-w)\).
The binomial expansion and \(q-1\ge q/2\) now give the stated gain of at least \(\min(1,qe/m)/8\).

Each such class contributes at least \(m\min(m,qe)/32\) to \(v_p(I_q)\) from unordered pairs.
The Vandermonde quotients for all other pairs are integral, so doubling and summing gives \(2\log I_q\ge(d/64)\min(L,qe)\log p\).
The full degree of \(\alpha^q\) allows the upper bound \(2\log I_q\le d\Delta+2q(d-1)\mu\).
Since \(2q\mu\le1+\Delta\), we have \(\min(L,qe)\le128(1+\Delta)/\log p<L\), forcing (7).
For \(e<32\), (6) suffices directly.

### Uniform summation and the lower bound

For \(p\le H^{1/4}\) the single prime power bound in v304 costs \(O_A(H^{1/4+2/3})\) in total.
For the larger primes with \(f_p(L)<1/4\), (6) and (7) reduce the sum to a harmonic sum through \(K(1+H)\) multiplied by \(O_A(1+\Delta)\).
This is \(O_A(H^{11/12})\) as well.
At the other primes the exceptional range includes equality \(p^{\lceil e/2\rceil}=L\) and costs \(O(L)\).
On the complementary subset v305 permits the same real threshold \(L\) at every prime.
There \(f_p(L)^2\ge1/16\) and \(H+\log d=2H\), giving \(O_A(L\sqrt{\mu H})\), which absorbs the exceptions.
Substitution of \(L\) proves (1), since \(\mu\le1\) eventually.

For fixed \(c>0\), \(H^{11/12}=o(cH)\).
After absorption and multiplication by \(\log H\), the two terms are bounded by constants times \(\mu^{5/6}H^{7/6}\) and \(\mu^{3/2}H^{1/2}X\).
At least one must supply the required order \(H\log H\), giving the minimum in (2).
The two bounds coincide at \(X=(H/\log H)^{4/5}\), and at \(X=H\) the second is smaller and equals \((\log H)^{2/3}/H^{1/3}\).
It can become weaker than the degree bound of v303 for very large \(X\).

### Source evidence and limits

The selected decisions for all six directly cited claims cover the passages used.
The independent findings on v303, v304 and v305 cover the same normalizations, limits and prime ranges.
The reviewer found no unresolved source requirement for this argument.
The recorded identification of Wiener's lemma applies to the atomless mean square with positive moment exponents and serves as attribution for the local kernel calculation.
The review checked the applicable arguments and evidence without repeating every upstream proof or inspecting external originals anew.
The Task and strategy references identify the setting only, and the account of the development discussion was outside the review.
The argument leaves open the existence of the assumed corrections on shrinking records and does not resolve Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0904_v307.md#origin) | Comparison at exponent \(p\), multiplicity costs and the possible loss after powering. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0904_v307.md#statement) | Units with full powered degree, general complex corrections, fixed \(A\), shrinking measure, all real \(X\ge2\) and the extra condition for (2). |
| [Finding](#finding) | [Displacements](../../claims/Yin_C_G0904_v307.md#local) | Every \(p^e\parallel d\), residue and \(j\ge1\) with \(j\ge k_z\), projected congruence, induction, integral interpolation and (3)–(4). |
| [Finding](#finding) | [Order index](../../claims/Yin_C_G0904_v307.md#index) | Limit (5), selection, exclusion of \(q=1\), (6), both ranges of \(e\), pair gains and (7). |
| [Finding](#finding) | [Prime sums](../../claims/Yin_C_G0904_v307.md#sum) | Uniform partition, exceptional prime powers, absorption, (1)–(2), crossover, example and limits. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identity and scope of the cited continuation only. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | Original question and total logarithmic measure convention only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0904_v46.md#statement) | Strict comparison with all lower degrees at positive logarithmic measure. |
| [Finding](#finding) | [Degree preservation](../../claims/Yin_C_G0904_v46.md#records) | Collision of powered conjugates and the smaller degree competitor. |
| [Finding](#finding) | [Class products](../../claims/Yin_C_G0345_v264.md#labels) | Degree and measure of the product of a torsion class for units. |
| [Finding](#finding) | [Power hypotheses](../../claims/Yin_C_G0904_v55.md#statement) | Absence of torsion quotients and the nonnegative discriminant deficit. |
| [Finding](#finding) | [Vandermonde formula](../../claims/Yin_C_G0904_v55.md#index) | Index over unordered pairs, integrality, discriminant identity and row norm estimate. |
| [Finding](#finding) | [Jordan estimate](../../claims/Yin_C_G0904_v57.md#statement) | Full degree at a prime power, signed deficit and nonnegative local summands. |
| [Finding](#finding) | [Block lengths](../../claims/Yin_C_G0904_v57.md#layers) | Jordan costs of a repeated residue at exponents \(p\) and \(R\). |
| [Finding](#finding) | [Derivative deficit](../../claims/Yin_C_G0904_v303.md#statement) | Normalization of \(S/d,H,\Delta\), general complex correction and hypotheses at \(N=d\). |
| [Finding](#finding) | [Integrated estimate](../../claims/Yin_C_G0904_v303.md#integration) | Growth of the deficit and the two bounds on \(D\) in (3). |
| [Finding](#finding) | [Degree denominator](../../claims/Yin_C_G0904_v303.md#boundary) | Bound (4) and growth of \(\mu H\) without any condition on \(\Theta(X)\). |
| [Finding](#finding) | [Single prime power](../../claims/Yin_C_G0904_v304.md#statement) | All primes with \(N=d\), the fixed bound on the number of atoms and the threshold on \(\mu\). |
| [Finding](#finding) | [Local projection](../../claims/Yin_C_G0904_v304.md#newton) | Full orbits, residue factors, polynomial multipliers and the estimate after taking powers. |
| [Finding](#finding) | [Selected classes](../../claims/Yin_C_G0904_v304.md#selection) | Inequality (5), least allowed power and bounds on the two discarded fractions. |
| [Finding](#finding) | [Single prime proof](../../claims/Yin_C_G0904_v304.md#pairing) | Uniform cost in (1), including ramified reductions. |
| [Finding](#finding) | [Prime count](../../claims/Yin_C_G0904_v304.md#degree) | Elementary upper bound for the number of primes through a real cutoff. |
| [Finding](#finding) | [Multiplicity count](../../claims/Yin_C_G0904_v305.md#statement) | Arbitrary prime subset, real thresholds, weights by conjugate and separate squares at each prime. |
| [Finding](#finding) | [Contact depth](../../claims/Yin_C_G0904_v305.md#contacts) | Admissible thresholds and the count for classes of small multiplicity. |
| [Finding](#finding) | [Discriminant sum](../../claims/Yin_C_G0904_v305.md#index) | Normalization of the bound with divisor weights and separate squares. |
| [Finding](#finding) | [Prime power exceptions](../../claims/Yin_C_G0904_v305.md#exception) | Total weight including equality at the threshold. |
| [Finding](#finding) | [Periodic reduction](../../claims/Yin_C_G0147_v190.md#atomic) | General bilateral periodic residues, one-sided correction, full primitive orbits and the annihilator congruence. |
| [Finding](#finding) | [Discriminant lower bound](../../claims/Yin_C_G0219_v10.md#bound) | Divergence of the deficit for nontorsion units with shrinking measure. |
| [Finding](#finding) | [Determinant comparison](../../claims/Yin_C_G0147_v280.md#statement) | Lower half of Theorem 1 and Theorem 2 at the actual deficit. |
| [Finding](#finding) | [Determinant limit](../../claims/Yin_C_G0147_v280.md#limit) | Positive constant for a fixed cap as degree and deficit diverge. |
| [Finding](#finding) | [Wiener attribution](Yin_R_G1940_v1.md#wiener-source) | Recorded source check for finite complex circle measures and one-sided moments. |
| [Finding](#finding) | [Review of v303](Yin_R_G2791_v1.md#finding) | Integrated estimate and the degree endpoint. |
| [Finding](#finding) | [Review of v304](Yin_R_G2792_v1.md#finding) | Local projection, selection and single prime power bound. |
| [Finding](#finding) | [Review of v305](Yin_R_G2793_v1.md#finding) | Uniformity over prime subsets and real thresholds and inclusion of the exceptional endpoint. |
