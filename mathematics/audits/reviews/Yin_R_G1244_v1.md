---
author: Yin
---

# Review of the first power traces detecting a denominator

At 2026-12-10T17:34 UTC the reviewer independently examined the three sections of registered G0910 physical version 7 and its comparison with physical version 5.
The reviewer had inspected the preceding one-denominator constructions and did not develop the local recurrence, the cutoff theorem or the irreducible examples in version 7.
The inputs were the fixed mathematical text and the indicated comparison material, without development discussion for the new argument.

<a id="finding"></a>
## Local propagation, exact cutoffs and irreducible realizations

The three assertions hold in their respective classes, including repeated roots in the local theorem.
In a splitting field of the monic polynomial the extension of the \(p\)-adic valuation is invariant under the Galois group.
The negative-valuation roots with their multiplicities therefore form a stable multiset, and its complement has integral traces in \(\mathbb Q_p\) at every positive exponent.
Zero roots in that complement cause no difficulty.
The reciprocal polynomial of the selected list has nonzero constant coefficient, and every one of its nonleading coefficients has positive valuation or is zero by the nonarchimedean triangle inequality.
Its coefficients belong to \(\mathbb Q_p\), so their common minimum valuation \(\kappa\) is a finite integer at least one.
Multiplication of the reciprocal-root equation by the selected root to the power \(h+r\) gives \(s_h=-\sum_{j=1}^r b_j s_{h+j}\) also at \(h=0\), where \(s_0=r\).
Every substitution advances the index by at least one and at most \(r\).
The stopping expansion starting at \(h\le B\) therefore terminates in the block \([B+1,B+r]\), after at least \(\lceil(B+1-h)/r\rceil\) factors of valuation at least \(\kappa\).
Cancellation only raises the resulting valuation.
This proves (1) for every permitted pair of initial and terminal indices, including a zero \(s_h\).
At \(h=0\) the initial quantity is nonzero and the ceiling is \(\lfloor B/r\rfloor+1\), so the minimum in the terminal block is finite and bounded above as claimed.
Under the displayed strict threshold that minimum is negative, and the complementary integral trace preserves it at a minimizing index.
For rational traces its negative valuation is exactly the power of \(p\) in the reduced denominator, giving (2) and the least-common-multiple bound.

Monic \(p\)-integral coefficients imply integral roots, since otherwise the leading term of the root equation has uniquely least valuation.
Integral roots imply \(p\)-integral coefficients by their elementary symmetric functions.
For reciprocal polynomials the negative-valuation roots pair with positive-valuation roots of the same multiplicities, giving \(r\le\lfloor d/2\rfloor\), including in odd degree.
When any denominator occurs, application of (2) with \(B=r v_p(r)\) supplies a failed trace by index \(r(1+v_p(r))\).
Taking the maximum gives the local cutoff, and applying this separately at every rational prime gives both the global cutoff and the equality of the two denominator-prime sets.
For \(p>m\) the local maximum equals \(m\), so the global maximum is attained.
The empty-cutoff convention covers \(m=0\).

The binomial \(X^r-p^{-1}\) has trace zero away from multiples of \(r\), and trace \(r p^{-j}\) at \(jr\).
Its negative roots have reciprocal polynomial \(X^r-p\), so \(\kappa=1\).
The supplementary factors in the two test classes have integral traces, the reciprocal pair of binomials has constant term one and is reciprocal, and the final power of \(X+1\) handles arbitrary remaining reciprocal degree.
Each block of \(r\) successive positive indices has precisely one multiple \(Mr\) of \(r\), with \(M=\lfloor B/r\rfloor+1\) for the block following \(B\).
For \(B\ge r v_p(r)\) its valuation is exactly \(v_p(r)-M<0\) and persists on adding any supplementary traces.
This gives equality in (2), and taking a maximizing \(r\) and then a maximizing prime proves sharpness of each cutoff at the specified degree.
The upper asymptotic bounds follow from \(v_p(r)\le\log_p m\).
For the stated lower trial \(r\), \(0\le m-r<p^b\le m/\log m\) and \(b/\log_p m\to1\).
This gives \(B_p(m)\sim m\log_p m\) for each fixed \(p\) and the global equivalent by taking \(p=2\).

For the irreducible examples \(A=C_r-1/p\) has a simple zero between each successive pair of extrema of \(2\cos(r\theta)\) on the open semicircle.
The recurrence for the difference quotient shows \(U=C'_r/r\) is monic integral, and its \(r-1\) simple zeros are exactly the successive interior critical points of \(A\).
The residue of \(A/U\) at a maximum is negative since \(A>0\) and \(U'=A''/r<0\), and at a minimum the two signs reverse.
Its polynomial part has slope one, so the quotient is strictly increasing on every pole-free interval and attains every real level on each.
The level \(D>0\) moves the leftmost root to the right of a root above \(-2\), and all except the rightmost stay below the last pole or in a bounded gap.
At \(x=2\) the quotient is \((2-1/p)/r<D\), putting exactly the last root above two even for \(r=2\).
This proves the signature and simplicity.

The constant trace coefficient has valuation \(-1\), and every other coefficient is \(p\)-integral.
For a root of valuation less than \(-1/r\) the monic term is uniquely smallest, and above that valuation the constant is uniquely smallest.
Thus all \(r\) valuations equal \(-1/r\), forcing any monic local factor to have degree divisible by \(r\) from its constant term.
The resulting irreducible rational trace field has a real embedding at a root in \((-2,2)\), so \(x^2-4\) is not a square there.
The reciprocal quadratic lift is irreducible of degree \(2r\), and its unique exterior conjugate implies that each positive power retains full degree.

The coefficient perturbation from \(P_0\) is \(-D z^r U(z+z^{-1})\), so all its coefficients are divisible by \(p^a\).
Only the middle coefficient can have negative valuation in either polynomial.
In the integer Newton trace polynomial a monomial of weight \(n\) telescopes into terms with one coefficient difference and residual coefficient weight at most \(n-1\).
At most \(\lfloor(n-1)/r\rfloor\) residual factors can therefore be middle coefficients.
The difference terms have nonnegative valuation through \(n=r(a+1)\) inclusive, and the other primes are integral throughout.
The baseline \(P_0\) has two full \(r\)-th root fibers, whose trace at \(jr\) is \(r C_j(1/p)\) and is zero off those multiples.
Monicity of \(C_j\) gives \(v_p(C_j(1/p))=-j\) for \(j\ge1\), so the first failure at \(r(a+1)\) survives addition of the integral perturbation.
At \(r=p^a\), the maximum over \(s\le r\) is attained at \(s=r\), giving an irreducible optimum in the claimed degrees.
Version 5 concerns agreement with the prescribed traces of a fixed Salem seed and a controlled measure window, while the examples here give exact first failure with the asserted real signature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Local pullback](../../claims/Yin_C_G0910_v7.md#local) | Galois stability, recurrence at zero and arbitrary earlier indices, ceiling, strict threshold and denominator valuations. |
| [Finding](#finding) | [Local and global cutoffs](../../claims/Yin_C_G0910_v7.md#cutoff) | Reciprocal root count, simultaneous prime detection, sharp examples, every block boundary and asymptotic equivalents. |
| [Finding](#finding) | [Irreducible examples](../../claims/Yin_C_G0910_v7.md#irreducible) | Chebyshev interlacing, local and quadratic irreducibility, power preservation, Newton weights and the first failure index. |
| [Finding](#finding) | [Earlier fixed-window examples](../../claims/Yin_C_G0910_v5.md#statement) | Scope of comparison with a prescribed trace sequence and constrained exterior measure. |
