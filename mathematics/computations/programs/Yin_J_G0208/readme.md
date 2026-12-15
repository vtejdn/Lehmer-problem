---
author: Yin
---

# Four rational primes with a common zero signature at conductor 128

<a id="statement"></a>
## Question and scope

A research delegate for Yin developed this exact computation on 2026-12-15T10:36 UTC for [G0001](../../../tasks/Yin_T_G0001_v1.md#contract) and the [joint Lehmer problem](../../../tasks/Yin_T_G0002_v1.md#contract).
It tests [cancellation across rational primes](../../../claims/Yin_C_G0933_v10.md#patterns) using the [angular signature and ideal definitions of C933 v9](../../../claims/Yin_C_G0933_v9.md#statement).
With \(N=128\), \(D=32\) and \(k=1\), which squarefree ideals supported over the four primes below have at most one factor over each prime and \(J(s_N(I))\le1\)?
We include the unit ideal as a control.
For each \(p\) the distinguished prime is \(\mathfrak q=(p,t_N-a)\), with \(t_N=\zeta_N+\zeta_N^{-1}\) and \(\zeta_N=\exp(2\pi i/N)\).

| \(p\) | \(a\) | Computed \(c_N(\mathfrak q)\) in hexadecimal |
| ---: | ---: | ---: |
| 3583 | 1147 | `e892a110` |
| 233983 | 8486 | `ee74ef8b` |
| 20479 | 2547 | `10ec6a34` |
| 152063 | 114798 | `160a24af` |

Bit \(j\), starting with the least significant bit at \(j=0\), records a nonsquare for the unit indexed by \(3^j\bmod N\) up to sign.
The four trace labels were found by matching sums of pairs of character vectors up to cyclic translation in an exploratory calculation.
The evidence here starts from the four explicit pairs \((p,a)\) and requires no search history.

## Files

[verify.py](verify.py) contains the fixed inputs and the complete verifier.
It recomputes the character vectors from the trace labels and checks them against the expected values recorded in the program and displayed above.
All calculations are deterministic and use only integers and rational numbers.
There are no external inputs, output files, random seeds or numerical tolerances.

## Reproduction

Run the following command at the repository root with Python 3.10 or later for `int.bit_count`.

```text
python -B mathematics/computations/programs/Yin_J_G0208/verify.py
```

The calculation requires only the standard library and prints its results after all checks succeed.
The delegate ran this command with Python 3.13.15.

<a id="arithmetic"></a>
### Trace labels and residue characters

The verifier checks distinctness, primality by trial division through \(\lfloor\sqrt p\rfloor\) and \(p\equiv-1\bmod512\).
In \(\mathbb F_p\) it forms \(t_0=2,\ t_1=a,\ t_{j+1}=at_j-t_{j-1}\).
If \(z\) is either root of \(X^2-aX+1\) in the algebraic closure, then \(t_j=z^j+z^{-j}\).
The tests \(t_{64}=-2\) and \(t_{128}=2\) certify order 128, since the first implies \((z^{64}+1)^2=0\).
The 32 distinct traces \(t_b\) for \(b=1,3,\ldots,63\) therefore give all primes above \(p\) by the [trace factorization](../../../claims/Yin_C_G0933_v9.md#proof).

Index 0 omits the rational prime.
Index \(i+1\), \(0\le i<32\), selects \(\sigma_{3^i}\mathfrak q\).
At that prime the trace label is \(t_b\) with \(b=3^{-i}\bmod128\), because one applies the inverse automorphism to the element being reduced.
The verifier checks coverage of the trace set and tests each \(1+t_{b3^j\bmod128}\) for nonvanishing and membership in the set of all squares modulo \(p\).
It also checks the [cyclic translation formula](../../../claims/Yin_C_G0933_v9.md#fibers) against all 32 direct reductions in each fiber.

<a id="enumeration"></a>
### Exhaustion of the angular condition

The signature matrix \(S_N\) uses rows \(3^j\) and columns \(b=1,3,\ldots,63\) in increasing order.
Its entry is one precisely when \(N<3r<2N\) for the least nonnegative residue \(r=3^jb\bmod N\), since \(1+2\cos(2\pi r/N)<0\) exactly on this interval.
The verifier inverts \(S_N\) over \(\mathbb F_2\) and checks the product on every coordinate vector.
It adds the four inverse images by bitwise exclusive or and counts changes across the 31 consecutive pairs, with no wraparound.
It separately forms all possible images under \(S_N\) of an initial string of ones followed by zeros and their complements.
These are exactly the 64 targets for at most one change, including the two constants.
For every tuple of indices the two tests must agree.
The verifier checks the entire ordered list of solutions and requires zero signature at every solution.

<a id="outcome"></a>
## Results and limits

The run checked \(33^4=1\,185\,921\) tuples.
The 33 solutions were exactly \((i,i,i,i)\) for \(0\le i\le32\).
The nonempty solutions are the simultaneous Galois translates of the product of the four distinguished primes.
All have \(s_N(I)=0\), and none uses a proper subset of the four rational primes.
Each has absolute norm \(P=2610738738922634753\) and satisfies
\[
             1.32519265302848 < \frac{\log P}{32} < 1.32519265302849 .
\]

For the bounds, write \(P=2^h x\) with \(h=\lfloor\log_2 P\rfloor\) and \(1<x<2\).
For \(y=2,x\) set \(z=(y-1)/(y+1)\).
Integrating the geometric expansion of \(2/(1-u^2)\) from zero to \(z\) gives
\[
  0<\log y-2\sum_{j=0}^{19}\frac{z^{2j+1}}{2j+1}
  \le \frac{2z^{41}}{41(1-z^2)}.
\]
The verifier combines these rational endpoints for \(h\log 2+\log x\) and compares after division by 32.

This exhausts the specified four fibers only.
The [general construction](../../../claims/Yin_C_G0933_v10.md#count) uses a separate density argument.
Its [sufficient inequality (5)](../../../claims/Yin_C_G0933_v10.md#patterns) fails here since \(4\log_2(33)+7>16\).
The finite check gives no estimate for the least norm at another conductor and no realization by a polynomial of small positive Mahler measure.
