---
author: Yin
---

# Large-prime divisors in the Fourier spectrum of a polynomial of small measure

<a id="prime"></a>
## A necessary estimate at each prime in a measure window

Let \(P\) be a monic integer polynomial of degree \(d\) with constant coefficient of modulus one and \(0<\varepsilon=m(P)\).
Put \(f(t)=\log|P(e^{it})|-\varepsilon\), using probability circle measure, and define
\[
             T_p f(t)=p^{-1}\sum_{j=0}^{p-1} f((t+2\pi j)/p).
\]
Then \(\widehat{T_p f}(k)=\widehat f(pk)\), and for each prime \(p\), with \(M=(p+1)\varepsilon\),
\[
        \|T_p f\|_1\ \ge\
        \tfrac12e^{-M}-\frac{1+2M}{2p}-\frac{\|f\|_1}{p}.             \tag{1}
\]
Indeed the boundary logarithm of \(P_{[p]}\) is \(p\varepsilon+p T_p f\) by [factoring at the \(p\)-th roots](Yin_C_G0911_v7.md#difference).
The positive part of a real function of nonnegative mean \(m\) has integral at most \(m+\tfrac12\|f_0\|_1\), where \(f_0\) is its centered part.
Thus the integral \(H\) of the log maximum for \(P,P_{[p]}\) is at most \(M+(\|f\|_1+p\|T_p f\|_1)/2\).
The [first-coefficient inequality](Yin_C_G0917_v5.md#powers) with \(a=1\) gives \(4H\ge e^{-M}p-1+2M\), proving (1).

In particular a family with relatively compact centered boundary logarithms in \(L^1\) has a positive lower bound on its positive measures.
Indeed the \(T_p\) are contractions in \(L^1\), and \(T_p h\to0\) for any fixed centered \(h\in L^1\) as \(p\to\infty\), by approximating with centered trigonometric polynomials.
A finite net gives uniform convergence on a relatively compact family.
If \(\varepsilon\to0\), take primes tending to infinity with \(p\varepsilon\to0\), for example the largest prime at most \(\varepsilon^{-1/2}\).
The right side of (1) then tends to \(1/2\), since the family has bounded norms.

<a id="spectrum"></a>
## Fourier mass at integers containing many primes from a single interval

Fix \(B>0\) and assume \(\|f\|_2\le B\).
For sufficiently small \(\varepsilon\) depending on \(B\), let \(X=1/\varepsilon\) and \(\mathcal P\) be the primes in \([X,2X]\).
There are constants \(c_B,\delta_B>0\) and an absolute \(c_0>0\) such that
\[
 \sum_{\substack{n\ne0:\\
       \#\{\ell\in\mathcal P:\ell\mid n\}\ge\delta_B|\mathcal P|}}
                       |\widehat f(n)|^2\ \ge c_0,\qquad
                     \log(2d)\ge c_B/\varepsilon.                     \tag{2}
\]
In particular the primes required in the Fourier support may all grow like \(1/\varepsilon\).

For \(p\in\mathcal P\) one has \(M\le3\) and \(\|f\|_1\le B\).
Thus (1) gives \(\|T_p f\|_2\ge\|T_p f\|_1\ge c=e^{-3}/4\) for sufficiently small \(\varepsilon\).
By Parseval, \(\sum_{p\mid n}|\widehat f(n)|^2\ge c^2\) for every such prime, with \(n\) over nonzero integers.
Averaging over the primes and discarding the terms for which fewer than \(\delta_B|\mathcal P|\) primes divide \(n\) costs at most \(\delta_B B^2\).
Taking \(\delta_B=\min(1/2,c^2/(2B^2))\) proves the first estimate with \(c_0=c^2/2\).
Every surviving \(|n|\) is at least \(X^{\delta_B|\mathcal P|}\ge\exp(c'_B X)\), by the [prime number theorem at modulus one](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz).
For a nonzero frequency the Fourier coefficient of the boundary logarithm of a single linear factor has modulus at most \(1/(2|n|)\), by reflecting its root into the closed disk.
Hence \(\sum_{|n|\ge Y}|\widehat f(n)|^2\ll d^2/Y\) for \(Y\ge2\).
The first bound in (2) with \(Y=\exp(c'_BX)\) now proves the second.

<a id="example"></a>
## Simultaneous Fourier concentration in a positive-measure family

Even for irreducible units that preserve degree under every power and have uniformly bounded centered boundary logarithms in \(L^\infty\), large primes need not erase the nonconstant frequencies uniformly.
More precisely, there is an absolute \(\kappa>0\) such that, for any finite set \(S\) of primes different from three, there are arbitrarily large degrees \(d\) and such units for which \(\|T_p f\|_1\ge\kappa\) simultaneously for every \(p\in S\).
The seed measures in this example stay between \(\log3\) and \(\log19\).

Use the [long-prefix family](Yin_C_G0910_v3.md#long-prefix) with its parameters \(p=2,J=1,q=3\), so \(n=3^k\) and
\[
       P_n(z)=(z^n-1)^2-3z^n(3+z^2+z^{-2}).
\]
It has the stated irreducibility and power-degree properties.
At \(z=e^{it}\) its boundary logarithm is \(g(t,nt)\), where
\[
          g(t,s)=\log(C(t)-2\cos s),\qquad C(t)=11+6\cos(2t).
\]
The argument of this logarithm lies in \([3,19]\), giving the uniform bounds.
Let \(w(t)=(C(t)-\sqrt{C(t)^2-4})/2\in(0,1)\).
The factorization \(C(t)-2\cos s=|1-w(t)e^{is}|^2/w(t)\) gives its log Fourier coefficient in \(s\) at frequency two as \(-w(t)^2/2\).
Consequently the mixed Fourier coefficient \(\widehat g(-2,2)=-\tfrac12\int w(t)^2\cos(2t)\,d\nu(t)\) is strictly positive.
Indeed \(w(t)^2\) strictly decreases as a function of \(\cos(2t)\), whose distribution is symmetric about zero, and pairing opposite values gives a strictly negative integral before multiplication by \(-1/2\).

The Fourier coefficient of \(g(t,nt)\) at \(2n-2\) tends to \(\widehat g(-2,2)\).
For a fixed trigonometric polynomial on the two-torus, the only frequency \((h,j)\) satisfying \(h+jn=2n-2\) for arbitrarily large \(n\) is \((-2,2)\).
Uniform trigonometric approximation of the continuous \(g\) proves the limit.
Choose arbitrarily large \(k\) divisible by the multiplicative orders of three modulo every \(p\in S\).
Then \(p\mid 2n-2\) for all those primes.
The corresponding nonzero Fourier coefficient of \(T_p f\) at \((2n-2)/p\) has modulus at least \(\kappa=\widehat g(-2,2)/2\) for all sufficiently large such \(k\).
This proves the simultaneous assertion.
The example shows why bounded norms and preservation of degree alone give no decay uniform in the primes.
It leaves the small-positive-measure concentration threshold (2) open to further arithmetic restrictions.

## Assessment history

### Decision prime-window-spectrum

| Field | Value |
| --- | --- |
| date | 2026-12-10T12:15 |
| status | proved |
| reason | Prime transfer forces Fourier mass at integers divisible by many large primes and a degree bound under bounded centered energy, with a positive-measure example delimiting compactness. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prime transfer and compactness](#prime) | Prime transfer and compactness. |
| argument | [Large-prime concentration and degree](#spectrum) | Large-prime concentration and degree. |
| argument | [Simultaneous frequencies in an actual unit family](#example) | Simultaneous frequencies in an actual unit family. |
| dependency | [First-coefficient lower bound](Yin_C_G0917_v5.md#powers) | First-coefficient lower bound. |
| dependency | [Full power transfer](Yin_C_G0911_v7.md#difference) | Full power transfer. |
| dependency | [Irreducible example with full-degree powers](Yin_C_G0910_v3.md#long-prefix) | Irreducible example with full-degree powers. |
| dependency | [Prime number theorem at modulus one](../audits/literature/Ked07/Yin_U001.md#ked07-u001) | Prime number theorem at modulus one. |
| review | [Independent review](../audits/reviews/Yin_R_G1168_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-prime-window-spectrum)
