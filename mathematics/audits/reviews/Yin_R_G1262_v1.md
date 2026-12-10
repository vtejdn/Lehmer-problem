---
author: Yin
---

# Review of cyclotomic sampling at a prescribed conductor and over pairs

On 2026-12-10T18:41 UTC a reviewer outside the development of G0147 physical version 10 independently checked its three prepared sections and their cited interfaces.
The reviewer had developed the version 7 sampling estimates and checked Dimitrov's cubical convergence statement for its source unit.
The review of this new argument used the candidate and the fixed inputs below, without its proof-development dialogue, author explanations or earlier verdicts about it.

<a id="finding"></a>
## The weighted conductor limit and the unweighted mean over pairs hold

For a primitive \(m\)-th root \(x\), the specialization is an algebraic integer because \(x\) is a unit and \(F\) is integral Laurent.
All primitive values are its Galois images, counted with their embedding multiplicities.
Hence a single zero makes the whole primitive sum empty, and otherwise the absolute product is a positive integer equal to the absolute resultant after clearing a monomial.
This gives \(0\le V_m(n)\le\log\|F\|_1\), including a specialization that vanishes identically.
The factor \(d_m=\varphi(m)/m\) converts the original \(m^{-1}\) normalization to the primitive-orbit mean exactly.

For \(h=a+bn\), multiplicativity and the prime-power formula for \(c_m(h)\) give \(|c_m(h)|\le\gcd(m,h)\).
On a prime power \(p^e\), the respective bounds when \(p^e\mid h\), \(v_p(h)=e-1\), and \(v_p(h)<e-1\) follow from the values \(\varphi(p^e),-p^{e-1},0\).
This includes \(h=0\) and conductor one.
For \(b=0,\ a\ne0\) the bound is \(|a|/m\) after normalization.
For \(b\ne0\), expansion of the gcd into its totient divisors reduces the progression average to congruences in the index \(j\).
For each \(u\mid m\), a solvable congruence occupies one class modulo \(u/\gcd(u,bq)\), giving proportion at most \(\gcd(u,bq)/u+1/H\) for any starting point.
Using \(\varphi(u)/u\le1,\ \gcd(u,bq)\le|b|q\) and \(\sum_{u\mid m}\varphi(u)=m\) leaves exactly \(|b|q\tau(m)/m+1/H\).
The divisor pairing and \(H\ge cm\) make this bound tend to zero for each fixed nonconstant character, uniformly in start and permissible length.
The constant mode has mass \(d_m\).
Uniform approximation bounds the two remainder integrals for a continuous test by twice its approximation error, as \(d_m\le1\).
This justifies placing the absolute value inside the exponent average.

For the truncated logarithm, on a full square grid \(E_T=f_T-g\) off the zeros and \(E_T=f_T-g+2T\) at the zeros, with \(g=0\) there.
After clearing Laurent monomials, only finitely many first coordinates can make all coefficients vanish as a polynomial in the second coordinate.
For each other first coordinate the number of zeros is bounded by that second degree, giving \(O_F(m)\) exact zeros on the full \(m^2\) grid.
Thus the zero correction vanishes for fixed \(T\), and Dimitrov's limit with denominator \(m^2\) gives the indicated limit \(e_T\) for \(E_T\) by continuous grid convergence for \(f_T\).
Logarithmic integrability on the torus gives \(e_T\to0\).
For every primitive \(x\), the map \(j\mapsto x^{n_0+qj}\) runs periodically through an orbit of size \(m/\gcd(m,q)\).
The multiplicity of any \(y\) among the \(H\) terms is at most \(H\gcd(m,q)/m+1\), also if \(y\) does not occur.
Enlarging the primitive \(x\)-sum to the full grid costs only this multiplicity because \(E_T\ge0\).
With the original normalization \(1/(Hm)\), the resulting factor on the full \(m^{-2}\)-normalized grid is at most \(q+m/H\).
The triangle inequality for the difference from \(d_m m(F)\) costs in addition \(d_m e_T\le e_T\), giving the stated limsup constant after sending \(m\to\infty\) first.
This establishes the \(d_m\)-weighted limit at all conductors and the unweighted conclusion at conductors with \(d_m\ge\delta>0\), including varying prime powers.
For \(m(F)>0\) and \(0<\varepsilon<m(F)\), a deviation at most \(\varepsilon\) forces \(V_m(n)>0\) and the claimed exponential lower bound for that individual nonzero resultant.

For the pair average, fix \(\delta>0\) before taking \(M\to\infty\).
All conductors \(m\le M\) have \(H\ge cm\), so the large conductors with \(d_m\ge\delta\) are controlled uniformly by the single-conductor estimate divided by \(\delta\).
The finitely many smaller conductors cost \(O(1/M)\) by the uniform pointwise bound.
The expansion of \(m/\varphi(m)\) gives an absolute bound on its mean via \(\prod_p(1+1/(p(p-1)))<\infty\).
Markov's inequality therefore bounds the fraction of the discarded \(d_m<\delta\) by \(O(\delta)\), and each such pair has uniformly bounded error.
Sending \(\delta\) to zero proves the unweighted mean (2).
The fraction failing any positive tolerance tends to zero, and applying Markov a second time to the row or column failure counts proves both fixed-\(\eta\) assertions.
The same argument for primes uses only \(d_p\ge1/2\) and divergence of the number of primes.
These are progression and pair averages with fixed \(q,c\) and with the specified lower bound on progression length.
They allow exceptional exponent selections for a given moving conductor.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Prescribed conductors](../../claims/Yin_C_G0147_v10.md#conductor) | Galois orbit, vanishing convention, exact normalized resultant, conductor weight and prime powers. |
| [Finding](#finding) | [Character and singular estimates](../../claims/Yin_C_G0147_v10.md#characters) | Fixed-step congruences, mean absolute deviation, exact zeros, full-grid normalization and multiplicity transfer. |
| [Finding](#finding) | [Pairs of conductors and exponents](../../claims/Yin_C_G0147_v10.md#pairs) | Uniformity over the prescribed progressions, discarded small totient densities, Markov bounds in both directions and prime-only averages. |
| [Finding](#finding) | [Primitive weights](../../claims/Yin_C_G0147_v7.md#sampling) | Ramanujan expansion and bounded mean reciprocal totient ratio. |
| [Finding](#finding) | [Exact-zero correction](../../claims/Yin_C_G0147_v8.md#averaging) | Full-grid zero count and the truncation error for the zero-at-zeros convention. |
| [Finding](#finding) | [Cubical convergence](../literature/Dim16/Yin_U002.md#dim16-u002) | Fixed nonzero integral Laurent polynomial on the full square grid, exact zeros omitted and full \(m^2\) denominator. |
