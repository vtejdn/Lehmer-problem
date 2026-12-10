---
author: Yin
---

# Review of the transfer from totally positive heights to primitive cyclotomic samples

On 2026-12-10T19:33 UTC I independently reviewed the four sections of the completed G0147 version 21 candidate, including the final prime-order example, against its fixed mathematical inputs.
I developed earlier results on cyclotomic sampling and reviewed other versions of this family, but did not develop this height-spectrum argument or its common-set proof.
I checked the two external height inputs at theorem level against the original source statements and their respective normalizations.

<a id="finding"></a>
## Finite height exceptions and a single set supporting both signs at every allowed power

In \(K=\mathbb Q(\zeta_m)\), the cyclotomic embeddings commute with conjugation, so every conjugate of \(\gamma=P(\zeta_m)\overline{P(\zeta_m)}\) is a positive squared modulus.
The full set of \([K:\mathbb Q]\) embeddings counts each conjugate of an element with equal multiplicity, including the two embeddings at each complex place.
At every finite place both integral elements contribute zero to the positive part defining the height.
Consequently \(h(\gamma)=2h(P(\zeta_m))=2H_m^+\), and subtraction of the signed orbit mean gives \(H_m^-=H_m^+-V_m\).
The positive square root of \(\gamma\) is integral, and each of its conjugates squares to a positive real number, which proves total reality without requiring the square root to belong to \(K\).

At a primitive point \(\zeta\), the product \(P(\zeta)P^*(\zeta)\) is \(\zeta^d\gamma\).
For fixed \(t\), the coefficient at the largest positive frequency of \(P(X)P(X^{-1})\) is the product of the two extreme nonzero coefficients, so \(PP^*-tX^d\) is nonzero even when the constant coefficient of \(P\) vanishes.
Its degree is at most \(2d\).
A set closed under all algebraic conjugates contains the entire Galois orbit of an exceptional value, and different conductors count disjoint primitive points.
The union bound \(2dJ\) uses \(J\) distinct numbers, counting all conjugates that enter the set.
Splitting at \(\sqrt{2dJ}\) gives \(2\sqrt{2dJ}\) for the harmonic weight also when this splitting point exceeds the conductor cutoff, and the empty set has zero mass.
I checked Theorem 1 on manuscript page 2 of the deposited Flammang paper.
Its ordinary absolute Mahler-measure bound is \(1.722069\), and the displayed polynomial degrees sum to \(1+2+4+6+8+8+16=45\).
Taking all totally positive conjugates among their roots suffices even for a reducible displayed polynomial.
Thus \(\tfrac12\log(1.722069)=0.27176323\ldots\) and the exceptional bounds \(90d\) and \(2\sqrt{90d}\) have the stated normalizations.

The original-field power polynomial retains degree \(d\) with multiplicity, remains monic with nonzero constant coefficient, and has no root of unity among its roots.
Resultants at all conductors are therefore nonzero integers, giving \(V_m\ge0\), including when the minimal degree of a power falls.
At \(M=L\sqrt{d\log(2d)}\) the two normalization sums are asymptotic to \(3M^2/\pi^2\) and \(M/\zeta(2)\).
For fixed \(J\), dividing the exception bounds by those sums gives the claimed relative errors uniformly in the power.
The fixed critical-window estimate controls the mean of \(V_m\) uniformly when \(b_d\mu\to0\), so a single application of Markov's inequality for each power gives (3).
Nonnegativity of both parts and arbitrary fixed slack give (4) after the lower limit.
Their real-variable Lipschitz constant is one, and the power polynomial has circle mean \(a\mu\), which proves the centered average assertion.
The divisor expansion of \(m/\varphi(m)\) gives an upper bound \(M\prod_p(1+1/(p(p-1)))\) for its sum through \(M\).
Cauchy–Schwarz therefore transfers a negligible harmonic fraction to a negligible natural fraction, uniformly in any power already controlled.
This proves the lower bounds for natural averages directly from the one-sided mass conclusion.

Finiteness of the strict sublevel sets is downward closed in the threshold, so every number strictly below \(b_+\) has the required property.
For the principal primitive roots at increasing odd primes, \(2+2\cos(2\pi/p)\) gives infinitely many distinct algebraic integers with every conjugate strictly between zero and four, hence with bounded height.
This proves \(b_+<\infty\).
The square map from nonzero totally real integers onto totally positive integers has fibers of size at most two and multiplies height by two, which establishes the asserted equality of essential thresholds.
I checked Theorem 1.1 and equation (3.1) of Tomar's version 2.
For each fixed positive \(\delta\) only finitely many totally positive algebraic numbers have height below \(m_0-\delta\), so the same holds for totally positive algebraic integers.
The exact rational \(19152077587359311629/35184372088832000000\) gives \(m_0/2=0.2721673920\ldots\).
Taking a lower limit at each fixed \(\delta\) suffices and entails no assumption concerning the endpoint exceptional set.

For the simultaneous statement one first fixes a single finite set \(S\) using \(b_+-\eta<2c<b_+\).
Its exceptional orders across all \(b\) powers have ordinary totient mass at most \(2bd|S|\).
Splitting this union once bounds its harmonic mass by \(2\sqrt{2bd|S|}\) for nonempty \(S\), giving relative errors of orders \(b/\log(2d)\) and \(\sqrt{b/\log(2d)}\).
Both tend to zero under the stated power-range condition.
With \(T=\sqrt{d\log(2d)}\), \(s=\min(\log(2d),(b^3\mu)^{-1/2})\) diverges and \(K=\lceil bTs\rceil\) eventually satisfies \(K\ge2M\) with \(\log K=O(\log(2d))\).
The finite harmonic estimate contributes \(4bd\log K/K\) and at most \(4b^2\mu K/3\) after summation in \(a\), so division by \(T\) bounds the sum by \(O(s^{-1}+b^3\mu s)=o(1)\).
The harmonic weighted numerator for the sum of the \(V_m\) is exactly the sum just bounded before division by \(T\), and the ordinary weighted numerator is at most \(M\) times as large by nonnegativity.
Thus the same set defined by \(\sum_{a\le b} V_m(P_{[a]})\ge\eta/4\) has vanishing fraction under both weights and under natural counting.
Outside its union with the height exceptions, every allowed power has \(H_m^+\ge c\) and \(H_m^-\ge c-\eta/4>b_+/2-3\eta/4\).
Centering costs at most \(b\mu=o(1)\), and the required slack survives for all powers on the same orders.

In the final calibration \(q\) is prime and \(M/q\to0\), so the \(q\)-power map permutes each primitive orbit of order \(2\le m\le M\).
In the product of \((\zeta^q-1)/(\zeta-1)\) over that orbit both numerator and denominator are nonzero and agree as products.
The absolute resultant is one there and is \(q\) at \(m=1\).
Every power map with \(1\le a<q\) permutes the primitive \(q\)-th roots, so a single exception estimate for \(\Phi_q\) covers all those powers.
Deleting order one and the height exceptions leaves equal positive and negative parts above every fixed threshold strictly below \(b_+/2\) on a fraction tending to one under all three weights.
This example has zero Mahler measure and establishes the stated scope of the necessary sampling bounds.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Spectrum at primitive orders](../../claims/Yin_C_G0147_v21.md#spectrum) | Cyclotomic height normalization, distinct exceptional values, both counting bounds and the explicit Flammang specialization. |
| [Finding](#finding) | [Both signs in the degree window](../../claims/Yin_C_G0147_v21.md#window) | Uniformity in the individual powers, centering, conductor fractions and three averaging laws. |
| [Finding](#finding) | [Essential height thresholds](../../claims/Yin_C_G0147_v21.md#limit) | Finite strict sublevels, totally real squares, the finite upper bound and the Tomar lower bound with slack. |
| [Finding](#finding) | [One set for all powers](../../claims/Yin_C_G0147_v21.md#common) | Single exceptional union, summed norm budget, natural counting, uniform centering and the prime cyclotomic calibration. |
| [Finding](#finding) | [Primitive orbit means](../../claims/Yin_C_G0147_v17.md#orbit) | Full cyclotomic degree in the signed norm and the two one-sided logarithmic means. |
| [Finding](#finding) | [Critical-window estimates](../../claims/Yin_C_G0147_v17.md#window) | Powers counted over all original embeddings, uniform negligible norm income and the centering scale. |
| [Finding](#finding) | [Finite harmonic inequality](../../claims/Yin_C_G0147_v6.md#harmonic) | Sum through a real cutoff with \(K\ge2M\), original degree, and linear dependence on \(a\mu\). |
| [Finding](#finding) | [Primitive conductor weights](../../claims/Yin_C_G0147_v7.md#sampling) | Normalization of the harmonic conductor mass used in the original-degree window. |
| [Finding](#finding) | [Flammang's absolute-measure theorem](../literature/Fla15/Yin_U001.md#fla15-u001) | Theorem 1, ordinary multiplicative normalization and seven displayed polynomials of total degree 45. |
| [Finding](#finding) | [Tomar's totally positive theorem](../literature/Tom26/Yin_U001.md#tom26-u001) | Version 2, Theorem 1.1, exact constant (3.1), and finiteness at every fixed positive slack. |
