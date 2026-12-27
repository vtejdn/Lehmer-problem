---
author: Yin
---

# Independent review of the Galois average criterion for sparse Laurent polynomials

## Finding

I found no gap in the full proof of [Yin C G0904 v301](../../claims/Yin_C_G0904_v301.md#statement), including the assertion for monic divisors.
This finding covers the working file with SHA-256 `BF3ABDCE75EE055581B829C2814A7BD5941AFB3CDE8D89788CA245E74513661C` at the time of review.
I reviewed it for Sheng Yin at `2026-12-27T06:43` UTC as an isolated agent with no role in developing the proof.
I formed my initial findings from the candidate and the cited mathematical arguments of v276 before consulting the relevant assessment and source inspection records.
I received no development dialogue or separate defense and relied on no earlier project proof verdict.

### Reduction and the two ends

Vanishing of a collected coefficient is preserved and reflected by every field embedding.
Deleting its entire block and shifting the least surviving exponent to zero preserves the measure and all nonzero roots at every embedding.
A single surviving block already gives the root conclusion.
On a subsequence of failures, the bound before collection leaves finitely many ordered block sizes and sign patterns, so the proof can fix these with $r\ge 2$.
The cyclotomic description gives the uniform average over $U_{N_n}$, counting repetitions even when the tuple generates a proper subfield.
This includes the single embedding at $N_n=1$.

The polynomial and its reversal have respective nonzero center values $A_1(y)$ and $A_r(y)$ on $U$.
Reversal preserves the boundary mean and sends the exterior roots to the interior with reciprocal moduli.
Thus the two Jensen differences count the positive interior and exterior contributions separately, including multiplicities and allowing boundary zeros.
For each end the conjugate mean of the coefficient logarithm is the logarithm of the absolute norm divided by the field degree.
A nonzero sum of signed roots of unity is an algebraic integer with absolute norm at least one.
This proves both bounds in (2) without a unit hypothesis or an assumption on the sign of each individual measure.

### Simultaneous extraction and support

One diagonal subsequence suffices for the two countable character lattices.
At each coefficient character, infinitely many bounded orders allow a single value to be fixed, and otherwise the orders tend to infinity.
An eventual constant for a positive multiple bounds the original orders, proving saturation of $L$ after extraction.
For the exponent relations, torsion freeness of the integers gives saturation of $R$ directly.
The primitive vector reduction in v276 works for both groups since the intersection with the complementary coordinate lattice stays saturated.
Their finite bases give a common tail on which the entire coefficient orbit lies in $\Omega$ and the entire circle image lies in $H$.

The tuple $\eta$ has order $M$ dividing every conductor on that tail.
Reduction of units onto the units of any divisor has equal fibres by prime power lifting and the Chinese remainder theorem, including for the trivial group.
Hence the characters in $L$ have the prescribed finite orbit means.
Outside $L$ the mean has absolute value at most $1/\varphi(q_n)$ for $q_n\to\infty$ by the primitive root sum.
This tends to zero for arbitrary conductors since a bound on the totient bounds each prime power divisor.
The free torus integral kills exactly those characters outside $L$ on each component.
These character tests determine the weak limit by uniform trigonometric approximation and give full support on every component, including point components.
They also cover the empty tuple with $M=1$.

### Logarithmic limits and exact equality

On the exponent side the character integrals stabilize to the indicator of $R$, which gives Haar probability on $H$ in the adapted coordinates.
No difference of distinct coordinate vectors belongs to $R$, so the characters in $F_y$ remain distinct and $H$ has positive dimension.
For $y\in U$ both extremes survive in $F_y$, $Q_{n,y}$ and every translate $B_x$, even when intermediate coefficients vanish.
The cutoffs stay inside $U$ and avoid any identically zero specialization outside it.

I checked the induction in v276, (5), for complex coefficients.
For a sublevel set of measure $a>0$, the mean measure of its intersection with a translate is $a^2$.
The translations with character separation below $a/4$ contribute at most $a^2/4$ by uniformity of the nontrivial quotient character.
Some remaining translation gives intersection measure at least $a^2/2$ and the normalized difference retains the chosen coefficient while losing a term.
Its modulus on the intersection is at most $8t/a$, which gives the stated positive exponent by induction, extending the bound trivially to thresholds at least one.

On each compact subset of $U$, division by a common lower bound $\delta>0$ for $|A_1|$ therefore bounds both logarithmic truncation errors by $C_r\delta^{-\lambda_r}e^{-\lambda_r T}/\lambda_r$ for $e^{-T}<\delta$.
For fixed truncation the continuous family on $H$ is compact in the uniform norm, so finite approximation gives uniform convergence of the integrals.
This proves (4) and continuity of $J$ locally.
For a cutoff supported inside $U$, the limit product extends continuously by zero and the error on its support tends uniformly to zero.
Equation (2) then forces zero integral for each limiting product.
A strictly positive difference anywhere in $\Omega\cap U$ would give a positive integral for a cutoff there by full support.
This proves (5) at every such point without passing an unbounded coefficient logarithm through a weak limit.

Fixing any actual orbit point on the common tail now gives a fixed positive lower bound $|A_1(y)|$ for the translates at that point.
The same tail estimate gives continuity in $x$ and integrability of the negative part on the product, while $|B_x|\le K$ controls the positive part.
Translation by $\phi_n(z)$ preserves Haar measure on $H$, so Fubini gives mean $J(y)$ for $m(B_x)$.
By (5) both Jensen differences equal the continuous nonnegative function $m(B_x)-J(y)$.
Its zero mean forces it to vanish at the identity.
This applies separately to every orbit point, however close to the excluded set, contradicting a failure at even one embedding per extracted index.

### Consequences and source limits

Evaluation of Laurent divisibility at a nonzero root transfers that root to the conjugate of $W_n$.
For a monic divisor the leading term contributes zero to the logarithmic measure, as do the roots at zero and the roots on the circle.
The four summands in the prime example give mean $\log p/(p-1)$ since $\Phi_p(1)=p$ and $m(z-1)=0$.
The bounded presentation remains essential to the scope reviewed here.
This finding supplies no Task verdict on unrestricted integer polynomials.

I checked the statements and hypotheses in the cited local source records and accepted the cyclotomic and centered Jensen formulas in the indicated cases.
The centered formula (1.2) in Hay59 supplies the signs and boundary case despite the display issue documented for Theorem 1.
For the specialization comparison, each nonzero potential relation in the free coordinates lifts to a vector outside $R$ and therefore fails eventually.
Each bounded box contains only finitely many such vectors, so the minimum sup norm tends to infinity with the empty minimum interpreted as infinity.
IL13 describes positive directions and Den09 records the integer Laurent version, whose multiplicative measure is positive here and can be logged.
The local truncation argument supplies the uniformity for moving coefficients.
I did not re-audit the original literature proofs or the other conclusions of v276.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0904_v301.md#statement) | I checked the bound before collection, total natural logarithm, arbitrary conductors, eventual quantifier over all embeddings and monic divisors. |
| [Finding](#finding) | [Proof outline](../../claims/Yin_C_G0904_v301.md#origin) | I checked the separation of torsion and exponent relations and the use of local coefficient bounds. |
| [Finding](#finding) | [Jensen differences](../../claims/Yin_C_G0904_v301.md#ends) | I checked cancellation, reversal, embedding multiplicities and the two norm inequalities. |
| [Finding](#finding) | [Galois components](../../claims/Yin_C_G0904_v301.md#orbits) | I checked simultaneous extraction, saturation, exact orbit containment and the full support limit. |
| [Finding](#finding) | [Exponent torus](../../claims/Yin_C_G0904_v301.md#directions) | I checked the character limit, surviving terms, uniform logarithmic tails and continuity in (4). |
| [Finding](#finding) | [Every specialization](../../claims/Yin_C_G0904_v301.md#equality) | I checked the cutoff argument, product integrability, equality at the identity and Laurent divisibility. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0904_v301.md#scope) | I checked the prime scalar example and the restriction on the number of summands. |
| [Finding](#finding) | [Sublevel estimate](../../claims/Yin_C_G0904_v276.md#sublevel) | I checked the proof of (5) and its rescaling for both tori and the translates. |
| [Finding](#finding) | [Lattice argument](../../claims/Yin_C_G0904_v276.md#moving) | I checked the diagonal extraction and integral basis argument used for eventual relations. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar normalization, logarithm and root formula in the account of Section 1 of the preprint. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the embedding description from pages 6–7 and Theorem 9 on page 8 for the prime example. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, (1.2), for the two center values and boundary zeros, including the translated polynomials. |
| [Finding](#finding) | [IL13 specialization](../literature/IL13/readme.md#specialization) | I checked the recorded statement of Theorem 1.1 on page 759 for the comparison with fixed coefficients and positive directions. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | I checked the recorded statement of Theorem 14 on page 12 for integer directions in the free coordinates. |
