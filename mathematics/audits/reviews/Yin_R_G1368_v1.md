---
author: Yin
---

# Independent review of short trace blocks for separated powers

<a id="finding"></a>
## Uniform block detection, the first index and the polylogarithmic prefix

A separate agent acting for Sheng Yin examined the three sections prepared for G0147 v115 and their fixed inputs on 2026-12-11 at 03:48 UTC.
The reviewer had previously reviewed the signed comparison and exterior reflection inputs in G0147 v95 and v107, took no part in developing the present argument, and received its fixed text without development dialogue, author explanations or previous findings on it.
The stated length and starting threshold give a discrepancy on every indicated block, uniformly as the largest exterior share \(A\) decreases.
The prime-weight and trace-prefix consequences follow with their stated additional hypotheses.

Reflection of an exterior root sends its modulus to its reciprocal and preserves its argument.
The positive-frequency Fourier coefficient of the centered log modulus bounds the absolute reflected trace by \(2nY_{mk}\) on a power column \(k\), including roots and poles of the shared cyclotomic correction.
Thus the difference between the true and reflected traces is exactly the exterior signed sum in (1).
In the smaller column the maximal rate falls short of \(\Lambda\) by at least \(EA(q-p)/x\ge\delta A\).
In the larger column every exponent below \(E\) loses at least \(Aq/x\ge uA\).
In the indicated rate interval, which lies at or above \(\Lambda/2\), only exponent \(E\) and shares \(s_i\ge A/2\) can occur.
There are at most \(2/A\) such roots with repetitions because the shares sum to one.
The midpoint of a longest component has distance at least \(bA/(1+2/A)\ge bA^2/3\) from all the rates, with an outside rate at least as far away as the adjacent interval endpoint.
There is always a retained maximal-rate term.
All retained terms have the same coefficient \(c_E\), the least retained rate \(\lambda\) is at least \(uA/2\), and all discarded rates lie below \(\lambda-cA^2\) for a uniform positive \(c\).
At an equal trace, keeping each discarded exterior term paired with its reflection gives a cost \(O(n\exp((\lambda-cA^2)n))\), by \(2\sinh t\le2t e^t\), \(k/x\le v\), \(\sum s_i=1\) and the row budget.
The retained negative exponentials cost \(O(h)\), and the two reflected errors cost \(O(nK)\), proving (2).

Write \(D(t)=\prod_i(1-t/z_i)\) and \(F_j=\sum_i z_i^{N+h-1-j}\).
The numerator of \(\sum_{j\ge0} F_j t^j\) over \(D(t)\) has degree less than \(h\), by summing the corresponding geometric series even if some bases coincide.
If the first \(h\) values have absolute value at most \(M\), each numerator coefficient is at most \(2^h M\).
The coefficient of \(D(t)^{-1}\) at \(l\) is bounded by \(\binom{l+h-1}{h-1}e^{-\lambda l}\) by expanding the product.
In the convolution for \(F_{N+h-1}=h\), all inverse-denominator indices are between \(N\) and \(N+h-1\).
There are at most \(h\) contributions, so division by \(h\) gives precisely the lower estimate (3).

For \(N\ge h\) the logarithmic loss in this estimate is \(O(A^{-1}\log(2+N))\).
At \(N_0=C_0 A^{-3}\log(2/A)\), the ratio \(A^3N_0/\log(2+N_0)\) has infimum over \(0<A\le1\) tending to infinity as \(C_0\to\infty\), since \(\log(2+N_0)\ll(1+\log C_0)\log(2/A)\).
The increase of \(N/\log(2+N)\) gives the same absorption by any required small multiple of \(A^2N\) throughout the asserted range.
Also \(AN\ge C_0\log(2+K)\), while \(\lambda h\le EA(q/x)(2/A)\le2Wv\).
Consequently the logarithm of the discarded exponential in (2) loses \(cA^2N\) against the leading \(\lambda N\) in (3), up to the absorbed polynomial factors and the bounded variation across the block.
The \(nK+h\) term is also smaller than (3), using \(\lambda\ge uA/2\) to absorb \(\log(2+K)\) and the same control of the combinatorial loss.
This contradiction to equality throughout the block works for \(K=0\) and \(h=1\) as well.
Since \(h\le\lceil2/A\rceil\), it gives the claimed witness without a bound on the parent norm or a primality assumption on the separated columns.

In the prime-weight regime a span below \(\delta x\) would put every selected prime in \(\ell\le\delta x+1\) consecutive integers ending at \(H\le vx+1\).
Taking \(\delta<u\) ensures that no selected prime divides \(\ell!\) for sufficiently large \(x\), so their product divides \(\binom H\ell\).
The upper estimate \(\ell\log(\mathrm eH/\ell)<\sigma x\) follows by choosing \(\delta\) sufficiently small, since \(\delta\log(1/\delta)\to0\).
The extreme primes therefore satisfy the block hypothesis.
At the first block witness at least one of the two extreme traces differs from the common parent trace.
Rounding up the starting threshold and adding the block length costs \(O(A^{-1}+1)\), absorbed by (4).

For \(1+K=o(x)\), the diameter bound and the stronger factorial-denominator condition of the synchronized discrepancy result both hold eventually, because the least prime is at least \(ux\).
Thus the nonzero same-sign first coefficients lie in a consecutive positive interval after taking absolute values, with length \(O(1+K)\).
Their binomial divisibility and the given prime weight imply \(\log H_0\ge c x/(1+K)-1\).
Summation of the full exterior differences and the reflected error gives (5) at any frequency.
Under \(A\ge a>0\), (4) bounds \(g\) by \(O_a(\log(2+K))\), so (5) at \(g\) gives a fixed power of \(2+K\) for the output trace divided by \(g\).
For \(1+K\le x^{1-\eta}\) the lower bound for \(\log H_0\) dominates the logarithm of that power uniformly.
The prime realizing \(H_0\) therefore gives (6) by the triangle inequality.
For a genuine dyadic row at \(m=1\) with bounded \(K\), this is an assertion about at least one of the original power sums at the finitely many possible orders \(g,2g\).

The integral coefficientwise power congruence persists under signed products, constant-one inversion and a logarithmic derivative multiplied by \(z\).
If \(2B_n+1<ux\) and the parent trace were inside \([-B_n,B_n]\), each congruent bounded output would have to equal that parent trace, contradicting the block witness.
When the parent trace lies outside the interval, all distances to the outputs are positive and lie in the interval of \(2B_n+1\) integers centered at its absolute value.
Each selected prime divides at least one entry and exceeds the interval length, proving the binomial divisibility in (7).
The elementary upper bound for the binomial then gives the claimed logarithmic lower bound at that witness.

For the final implication set \(N=\lceil c_2\log x/A\rceil\) with \(Wv c_2<\varepsilon/4\).
Under the contrary house assumption one has \(\log(2/A)=O(\log\log x)\), so choosing \(L\) large makes \(c_2 A^2\log x\) exceed the required multiple of \(\log(2/A)\).
Bounded \(K\) permits the remaining term in the block threshold for large \(x\).
The block lies in the tested prefix because its upper index is \(O(\log x/A)=O((\log x)^{3/2}/\sqrt{\log\log x})\).
On the block \(An\le c_2\log x+O(1)\), so the polynomial factors in (5) leave \(B_n\le x^{\varepsilon/2}\), and \(2B_n+1<ux\).
The lower bound in (7) grows at least as \(x^{1-\varepsilon/2}\) up to a fixed constant, whereas the prefix hypothesis and this bound on \(B_n\) give an upper bound \(x^{1-\varepsilon}+O(1)\) on the logarithm there.
This proves (8), and the exterior multiplicity conclusion follows because a list of shares at most \(A\) summing to one has at least \(1/A\) members.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Separated power traces](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Separated power traces](#finding) | [Short trace blocks](../../claims/Yin_C_G0147_v115.md#blocks) | Exterior rate isolation, reflected errors, reverse recurrence with varying \(h\), and threshold uniform in \(A,K,N\). |
| [Separated power traces](#finding) | [First discrepancy](../../claims/Yin_C_G0147_v115.md#first) | Prime span, from a separated pair to (4), first coefficient diameter, binomial growth and transfer to an original trace. |
| [Separated power traces](#finding) | [Polylogarithmic prefix](../../claims/Yin_C_G0147_v115.md#prefix) | Congruences at every witness, factorial condition, prefix cutoff, control of \(B_n\) and final share bound. |
| [Separated power traces](#finding) | [Signed comparison](../../claims/Yin_C_G0147_v95.md#primes) | Full signed powers, shared correction and centered output norms. |
| [Separated power traces](#finding) | [Reflected exterior sums](../../claims/Yin_C_G0147_v107.md#filter) | Centered Fourier coefficients and summation with the row budget and total exterior share. |
| [Separated power traces](#finding) | [Reverse power sums](../../claims/Yin_C_G0147_v104.md#filter) | Generating function, repeated bases and recovery of the exact value at exponent zero. |
| [Separated power traces](#finding) | [Synchronized coefficients](../../claims/Yin_C_G0147_v102.md#discrepancy) | Common first index, nonzero coefficients of one sign and binomial divisibility under the stronger diameter condition. |
| [Separated power traces](#finding) | [Full power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Modulo-prime congruence for full integral power lists and its preservation in signed formal logarithmic derivatives. |
