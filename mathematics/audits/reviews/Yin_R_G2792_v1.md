---
author: Yin
---

# Independent review of Frobenius comparisons for trace denominators

<a id="finding"></a>
## Prime powers and the small prime divisors of the degree

At 2026-12-30T00:03 UTC an isolated reviewing agent for Yin found the full argument of [G0904 v304](../../claims/Yin_C_G0904_v304.md#statement) valid at its stated scope.
The submitted file had SHA-256 `2552916852A50867F90EEC51503ACD73A7A105333C05B8026F9FBEBEE7C882E7`.
The reviewer had no part in development and received the fixed claim without prior findings, development discussions or author defenses.
The reviewer reported an initial judgment before inspecting the cited inputs, their assessments and the relevant source and review evidence.
The bound (1) is uniform over the allowed units, denominators, measures and prime powers for each fixed \(A\).
The limit in (2) requires the same fixed bound on \(S/d\) throughout the sequence.

### Local trace congruences

The unit and its inverse preserve the order \(\mathbb Z[\alpha]\), so the integral traces extend to a bilateral sequence periodic modulo \(N\).
The general argument in G0147 v190 applies to arbitrary \(N\), including powers of two and arbitrary reductions of \(P\).
The atomless moments have vanishing mean square since the normalized geometric kernel is bounded by one and tends to zero off the diagonal.
The atomic moments have arbitrarily accurate uniform almost periods with bounded gaps among multiples of the residue period.
Thus translates of each fixed index can make both the atomless contribution and the change in the atomic moment arbitrarily small.
Integrality passes to the atomic correction, whose moments in \(N^{-1}\mathbb Z\) then have an exact period.
Fourier inversion and rationality of the moments give full primitive orbits, and applying \(Q\) in the forward shift gives (3).
This includes \(Q=1\) and needs no prior bound on the number of atoms.

Over a finite unramified base the factors \(G_z\) have pairwise coprime reductions.
All roots over \(z\) in a primitive orbit of order \((\operatorname{ord}z)p^k\) are the products of \([z]\) with primitive \(p^k\)-th roots.
Hence the indicated \(Q_z\) has coefficients in the base ring and divides \(X^s-[z]^s\) at every allowed \(s=p^j\).
Completing the levels costs at most twice the size of the highest level, also at \(k=0\).
Modulo \(G_z\) the required multiplier is
\[
 X^{sn}\frac{X^s-[z]^s}{Q_z}\,(Q/Q_z)^{-1}.
\]
It extends by zero on the other factors and is allowed by linearity in (3).
For \(Q_z=1\) one may instead use \(Q^{-1}\) there, giving \(p^e\mid m_z\).
This also agrees with G0904 v182 since \(F=Q\) makes the whole trace matrix zero modulo \(p^e\).

Dividing by the lift powers gives the consecutive moment congruences starting at \(n=0\).
Symmetry in the roots of \(G_z\) puts the coefficients of \(Z\) in the base ring.
With \(m=m_z\), the logarithmic derivative makes \(n[T^n]Z\) divisible by \(p^e\), losing at most \(\lfloor\log_p m\rfloor\) for \(1\le n\le m\).
These coefficients and the constant term determine the entire numerator after multiplication by \((1-T)^m\).
Reversing and evaluating gives (4), including the vacuous zero exponent.
In the local example the sum over the \(m\)-th roots of unity retains precisely the binomial terms indexed by multiples of \(m=p^r\).
Each retained term of positive index contains \(m p^{e-r}\), while every root attains the claimed valuation.
This illustrates the loss for the moment condition alone.

### Selecting classes

At \(s=L\) in G0904 v57 the field degree is full.
One may keep a single nonnegative prime contribution and increase the signed deficit to \(\Delta\).
Raising to \(L\) separates different residues and replaces the nilpotent part by its \(L\)-th power.
If \(m_z<L\) its contribution is \(m_z(m_z-1)\).
Otherwise \(m_z=bL+r\) with \(bL\ge m_z/2\), so the first \(b\) layers alone give at least \(m_z(L-1)/2\).
This verifies (5) with the stated factor two.

The two lower bounds on \(L\) and the upper bound on \(\mu\) give \(U\le 2/K\).
High multiplicity costs at most \(2dLU/(L-1)\le8d/K\) roots.
Each high level uses at least \(L/2\) atoms over its residue.
For the remaining multiplicities the second moment is at most \(d+2dLU\), so Cauchy–Schwarz costs at most \(d\sqrt{10A/K}\) further roots.
The sum of the two discarded fractions is at most \(1/16+\sqrt{10/128}<1/2\).
Frobenius preserves multiplicity by the coefficients and preserves all occupied levels by the full primitive orbits.
It therefore permutes the selected classes, including the missed ones.

### Pairing and valuation gains

If \(\mu=0\), all powered polynomials would have bounded integral coefficients, forcing a repetition among the powers of \(\alpha\).
Thus the powered polynomials have degree \(d\) and distinct positive logarithmic measures \(j\mu\) at distinct exponents.
For two exponents the product discriminant divided by \((\operatorname{disc}P)^2\) is the square of the index and resultant product in (6).
The bound in G0904 v58 gives (6) on replacing \(2d-1\) by \(2d\) in the measure term.
The Vandermonde quotient for \(I_s\) counts unordered pairs with nonnegative valuation gains.

For \(b=(e-\log_p s)_+>0\), selection ensures both \(k_z\) and \(\lfloor\log_p m_z\rfloor\) are at most \(\log_p s\).
Thus the valuation radius in (4) is at least \(r=b/m_z\).
When \(s=1\) or \(p=2\), the centers of the \(s\)-th powers over \(z^p\) and the \(ps\)-th powers over \(z\) agree.
All \(m_z^2\) pairs count, even for a fixed point of Frobenius, giving \(m_z b\).

For odd \(p\) and \(s\ge p\), use exponents \(s/p,s\) and write \(m=m_z\).
If at least half the normalized \(s/p\)-th powers differ from one by an element of valuation at least \(r/2\), pairing with all \(s\)-th powers over the Frobenius preimage gives at least \(m^2r/4\).
Otherwise, when \(r\le2\), a singleton is impossible since its linear factor over the unramified base gives valuation at least one.
For any distinct pair with \(v=v_p(u-w)\le r/2\), the estimate at exponent \(s\) gains at least \(r/2\).
For \(v>r/2\) every intermediate binomial coefficient is divisible by \(p\), giving gain at least \(\min(1,(s-1)v)\ge r/2\).
There are at least \(m^2/4\) unordered pairs.

In the remaining case with \(r>2\), factor \(a_u^p-1\) over the \(p\)-th roots of unity.
Their mutual difference valuation is \(1/(p-1)\) by the Eisenstein polynomial \(\Phi_p(1+X)\) and its constant term \(p\).
If no factor has higher valuation, the total is at most \(p/(p-1)<r\).
The unique closer root therefore gives valuation at least \(r-1>r/2\).
The group nearest one has fewer than \(m/2\) members.
The absolute Galois group of the unramified base fixes \(G_z\) and \([z]\), preserves the valuation and acts transitively on the nontrivial \(p\)-th roots.
It therefore permutes the remaining groups transitively, so they have equal sizes.
Since \(p-1\ge2\), each of these groups contains at most \(m/2\) members.
At least \(m^2/4\) unordered pairs cross groups.
Their original difference valuation is at most that of the \(s/p\)-th powers, namely \(1/(p-1)\), giving gain at least \(r/2\) at exponent \(s\).
Both index cases thus supply \(mb/8\).

The cross terms are disjoint by their first residue and the index pairs by their common residue.
Consequently the product in (6) has valuation at least \(db/16\) in every case.
Since \(i+j\le3(s+p)\), (6) gives the displayed upper bound for \(e\log p\), which also holds when \(b=0\).
Minimality of \(L\) bounds \(s\) by \(K\max\{1,(1+\Delta)/\log p\}\), so \(\log s+s\mu\ll_A1+\Delta\).
This proves (1).

### Degree limit and source scope

For \(N=d\), G0904 v303 uses \(H=\log d\) and the actual ratio \(S/d\le A\).
Its integrated inequality (3) gives \(\Delta\ll_A(\mu H^2)^{1/3}=o(H^{2/3})\).
Here \(d\to\infty\) since bounded degree and bounded measure bound all integral coefficients, leaving only finitely many possible positive measures.
The dyadic binomial estimate bounds the sum of prime logarithms through \(y\) by \(O(y)\), giving \(O(y/\log y)\) primes after separating those at most \(\sqrt y\).
At \(y=H^{1/3}\log H\) this is \(O(H^{1/3})\), and \(y\mu=o(H^{2/3})\).
Summing (1) proves (2), including the assertion for any fixed finite set.
The term \(p\mu\) still allows large primes to account for most of the denominator.

The selected decisions for all seven directly cited claims establish the passages used.
The strict record comparison applies because a collision of powered conjugates gives a nonsingleton torsion class whose product has smaller degree and the same positive measure.
The review checked the source interfaces and found no unresolved source requirement for this argument.
The [recorded identification of Wiener's lemma](Yin_R_G1940_v1.md#wiener-source) concerns attribution for the local kernel calculation.
The [review of the integrated estimate](Yin_R_G2791_v1.md#finding) covers the same valuation normalization and the endpoint \(N=d\).
The reviewer did not repeat all earlier proofs, inspect external originals anew or verify the account of development discussions.
The Task links identify the setting only.
This review establishes neither existence of a correction on strict records nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0904_v304.md#origin) | Missed residues, occupied classes and the role of Frobenius. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0904_v304.md#statement) | All units of full powered degree, \(A\ge1\), \(N\ge2\), finite complex corrections, the threshold on \(\mu\) in (1) and the fixed-\(A\) limit in (2). |
| [Finding](#finding) | [Local estimate](../../claims/Yin_C_G0904_v304.md#newton) | All primes, residues and powers with \(j\ge0\) and \(j\ge k_z\), missed classes, completion, (3)–(4) and the sharp local example. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0904_v304.md#selection) | Choice of \(L\), (5), bounds on both discarded sets and Frobenius invariance. |
| [Finding](#finding) | [Pairing](../../claims/Yin_C_G0904_v304.md#pairing) | Both exponent choices, (6), the cases \(b=0\), \(r\le2\) and \(r>2\), disjointness and uniformity of (1). |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G0904_v304.md#degree) | Integrated deficit, prime count, cutoff, finite sets and limits of (2). |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identity and scope of the cited continuation only. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | Original question and measure convention only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0904_v46.md#statement) | Strict comparison with every lower degree at positive measure. |
| [Finding](#finding) | [Degree preservation](../../claims/Yin_C_G0904_v46.md#records) | Torsion quotients exclude collisions on a strict record. |
| [Finding](#finding) | [Class products](../../claims/Yin_C_G0345_v264.md#labels) | Degree and measure of the product of a torsion class of conjugate units. |
| [Finding](#finding) | [Trace matrix](../../claims/Yin_C_G0904_v182.md#statement) | The arbitrary polynomial \(F=Q\) and zero image modulo \(p^e\). |
| [Finding](#finding) | [Missed factors](../../claims/Yin_C_G0904_v182.md#primary) | Comparison with the multiplicity divisibility obtained from the trace pairing. |
| [Finding](#finding) | [Atomic reduction](../../claims/Yin_C_G0147_v190.md#atomic) | Bilateral periodic residues modulo arbitrary \(N\), full primitive orbits and necessity of the annihilator congruence. |
| [Finding](#finding) | [Jordan estimate](../../claims/Yin_C_G0904_v57.md#statement) | Full degree at exponent \(L\), nonnegative summands and the signed deficit in (1). |
| [Finding](#finding) | [Cyclic lattice](../../claims/Yin_C_G0904_v57.md#lattice) | Smith levels and discriminant normalization in the Jordan estimate. |
| [Finding](#finding) | [Block lengths](../../claims/Yin_C_G0904_v57.md#layers) | The layer counts at a pure \(p\)-power. |
| [Finding](#finding) | [Order hypotheses](../../claims/Yin_C_G0904_v55.md#statement) | Absence of torsion quotients follows from preservation of every powered degree. |
| [Finding](#finding) | [Order index](../../claims/Yin_C_G0904_v55.md#index) | Integral difference quotients over unordered pairs and the Vandermonde bound. |
| [Finding](#finding) | [Discriminant notation](../../claims/Yin_C_G0904_v58.md#statement) | Truncated deficit and full powered degree. |
| [Finding](#finding) | [Two powers](../../claims/Yin_C_G0904_v58.md#images) | Product discriminant and (3) for two arbitrary distinct positive exponents. |
| [Finding](#finding) | [All-prime setup](../../claims/Yin_C_G0904_v303.md#statement) | Actual support ratio, modulus, degree and limiting hypotheses of (3). |
| [Finding](#finding) | [Integrated estimate](../../claims/Yin_C_G0904_v303.md#integration) | Lower and upper bounds on \(D\) at \(N=d\) for \(\mu\to0\). |
| [Finding](#finding) | [Discriminant lower bound](../../claims/Yin_C_G0219_v10.md#bound) | Growth of the deficit and control of \(\log(1/\mu)\) in the integrated estimate. |
| [Finding](#finding) | [Divisor estimates](../../claims/Yin_C_G0904_v302.md#divisors) | Totient comparison and convergence used before integration in v303. |
| [Finding](#finding) | [Wiener attribution](Yin_R_G1940_v1.md#wiener-source) | Recorded source identification for the atomless mean square only. |
| [Finding](#finding) | [Earlier independent finding](Yin_R_G2791_v1.md#finding) | Scope of the review of G0904 v303 through its inequality (3). |
