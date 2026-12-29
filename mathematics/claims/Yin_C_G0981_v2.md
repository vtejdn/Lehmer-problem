---
author: Yin
---

# Coupling the conjugates in alternating blocks with independent angles

<a id="statement"></a>
## A uniform estimate for arbitrary weights

On 29 December 2026 UTC I investigated [the angular cost of products](../strategies/Yin_S_G0059.md#selection) for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The strategy comparison suggested testing the first Fourier coefficient using disjoint three-cycles.
I use the full alternating action and pair sorted angles on each block.
This gives a comparison of the entire boundary logarithm with the [independent model](Yin_C_G0981_v1.md#statement).

Let \(L\) be a finite Galois extension of \(\mathbb Q\) in \(\mathbb C\), and \(y_i\) a finite list of algebraic units in \(L\) indexed by disjoint blocks \(B\) of sizes \(b_B\ge4\).
Within each block assume that distinct positions have nontorsion quotient and that the [absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) is \(h_B\in(0,1]\).
Assume every even permutation of each block is induced on the list by an automorphism of \(L\) fixing all entries outside that block.
On any designated block we may impose the further hypothesis that every inversion of an even number of entries is induced in the same way, without permuting the entries.

Use natural logarithms and probability arclength \(\nu\) on the unit circle.
For \(y\ne0\) put
\[
  L_y(z)=\log|z-y|-\log|1-yz|,\quad
  \Delta_B=h_B\log(2/h_B)+\frac{\log(2b_B)}{b_B}.
\]
Given real \(a_i\), set \(m_B=0\) on the designated blocks and \(m_B=b_B^{-1}\sum_{i\in B}a_i\) on the others.
Write \(c_i=a_i-m_B\) for \(i\in B\), and define
\[
  Z_\sigma(z)=\sum_B m_B\sum_{i\in B} L_{\sigma y_i}(z).
\]
There exist jointly distributed uniform automorphisms \(\sigma,\tau\) of \(L\) and independent uniform circle variables \(W_i\), with the whole list \(W\) independent of \(\sigma\), such that
\[
 \mathbb E\left\|\sum_i a_i L_{\tau y_i}-Z_\sigma-\sum_i c_i L_{W_i}\right\|_2^2
             \ll\sum_B\sqrt{\Delta_B}\sum_{i\in B} c_i^2 .                           \tag{1}
\]
The norm is in \(L^2(\nu)\), with almost everywhere boundary values.
We can use the same coupling for all lists of weights.
The part left unchanged by the permutations satisfies
\[
    \left(\mathbb E\|Z_\sigma\|_2^2\right)^{1/2}
                      \ll \sum_B\sqrt{\Delta_B}\left|\sum_{i\in B} a_i\right| .     \tag{2}
\]
The constants are absolute.
In particular there is no restriction on the number of blocks relative to their sizes.

<a id="phases"></a>
## Mean squared angular discrepancy in each block

Fix one block, writing \(b=b_B,\ h=h_B,\ \Delta=\Delta_B\).
Let \(\sigma\) be a uniform automorphism, \(u_i=\sigma y_i/|\sigma y_i|\) and \(S_j=b^{-1}\sum_{i\in B}u_i^j\).
Then
\[
       \mathbb E_\sigma |S_j|^2
                   \le 6 jh+3\log(2b)/b\qquad (j\ge1).                             \tag{3}
\]
Indeed take the subgroup of automorphisms acting by pure even permutations on this block and fixing the other entries.
Over its fixed field the orbit of \(y_i^j\) consists of all \(b\) distinct \(j\)-th powers, by transitivity and exclusion of torsion quotients.
The embeddings of that field are sampled uniformly by restriction, with each orbit transported by \(\sigma\).
Thus the [relative mean estimate (3)](Yin_C_G0904_v271.md#phases) at height \(jh\) proves (3).
Using also \(|S_j|\le1\) and summing to \(\lfloor1/h\rfloor\) and then beyond gives
\[
                        \sum_{j\ge1}\frac{\mathbb E_\sigma |S_j|^2}{j^2}\ll\Delta.  \tag{4}
\]

Write \(f_r(z)=\log|z-r|\) for \(r>0\).
The [logarithmic sine series](Yin_C_G0147_v16.md#sign) and the series of \(\log(1-z)\) give, in \(L^2(\nu)\),
\[
 f_r(e^{it})=\log^+r-\sum_{j\ge1}\frac{e^{-j|\log r|}}j\cos(jt).
\]
Since \(L_{rw}(z)=f_r(z\bar w)-f_r(zw)\) for \(|w|=1\), Parseval's identity gives
\[
 \|L_{rw}-L_w\|_2^2\ll|\log r|,\qquad
 \|L_w-L_{w'}\|_2^2\ll \operatorname{dist}(w,w')                                 \tag{5}
\]
with circle distance in turns for \(|w'|=1\).
Both follow from \(\sum_{j\ge1}\min(1,jx)^2/j^2\ll x\) for \(x\ge0\).
Also the squared norm of \(b^{-1}\sum_{i\in B} L_{u_i}\) is at most an absolute multiple of \(\sum_{j\ge1}|S_j|^2/j^2\).
As the \(y_i\) are units, \(\mathbb E_\sigma|\log|\sigma y_i||=2h\).
By (4), (5) and convexity of the squared norm we obtain
\[
           \mathbb E_\sigma\left\|\frac1b\sum_{i\in B}L_{\sigma y_i}\right\|_2^2
                           \ll\Delta .
\]
Summing by the triangle inequality in the product space gives (2).

<a id="matching"></a>
## Ordering the samples and correcting parity

Independently of \(\sigma\), sample independent uniform circle variables \(V_i\) for the block, and independently choose a uniform cut on the circle.
Starting at that cut, write the positions in turns of \(u_i,V_i\) in \([0,1)\).
Match the \(j\)-th ordered point of each list to the \(j\)-th of the other, breaking any ties among \(u_i\) by a fixed rule.
The mean absolute difference of matched coordinates is
\[
                    \int_0^1 |F(s)-G(s)|\,ds ,
\]
where \(F,G\) are the respective empirical distribution functions.
Indeed at any \(s\) the two initial sets of ranks are nested, so their difference in size counts the matched intervals crossing \(s\) up to endpoints.

For fixed \(s\) the mean square of \(F(s)-s\) over the cut is \(O(\sum_{j\ge1}|S_j|^2/j^2)\).
This follows by Parseval in the cut coordinate, since the nonconstant Fourier coefficients of an interval indicator have modulus at most \(1/(\pi |j|)\) and averaging its translates multiplies them by a phase mean up to conjugation.
For the independent list the mean square of \(G(s)-s\) is \(s(1-s)/b\).
By (4) and Cauchy–Schwarz the expected mean matching distance is \(O(\sqrt\Delta)\).

Regard the matching as a permutation \(\pi\) from the indices of \(V_i\) to the indices of \(u_i\).
If odd, interchange the matches at the first two ranks.
This adds at most \(2/b\) to the mean distance and leaves \(\pi\) even.
Condition on \(\sigma\), the cut, the ordered sample points without their indices and the original parity.
Given the ordered values the sample indices were uniformly permuted.
Thus given also the original parity, the corrected \(\pi\) is uniform on the alternating group.
The sample value \(w_j\) matched to each target index \(j\) is already determined by this conditioning, so \(V_i=w_{\pi(i)}\).
Set \(D_j=L_{\sigma y_j}-L_{w_j}\).
By (5), the mean radial estimate and the matching bound,
\[
                 \mathbb E\frac1b\sum_{j\in B}\|D_j\|_2^2\ll\sqrt\Delta .           \tag{6}
\]
Here \(h\le1\) gives \(h\ll\sqrt\Delta\).

<a id="coupling"></a>
## Centered errors and independent inversions

Perform the matching independently for each block given \(\sigma\).
For a designated block choose independent additional randomness, a uniform sign vector \((\epsilon_i)\) on that block of product one.
On the other blocks take all \(\epsilon_i=1\).
Set \(W_i=V_i^{\epsilon_i}\).
The \(W_i\) still have joint product law independent of \(\sigma\), because the signs were independent of the samples and inversion preserves uniform measure.
Choose an automorphism \(s\) realizing
\[
                       s y_i=y_{\pi(i)}^{\epsilon_i}
\]
for the block permutations taken together, and put \(\tau=\sigma s\).
Such \(s\) exist by composition, using first the inversions and then the permutations.
Use a fixed choice for each list of permutations and signs.
As the corrected permutations and signs have a joint law independent of \(\sigma\), \(\tau\) is uniform.

Since \(L_{1/y}=-L_y\), the expression inside the norm in (1) is the sum over blocks of
\[
                         \sum_{i\in B} c_i\epsilon_i D_{\pi(i)} .                   \tag{7}
\]
Use the above conditioning on all blocks, keeping the corrected permutations and extra signs random.
The block contributions are conditionally independent and have conditional mean zero.
Indeed the random signs in a designated block have mean zero and are pairwise independent, since there are at least four positions.
The conditional mean squared norm in that block is
\[
                        \left(\sum_{i\in B} c_i^2\right)\frac1b\sum_{j\in B}\|D_j\|_2^2.
\]
On every other block \(\sum_{i\in B}c_i=0\).
Here the conditional mean vanishes by transitivity.
Expanding the squared norm and using transitivity on ordered distinct pairs gives the conditional mean squared norm
\[
          \left(\sum_{i\in B} c_i^2\right)
                        \frac1{b-1}\sum_{j\in B}\|D_j-\bar D\|_2^2,
          \qquad \bar D=\frac1b\sum_{j\in B}D_j .
\]
For this transitivity one may correct parity on two unused positions.
Now sum the conditional second moments and apply (6) to obtain (1).

## Assessment history

### Decision coupling

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:16 |
| status | proved |
| reason | I accept the joint construction and (1) through (7). The correction of permutation parity is fixed by the conditioned data. The sampled angles are independent of the automorphism retaining the block means, while only marginal uniformity is needed for the automorphism transporting the full sum. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C981 v2 statement](#statement) | All finite lists, unit and action hypotheses, either block type, marginal and joint laws, common coupling for all real weights and absolute estimates (1)–(2). |
| argument | [Phase estimates](#phases) | Relative degrees, uniform restrictions, (3)–(5), radial error and the block average for (2). |
| argument | [Matching](#matching) | Ranks, cuts, discrepancy, ties, parity correction, conditional law and (6). |
| argument | [Coupling](#coupling) | Lift, marginal uniformity, independence from the first automorphism, (7), conditional independence and both second moments for (1). |
| dependency | [Smy08 height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height, unit specialization and multiplicities of embeddings. |
| dependency | [C904 v271 relative means](Yin_C_G0904_v271.md#phases) | Equation (3), its reflected mean proof and its application over the fixed field to every positive power. |
| dependency | [C933 v4 heights](Yin_C_G0933_v4.md#weights) | Product formula and place weights entering the relative estimate only. |
| dependency | [Mil22 field facts](../audits/literature/Mil22/readme.md#finite-splitting-field) | Recorded characteristic-zero separability and conjugate counts in the embedding argument. |
| dependency | [C147 v16 logarithm](Yin_C_G0147_v16.md#sign) | Radial damping and the square-integrable logarithmic sine series only. |
| support | [C981 v1 model](Yin_C_G0981_v1.md#statement) | Comparison only, with the same logarithm, probability arclength, independent angles and shared evaluation point. |
| review | [R2697](../audits/reviews/Yin_R_G2697_v1.md#finding) | Independent review of the phase and mean bounds, pairing, parity, even inversions and the joint error for arbitrary deterministic weights. |

## Current assessment

[Selected decision](#decision-coupling)
