---
author: Yin
---
# An integer upper bound for weighted returns at Lehmer's number

<a id="statement"></a>
## Question and scope

The [scalar obstruction for G0001](../../../claims/Yin_C_G0917_v194.md#statement) needs an upper bound on the exponential integral at \(t=3/20\).
The [reduction to a finite comparison](../../../claims/Yin_C_G0917_v194.md#certificate) uses the positive exterior root \(\beta\) of
\[
 P(z)=z^{10}+z^9-z^7-z^6-z^5-z^4-z^3+z+1.
\]
It suffices to dominate the total weight of paths starting at zero and returning to zero after \(n\) steps \(x\mapsto\beta x+d\) by \(f_0(626/625)^n\).
For \(d=-2,-1,0,1,2\) the weights are \(b_d/3200\), where \((b_d)=(9,240,3200,240,9)\) in that order.
They need no probability normalization.

Take \(a=117628081825/10^{11}\), \(b=117628081826/10^{11}\), \(N=10000\) and \(M=12N\).
The two signs \(P(a)<0<P(b)\) locate \(\beta\) by the [unique exterior root property](../../../claims/Yin_C_G0345_v131.md#minus).
For a vector \(f\) indexed by \(0\le i<M\), define
\[
 \iota(j)=\begin{cases}j&j\ge0,\\-1-j&j<0,\end{cases}
 \qquad
 F(j)=\begin{cases}f_{\iota(j)}&\iota(j)<M,\\0&\iota(j)\ge M.\end{cases}
\]
Use the integer operator
\[
 (\mathcal T f)_i=
 \sum_{d=-2}^2 b_d
 \max_{\lfloor ai\rfloor+dN\le j\le\lfloor b(i+1)\rfloor+dN} F(j),
 \qquad j\in\mathbb Z\ \text{in each maximum}.
\]
The finite question is whether the constructed integer vector satisfies
\[
 f\ge0,\qquad f_0\ge1,\qquad
 625(\mathcal T f)_i\le626\cdot3200 f_i\quad(0\le i<M).                 \tag{1}
\]
With closed cells \([i/N,(i+1)/N]\) on the nonnegative axis, the starting indicator is supported at the left endpoint of cell zero.
For an image of either sign the signed cell index is the floor of \(N\) times the image.
Reflection of a negative cell gives \(\iota(j)=-1-j\), including at grid endpoints.
The [induction and escape estimate](../../../claims/Yin_C_G0917_v194.md#certificate) explain why (1) suffices even where \(f_i=0\).

<a id="programs"></a>
## Files

[certificate.py](certificate.py) contains the inputs, the generator, a direct verification of (1) and the rational comparisons in the proof.
All data are generated in memory from these fixed parameters.
The program needs no saved vector or output files.

* `check_constants` evaluates the polynomial at both endpoints, checks escape and the Fourier majorant, and verifies the rational estimates for the logarithms, the cutoff and the two continuation intervals in the [proof](../../../claims/Yin_C_G0917_v194.md#proof).
* `construct` starts with all entries \(10^9\) and makes 250 simultaneous updates \(f\gets\lceil\mathcal T f/3200\rceil\).
  It then makes two simultaneous updates \(f\gets\max(f,\lceil625\mathcal T f/(626\cdot3200)\rceil)\), componentwise.
  The routine checks the cell spans and uses moving maxima of pairs and triples in a reflected, zero-extended list.
* `verify` checks every entry and the initial indicator.
  It recomputes both signed endpoints for each of the five digits in every cell, takes floors by integer division, visits every intervening index and checks (1) directly.
  Its calculation uses neither the generator's windows nor its moving maxima.
  Only the resulting vector and the inequalities are needed, with no assumption that the iteration converges.

## Reproduction

Run from the repository root with Python 3.6 or later and the standard library.

```text
python -B mathematics/computations/programs/Yin_J_G0214/certificate.py
```

The generator and verifier use arbitrary-precision Python integers, and the scalar checks use exact fractions with integer or decimal-string inputs.
There are no floating-point comparisons, tolerances or random choices.
The verification raises an exception on failure even when Python assertions are disabled.
The script prints the summaries only after checking the vector and writes no files.

<a id="outcome"></a>
## Results and limits

On 2026-12-15T14:49 UTC the assigned research agent for Yin completed the calculation with Python 3.13.15 for the [individual Task](../../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) under the [joint contract](../../../tasks/Yin_T_G0002_v1.md#contract).
All rational checks and all 120000 cell inequalities succeeded.
The margin is \(626\cdot3200 f_i-625(\mathcal T f)_i\).

| Quantity | Exact value |
| --- | ---: |
| Positive entries | 113462 |
| Entries increased by the two final updates | 14, then 1 |
| \(f_0\) | 36670304066 |
| \(\max_i f_i\) | 36675283382 |
| \(\sum_i f_i\) | 13715629675092 |
| \(\sum_i(i+1)f_i\) | 62923434468034455 |
| Minimum margin | 0 |
| Minimum margin where \(f_i>0\) | 16075 |

The positive-entry count, both sums, the first entry, maximum and minimum margins agree with the same agent's earlier in-memory calculation using a separate implementation and integer verification.
These summaries help compare reconstructions.
The proof uses the full coordinate inequalities.

As controls, the agent also passed two integer lists of length \(M\) to the verifier with Python assertions disabled.
The zero vector failed the initial indicator check.
The vector with \(f_0=1\) and every other entry zero failed at cell \(8500\) with margin \(-150000\).
In that row the digit \(-1\) reaches signed cell \(-1\), which reflects to cell zero and contributes \(240\) to the integer operator.

The computation alone neither estimates a limiting derivative nor identifies a violating order for a given \(n\).
The [analytic argument](../../../claims/Yin_C_G0917_v194.md#proof) supplies the passage to all sufficiently large windows.
This is project computation evidence without independent review.
