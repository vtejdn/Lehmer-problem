---
author: Yin
---

# Comparing three algebraic polynomials with an analytic row at every embedding

<a id="statement"></a>
## A uniform estimate before fixing the coefficients of the relation

On 29 December 2026 UTC I continued the [rotation test](../strategies/Yin_S_G0057.md#rotations) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [comparison for a weighted sum](Yin_C_G0345_v1033.md#comparison) uses the first nonzero coefficient of each minor.
At a single embedding a nonzero algebraic integer may have very small modulus.
The pair with the smallest coefficient may also depend on the embedding.
We control the three negative logarithms before making this choice.

Let \(K\subset\mathbb C\) be any number field with integers \(\mathcal O_K\) and use \(\mathbb E\) for the mean over its embeddings.
Use the [logarithmic means](Yin_C_G0917_v20.md#determinant) \(m,h_s\), extending \(h_s\) to a row by taking the maximum over its entries at radius \(e^{-s}\) with probability arclength.
Write
\[
  x=(A,B,C)\in\mathcal O_K[z]^3,\quad
  aA=bB+cC,\quad a,b,c\in K^\times,\qquad
  A(0)=C(0)=1,\quad B=z^r+O(z^{r+1}),\quad r\ge0.
\]
Let \(M=\mathbb E\sum_j m(x_j^\sigma)\), where \(\sigma\) denotes the embedding.
This is nonnegative by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) applied after removing the initial monomial.
For \(t>0\) put \(\log^\pm t=\max(0,\pm\log t)\).

Take \(y=(1,F,G)\) with \(F,G\in\mathcal O_K[[z]]\) and \(a=bF+cG\).
Require \(G(0)=1,\ F=z^r+O(z^{r+1})\) and require both series at each embedding to be holomorphic on the unit disk with no zeros in the punctured disk.
Suppose
\[
          2r<J=\operatorname{ord}_0(AF-B)<\infty .
\]
Then, with absolute implied constants, for all \(s>0\),
\[
 \boxed{\quad
       \mathbb E\big(h_s(x^\sigma)+h_s(y^\sigma)\big)
                   \ll 1+M+\log^+(1/(Js)).
       \quad}                                                        \tag{1}
\]
All three minors \(E_{jk}=x_jy_k-x_ky_j\) for \(j<k\) have order \(J\).
For \(d_{jk}=[z^J]E_{jk}\) we have
\[
                   \mathbb E\big|\log|\sigma d_{jk}|\big|\ll 1+M.    \tag{2}
\]
If \(r>0\), without any comparison row we have
\[
        \mathbb E h_s(x^\sigma)\ll1+M+\log^+(1/(rs)),\qquad
        \mathbb E\big|\log|\sigma(b/a)|\big|\ll1+M.                 \tag{3}
\]
Consequently for bounded \(M\) and bounded field degree, among all triples of the stated normalization with nonproportional entries only finitely many projective relations \([a:b:c]\) are possible.

<a id="cross"></a>
## Comparing the three pairs on a smaller disk

The vector \((E_{23},-E_{13},E_{12})\) is proportional to \((a,-b,-c)\) over the Laurent series field, since both rows are annihilated by the latter vector and \(E_{12}\ne0\).
Thus the three minors have the same order and the same zeros in the disk, with all \(d_{jk}\) nonzero algebraic integers.
Set \((r_1,r_2,r_3)=(0,r,0)\), and let \(X_{jk},Y_{jk}\) be \(x_jy_k,x_ky_j\) divided by \(z^{r_j+r_k}\).
These have constants one.
Their difference has order \(J-r_j-r_k>J/2\) with coefficient \(d_{jk}\).
Write
\[
  W(s)=\mathbb E\sum_{j<k} h_s(X_{jk}^\sigma,Y_{jk}^\sigma),\qquad
  Z(s)=\mathbb E\sum_{\substack{0<|\alpha|<e^{-s}\\E_{12}^\sigma(\alpha)=0}}^{*}
                          \log(e^{-s}/|\alpha|),
\]
where the star counts distinct zeros.
Fix \(0<u\le1/(2J)\).
For \(0<s\le1/J\) we claim that
\[
 W(u+s)\le2(1+O(\eta)) Z(u+s/2)
          +C_\eta\big(1+M+\log(1/(Js))+\log(2+W(u+s))\big)             \tag{4}
\]
for every sufficiently small \(\eta>0\).

Here are the hypotheses for the [radial area estimate (10)–(12) of C917 v20](Yin_C_G0917_v20.md#radial).
Apply its [local three-pair inequality](Yin_C_G0917_v20.md#local) to both rows with columns scaled by \(a,-b,c\), respectively.
The third entry then equals the sum of the first two.
This uses the [area comparison for three fixed values](Yin_C_G0917_v20.md#ahlfors) with the choices \(0,\infty,1\) and \(0,\infty,-1\).
The three ratios do not see the column factors or removed monomials.
Row zeros away from zero have total averaged Jensen weight at most \(M\), since the second row has none there.
The determinant zeros off zero are precisely those in \(Z\), and the factor two in (4) comes from (9) of that local argument.

To work with open disk series, substitute \(\rho z\) in the two rows with \(\rho=e^{-u}\), dividing cross products by \((\rho z)^{r_j+r_k}\).
The [integration with holomorphic entries](Yin_C_G0345_v1024.md#comparison) applies since all resulting functions are holomorphic past the closed disk.
In the [center calculation](Yin_C_G0917_v20.md#center) the three pairs have unit constants, so no column factor is charged.
Their first entries have zeros covered by the same Jensen weights.
In the [deep disk estimate](Yin_C_G0917_v20.md#deep) each mean loss is at most the corresponding \(h_s\) for the dilated pair, again by the unit constant.
These are the only costs besides the order, the counted zeros and the logarithm in (4).
The two rows may be composed with a common power map as in that proof since the same local inequalities apply and the indicated Jensen weights are preserved at the outer boundary.
The dilation increases the depths in \(W,Z\) by \(u\), proving (4).

For each pair the algebraic norm gives \(\mathbb E\log|\sigma d_{jk}|\ge0\).
Apply Jensen to its difference, retaining the nonzero zeros with multiplicity as an upper bound on the distinct ones, and average the resulting three upper bounds.
This gives
\[
             Z(u+s/2)\le W(u+s/2)/3+\log2+J(u+s/2) .
\]
Choose \(\eta\) small and absorb the logarithm of \(2+W(u+s)\) into a small multiple of \(W(u+s)\) plus a constant.
This yields
\[
       W(u+s)\le\theta W(u+s/2)+O(1+M+\log(1/(Js))),\qquad 0<\theta<1.
\]
Iterate at \(s=u\).
The remainder tends to zero since it is at most \(\theta^l W(u)\) after \(l\) steps, with \(W(u)<\infty\) for the fixed input.
The errors sum to \(O(1+M+\log(1/(Ju)))\).
Thus, by varying \(u\) and using monotonicity of the circular means,
\[
               W(s)\ll1+M+\log^+(1/(Js))\qquad(s>0).                \tag{5}
\]

<a id="rows"></a>
## Recovering the row heights

For each embedding and pair, Jensen on the difference at depth \(1/J\) gives
\[
       \log|\sigma d_{jk}|\le h_{1/J}(X_{jk}^\sigma,Y_{jk}^\sigma)
                                         +1+\log2 .
\]
The right side is positive.
Thus (5) bounds \(\mathbb E\log^+|\sigma d_{jk}|\) by \(O(1+M)\).
The norm then gives the same bound on \(\mathbb E\log^-|\sigma d_{jk}|\), proving (2).
In particular
\[
      \mathbb E\log\min_{j<k}|\sigma d_{jk}|\ge
                 -\sum_{j<k}\mathbb E\log^-|\sigma d_{jk}|\ge -C_0(1+M).
\]

Use the following variation on the [product inequality of C917 v64](Yin_C_G0917_v64.md#separate).
At a point put \(H_x=\max_j|x_j|,\ H_y=\max_j|y_j|\) and \(M_{jk}=\max(|x_jy_k|,|x_ky_j|)\).
Even without a sum relation we have
\[
             \prod_{j<k}M_{jk}\ge
                    H_x H_y\min_{j<k}|E_{jk}|^2/4.                   \tag{6}
\]
If the maxima occur on distinct indices, one factor is \(H_xH_y\) and each other factor is at least half the modulus of its minor.
If both occur at \(l\), the two factors involving \(l\) have product at least \(H_xH_y M_{jk}\) for the other indices \(j,k\), by taking the two possible cross terms.

At a fixed embedding the minor of smallest leading modulus has smallest modulus at every point by proportionality.
For \(s\le1/J\) its circular mean logarithm is at least \(\log\min_{j<k}|\sigma d_{jk}|-1\).
Integrate (6) in logarithms, observing that restoring the monomial factors in the cross products only decreases their means.
Using (2) and (5) gives (1) on this range, and monotonicity extends it to larger \(s\).

<a id="delay"></a>
## Positive order and the choices of scalars

Suppose \(r>0\).
Then \(a=c\) and \(A-C=\kappa B\) for \(\kappa=b/a\in\mathcal O_K\setminus\{0\}\), by the first coefficient at \(r\).
Apply the [same radial estimate](Yin_C_G0917_v20.md#radial) to the single pair \((A,C)\) at order \(r\).
The first alternative in (10) holds.
By [the three-value bound (7)](Yin_C_G0917_v20.md#ahlfors), (11) holds with determinant coefficient zero, since all preimages of \(0,\infty,1\) for \(C/A\) off zero are counted by the zeros of \(C,A,B\), respectively.
No cost for \(\kappa\) occurs, as only the zeros of \(B\) are used and \(A,C\) have constant one.
The three Jensen weights have sum at most \(M\) after averaging.
Thus absorption of the logarithm in (12), then monotonicity, give
\[
           \mathbb E h_s(A^\sigma,C^\sigma)\ll1+M+\log^+(1/(rs)).
\]
Jensen on \(A-C\) at depth \(1/r\) gives the bound on \(\kappa\) in (3) just as for (2).
Since \(|B^\sigma|\le2\max(|A^\sigma|,|C^\sigma|)/|\sigma\kappa|\), this proves (3).

For \(r=0\) the relation gives \(a=b+c\).
If the entries are not proportional, comparison with \(y=(1,1,1)\) has finite positive order.
The three coefficients in (2) determine the projective relation by the cross product.
For \(r>0\) only \(\kappa\) is needed.
In either case bounded degree and bounded \(M\) bound the moduli of all conjugates of the relevant algebraic integers.
Only finitely many monic minimal polynomials are possible by the elementary symmetric expressions for their integer coefficients.
This proves finiteness.
The estimates (1)–(3) themselves have no field degree factor.

## Assessment history

### Decision embeddings

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:26 |
| status | proved |
| reason | I accept the bounds with absolute constants. Averaging the three negative parts separately controls the pair chosen at each embedding, and dilation makes the contraction independent of boundary growth. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All normalizations, quantifiers, (1)–(3), minor orders and projective finiteness. |
| argument | [Cross products](#cross) | Proportionality, weighted rows, unweighted pairs, dilation, (4), norm averaging, iteration and (5). |
| argument | [Rows](#rows) | Both logarithmic parts, embedding-dependent minimum, both cases of (6), integration and all depths. |
| argument | [Positive order](#delay) | Single pair, coefficient bound, recovery of the third entry and finiteness in both order cases. |
| dependency | [Holomorphic entries](Yin_C_G0345_v1024.md#comparison) | Extension of radial integration to holomorphic rows, zero costs, majorants and central terms. |
| dependency | [Radial means](Yin_C_G0917_v20.md#determinant) | Pair means, centered Jensen and both zero counts in (4). |
| dependency | [Three values](Yin_C_G0917_v20.md#ahlfors) | (6)–(7), metric, multiplicities, atoms and the two fixed triples. |
| dependency | [Local areas](Yin_C_G0917_v20.md#local) | Sum relations, disk potentials and two determinant counts in (8)–(9). |
| dependency | [Radial estimate](Yin_C_G0917_v20.md#radial) | First alternative in (10), determinant coefficients two and zero in (11)–(12). |
| dependency | [Center](Yin_C_G0917_v20.md#center) | (13)–(14), common atoms, power substitution and return to the original depths. |
| dependency | [Disk averages](Yin_C_G0917_v20.md#averaging) | (15)–(16), positive integration and the limiting factors. |
| dependency | [Deep disks](Yin_C_G0917_v20.md#deep) | Majorants, (17), loss, exceptional centers and integrable area decay. |
| dependency | [Centered formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), initial monomials, multiplicity and circle zeros. |
| review | [R2634](../audits/reviews/Yin_R_G2634_v1.md#finding) | Isolated independent review of the analytic comparison, embedding averages, positive order and finite projective choices. |

## Current assessment

[Selected decision](#decision-embeddings)
