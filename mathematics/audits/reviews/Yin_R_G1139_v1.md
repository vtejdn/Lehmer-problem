---
author: Yin
---

# Uniform seed growth for bounded cyclotomic cofactors and bounded overlap

An agent outside proof development independently reviewed the four sections of \(G0915\), physical version 2, on 2026-12-10T09:40 UTC.
The inputs were the fixed proof, its cited mathematical interfaces and the review scope.
The reviewer received no proof-development discussion or author explanation and consulted no prior finding on this version.

<a id="finding"></a>
## The obstruction, the bounded replacement and the simultaneous sequence

For every fixed \(K,W\), the stated family forces \(m(f)\ge\log n-c_{K,W}\) for every representation (1), with either sign, including any central coefficients that cancel in the completion.
The varying-cofactor completion satisfies all hypotheses of the auxiliary resultant estimate.
One sequence has both properties simultaneously for all fixed pairs \(K,W\).

### The fixed positive interval and all powers

The geometric sum reduces to \((X-1)^h\) in characteristic three since its numerator and denominator reduce to powers of \(X-1\) of degrees \(sn\) and \(s\).
The central correction is divisible by three, and \(P_{s,n}(1)=n^2-3\) has valuation one.
The shift is therefore Eisenstein, while reversal symmetry, degree \(2h\) and constant term one follow directly from the exponents.
The factorization of \(H_s(X,X^{sn})\) follows by writing \(X^s+X^{-s}-2=X^{-s}(X^s-1)^2\).
The removed factor has zero logarithmic measure and \(\|H_s\|_1\le 2+2+3\cdot5\cdot4=64\).
For fixed \(s\), every nonzero relation on \((1,sn)\) is a nonzero multiple of \((sn,-1)\), so the retained Boyd–Lawton theorem applies even if the specialization has circle zeros.
For half of the values of \(t\), \(\cos(st)\le0\), giving quadratic trace at most \(2-6=-4\) since \(V(e^{it})\ge1\).
The \(Y\)-measure there is at least \(\log(2+\sqrt3)\), and it is nonnegative elsewhere.
The resulting limiting lower bound leaves a strict margin above the required lower endpoint, while \(\log64<\log65\).
The review uses the established specialization theorem at its recorded interface.

With \(w=-X\), expanding the trace gives the constant \(16\) and positive coefficients \(6,3,9,3\) at \(1,s-1,s,s+1\) and their negatives.
These indices are distinct even at \(s=3\), and smaller than \(sn\).
For \(0\le j<sn\), \(j\tanh(jt)<sn\tanh(snt)\) for \(t>0\), so each \(\cosh(jt)/\cosh(snt)\) decreases to zero.
The resulting intersection \(t_0>0\) is unique.
At a root with \(t>0\) the left side in normalized ellipse coordinates has norm one.
On the right, the \(j=1\) term lies strictly within its radial bound when \(\sin\phi\ne0\), since \(\tanh t<\tanh(snt)\).
Equality at \(t_0\) also requires alignment with the positive constant, hence \(\phi=0\) modulo \(2\pi\).
The positive real solution \(w=e^{t_0}\) gives a root of \(P_{s,n}\) because \((-w)^s\ne1\).
Its modulus exceeds one and is attained by no other root.
Consequently its \(a\)-th power has a singleton fiber on the conjugates for every \(a\ge1\), and Galois transitivity makes all fibers singletons.

### Uniformity in the coefficients of the representation

Since \(L\ge1\) and \(\deg f^*\le k\), the top term of \(X^Lf\) survives and has coefficient one.
Thus \(L+k=2h+c\) and \(m(f)\ge0\), even when \(f(0)=0\).
Failure of a common lower constant gives a sequence with \(m(f)-\log n\to-\infty\) and hence \(n\to\infty\).
The degree bound leaves finitely many products \(C\), with multiplicity, and the discrepancy \(L-k\) takes finitely many integer values.
Fixing both along a subsequence fixes the integer \(\lambda=L-h\), and gives \(k\to\infty\).
For \(j>W\), \(L+j>k\), so the high coefficient \(b_j\) is determined solely by \(CP_{s,n}\).
This argument permits a gap when \(L>k\) and either sign of the reversal.
The triangular coefficients of the square give a uniform \(O_K(n)\) bound on that tail and, after division by \(n\), the stated periodic limit at each fixed \(j>W\).
At every \(j\equiv-\lambda\bmod s\) on the tail the limit is \(\gamma_0=\pm1\), since \(c<s\) prevents a second term in that residue class.
The central perturbation of \(P_{s,n}\) has bounded coefficients and does not affect these limits.

Dividing by \(D_n=\max(n,|b_0|,\ldots,|b_W|)\) bounds every coefficient, including the freely cancelling ones.
A diagonal subsequence gives a coefficientwise limit, and the geometric tail bound gives uniform convergence to its sum \(F\) on each disk of radius less than one.
After also taking \(D_n/n\to\delta\), a nonzero tail coefficient survives when \(\delta<\infty\).
When \(\delta=\infty\), a further fixed index among \(0,\ldots,W\) has coefficient of normalized modulus one.
Thus \(F\) is nonzero in both cases, even if it vanishes at the origin.
Its isolated zeros permit a circle of radius \(\rho<1\) on which \(|F|\) has a strictly positive minimum.
The means of the normalized log moduli on that circle converge to a finite value.
The mean on the unit circle is at least the mean on the smaller circle by Jensen's formula, including for polynomials divisible by \(X\).
It follows that \(m(f)-\log D_n\) is bounded below on this subsequence, whereas \(D_n\ge n\) and the chosen \(m(f)-\log n\) tends to minus infinity.
This contradiction proves uniformity over every representation with the prescribed \(K,W\).
For \(K=W=0\), the middle coefficient \(p_h=n-9\) is positive and even, so splitting it equally yields the asserted representation with nonzero constant term.

### The changing cofactor and diagonal choice

Writing \(q(X)=U(X)-X^{sn}\), expansion gives \(q(X)+q(X^{-1})=-2-3V(X)(X^s+X^{-s}-2)\).
This verifies \(X^{sn}U+U^*=(X^s-1)^2P_{s,n}\) by comparison with \(H_s(X,X^{sn})\).
At an \(s\)-th root of unity, \(U(\zeta)=3(\zeta^{-1}-\zeta)\), so odd \(s\) leaves only \(1\).
The derivative \(s(n-3)-6>0\) there rules out a repeated factor, and the irreducible degree \(2s(n-1)>sn\) excludes every root of \(P_{s,n}\) from \(U\).
The sole common factor is therefore \(X-1\), whose reversal supplies the minus sign on cancellation.
The resulting monic \(g\) has \(g(0)=-8\), degree \(sn-1<2s(n-1)\), and \(m(g)=m(U)\le\log30\) by the sum of absolute coefficients.
Its reversal is coprime to it.
The cofactor \((X^s-1)^2/(X-1)\) is a monic cyclotomic product of degree \(2s-1\), whose ratio to \(2s(n-1)\) is less than \(1/(n-1)\).
The delay exceeds the seed degree by one, and the circle inequality holds with \(A=2\) for the reduced seed.

At stage \(j\), first fix \(K=W=j\), hence \(s\), its finite constant \(c_{j,j}\), and its measure-convergence threshold.
There are arbitrarily large powers of three beyond this threshold with \(\log n_j\ge j c_{j,j}\), so \(n_j\) can also be chosen strictly increasing.
For every fixed \(K,W\), all their admissible representations at stages \(j\ge\max(K,W)\) then obey the stage bound \((1-1/j)\log n_j\).
Meanwhile \(s>j\) makes the explicit cofactor degrees tend to infinity.
This choice requires convergence for each fixed \(s\) only.
Since the base measures exceed a fixed positive lower endpoint and every power preserves degree, \(m(\alpha^a)=a\,m(\alpha)\) bounds the exponent in a fixed bounded measure window.
The obstruction thus leaves the question for bases of vanishing measure open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Uniform obstruction](../../claims/Yin_C_G0915_v2.md#bounded-cofactors) | Family, measure interval, quantifiers, lower bound and existence at zero cofactor degree and overlap. |
| [Finding](#finding) | [Power degrees](../../claims/Yin_C_G0915_v2.md#full-powers) | Eisenstein, specialization, limiting measure, ellipse equality and preservation of degree. |
| [Finding](#finding) | [Overlap](../../claims/Yin_C_G0915_v2.md#overlap) | Tail coefficients, two normalization limits, zeros and uniformity over every representation. |
| [Finding](#finding) | [Changing cofactor](../../claims/Yin_C_G0915_v2.md#variable-cofactor) | Expansion, gcd and reversal, bounded measure, resultant applicability, diagonal choice and power-window limit. |
| [Finding](#finding) | [Boyd–Lawton specialization](../literature/Den09/Yin_U002.md#den09-u002) | Fixed Laurent polynomial and unbounded length of the shortest relation, with zeros allowed. |
| [Finding](#finding) | [Singleton fibers](../../claims/Yin_C_G0915_v1.md#powers) | Transitivity makes every power preserve degree once a singleton power fiber is known. |
| [Finding](#finding) | [Auxiliary resultant estimate](../../claims/Yin_C_G0911_v4.md#outer-bound) | Hypotheses for the reduced seed and the factorization with circle constant two. |
| [Finding](#finding) | [Earlier cofactor family](../../claims/Yin_C_G0915_v1.md#cofactor) | Fixed positive base measure bounds the exponents in any bounded measure window. |
