---
author: Yin
---

# Coefficients of logarithmic derivatives for an omitted exponent

<a id="statement"></a>
## Question and scope

As a research delegate for Sheng Yin I developed these finite checks on 1 January 2027 UTC for [the elementary symmetric sums in C1027 v1](../../../claims/Yin_C_G1027_v1.md#statement) under [S93](../../../strategies/Yin_S_G0093.md#mechanism).
They test the two strict coefficient inequalities used to find zeros inside a disk.
For a series \(A(t)=1+\sum_{j\ge1}A_jt^j\) use
\[
 L_N(A)=[t^N]\frac{tA'(t)}{A(t)}
        =N A_N-\sum_{j=1}^{N-1} A_j L_{N-j}(A).
\]
The identity follows by multiplying by \(A\), so coefficients through index \(N\) suffice over any of the rings below.

For [fixed \(s\)](../../../claims/Yin_C_G1027_v1.md#fixed) take \(A=F_s\) with terms \((-1)^jt^{j(s+1)+j(j-1)/2}\) for \(j\ge0\).
For \(0\le s<50\) take \(N=12(s+1)+5\), with replacements \(N=19,44,78,114\) for \(s=0,1,5,8\), respectively.
Check \(1\le N\le25(s+1)\) and \(|L_N|>12N\) for every \(s\).

For [the fifth roots](../../../claims/Yin_C_G1027_v1.md#fifth) use the numerator \(A_\zeta(w,v)\) from [the block sum](../../../claims/Yin_C_G1027_v1.md#blocks) with period five.
For \(2\le h\le10\), take all \(1\le b<h\) with \(\gcd(b,h)=1\) and \(h\le6b\), and all \(0\le c<5\).
Set \(a=h-b\), \(J=30\) and substitute
\[
 \zeta=Q^b,\qquad w=t^b,\qquad v=Q^c t^a
 \quad\text{in }\mathbb Z[Q]/(Q^{5b}-1).
\]
Check that \(L_{Jb}\) is supported on multiples of \(b\) in the \(Q\) exponent.
Write the result as \(\sum_{i=0}^4 x_i Q^{bi}\).
For \(h>10\) the [coefficient reduction](../../../claims/Yin_C_G1027_v1.md#counts) requires just \(L_{10}\) of \(\sum_{j=0}^4(-t)^j Q^{j(j+1)/2}\) with \(Q^5=1\), after removing the factor \(b\).

In both calculations with fifth roots take \(S=5\sum_i x_i^2-(\sum_i x_i)^2\).
Check \(5^{2J} S>4D^2 6^{2J}\) with \(D=4(h+b)\) in the finite range and \((J,D)=(10,28)\) in the reduced calculation.

## Files

[check.py](check.py) contains the parameters, the expansions and the integer recurrence.
A triple \((d,e,x)\) denotes \(x t^d Q^e\).
The program multiplies by a binomial by adding a shifted copy with opposite sign, then reduces shifts modulo the order of \(Q\) during the recurrence.
The fixed \(s\) calculation uses order one.

<a id="run"></a>
## Reproduction

Run the following command at the repository root with Python 3 and the standard library.

~~~text
python -X utf8 -B mathematics/computations/programs/Yin_J_G0226/check.py
~~~

All inputs are in the script.
The only import is the integer greatest common divisor from the standard library.
The checks use exact integers, with no sampling, rounding, tolerance or external data.
The program prints its summary after completing every comparison and creates no files.

<a id="results"></a>
## Results and limits

My run of the command above gave the following output.

~~~text
fixed s cases 50
minimum (excess, s, N, coefficient) (18, 0, 19, 246)
large h vector [-159, 35, -30, 95, 55]
large h square sum 197264
small h cases 135
minimum (square sum, h, b, c) (32374516126, 2, 1, 1)
~~~

The excess is \(|L_N|-12N\).
The last minimum is taken over 27 coprime pairs and five residues per pair.
The program checks each inequality with its own degree bound.
These results cover the finite coefficients only.
The reasons that they force zeros, cover the required parameter ranges and imply a lower bound for the complete polynomial are in [C1027 v1](../../../claims/Yin_C_G1027_v1.md#conclusion).
The calculation does not locate the zeros among irreducible factors.
For an additional author-side check I computed each fixed \(s\) coefficient by formal series inversion and multiplication.
I also expanded \(w\,\partial_w A_\zeta/A_\zeta\) in two variables, using the coefficient formula following [C1027 v1, (18)](../../../claims/Yin_C_G1027_v1.md#fifth) with exact division by the \(w\)-degree after multiplication by \(Jb\).
These calculations agreed on all 50 coefficients, the vector for \(h>10\) and all 135 sums of squares.
The retained script supplies the reproducible integer checks used in the proof.

<a id="review"></a>
## Suggestions for two independent checks

One reviewer can reconstruct the analytic argument from the original symmetric sum and reproduce the command above.
In particular, check the last incomplete block, the parameter relation on each branch and the disjointness of the images of one disk.
For the fixed \(s\) coefficients an alternative calculation is to multiply \(tF_s'\) by \(\sum_{i=0}^N(1-F_s)^i\) modulo \(t^{N+1}\).

A second reviewer can reconstruct the finite inequalities separately from the formulas in C1027 v1.
For example, first compute \(w\,\partial_w A_\zeta/A_\zeta\) and \(v\,\partial_v A_\zeta/A_\zeta\) in two variables through \(w\)-degree \(J\), using \(\zeta^5=1\).
Combine the series with weights \(b,a\).
For \(L_{Jb}\) sum their combined coefficients at \(w^{J-a\ell}v^{b\ell}\) multiplied by \(\zeta^{c\ell}\) for \(0\le\ell\le\lfloor J/h\rfloor\).
This permits comparison with the four evaluations of each vector without using the script's substitution in one variable.
