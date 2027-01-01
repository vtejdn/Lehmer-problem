---
author: Yin
---

# Predictable lists at the boundaries of consecutive blocks

<a id="question"></a>
## Can the terminal equality force frequent visits to small lists?

On 1 January 2027 UTC a strategy delegate for Sheng Yin proposed this test under [the continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
I checked it against the [nearly full sign relations](../strategies/Yin_S_G0067.md#signs) and the [count of dependencies](../strategies/Yin_S_G0082.md#obstruction).
The issue concerns exact equalities before [taking the finite image](../strategies/Yin_S_G0018.md#integer-readings).
Could one bound the number of ways to divide a balanced relation by predicting the two partial sums at a positive fraction of the boundaries?

<a id="test"></a>
## Holding the original signs fixed

Suppose there is a sequence of Salem numbers \(\alpha\) of degrees \(d\) with \(\mu=\log\alpha\to0\).
Then \(d\to\infty\) by the coefficient bounds at bounded degree in [the minimum argument](../claims/Yin_C_G0933_v35.md#records).
Choose lengths \(n=kd\) sufficiently large that \(d\log(2n)/n=o((\mu/\log(1/\mu))^2)\).
In [C990 v11, (1) and (2)](../claims/Yin_C_G0990_v11.md#statement) take \(\lambda=\mu\) and \(\nu=0\).
There are at least \(2^n e^{-o(n)}\) sign relations with the same number \(h=o(n)\) of holes.
The number of possible supports is \(\binom nh=e^{o(n)}\), by the bound \((en/h)^h\) for \(h>0\) and the single choice for \(h=0\).
Thus on some fixed support \(T\) there are \(2^{|T|}e^{-o(n)}\) choices of signs with
\[
                   \sum_{i\in T}\sigma_i(1,\alpha^i)=0.
\]
Fix any one such \(\sigma\).
For each second choice, allowing the identical one, let \(U\subseteq T\) be the positions of agreement.
Adding and subtracting the two identities and dividing by two shows that both \(U\) and its complement in \(T\) give zero sums with the original signs.
This is the [sign reversal argument](../claims/Yin_C_G0933_v89.md#products) with the cardinality coordinate included.
The set \(U\) determines the other signing.

<a id="loss"></a>
## The cost of the predictions

For \(1\le j\le k\) put
\[
        c_j(U)=\alpha^{-jd}\sum_{i\in U,\ i<jd}\sigma_i\alpha^i.
\]
Fix \(0<\varepsilon,\delta<1\).
For each part allow a prescribed list of at most \(2^{(1-\varepsilon)d}\) values at the end of each block, chosen using the original relation and the choices strictly before that block.
Over all subsets \(U\) with independent fair inclusion, conditional on that past the current block gives distinct carries for all its subsets.
Indeed the difference of two choices would give a polynomial of degree less than \(d\) vanishing at \(\alpha\) after removing a common power.
For the complement the two carries add to the known carry of the entire support.

At most \(2h/(\varepsilon d)=o(k)\) blocks have fewer than \((1-\varepsilon/2)d\) occupied positions.
At any other block the conditional probability of hitting either list is at most \(2^{1-\varepsilon d/2}\).
Success on at least \(\delta k\) blocks requires success on at least \(\delta k/2\) of these latter blocks for large \(d\).
Successively conditioning at a specified set of those blocks and taking a union bound gives probability at most
\[
              2^k(2^{1-\varepsilon d/2})^{\delta k/2}
                        =e^{-\Omega_{\delta,\varepsilon}(n)} .
\]
This is too small to contain all the valid subsets, whose fraction is \(e^{-o(n)}\).
For any such prediction rule almost all valid subsets avoid this frequency of visits.
The order of choices matters since the lists cannot use future choices of the partition.

<a id="next"></a>
## What remains possible

This test assumes the shrinking Salem regime and does not produce such a sequence.
It leaves constraints involving both the past and the future.
For example, for independent fair binary words \(X,Y\) of length \(n=\lceil C d\log d\rceil\) on [small strict records](../claims/Yin_C_G0933_v35.md#records), ask whether their values coincide modulo \(2^{\lceil3\log_2(16n)\rceil}\mathbb Z[\alpha]\) with probability at most \((16n)^{-2d}\) for some absolute \(C>0\) and all large \(d\).
Such a bound would already force \(n\mu\ge d\log(16n)\) by [C1018 v1, (9)](../claims/Yin_C_G1018_v1.md#count) with alphabet size two.
Indeed exact equality implies modular equality and Cauchy–Schwarz bounds the probability of exact equality below by the reciprocal of the number of distinct values.
The proposed upper estimate on the same pair through all powers of two remains unproved.
