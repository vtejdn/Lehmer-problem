---
author: Yin
---

# Review of torsion corrections for divided power traces

<a id="finding"></a>
## Exact orbit costs and variation bounds for ordinary and differenced traces

At 2026-12-11T13:47 UTC an agent for Yin independently reviewed all six mathematical sections of G0147 v190.
The reviewer received the fixed Claim and questions specifying the scope, took no part in proof development, and consulted no exploration notes, proof-generation dialogue, author explanation or prior verdict on this candidate.

For a complex atomless measure the mean square of the moments tends to zero by dominated convergence against its product variation, since the diagonal has zero mass.
The uniformly approximable trigonometric sum of the atoms has relatively dense almost periods within the period lattice of the residues, by compactness of the finite-dimensional rotation closure.
For any bilateral index its translates by those almost periods therefore meet the density-one set of nonnegative indices where the continuous contribution is small.
The closedness of the integer lattice gives the required congruence for the atomic part at every index.
Its coefficients belong to \(M^{-1}\mathbb Z\), so an almost period of accuracy strictly below \(1/M\) gives an exact period \(Q\).
Fourier uniqueness applied to \((z_0^Q-1)d\beta\) excludes nontorsion atoms, and rationality of the moment sequence makes the nonzero weights a union of full primitive orbits.

For an allowed set of orbits the product \(C\) of their cyclotomic polynomials annihilates every supported moment sequence.
A residue sequence satisfying this recurrence lifts to an integral bilateral solution because the two end coefficients are units in \(\mathbb Z\).
Divisibility of a common \(X^Q-1\) by \(C\) guarantees periodicity with no extra frequencies.
For odd \(M\) and even residues, multiplying the sum of the lift and its reversal by an inverse of two modulo \(M\) preserves the residues and the allowed support.
Adding an integer to the real symmetric weights separately on each full orbit adds integral Ramanujan sums to all moments.
Thus all weights there can be made strictly positive with unchanged support cost.

The trace matrix reduces to the nondegenerate pairing of the finite residue field, so testing the first \(d\) translates detects divisibility of \(C(\alpha)\) and also detects every period.
The only contributing orders have prime-to-\(p\) part \(H\).
At level zero the valuation is \(s\), and the valuations at the positive levels are the successive increments of \(v_p((\alpha^H)^{p^a}-1)=s+a\), all equal to one.
The increasing positive-level costs are \(\varphi(H)(p-1)p^{a-1}\).
With level zero the cheapest admissible sum is \(\varphi(H)p^j\) for \(j=(b-s)_+\).
Without level zero the least possible cost is \(\varphi(H)(p^b-1)\), strictly greater for odd \(p\) and \(s,b\ge1\).
The order modulo \(p^b\) is \(Hp^j\), which divides every period of an atomic correction and is attained by these same levels.

Modulo \(p^2\), invariance of the ring trace under the lifted residue Frobenius turns the difference of traces into the trace of \((\sigma\alpha)^n((1+p\epsilon)^n-1)\).
This gives the stated factor \(n\) modulo \(p\) after division, including for negative \(n\) since \(\alpha\) is a unit.
Raising the ratio to \(H\) gives \(H\epsilon=-\overline c_0^{\,p}\), making every difference divisible by \(p^2\) when \(s>1\).
When \(s=1\), all the coefficients of \(n u_i^n\) in the split trace are nonzero.
Application of \(\overline T(E)\) leaves nonzero coefficients \(c_i u_i\overline T'(u_i)\) at distinct frequencies, so a second factor \(\overline T\) is necessary and sufficient.
A single positive level \(Hp\) already supplies multiplicity \(p-1\ge2\) and has the least possible cost \(\varphi(Hp)\).
Its full orbit gives period \(Hp\), and reciprocity supplies the even residues required for the positive construction.

The finite Fourier norm of the phase on each tested progression is at most \(\exp(2\pi\|\beta\|)\), since weighting by a unit-modulus function and pushing forward the atoms do not increase variation before convolution exponentiation.
For the progression modulo \(N=p^{b-s}\) let \(D=p^{b-2s}\), with \(b>2s\).
For a shift of valuation \(l<b-2s\), translation by \(p^{b-2s-l-1}\) multiplies the autocorrelation summand by a fixed nontrivial \(p\)-th root of unity.
The leading residue is \((h/p^l)\operatorname{Tr}(z^r\overline c^2)\ne0\), so the normalized average is zero.
For shifts in \(D\mathbb Z/N\), the cross term involving \(u^k-1\) vanishes modulo \(p^b\), and the remaining phase is a character there because \(2(b-s)\ge b\).
Its normalized transform has magnitude \(1/D\) on exactly \(D\) extensions of the character and zero elsewhere.
These values are the squared magnitudes of the phase coefficients, giving Fourier norm \(\sqrt D\) and the constant \(1/(4\pi)\) in the first bound.

For a reciprocal irreducible reduction of degree \(2m\), inversion is the nontrivial involution on the orbit and hence equals \(q\)-power Frobenius for \(q=p^m\).
For nonzero sum \(a=x+y\) in the norm-one subgroup, \(xy=a/a^q\), so there are at most two ordered representations for that sum once one representation is specified.
The zero sum contributes at most \(H^2\) to the additive energy and all other sums together contribute at most \(2H^2\).
Additive orthogonality bounds the fourth moment of each character-twisted sum by \(3q^2H^2\).
Its magnitude is constant on \(wG\) for \(w\ne0\), so each individual normalized coefficient has fourth power at most \(3q^2/H^3\).
Parseval gives the reciprocal maximum as a lower bound for the Fourier norm, yielding the second variation constant \(1/(8\pi)\).
The progression \(n=1+pk\) for the difference has frequency generator \(z^{p^2}\) and nonzero multiplier \(\epsilon z^p\) exactly in the stated case.

For every odd \(p\) and \(m\ge2\), an element of order \(p^m+1\) has degree \(2m\) and is conjugate to its inverse.
The paired trace polynomial has degree \(m\).
The fixed bounded perturbations preserve a sign change near each of the \(m-1\) simple roots of \(U\) for all sufficiently large \(L\equiv0\bmod p\).
The sum of all roots is \(L+O(1)\), giving the one large positive trace root and exactly one exterior root of the reciprocal lift.
Irreducibility follows from the fixed residue minimum.
Of the two lifts differing by \(pX^m\), at most one vanishes modulo \(p^2\) at the unique torsion lift of \(z\).
The simple root above \(z\) for the other consequently has \(v_p(\alpha^H-1)=1\).
This proves the examples with unbounded exterior root and the linear growth of the second variation bound at fixed \(p\).
For the quartic at three, the difference from \(\Phi_{10}\) is \(-9X^3+3X^2-9X\), of valuation one at the unit root.
Together with the order four of three modulo ten this gives \(H=10,\ s=1\) and the three asserted support sizes \(4,8,12\).
The estimates concern the specified corrections and leave open the uniform Mahler gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Support statements](../../claims/Yin_C_G0147_v190.md#support) | Attained minimum atom counts and periods, arbitrary circle corrections and reciprocity. |
| [Finding](#finding) | [Reduction to primitive orbits](../../claims/Yin_C_G0147_v190.md#atomic) | Bilateral congruence, orbit necessity and sufficiency, even lifts and positivity. |
| [Finding](#finding) | [Local trace test](../../claims/Yin_C_G0147_v190.md#local) | Trace pairing, exact period, complete list of valuations and support minimization. |
| [Finding](#finding) | [First arithmetic difference](../../claims/Yin_C_G0147_v190.md#difference) | Lifted Frobenius formula, exact recurrence or zero residue, primitive orbit and positive choice. |
| [Finding](#finding) | [Variation bounds](../../claims/Yin_C_G0147_v190.md#variation) | Convolution norm on progressions, exact autocorrelations, norm-one energy, fourth moment and both constants. |
| [Finding](#finding) | [Salem examples](../../claims/Yin_C_G0147_v190.md#examples) | All odd primes and half-degrees at least two, archimedean and local conditions, growth and explicit quartic. |
| [Finding](#finding) | [Convolution exponential](../../claims/Yin_C_G0147_v186.md#gap) | Norm and Fourier coefficients of the exponential of a finite circle measure. |
| [Finding](#finding) | [Earlier torsion construction](../../claims/Yin_C_G0147_v186.md#torsion) | Comparison with positive symmetric correction on a whole period. |
| [Finding](#finding) | [Earlier discrepancy estimates](../../claims/Yin_C_G0147_v181.md#prime) | Identification of the difference used for the short-window comparison. |
