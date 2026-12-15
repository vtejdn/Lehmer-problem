---
author: Yin
---

# Dyadic signatures for the two trace orbits of order seventeen

<a id="statement"></a>
## Question and scope

A research delegate for Yin developed this computation on 2026-12-15T11:06 UTC for [G0001](../../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace), the [joint Lehmer problem](../../../tasks/Yin_T_G0002_v1.md#contract) and [S20](../../../strategies/Yin_S_G0020.md#tower).
It supplies the finite evidence in the [project proof draft C933 v12](../../../claims/Yin_C_G0933_v12.md#finite).
We compute the angular changes of the dyadic vectors for
\[
 q_1=X^4+X+1,\qquad q_2=X^4+X^3+X^2+X+1
\]
and their product, check the transform against actual divisors of one integer polynomial, and minimize \(J(s_N(I)+\eta_N(q))\) over all eligible ideals under two explicit norm bounds.
Here \(D=N/4\), and \(J\) uses the \(D-1\) consecutive pairs of odd indices \(1,3,\ldots,N/2-1\).
See [the sign and ideal definitions](../../../claims/Yin_C_G0933_v11.md#statement) and [the transform and projection theorem](../../../claims/Yin_C_G0933_v12.md#statement).

<a id="files"></a>
## Program and inputs

[verify.py](verify.py) contains all input polynomials, conductors, prime labels for the polynomial example, norm bounds and numerical checks.
It generates the entire prime search from the bounds.
The recorded answers serve as comparisons after calculation.
All generation and checking take place in memory and the program prints the report only after the checks succeed.
There are no required output files or external data.

<a id="reproduction"></a>
## Reproducing the calculation

Run at the repository root with Python 3.10 or later for `int.bit_count`.

```text
python -B mathematics/computations/programs/Yin_J_G0209/verify.py
```

The authoring delegate ran this command with Python 3.13.15.
It uses only the standard library, no randomness and no floating-point arithmetic.
Explicit checks raise exceptions on failure.
The short deterministic calculation can be reproduced from the retained program alone.

<a id="indexing"></a>
### Coefficients and angular order

A polynomial over \(\mathbb F_2\) is encoded by the nonnegative integer with bit \(j\) equal to its coefficient of degree \(j\).
Multiplication uses shifts and exclusive or.
For cyclic products at size \(m=N\) or \(D\), reduce degrees modulo \(m\).
Each factor has degree less than \(m\), so a single fold suffices.
If the coefficient sum of \(x\) is one, \(x^m=1\) in this ring by successive squaring.
The verifier computes \(x^{m-1}\) and checks the inverse product.

For [formula (A)](../../../claims/Yin_C_G0933_v12.md#proof) the program removes the power of \(X\) but keeps the original degree for the constant term.
It substitutes \(Z+Z^{-1}\), takes the odd coefficient part of the resulting unit, divides that part by the unit as in [the coefficient calculation](../../../claims/Yin_C_G0933_v12.md#coefficients), and checks the equality of the odd part of \(L_r\) with \(L_r+L_r^2\).
It checks reflection and the denominator coefficients from (5).
In group order bit \(i\) belongs to the class of \(3^i\), with one coefficient for the pair of signs.
For \(A_j=S_N(1,3^j)\) and \(E=\sum_i e_iT^i\), the nonconstant term of (A) is \(E(T^{-1})A(T)\) modulo \(T^D-1\).
The angular position of \(3^i\) is \((b-1)/2\) for the representative \(0<b<N/2\) of its class.
All displayed strings read from left to right in increasing angular order.
The program masks off the extra comparison introduced by a right shift.
Projection pairs angular positions \(i,2D-1-i\) at level \(2N\).

<a id="arithmetic"></a>
### Exact signs and ideals

The [monogenic trace calculation](../../../claims/Yin_C_G0933_v9.md#proof) identifies the prime \((p,t_N-a)\) by the trace \(a\) of a root of order \(N\).
For a proposed label \(a\) the program generates \(v_0=2,\ v_1=a,\ v_{j+1}=av_j-v_{j-1}\bmod p\) and checks
\[
               v_D=0,\qquad v_{N/2}=-2,\qquad v_N=2 .
\]
Indeed \(v_j=z^j+z^{-j}\) for either root \(z\) of \(Z^2-aZ+1\).
The middle test forces \(z^{N/2}=-1\), hence exact order \(N\) in odd characteristic.
The verifier also checks that the \(D\) angular traces are distinct.
They exhaust the degree-one primes above \(p\) by [Sut21c U001, Theorem 6.14, p. 9](../../../audits/literature/Sut21c/Yin_U001.md#sut21c-u001), since \(t_N\) generates the integer ring and its minimal polynomial has degree \(D\).

At the prime with trace \(v_h\), row \(a'\) uses the residue \(1+v_{a'h}\).
For each prime the verifier checks that the powers \((1+v_b)^{(p-1)/2}\) for the angular representatives are all \(1\) or \(-1\), and records bit one for \(-1\).
This is Euler's criterion in [Mil96, version 4.03, VIII §5, p. 243, PDF p. 252](../../../literature/pdf/Mil96--v4.03.pdf#page=252).
The angular matrix has entry one for \(N<3(a'b\bmod N)<2N\) with the least nonnegative residue.
The program inverts the matrix by binary row operations and checks the inverse on every coordinate vector.

For the bounded searches the verifier also solves the cyclic equation \(c(T)=A(T)s(T^{-1})\) at the initial trace, with all coordinates in generator order.
Replacing the trace by \(v_{3^i}\) replaces \(c_j\) by \(c_{j+i}\), and hence \(s_j\) by \(s_{j-i}\), with indices modulo \(D\).
For every label it checks that this translated solution in angular order equals direct angular inversion of the character vector at that label.
For each minimizer it starts again from the minimizing trace and counts adjacent changes directly in the printed bit order.

<a id="outcome"></a>
## Results and limits

<a id="orbits"></a>
### Order seventeen

The reduction \(Z^8+Z^5+Z^4+Z^3+1\) has mask `0x139`.
The program verifies that multiplying by `0x1D7` gives \(\sum_{j=0}^{16} Z^j\) and that \(2\) has order eight modulo \(17\).
Thus the first polynomial is irreducible by the [Frobenius orbit argument](../../../claims/Yin_C_G0933_v12.md#finite).
In the resulting field of 256 elements, with \(\beta\) the class of \(Z\), the program evaluates \(q_i(\beta^j+\beta^{-j})\) for \(1\le j\le16\).
The vanishing exponent sets in order are
\[
  \{1,2,4,8,9,13,15,16\},\qquad \{3,5,6,7,10,11,12,14\}.
\]
It verifies the partition and each orbit, and checks [formula (1)](../../../claims/Yin_C_G0933_v12.md#coefficients) by field arithmetic for each orbit and every conductor in the table.
The root sum is periodic in the exponent modulo \(17\), so the verifier computes its seventeen values, then compares every representative coefficient with the binary ring calculation.
It checks additivity and the projections between successive rows.

| \(N\) | Changes for \(q_1\) | Changes for \(q_2\) | Changes for \(q_1q_2\) |
| ---: | ---: | ---: | ---: |
| 32 | 3 | 4 | 7 |
| 64 | 7 | 7 | 8 |
| 128 | 16 | 16 | 8 |
| 256 | 32 | 32 | 8 |
| 512 | 73 | 71 | 8 |
| 1024 | 129 | 129 | 8 |
| 2048 | 254 | 258 | 8 |
| 4096 | 490 | 490 | 8 |
| 8192 | 983 | 987 | 8 |
| 16384 | 2024 | 2018 | 8 |

The three vectors at \(N=128\) in the order of the columns are

```text
00001110101111110010010010101000
00000001101000010011101010010100
00001111000111100001111000111100
```

For the product at \(N=32\) the degree equals \(D\), so the entry 7 tests only the formal expression and the [complete unit lift](../../../claims/Yin_C_G0933_v12.md#complete).
Every other entry uses \(\deg q<D\).
For all 38 odd \(m\) from 3 to 77 and \(N=8,16,32,64,128,256\) the program compared the formal transform of \(1+\sum_{j=1}^{(m-1)/2}C_j\) modulo two with the bits \(\lfloor mb/N\rfloor\bmod2\).
All 228 comparisons agreed, including those outside the degree cutoff for the definition in v11.
At \(N=32\) it checked [projection (B)](../../../claims/Yin_C_G0933_v12.md#projection) from \(64\) for the 255 monic inputs of degrees zero through seven and [criterion (2)](../../../claims/Yin_C_G0933_v12.md#injectivity) for all 32640 unordered pairs including equal pairs.
The square test strips the power of \(X\) from the product and checks that every remaining exponent is even.
When the difference of signatures is constant, the verifier also checks that the constant is the parity of the stripped exponent.

<a id="polynomial"></a>
### An integer polynomial and its projections

Use [the fixed polynomial in v12](../../../claims/Yin_C_G0933_v12.md#polynomial),
\[
 P(z)=z^8-z^5-z^4-z^3+1,\qquad
 Q_1(X)=X^4-4X^2-X+1,\qquad Q_4(X)=X^4-4X^3+2X^2+3X-1 .
\]
The verifier expands \(z^4Q_1(z+z^{-1})\) over the integers and checks all nine coefficients against \(P\).
It checks both reductions modulo two, the six integer sign tests on \(Q_1\) and the computation of \(Q_4\).
For a monic quartic \(f\), multiplication of \(f(\sqrt{X+2})\) by \(f(-\sqrt{X+2})\) gives \(f^{(2)}(X)\).
Iterating from \(Q_4\) for \(\log_2 D\) steps and evaluating at zero gives \(\mathrm N_{K_N/\mathbb Q} Q_4(t_N)\), since the paired traces above \(t_{N/2}\) are opposite and \(t_4=0\).
The verifier checks the signed norm against the table, its absolute value against the product of the listed primes, primality by trial division through the integer square root, distinctness across all three levels and the congruence \(p\equiv\pm1\bmod4N\).
At each prime \(Q_4\) vanishes at the indicated label and at no other angular trace.
The [norm argument of v12](../../../claims/Yin_C_G0933_v12.md#polynomial) thus gives the entire divisor in each row.

| \(N\) | Signed norm | Labels \((p,a)\) | \(s_N(J_N)\) | Real negative bits |
| ---: | ---: | --- | --- | --- |
| 32 | \(-7297\) | \((7297,1770)\) | `00001010` | `11001000` |
| 64 | \(-45643777\) | \((45643777,13113325)\) | `1110101001011011` | `1111000111000000` |
| 128 | \(84691812974591\) | \((5119,2090),(16544601089,10046949646)\) | `11110001101111001101010010101000` | `11111111000000111111000000000000` |

For the real entries the program encloses \(2\cos(2\pi b/N)\) with integer endpoints on scale \(S=2^{90}\).
Starting from zero at conductor four, each upward step uses \(\pm\sqrt{2+x}\), with positive sign when the folded representative is below the quarter conductor and negative sign otherwise.
For endpoints \(l/S,h/S\) on the lower level the positive endpoints on scale \(S\) are
\[
        \lfloor\sqrt{(2S+l)S}\rfloor,\qquad
        1+\lfloor\sqrt{(2S+h)S}\rfloor .
\]
Negation reverses the endpoints.
Interval Horner evaluation takes the minimum and maximum of the four endpoint products and increases the common denominator by a factor \(S\) at each multiplication.
All resulting intervals excluded zero.

For every top level \(M=32,64,128\) and each \(N=M/2^j\ge32\), the program projects the labels by \(a\mapsto a^2-2\bmod p\) at each step and checks the corresponding powered trace polynomial \(Q_{4\cdot2^j}\).
At all six pairs it recomputes the ideal signatures by angular inversion and verifies that adding the real bits gives the predicted \(\eta_N(q_1)\).
At each descent it also checks both projections of bits directly, with \(g=4\) even.
The three unprojected ideal signatures have \(4,10,17\) changes and each unprojected real vector has three.

<a id="search"></a>
### Exhaustion of the two norm ranges

For \(N=128,256\) take \(B=2^{17},2^{24}\), respectively.
The verifier lists every integer \(p=4Nk\pm1\) with \(k\ge1\) and \(p\le B\), tests primality by trial division, and compares the entire sorted list of primes with a separate sieve through \(B\) filtered by the congruence.
It checks that the least prime squared exceeds \(B\).
Thus the [eligible nontrivial ideals of norm at most \(B\)](../../../claims/Yin_C_G0933_v12.md#cost) each consist of one degree-one prime.
Two distinct prime ideals over the same rational prime would already cost \(p^2>B\).

For each prime put \(\epsilon=1\) or \(-1\) according to its residue modulo \(N\).
The program searches for a trace by applying \(C_{(p-\epsilon)/N}\) to successive residues starting at three.
To compute \(C_j(x)\) by binary powering it keeps \(C_k(x),C_{k+1}(x)\) and uses
\[
          C_{2k}=C_k^2-2,\qquad C_{2k+1}=C_k C_{k+1}-X .
\]
The trial ends only with a trace passing \(C_D=0\) or an error.
Every prime yielded a trace and passed the full [order and coverage checks](#arithmetic).
This search for a starting trace imposes no extra restriction on the \(D\) labels subsequently tested.

| \(N\) | \(B\) | Least prime | Primes | Labels | Minima for \(q_1,q_2,X^4\) |
| ---: | ---: | ---: | ---: | ---: | --- |
| 128 | 131072 | 3583 | 100 | 3200 | \(6,6,6\) |
| 256 | 16777216 | 5119 | 4206 | 269184 | \(14,13,15\) |

All minimizing labels for \(J(s_N(I)+\eta_N(q))\) are listed below.
The control \(X^4\) has zero dyadic vector.

| \(N\) | \(q\) | Minimizing labels \((p,a)\) |
| ---: | --- | --- |
| 128 | \(q_1\) | \((51713,26312)\) |
| 128 | \(q_2\) | \((15359,12371),(70657,16987)\) |
| 128 | \(X^4\) | \((118273,14296),(118273,103977)\) |
| 256 | \(q_1\) | \((14054399,6565399)\) |
| 256 | \(q_2\) | \((1324033,532397)\) |
| 256 | \(X^4\) | \((13754369,2874745),(13754369,10879624),(14880769,2723),(14880769,14878046)\) |

All minima exceed four, excluding the required single-level signature with at most four real jumps in these ranges.
These exclusions do not control larger norms or give an asymptotic estimate.
The order-seventeen data alone do not prove divergence of angular variation.
A choice of bits supplies no simultaneous ideal assignment across conductors.
The polynomial check concerns a single fixed polynomial of positive measure.
All comparisons in the verifier are checks by the authoring delegate.
