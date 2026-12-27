---
author: Yin
---

# Independent review of the periodic cyclotomic integer theorem

## Finding

I found no mathematical gap in either direction of the theorem in Yin_C_G0939_v1.
The number of terms is bounded in terms of \(M\) alone, including for conductors with arbitrarily many prime factors and arbitrary prime powers.
The conclusion allows the individual summands to have periods larger than \(m\).

I reviewed the entire working candidate for Sheng Yin at 2026-12-27T06:44 UTC in a fresh isolated agent context.
Its SHA-256 was `0341EA8AAC365A5B9B9B202A73D3C8917026A1826B7BF4782BCA629737285303`.
I had no role in developing the proof.
I formed my initial findings from the candidate and the mathematical passages of its cited inputs before checking the source inspection records and their limits.
I used no earlier project verdict, proposer discussion or defense.
The bounded-degree observation in C345 v79 explains the comparison in the introduction.
No result on torsion nodes or on the Mahler measure of a polynomial enters this proof.

### Embeddings, length and the converse

For the given field \(\mathbb Q(\zeta_q)\) and the presentation field \(\mathbb Q(\zeta_N)\), work in \(\mathbb Q(\zeta_{\operatorname{lcm}(q,N)})\).
Every unit exponent modulo either conductor lifts to a unit there by prescribing a nonzero residue at the missing primes.
Restriction to the other field then acts on the entire function at once.
Thus (1) controls every \(F_u\) used in the determinant and the recovery, even when the original field and the presentation field are incomparable.
Every conjugate of an individual value occurs by extension to the common field, so Fourier inversion bounds its house by \(M\).
For a fixed \(\lambda>\log 2\), Loxton's lower bound for the squared house grows without bound with the minimum length, since \(n^{1-\lambda/\log\log n}\to\infty\).
This gives a common initial \(k\) with \(\mathcal C=\{1\}\), including the empty presentation for zero.
The integral ring formula places any later fixed finite coefficient set in \(\mathbb Z[\zeta_{D_0}]\).

With normalized Fourier coefficients, a coset of index \(h\) has \(h\) coefficients of absolute value \(1/h\).
A character translates the spectrum and a surjective pullback preserves the norm because distinct characters remain distinct.
Applying an extended embedding to (2) preserves the root factors as roots of unity and fixes the indicators.
Taking a common multiple of \(m\), all the moduli and all the character orders proves the converse with \(\max(1,s)\).

### Rounding and detection

I checked the iteration in L464 v7 with bound \(B\).
After \(j\) subtractions the error is at most \(2^j\epsilon_B+(2^j-1)\eta\), hence at most \(\tau/4\) through \(n_0\) steps.
The integer residual remains the unique nearest integer function.
While it is nonzero, Lemma 10.2 applies with the original upper bound \(B\), with \(0<\eta\le1/4\), and gives a drop greater than \(1/2\).
Since \(n_0>2B\), the integer residual must vanish and the bounded integer coefficient masses give bounded signed length.

In (4) the norm after exclusion of repeated classes is at most \(2^{\binom{k}{2}}k!M^k\) by the algebra inequality and the subgroup indicators.
A common class gives identical first power vectors because \(D\mid a_i\), so fewer than \(k\) classes force rank below \(k\).
With \(k\) classes the determinant factors with coefficient \(\prod_h c_h\).
A pair in (5) with every ratio in \(\boldsymbol\mu_D\) exists precisely for an ordering of those classes.
Both permutations must be the same unique match.
Their signs multiply to one and the residual phase is constant since \(b_j\equiv1\bmod D\).

The uniform constrained law is a product over prime powers by the Chinese remainder theorem.
At \(p^e\Vert N\) with \(p\mid D\), the sum restrictions are automatic and a component of order greater than \(p^{v_p(D)}\) cancels on the free lifts of its own variable.
At \(p\nmid D\), a nontrivial component gives mean zero before conditioning by independence of the \(2k\) variables.
The probability \(q_p\) of an excluded sum is at most \(k^2/p\), so the conditional mean has modulus at most \(q_p/(1-q_p)\le 2k^2/P_0\).
One such factor suffices for each unmatched term since all other local means have modulus at most one.
This avoids any lower bound on the joint probability of the restrictions.

There are at most \((k!)^2\) terms and the nonzero main amplitudes range over a fixed finite set bounded away from zero.
Squaring the modulus therefore gives the stated uniform error.
For the fixed polynomial \(P(x)=\sum_\ell a_\ell x^\ell\) interpolating the indicator, \(\|P(|Z_0|^2)\|_A\le\sum_\ell |a_\ell|\|Z_0\|_A^{2\ell}\) by submultiplicativity and conjugation invariance.
Its rounding tolerance can be fixed before \(P_0\), hence before \(D\) and \(N\).
Uniqueness of rounding makes the indicator independent of the chosen presentations, which can be compared on a common multiple of their conductors.
Changing lifts within a class contributes only a constant phase to (4).
The indicator descends with the same norm, so Theorem 1.1 applies on \(G\times L^k\) and each fibre has size zero or \(k!\).

### Signed fibres and the larger period

Writing \(S=k!+\sum b_i\) over retained terms, each retention increases \(S\) by at most a factor \(1+2B_1\).
At a stop, the remaining signed sum on each fibre has support at most \(S\) by subtraction from the indicator and Fourier support at most \(B_1|V|/b_*\) by the annihilators of its constituent subgroups.
Their product is less than \(|V|/2\).
Cauchy–Schwarz bounds each squared Fourier coefficient by \(S\sum_x|f(x)|^2/|V|^2\), whereas Parseval sums them to \(\sum_x|f(x)|^2/|V|\).
This forces the remainder to vanish even with cancellations.
Summing the retained terms and dividing by \(k!\) bounds \(\|E\|_A\) on the original group.

Over \(c+h\mathbb Z\), translating a point by a direction above \(h\) lists the full fibre after multiplying by the vertical subgroup.
On \(G'\) the parameter \(j\) has period \(mN/h\), a multiple of \(N\).
For \(v_i\in\boldsymbol\mu_N\) choose \(w_i\in\boldsymbol\mu_{hN}\) with \(w_i^h=v_i\).
Then \(u_iw_i^{-c}w_i^t\) extends (6) because \(hN\mid mN\), also for \(h=m\) and for shared prime factors of \(m,N\).
On common domains the ratio of two tuple maps in \(V\) is a translate of a homomorphism, so equality cuts out a coset or the empty set.
There are boundedly many domains and comparisons.
Products of their indicators or complements bound the norms of the parts, and each equality class of active graphs has constant signed multiplicity on a part.
On a part above \(E=1\) one can thus choose a graph whose tuple has total multiplicity one throughout.

### Recovery and the power estimate

Each extended ratio power restricted by \(\mathbf1_H\) has norm one.
Write \(\nu\) for the uniform law on \(\Omega\) viewed in the additive group modulo \(N\), and \(U_s\) for the uniform law on the residues congruent to \(s\) modulo \(D\).
On the support of \(B\), \(r_{ij}^N=1\) and \(r_{ij}^D\ne1\), so the average with \(U_s\) vanishes.
Consequently \(B g_{ij}^s\) is the sum of \(B r_{ij}^a\) weighted by \((\nu^{*s}-U_s)(a)\), with any fixed representatives in the character extensions.
This identity uses only the progression \(H\), where reduction of exponents modulo \(N\) is valid.

At primes dividing \(D\) the two laws agree on all lifts of the prescribed residue.
At each other \(p^e\Vert N\) the lifts of the sum conditional on its residue modulo \(p\) are uniform, since already one independent uniform lift supplies that uniformity.
For \(\alpha=(-1/(p-1))^s\), inversion modulo \(p\) gives deviations \((p-1)\alpha/p\) at zero and \(-\alpha/p\) elsewhere.
The local sum of absolute deviations is exactly \(2(p-1)^{1-s}/p\), unchanged by lifting.
Telescoping the product laws and using the integral bound gives, for \(s\ge3\),
\[
 \|\nu^{*s}-U_s\|_1
 \le \sum_{j\ge P_0}j^{1-s}
 \le (P_0-1)^{2-s}/(s-2).
\]
Each \(B r_{ij}^a\) has norm at most \(\|B\|_A\), proving (7) uniformly even as the number of primes grows.

On the part the selected lifts differ from the presentation roots by elements of \(\boldsymbol\mu_D\).
Thus every \(d_j(t)\) is fixed by \(\Omega\), and multiplying each conjugated identity by \(\eta_i^{-a}\) gives diagonal one and the stated off-diagonal averages.
Zero extension yields \(b=(I_k+V_0)d\) globally with \(\|b_i\|_A\le M\|B\|_A\).
The calculation uses the Galois action on the lifts only on the selected part, where they take values in \(\boldsymbol\mu_N\).

For \(k=1\) the off-diagonal matrix vanishes.
For \(k\ge2\) each nonzero path product in a power of length \(s\ge3k^2\) contains one ordered pair at least \(s/k^2\) times.
The scalar factors commute and \(B^s=B\), so (7) applies with one factor of \(B\) and all remaining averages have norm at most one.
Summing at most \(k^s\) paths gives a geometric majorant with ratio \(k(P_0-1)^{-1/k^2}<1\).
The shorter powers are uniformly bounded by submultiplicativity.
The finite geometric identity and the vanishing remainder prove inversion in the matrix Fourier algebra, with uniform entry bounds independent of \(m,N\).

### Descent and scope of the inputs

Interpolation on \(\{0\}\cup\mathcal C\boldsymbol\mu_D\) now bounds each nonzero level indicator of each \(d_j\).
Theorem 1.1 applies to these integer indicators on \(G'\).
Multiplication by the extended character recovers the part since its level indicators vanish off the part.
Each scalar from the fixed set in \(\mathbb Z[\zeta_D]\) expands into boundedly many signed roots, and cyclic cosets give progressions on all integers.

The complementary function has the simultaneous bound \(M(1+\|E\|_A)\) because \(E\) is rational valued.
Use the uniform majorant for this bound from the retained sizes.
Its nonzero values have at most \(k-1\) classes and each grouped coefficient belongs to the fixed set of nonzero sums of at most \(k\) members of \(\mathcal C\boldsymbol\mu_D\).
Zero takes the empty presentation.
The induction thus decreases \(k\) to zero even if the coefficient sets and norm bounds increase.
Adding the resulting identities on the integers needs no compatibility between their individual periods.

I found the cited source evidence sufficient for the external statements used here.
I checked applicability from the local source units at the passages bound below, including the near-integer hypothesis of Sanders's Lemma 10.2.
I relied on their recorded inspections of the original editions and did not re-audit the source proofs.
This finding covers the intermediate theorem only.
An application to Lehmer's problem still needs the simultaneous bound and control of the passage to total logarithmic Mahler measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C939 v1, question](../../claims/Yin_C_G0939_v1.md#origin) | I distinguished the motivating comparison from the proof inputs. |
| [Finding](#finding) | [C939 v1, theorem](../../claims/Yin_C_G0939_v1.md#statement) | I checked all embeddings, the normalization, the uniform conclusion on the integers and the converse. |
| [Finding](#finding) | [C939 v1, rounding](../../claims/Yin_C_G0939_v1.md#rounding) | I checked the iteration, polynomial tolerance and exact level sets. |
| [Finding](#finding) | [C939 v1, induction](../../claims/Yin_C_G0939_v1.md#induction) | I checked the initial length, the finite coefficient sets and the order of the choices. |
| [Finding](#finding) | [C939 v1, detector](../../claims/Yin_C_G0939_v1.md#detector) | I checked the determinant, permutation phases, prime power conditioning, rounding and quotient. |
| [Finding](#finding) | [C939 v1, fibres](../../claims/Yin_C_G0939_v1.md#fibres) | I checked removal of the signed remainder, projection, graph lifts and the partition. |
| [Finding](#finding) | [C939 v1, averages](../../claims/Yin_C_G0939_v1.md#averages) | I checked the additive laws, the lift distributions and the Fourier norm estimate (7). |
| [Finding](#finding) | [C939 v1, coefficients](../../claims/Yin_C_G0939_v1.md#coefficients) | I checked the averaged system, uniform inversion, interpolation and reconstruction on each part. |
| [Finding](#finding) | [C939 v1, descent](../../claims/Yin_C_G0939_v1.md#descent) | I checked the strict decrease in length and the simultaneous bound for the complementary function. |
| [Finding](#finding) | [L464 v7, rounding](../../ledger/Yin_L_G0464_v7.md#rounding) | I verified the finite iteration in the first paragraph, independently of its subsequent application. |
| [Finding](#finding) | [San20 U001, normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I used the normalized transform and counting measure on the dual from Section 1 of arXiv v5. |
| [Finding](#finding) | [San20 U001, Lemma 10.2](../literature/San20/Yin_U001.md#near-integer-iteration) | I checked the nonzero nearest integer condition, tolerances, norm drop and coset mass as recorded for arXiv v5, pp. 38 and 43–44. |
| [Finding](#finding) | [San20 U001, Theorem 1.1](../literature/San20/Yin_U001.md#san20-u001) | I used the signed coset conclusion for integer functions of bounded Fourier norm on finite abelian groups as recorded for arXiv v5, pp. 1–2. |
| [Finding](#finding) | [Mil22 U001, cyclotomic degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I used Lemma 5.9 and Theorem 5.10, Kea Books edition, pp. 83–84, to identify all primitive conjugates. |
| [Finding](#finding) | [Lox72 U001, definitions](../literature/Lox72/Yin_U001.md#normalizations) | I used the definitions of house and unrestricted summand count including zero from the published edition, pp. 69–70. |
| [Finding](#finding) | [Lox72 U001, Theorem 1](../literature/Lox72/Yin_U001.md#mean-square) | I used the squared house bound on p. 69 of the published edition to bound the length uniformly. |
| [Finding](#finding) | [Bel17 U001, integer ring](../literature/Bel17/Yin_U001.md#bel17-u001) | I used the ring equality for general positive conductors stated on p. 7 of the 2017 author notes. |
| [Finding](#finding) | [C345 v79, normalized moments](../../claims/Yin_C_G0345_v79.md#product) | I checked the comparison with finiteness at bounded degree and house only. |
