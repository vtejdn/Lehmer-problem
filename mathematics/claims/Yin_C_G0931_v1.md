---
author: Yin
---

# Cyclotomic padding on every dyadic Fourier grid and the cost of separating the rectangle legs

A research delegate for Yin developed this proof draft as a project deduction on 2026-12-15 UTC for [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) under the [joint Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [proposed test in S18](../strategies/Yin_S_G0018.md#next-step) expects cyclotomic padding to remove enough Fourier rows to distinguish a reducible input from a Salem minimum.
We test the complete coefficient vector, compare two inputs of the same degree, and keep track of which tensor carries each price.

<a id="statement"></a>
## Fourier row ranks and the three placements of the bridge

Let \(N=2^a\) with \(a\) a nonnegative integer, \(\epsilon\in\{1,-1\}\) and \(X_\epsilon=\{t:t^N=\epsilon\}\).
The unit assertion includes \(N=1,2\), and we take \(a\ge2\) in the matrix constructions.
Write \(m\) for [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For \(Q\in\mathbb Z[z]\) put
\[
 E=(t^k)_{t\in X_\epsilon,\,0\le k<N},\qquad
 c=(1+i)^{-a},\qquad U=cE,\qquad
 W_Q=\operatorname{diag}(Q(t))U.
\]
Write \(\Delta_p Q=Q(z^p)-Q(z)^p=pR_p\) for a prime \(p\).
For an \(N\times N\) matrix \(M\), the rectangle tensor \(C_M\) has entry \(M_{xy}\) at \((x,y,x,y)\) and zero elsewhere.
Its two copies of \(x\) occupy the left corners and its two copies of \(y\) the right corners of a rectangle of height \(L>0\) and width one, with indices listed across the top and then across the bottom.

1. If \(C\) is a product of cyclotomic polynomials each of whose orders has at least two distinct odd prime factors, then \(C(t)\) is an algebraic unit for every root of unity of dyadic order, including one.
   Multiplication by \(C\) preserves the vanishing rows of \(W_Q\) on both grids for every \(N\), also over every odd residue characteristic.
   For a nonzero probe it preserves the geometric rectangle price by invertible maps at individual sites and the finite-place entry norms and local values [in the split coordinates](#padding).
2. There are monic reciprocal integer polynomials \(A,B\) of the same degree \(d\to\infty\), with \(A\) a Salem minimum and \(B\) a Salem minimum times a nonconstant cyclotomic product as in part 1.
   Both measures tend to \(\ln 2\) from below.
   For both signs, every dyadic \(N\ge4\) and every odd prime \(p\), all four matrices \(W_A,W_B,W_{\Delta_p A},W_{\Delta_p B}\) have rank \(N\) in characteristic zero.
   Their rectangle tensors are equivalent by invertible maps on individual legs.
   Their [coefficient and entry norms](#controls) need not agree.
3. At \(2d\le N<4d\) and \(L=3/\sqrt{\log_2 N}\), the split matrices of part 2 attain the character-table price for the functional of Ope26o.
   In the [specified Gaussian power bases](#coordinates), the corresponding normalized operators have the same complex singular values as before, but their rectangle prices are at most \((1+L)\ln N+o(1)\), for each fixed \(p\) in the difference case.
   The character-table price exceeds \((1+L)\ln N\) by a quantity tending to \(9\ln 2/2\).
4. For the [bridge of Ope26k](#bridge), designating both left and both right legs of any nonzero \(C_M\) of this format gives a strictly negative right side for every \(g,\lambda>0\).
   The loss parameter is zero for a full-rank two-point matrix moved apart horizontally.
   Moving only the two upper corners of a full-rank rectangle gives a loss parameter at most \((L+\sqrt{1+L^2}-1)\ln N\).

The [denominator calculation](#denominator) also gives the exact detection cost on the one-prime rational controls.
The arithmetic assertions are independent of tensor comparison theorems.
The price and bridge assertions are implications of the [specified functional properties](#prices) and the displayed source formulas, with [source scope and limits](#scope) below.
No equality between two separately constructed spectral functionals is assumed.

<a id="argument"></a>
## The coefficient action, the two signs and full powers

Take \(\zeta_r=\exp(2\pi i/r)\), \(\rho=1\) for the positive sign and \(\rho=\zeta_{2N}\) for the negative sign.
Order the rows by \(t_j=\rho\zeta_N^j\), \(0\le j<N\).
Then \(E=F_N\operatorname{diag}(\rho^k)\) for \(F_N=(\zeta_N^{jk})_{j,k}\).
Write \(M_Q\) for multiplication by \(Q\) in the basis \(1,z,\ldots,z^{N-1}\) modulo \(z^N-\epsilon\), acting on columns.
Evaluation of a product gives
\[
 EM_Q=D_QE,\qquad W_Q=UM_Q=D_QU,\qquad
 D_Q=\operatorname{diag}(Q(t_j)).
 \tag{1}
\]
The inverse of \(E\) has entries \(N^{-1}t_j^{-k}\) in position \((k,j)\), by summing the geometric series.
In particular \(U\) is unitary at infinity.
In characteristic zero, or over a splitting field in odd characteristic,
\[
 \operatorname{rank}W_Q=N-\deg\gcd(Q,z^N-\epsilon)
\]
because the grid polynomial has simple roots.
For the complex operator and the coefficient vector \(\bar q\) of the remainder of \(Q\),
\[
 \|W_Q\|_{\rm op}=\max_j|Q(t_j)|,\qquad
 \|W_Q\|_{\rm HS}^2=\sum_j|Q(t_j)|^2=N\|\bar q\|_2^2.
 \tag{2}
\]
These are operator and entry norms of \(W_Q\).
The diagonal operator represented by \(C_{W_Q}\) has the same Euclidean entry norm, but its operator norm is \(\max_j |Q(t_j)|/\sqrt N\).
For \(d=\deg Q<N\), the first column \(U\bar q\) recovers the entire coefficient list by \(U^{-1}\).
On monic reciprocal inputs of even degree \(d\) and constant one this has rational observation rank \(d/2\) when the field coordinates are retained, in the sense of [C910 v16](Yin_C_G0910_v16.md#observations).

For odd \(p\), substitution \(S_p:z^k\mapsto z^{pk}\) modulo \(z^N-\epsilon\) sends the \(k\)-th basis vector to \(\epsilon^{\lfloor pk/N\rfloor}\) times the vector of index \(pk\bmod N\).
This is an algebra automorphism since \(\epsilon^p=\epsilon\) and multiplication by \(p\) permutes the indices.
With \((\Pi_p v)_j=v_{\sigma_p(j)}\), we have
\[
 \sigma_p(j)=
 \begin{cases}
 pj\bmod N&(\epsilon=1),\\
 (pj+(p-1)/2)\bmod N&(\epsilon=-1),
 \end{cases}
 \quad US_p=\Pi_pU,\quad M_{Q(z^p)}=S_pM_QS_p^{-1}.
\]
Indeed \(t_j^p=t_{\sigma_p(j)}\).
More generally, on a rotated grid \(\rho\mu_N\) powering samples \(Q\) on \(\rho^p\mu_N\) with index \(pj\bmod N\).
For \(p=2\) the image of \(X_\epsilon\) consists of the \(N/2\) solutions of \(w^{N/2}=\epsilon\), each with two preimages.
In particular the negative sign stays negative at half the length.
For \(N=2n\) the primitive orbit of order \(2n\) used in [C147 v202](Yin_C_G0147_v202.md#equivalence) has length \(n\) and solves \(w^n=-1\).
The negative grid of length \(N\) has order \(2N\).

In \(\mathbb F_p[z]\) the \(p\)-th power map sends \(Q(z)\) to \(Q(z^p)\), so \(R_p\in\mathbb Z[z]\).
For odd \(p\), (1) gives
\[
 W_{\Delta_p Q}=(D_{Q(z^p)}-D_Q^p)U=p\,UM_{R_p},\qquad
 p\,U\overline{r_p}=\Pi_p v-c^{1-p}v^{\odot p},\quad v=U\bar q,
 \tag{3}
\]
where \(\overline{r_p}\) denotes the remainder vector and \(\odot p\) means coordinatewise powering.
The factor \(c^{1-p}\) accounts for \(v_j=cQ(t_j)\).
In particular the integral numerator gives zero upon reduction at \(p\), since \(c\) is a unit there.
No rank statement about \(R_p\bmod p\) follows.

For a monic polynomial \(P\) of degree \(d\) let \(P_{[b]}\) have the \(b\)-th powers of its roots with full multiplicities, for any integer \(b\ge1\).
Factoring each root term and using \(\prod_{\omega^b=1}\omega=(-1)^{b-1}\) gives
\[
 \prod_{\omega^b=1}P(\omega z)=(-1)^{(b-1)d}P_{[b]}(z^b).
 \tag{4}
\]
Thus for even \(d\) we obtain \(P(z)P(-z)=P_{[2]}(z^2)\).
This product of rotated values differs from the subtraction in (3).

<a id="padding"></a>
## Units at every dyadic order

Let \(t\) have order \(2^j\), \(j\ge0\), and let \(m_0\) have at least two distinct odd prime factors.
Neither order can be the other times a prime power.
The [cyclotomic resultant formula](../audits/literature/Lou97/Yin_U001.md#lou97-u001) gives
\[
 |\operatorname{Res}(\Phi_{2^j},\Phi_{m_0})|=1.
\]
We use the theorem on [printed p. 75](../literature/pdf/Lou97.pdf#page=1) for unequal orders greater than one, with reversal allowed in absolute value, and \(\Phi_{m_0}(1)=1\) from [Lemma 1, p. 76](../literature/pdf/Lou97.pdf#page=2) when \(j=0\).
Only the unit case is needed.
Each factor in the product over primitive \(2^j\)-th roots is an algebraic integer, hence a unit because their product is a unit.
It follows for every \(C\) in part 1 that \(C(t)\) is a unit and
\[
 |\det M_C|=\left|\prod_{t\in X_\epsilon}C(t)\right|=1.
\]
Here (1) diagonalizes \(M_C\), which has integer entries.
In particular its inverse has integer entries.

On the split grid \(W_{QC}=D_CW_Q\).
The diagonal multiplier acts on a single row leg of \(C_{W_Q}\), with inverse at the same site.
This preserves any price monotone under restriction and the zero rows over every odd residue characteristic, since the roots remain distinct there and the units remain nonzero.
At every finite place both maps have operator norm one for the maximum norm, so they also preserve the maximum entry norm and any local value monotone under such maps, as in [Ope26k A.1(2), p. 6](../literature/pdf/Ope26k.pdf#page=6).
The comparison is at the same \(N\) and for the same seed before and after multiplication.
It gives no equality of archimedean norms, nor a unit multiplier for the whole Frobenius difference.
Indeed
\[
 \Delta_p(QC)=C(z^p)\Delta_p Q+Q(z)^p\Delta_p C.
\]

In the [finite tests of C147 v125](Yin_C_G0147_v125.md#tests), every added order is \(U_i\) or \(2V_i\) with at least two distinct odd primes exceeding the cutoff \(H\).
For \(1\le b\le H\), powering preserves \(U_i\) and takes \(2V_i\) to \(2V_i\) or \(V_i\).
The condition on the odd parts therefore persists.
The unit conclusion now holds for all dyadic grid lengths simultaneously, even those exceeding \(H\).

<a id="controls"></a>
## An irreducible and a reducible input at one degree

Let \(K\to\infty\) through multiples of \(\operatorname{lcm}(1,\ldots,128)\).
For \(h=K,9K\) put \(L_h=\operatorname{lcm}(1,\ldots,120(h+1))\).
Choose one prime \(\ell>\max(9K,\exp(K^2))\) congruent to one modulo \(L_{9K}\).
The [prime selection and Salem construction of C147 v64](Yin_C_G0147_v64.md#salem) allow arbitrarily large such primes.
There the optional padding budget can be taken to be zero.
Both \(K\) and \(9K\) meet the divisibility condition, and \(L_K\mid L_{9K}\), so the construction applies to the same \(\ell\) for both values of \(h\).

Write
\[
 \begin{split}
 Q_{h,\ell}(z)&=(1+z^{\ell+2}-2z^{\ell+1})
                  \sum_{j=0}^{h-1}z^{j\ell}-2z,\\
 A&=Q_{9K,\ell},\qquad B=Q_{K,\ell}\Phi_{15}(z^{K\ell}).
 \end{split}                                                    \tag{5}
\]
We use precisely the conclusion there that \(Q_{h,\ell}\) is a Salem minimum of degree \(h\ell+2\), with all power degrees preserved and exterior root between the multinacci root \(\theta_{\ell+1}\to2\) and \(2\).
Every root of \(\Phi_{15}(z^{K\ell})\) has order \(r\) with \(r/\gcd(r,K\ell)=15\), hence with odd factors \(3,5\).
Conversely all primitive roots of each such order occur, each once by simplicity.
This gives a cyclotomic product of degree \(8K\ell\) as in part 1.
Thus \(d=9K\ell+2\) for both inputs, and the padding contributes zero to \(m(B)\).
In the [dyadic first-entry convention](Yin_C_G0147_v200.md#window), \(b\) is the least power of two with \(b\,m(P)\ge u\) for the input \(P\).
Eventually both measures lie in \([1/2,1)\), so both inputs in (5) first enter at \(b=1\) for \(u=1/2\).
This tests the proposed filter in a fixed window without realizing a sequence of unbounded first-entry exponents.
The measures need not be equal.

Neither input vanishes at any dyadic root of unity.
Moreover \(A(1)=B(1)=-2\), since \(\Phi_{15}(1)=1\).
In residue characteristic two every dyadic root of unity reduces to one, so for \(Q=A,B\) and every \(t\in X_\epsilon\), \(Q(t)\) is nonzero and is a nonunit above two.
For odd \(p\) the map \(t\mapsto t^p\) induces a field automorphism of \(\mathbb Q(t)\).
For order one or two this is immediate, and for order \(r\ge4\) the primitive dyadic roots have minimal polynomial \(z^{r/2}+1\), as verified [below](#coordinates).
If \(Q(t^p)=Q(t)^p\), iterating this automorphism to its finite order \(j\) gives \(Q(t)^{p^j-1}=1\), contradicting noninvertibility above two.
Hence \(\Delta_p Q\) has no zero on either grid.
This proves part 2 by (1), since every nonzero row weight can be removed by scaling one leg.
For fixed inputs, \(N\) and \(p\), all four matrices retain full rank at every odd certificate prime outside the finite set dividing the absolute field norms of their nonzero determinants after clearing dyadic denominators.
This assertion does not include reduction of the numerator at its own prime.

The three strings of exponents \(j\ell\), \((j+1)\ell+2\), \((j+1)\ell+1\) for \(0\le j<h\) and the extra exponent \(1\) are disjoint because \(\ell>2\).
Thus the squared coefficient norm of \(Q_{h,\ell}\) is \(6h+4\).
The coefficients \(b_j\) of \(\Phi_{15}\), in ascending order, are
\[
 (1,-1,0,1,-1,1,0,-1,1),
 \qquad \sum b_j^2=7,\qquad \sum_{j=0}^7 b_jb_{j+1}=-4.
\]
The list follows by multiplying by \((1-z^3)(1-z^5)\) to obtain \((1-z)(1-z^{15})\).
Two successive copies of \(Q_{K,\ell}\) shifted by \(K\ell\) overlap in their nonzero coefficients only at the translated exponent \(K\ell+1\), with coefficient \(-2\) on both sides.
Nonadjacent copies are disjoint.
Consequently
\[
 \|A\|_{\rm coeff,2}^2=54K+4,\qquad
 \|B\|_{\rm coeff,2}^2=7(6K+4)+2\cdot4(-4)=42K-4.
 \tag{6}
\]
In (2) for \(N>d\) these give different squared Hilbert–Schmidt norms after multiplication by \(N\).
Even the operator norm of \(W_Q\) is at least \(\|Q\|_{\rm coeff,2}\) by (2).
A bounded positive measure window alone supplies no uniform operator norm bound for this family.

<a id="denominator"></a>
## The one-prime-denominator control

For this control extend the matrix notation and the definition of \(\Delta_p\) to rational polynomials.
Take the actual trace perturbation in [C910 v6](Yin_C_G0910_v6.md#amplification) with the [last coefficient choice of C910 v5](Yin_C_G0910_v5.md#arithmetic).
For \(P=z^hT(z+z^{-1})\) of degree \(2h\), the trace constant has valuation \(-J<0\) at the prescribed prime \(q\), and all other coefficients have strictly greater valuation.
Consequently \(q^JP\) is integral and equals a nonzero multiple of \(z^h\) modulo \(q\).
For each \(b\ge1\) multiply each factor on the left of (4) by \(q^J\) and reduce at a place above \(q\).
The product becomes a nonzero multiple of \(z^{bh}\), since the root-of-unity factors are units even when \(q\mid b\).
Comparing coefficients of \(z^{bk}\) gives \(q^{bJ}P_{[b]}(z)\) integral at that place and congruent to a nonzero multiple of \(z^h\).

With \(Q=P_{[b]}\) and \(|q|_v=q^{-1}\), this yields at every place \(v\mid q\)
\[
 |Q(t)|_v=q^{bJ},\qquad |\Delta_pQ(t)|_v=q^{pbJ}
 \quad(t\in X_\epsilon).
\]
Indeed \(t^p\) is a unit too, and the two terms in the difference have unequal norms.
The entry norms of \(D_QE\) and \(D_{\Delta_pQ}E\) are exactly these values, also for \(q=2\).
Using \(U\) multiplies them by \(|c|_v\).
In particular the unnormalized log norm for the input is \(bJ\ln q\ge\ln q\).
This includes first entry into \([u,2u)\) for any fixed \(u>0\) along the [shrinking rational sequence](Yin_C_G0910_v6.md#range).
Indeed if \(0<\mu=m(P)<u\) for the monic rational input, the least power of two \(b\) with \(b\mu\ge u\) satisfies \(b\mu/2<u\), hence \(m(P_{[b]})=b\mu\in[u,2u)\) by the root formula.
To check the other primes, take the determinant of multiplication by \(P(x)\) in the power basis modulo \(x^b-y\) over \(\mathbb Z[1/q][y]\).
At \(y=z^b\) for an indeterminate \(z\), evaluation at the distinct \(\omega z\) diagonalizes this multiplication over a splitting field, so the determinant is the left side of (4).
Thus \(P_{[b]}\) has coefficients in \(\mathbb Z[1/q]\).
The congruence gives exact denominator \(q^{bJ}\), so clearing to a primitive integral polynomial adds \(bJ\ln q\) to the measure.
This detection uses the strict valuation condition on the coefficients.
The [observation threshold of C910 v16](Yin_C_G0910_v16.md#statement) alone is a statement about recovering the polynomial and does not give these entry norms.

<a id="coordinates"></a>
## Fourier evaluation over the Gaussian rationals

Write \(F=\mathbb Q(i)\).
For a dyadic order \(r\ge4\), the monic polynomial \((1+z)^{r/2}+1\) reduces to \(z^{r/2}\) modulo two and has constant term two.
[Conrad, Theorem 4.1, pp. 3–4](../audits/literature/Con26d/Yin_U001.md#con26d-u001) gives irreducibility over \(\mathbb Q\) by the [monic Eisenstein criterion](../literature/pdf/Con26d--author.pdf#page=3).
Thus \(z^{r/2}+1\) is the minimal polynomial of a primitive \(r\)-th root.
Since that field contains \(i\), its degree over \(F\) is \(r/4\).
The full matrices \(E\) require degree \(N/4\) over \(F\) on the positive grid and \(N/2\) on the negative grid.
The same is true of \(W_Q\) for rational \(Q\) nonvanishing on a primitive row of maximal order, since the ratio of entries in columns one and zero recovers that root.

The packing in [Ope26o, Theorem 8.1 and its proof, pp. 36–38](../literature/pdf/Ope26o.pdf#page=36) uses auxiliary extension scalars for a target already defined over the base field.
In particular the return to base coordinates on [p. 37](../literature/pdf/Ope26o.pdf#page=37) uses that the output of the target on each base input belongs to the base field.
It gives no such descent of the split cyclic character table when the degree just computed exceeds one.

Here is a specific change of output coordinates that keeps dimension \(N\).
For each order \(r\ge4\) present in \(X_\epsilon\), take two blocks \(z^e-\eta\), with \(e=r/4\) and \(\eta=i,-i\).
Their product is \(z^{r/2}+1\), and each is irreducible over \(F\) by the degree computation.
For orders one and two take the single blocks with \(e=1\) and \(\eta=1,-1\), respectively.
The positive grid uses every order dividing \(N\) and the negative grid only order \(2N\).
The product of these blocks is \(z^N-\epsilon\).
Use \(1,z,\ldots,z^{e-1}\) in each quotient.
Let \(G_0\) stack the maps taking the remainder in each block, and let \(G\) multiply the rows of each such block by
\[
 c_e=(1+i)^{-\log_2(N/e)}.
\]
Every column \(k\) of each block of \(G_0\) has just one nonzero entry, \(\eta^{\lfloor k/e\rfloor}\) in row \(k\bmod e\).
In particular, on the negative grid \(e=N/2\) and
\[
 G_0=\begin{pmatrix}I_e&iI_e\\ I_e&-iI_e\end{pmatrix},
 \qquad G=(1+i)^{-1}G_0.
 \tag{7}
\]
For odd \(p\) the output of \(GS_p\) in block \((e,\eta)\) is obtained from the output of \(G\) in \((e,\eta^p)\) by sending coordinate \(k\) to \(pk\bmod e\) with multiplier \(\eta^{\lfloor pk/e\rfloor}\).
Indeed \((z^p)^e=\eta^p\) in the target block and the row normalizations agree.
This is a permutation with unit multipliers.

Let \(E_{e,\eta}\) evaluate the block power basis at all \(e\) roots of \(z^e=\eta\).
After ordering the split rows by block,
\[
 U=\left(\bigoplus_{e,\eta}(1+i)^{-\log_2 e} E_{e,\eta}\right)G .
 \tag{8}
\]
Each summand in parentheses is unitary by the geometric series on a rotated grid.
Thus \(G\) is unitary and \(GM_Q\) has exactly the singular values of \(W_Q\).
The same reasoning applies to \(GM_{\Delta_pQ}\), using the remainder convention in (2).
In the block power bases multiplication by \(Q\) acts by block multiplication matrices, generally mixing coordinates.
An output change on an ordinary matrix does not automatically implement the same change on two separated copies of its row index.

<a id="cost"></a>
## Entry norms at the finite places

Use [Ope26k, A1, pp. 5–7](../literature/pdf/Ope26k.pdf#page=5) with \(F\) for \(G\) and the corresponding cyclotomic splitting field for \(U\).
Both are totally imaginary.
Write \(F_v\) for the Euclidean entry norm at infinity and the maximum entry norm at finite places, extending the usual absolute values of \(\mathbb Q\).
Use weights \(n_v=[F'_v:\mathbb Q_{v_0}]/[F':\mathbb Q]\) for the field \(F'\) used, where \(v_0\) is the underlying rational place.
The nonzero entries of a matrix and its rectangle tensor agree with multiplicities.

For integral monic \(Q\) with \(d<N\), both \(W_Q\) and \(GM_Q\) have \(F_v=1\) at odd finite places.
Indeed \(M_Q\) has integral entries and a one in its first column, and \(U,G\) and their inverses are integral away from two by their formulas and unitarity.
At infinity both have \(F_v=\sqrt N\|Q\|_{\rm coeff,2}\), since at every embedding the evaluations still run over the grid.
Above two the split norm is
\[
 F_v(W_Q)=\sqrt N\max_{t\in X_\epsilon}|Q(t)|_v .
 \tag{9}
\]
Multiplying \(E\) by \(c\) subtracts \(\tfrac12\ln N\) from the archimedean log norm and adds it at the dyadic places.
Each set of places has total weight one.
Likewise the scalar \(p\) in (3) contributes \(+\ln p\) at infinity and \(-\ln p\) above \(p\) for any nonzero tensor to which it is applied.

For \(Q=A,B\) in (5) and \(2d\le N<4d\) these costs can be evaluated explicitly.
Let \(\kappa\) be the largest power of two dividing \(K\) and let \(f=N/2\) for the positive sign, \(f=N\) for the negative sign.
At \(v\mid2\) one has
\[
 F_v(W_Q)=\sqrt N\,2^{-\kappa/f},\qquad
 F_v(GM_Q)=
 \begin{cases}
 \sqrt N/2&(\epsilon=1),\\
 \sqrt 2&(\epsilon=-1).
 \end{cases}                                                       \tag{10}
\]
To see the first identity, normalize the additive valuation by \(v(2)=1\).
Modulo two, \(Q_{h,\ell}\) equals
\((1+z^{\ell+2})\sum_{j=0}^{h-1}z^{j\ell}\).
The first factor has multiplicity one at \(1\), and the second has multiplicity \(\kappa-1\) because \(z^{h\ell}-1\) has multiplicity \(\kappa\) and \(z^\ell-1\) has multiplicity one, for both \(h=K,9K\).
The padding has value one at \(1\).
Thus the expansion of \(Q(1+x)\) has even coefficients below degree \(\kappa\) and odd coefficient at \(\kappa\).
For \(t\) of dyadic order \(r\ge2\), \(v(t-1)=1/\varphi(r)\).
Indeed the factors \(1-t^j\) for odd \(1\le j<r\) have equal valuation since their ratios to \(1-t\) reduce to one, and their product is two.
Hence \(v(Q(t))\ge\min(1,\kappa/\varphi(r))\), with equality when \(\varphi(r)>\kappa\) by uniqueness of the lowest term.
At \(t=1\) the valuation is one.
The largest \(\varphi(r)\) on the grid is \(f>\kappa\), proving (9) gives (10).

For the negative grid we have \(d<N/2\), since \(d=9K\ell+2\) is twice an odd integer greater than one and \(N/2\) is dyadic.
Thus the first column before normalization in (7) contains the constant coefficient one, and all entries are integral.
On the positive grid each block with \(e\ge4\) contributes at most \(\sqrt{N/e}\le\sqrt N/2\).
For \(e=1,2\) all its roots have orders dividing eight.
Since \(8\mid K\), the geometric sum in (5) vanishes there unless \(t=1\), where its prefactor vanishes.
The padding is one at all those roots, so \(Q\equiv-2z\) in each such block.
Multiplication by \(z\) is a permutation with unit multipliers there and the block of \(G_0\) has maximum norm one.
The block norm after normalization is therefore \(\sqrt{N/e}/2\), attaining \(\sqrt N/2\) for \(e=1\).
This proves (10) in the stated bases.
The change of entry cost is distinct from any change in geometric price.

<a id="prices"></a>
## Rectangle prices and the effect of the bases

Use natural logarithms for all prices, multiplying the base-two prices of [Ope26o, pp. 6–8](../literature/pdf/Ope26o.pdf#page=6) by \(\ln 2\).
Denote the latter converted functional by \(\mathcal P\), and the geometric functional of [Ope26k A.1](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001) by \(H\).
Here are the geometric properties used for either functional.
Prices are invariant under invertible changes at each site, monotone under restriction, additive on tensor products and subadditive in the list of positions of a fixed nonzero tensor.
A common label of \(r\) values costs the semiperimeter of the hull times \(\ln r\), with a segment counted twice in the perimeter.
On a direct sum of \(r\) copies with separate blocks at every site this same cost is added to the price of one copy.
For \(\mathcal P\) these are the properties of Theorem 2.1 and the discussion preceding (2.2).
For the geometric \(H\), use [A.1(1), p. 6](../literature/pdf/Ope26k.pdf#page=6) and the [consistent spectral plane and joint convexity, p. 8](../literature/pdf/Ope26k.pdf#page=8) for the homogeneous plane of [Lemma A.5, pp. 11–12](../literature/pdf/Ope26k.pdf#page=11).
Convexity and positive homogeneity give subadditivity by doubling the midpoint inequality.
We use no such subadditivity for the local arithmetic functionals \(P_v\).

Write \(J_M(L,W)\) for either geometric price of \(C_M\) at height \(L\) and width \(W\), for \(M\ne0\).
At height zero the two sites have matrix rank \(\operatorname{rank}M\), after removing unused coordinates.
At width zero the two sites see a diagonal with \(|\operatorname{supp}M|\) nonzero entries.
Reducing each matrix to a wire and adding the two placements gives
\[
 J_M(L,1)\le \ln\operatorname{rank}M+L\ln|\operatorname{supp}M|.
 \tag{11}
\]
There is also a bound \(J_M(L,1)\le (L+D)\ln N\), where \(D=\sqrt{1+L^2}\).
Share the row label among the two left corners and the center, and the column label among the two right corners and the center.
Each triangle has semiperimeter \((L+D)/2\).
At the center apply the functional with entries \(M_{xy}\), giving the bound by restriction.
These are the two collapsed placements and the construction of [Ope26o (2.3)–(2.4), p. 7](../literature/pdf/Ope26o.pdf#page=7).

For a split matrix with no vanishing row, \(W_Q\) differs from the cyclic character table by invertible row and column scalings.
Each scaling acts on one of the corresponding legs.
Over an algebraic closure, in characteristic zero or odd characteristic with the weights still nonzero, [Ope26o Theorem 2.2, p. 8](../literature/pdf/Ope26o.pdf#page=8) therefore gives
\[
 \mathcal P_{W_Q}(L,W)=(L+\sqrt{L^2+W^2})\ln N .
 \tag{12}
\]
The same applies with \(\Delta_p Q\) under the corresponding nonvanishing hypothesis.
At width one the excess above a permutation matrix, which shares one label across all four corners, is \((D-1)\ln N=L^2\ln N/(D+1)\).
This gives the limit in part 3.
We use (12) only for the price of that theorem.

In (7), grouping the two rows and two columns of each power index gives \(N/2\) separate blocks, each a scalar multiple of \(F_2\operatorname{diag}(1,i)\).
The rectangle tensors are block-disjoint at every corner.
Thus in characteristic zero at positive \(L\) we have exactly
\[
 \mathcal P_G(L,1)=(1+L)\ln(N/2)+(L+D)\ln 2
\]
for the negative grid, with the right side an upper bound for \(H\) by the triangle construction.
This direct sum calculation applies to \(G\) itself.
For \(GM_Q\) we instead use (11).
Each remainder map of degree \(e\) stacked in \(G\) has \(N\) nonzero entries before weighting.
There are two blocks on the negative grid and \(2+2(a-1)=2a\) blocks on the positive grid.
If \(Q\) has \(s\) nonzero coefficients, then \(M_Q\) is a sum of \(s\) scalar multiples of signed permutations.
Therefore
\[
 |\operatorname{supp}(GM_Q)|\le
 \begin{cases}
 2aNs&(\epsilon=1),\\
 2Ns&(\epsilon=-1).
 \end{cases}
\]
This bound allows folding and cancellation.
It applies with \(s+s^p\) in place of \(s\) for the difference in (3).
In (5) both supports have size \(O(K)\) before taking differences.
Since \(\ln N\ge K^2\) in the stated degree range, \(L\ln(2a(s+s^p))=o(1)\) for each fixed \(p\).
This proves the upper bound in part 3 separately for each functional.
For a growing \(p\) this argument requires the displayed error to tend to zero to give that conclusion.

There is also a change of input in the proposed use of [Ope26o Lemma 3.1, pp. 11–12](../literature/pdf/Ope26o.pdf#page=11).
The lemma tests the three-site list tensor \(\sum_j u_j\otimes e_j\otimes e_j\) of the columns of \([I_N\ \ F_N]\) in symmetric character coordinates, after a map of rank at least \((1-2^{-100})N\) on the vector leg, for \(N\) sufficiently large at the prescribed height.
For the list \([U\ \ W_Q]\), applying \(U^{-1}\) on that leg gives \([I_N\ \ M_Q]\) by (1).
The same holds for \([G\ \ GM_Q]\) with \(G^{-1}\).
Full rank of \(M_Q\) does not identify this list with the one in the lemma.

<a id="bridge"></a>
## Which legs are separated

Use the notation of [Ope26k Proposition A.12, pp. 26–27](../literature/pdf/Ope26k.pdf#page=26), writing \(b_0\) for the product of the designated leg dimensions on **each** side and \(m_{\rm sep}\) for its loss.
For \(g,\lambda>0\), shift the designated left legs horizontally by \(-g\) and the designated right legs by \(g\).
For a nonzero tensor \(T\) over the chosen totally imaginary field, let \(T'\) be the shifted tensor and write
\[
 \begin{split}
 m_{\rm sep}&=H(T)+2g\ln b_0-H(T')\ge0,\\
 B_\lambda&=\frac{\lambda}{2}\ln b_0-2m_{\rm sep}
        -g\log_2 b_0\ln\cosh(\lambda\ln 2/g).
 \end{split}                                                       \tag{13}
\]
Nonnegativity follows by moving the legs along wires.
The source inequality is
\[
 \sum_{v\in\Sigma_2}n_v\bigl(\mathbb E P_v(T)-H(T)\bigr)
   +\lambda\sum_{v\notin\Sigma_2}n_v\ln F_v(T)
 \ge B_\lambda,\qquad
 \Sigma_2=\{v:v\mid\infty\text{ or }v\mid2\}.
\]
In particular (10) is an entry-norm calculation and does not compute \(\mathbb E P_v(T)\) at the dyadic places.

**Two points.**
Place the two indices of an \(N\times N\) matrix of rank \(r>0\) at horizontal distance one.
The prices before and after the move are \(\ln r\) and \((1+2g)\ln r\) by reduction to wires.
Hence \(b_0=N\) and \(m_{\rm sep}=2g\ln(N/r)\).

**Both copies of each index.**
Place \(T=C_M\) on the stated rectangle with \(M\ne0\).
Now \(b_0=N^2\) and the new width is \(1+2g\).
In the displacement placement alone both copies of each index coincide, at horizontal distance \(2g\) from the other pair.
Its price is \(2g\ln\operatorname{rank}M\).
By subadditivity in placements,
\[
 m_{\rm sep}\ge 4g\ln N-2g\ln\operatorname{rank}M\ge2g\ln N .
\]
This argument uses no maximality theorem.
Since \(\ln\cosh x\ge x-\ln2\), (13) gives
\[
 B_\lambda\le
 \left(\lambda-4g-\frac{2g}{\ln2}\ln\cosh(\lambda\ln2/g)\right)\ln N
 \le-(\lambda+2g)\ln N .
\]
For comparison, inserting the two widths into (12) gives the geometric deficit
\((4g+D-\sqrt{L^2+(1+2g)^2})\ln N\) for the split nonvanishing character-table price \(\mathcal P\).
The bound for \(H\) above is independent of this comparison.

**One upper leg on each side.**
Take \(M\) of rank \(N\) and designate only the upper corners, with the two lower legs left in place as permitted in A.12.
Now \(b_0=N\).
Contract the two lower copies by all-ones covectors after displacement.
The upper two sites carry \(M\) at distance \(1+2g\).
Thus \(H(T')\ge(1+2g)\ln N\), while the triangle construction gives \(H(T)\le(L+D)\ln N\).
It follows that
\[
 0\le m_{\rm sep}\le(L+D-1)\ln N.
\]
At the height of part 3 this is \(O(\sqrt{\ln N})\).
For fixed \(\lambda>0\) and \(g=\lambda\sqrt{\ln N}\) the last term subtracted in (13) is also \(O(\lambda\sqrt{\ln N})\), since \(\ln\cosh x\le x^2/2\) by integration of \(\tanh x\le x\) for \(x\ge0\).
Hence the geometric and hyperbolic cosine losses leave a leading \((\lambda/2)\ln N\) in this variant.
This estimate does not evaluate the arithmetic side of the inequality.

<a id="scope"></a>
## Consequences for S18 and source limits

The [reducibility test](../strategies/Yin_S_G0012.md#calibration-gates) fails even with full coefficient observation.
For the actual padding from C147 v125 there is no loss of rows at any dyadic scale relative to the seed.
For the different equal-degree comparison (5), even adjoining the characteristic-zero ranks and split rectangle prices of all the odd-prime differences does not distinguish the two inputs.
The complete matrices do distinguish them by (6).
The Gaussian-coordinate calculation excludes carrying the split maximal price unchanged into these particular bases.
It leaves other representations and other arithmetic uses of the coefficients open.

The remaining question for the one-copy placement is to obtain a placewise estimate on a common tensor that distinguishes the controls and accounts for all the local terms of (13) uniformly in degree.
Near-zero values may affect such an estimate without changing any algebraic rank.
[DH24b, Proposition 4.5, pp. 19–20](../audits/literature/DH24b/Yin_U001.md#dh24b-u001) excludes nontorsion circle roots, which the Salem minima have, and Conjecture 1.5 on p. 7 supplies no established bound here.
Neither is a premise of this argument.
The integral controls (5) stay away from measure zero, and this calculation establishes neither alternative of the unrestricted Lehmer problem.

The [24 November Ope26o edition](../audits/literature/Ope26o/readme.md#edition) and the [9 December Ope26k edition](../audits/literature/Ope26k/readme.md) have matching printed and PDF page numbers.
The arguments above use the stated price properties and specialize the character-table formula and the bridge expression at the indicated placements.
The [rectangle source inspection](../audits/literature/Ope26o/Yin_U001.md#ope26o-u001) checks Theorem 2.2 conditional on Theorem 2.1, and the [bridge source inspection](../audits/literature/Ope26k/Yin_U001.md#bridge-inequality) checks A.12 conditional on A.1.
Their underlying existence proofs are outside this calculation.
The elementary obstruction to row loss, the basis changes and the norm identities require neither existence theorem.

## Assessment history

### Decision dyadic-units-and-bridge

| Field | Value |
| --- | --- |
| date | 2026-12-15T05:35 |
| status | proved |
| reason | Cyclotomic factors can be units on every grid of either sign. The comparison at equal degree survives every odd Frobenius difference in characteristic zero. The price and displacement bounds hold under the specified functional hypotheses and leave the arithmetic comparison for moving one copy open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four assertions, quantifiers, denominator control and conditional source boundary. |
| argument | [Fourier action](#argument) | Both signs, rank, norms, observation dimension, substitutions and (1)–(4). |
| argument | [Padding](#padding) | Unit, determinant, individual-leg maps, reductions, finite places and powered orders. |
| argument | [Integral controls](#controls) | Common prime, (5)–(6), equal degree, window entry, all odd differences and exceptional primes. |
| argument | [Rational controls](#denominator) | Full powers, local norms, primitivity, exact cost and first entry for each fixed window. |
| argument | [Coordinates](#coordinates) | Fields, packing hypothesis, block action and both unitary factorizations (7)–(8). |
| argument | [Place costs](#cost) | Weights, scalar normalizations and both grids in (9)–(10). |
| argument | [Prices](#prices) | Functional assumptions, (11)–(12), direct sums, fixed-prime limits and list comparison. |
| argument | [Bridge](#bridge) | Both sides of (13), three placements, loss estimates and fixed-parameter limit. |
| argument | [Scope](#scope) | Exact test excluded, unresolved arithmetic terms and source limits. |
| dependency | [C910 v16 observations](Yin_C_G0910_v16.md#observations) | Rational coordinates and dimension of the reciprocal perturbation space. |
| dependency | [C147 v125](Yin_C_G0147_v125.md#tests) | Orders of both sorts of added factors and their images through the finite cutoff. |
| dependency | [C147 v64 selection](Yin_C_G0147_v64.md#salem) | Arbitrarily large prime, moving seed, degree, irreducibility, power preservation and root interval. |
| dependency | [C910 v6 range](Yin_C_G0910_v6.md#range) | Localized monic reciprocal sequence and shrinking positive archimedean measures. |
| dependency | [C910 v6 amplification](Yin_C_G0910_v6.md#amplification) | Fixed rational prefix, finite simultaneous conditions and final choice of the constant. |
| dependency | [C910 v5 perturbation](Yin_C_G0910_v5.md#arithmetic) | Strict valuation inequalities and localization also for the prime two. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, total measure with multiplicity and leading scalar. |
| dependency | [Louboutin](../audits/literature/Lou97/Yin_U001.md#lou97-u001) | Absolute resultant convention and the unit case, unaffected by the counting typo. |
| dependency | [Unequal orders](../literature/pdf/Lou97.pdf#page=1) | Printed pp. 75–77, theorem for unequal indices greater than one and proof of the unit case. |
| dependency | [Evaluation at one](../literature/pdf/Lou97.pdf#page=2) | Printed p. 76, proof of Lemma 1 for a non-prime-power order. |
| dependency | [Conrad](../audits/literature/Con26d/Yin_U001.md#con26d-u001) | Monic specialization at two. |
| dependency | [Eisenstein](../literature/pdf/Con26d--author.pdf#page=3) | Theorem 4.1 and proof on pp. 3–4, applied after translation. |
| support | [C910 v16 threshold](Yin_C_G0910_v16.md#statement) | Full-rank identification versus what follows from rank alone. |
| support | [C147 v202](Yin_C_G0147_v202.md#equivalence) | Primitive dyadic orbit convention only. |
| support | [C147 v200](Yin_C_G0147_v200.md#window) | Least dyadic exponent convention only, without invoking divergence on these controls. |
| support | [Fourier edition](../audits/literature/Ope26o/readme.md#edition) | 24 November 2026 text and page correspondence. |
| support | [Rectangle inspection](../audits/literature/Ope26o/Yin_U001.md#ope26o-u001) | Theorem 2.2 conditional on Theorem 2.1 and the precise list in Lemma 3.1. |
| support | [Adelic edition](../audits/literature/Ope26k/readme.md) | 9 December 2026 text and page correspondence. |
| support | [Adelic inspection](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001) | Totally imaginary fields, place weights, geometric and local axioms at conditional scope. |
| support | [Bridge inspection](../audits/literature/Ope26k/Yin_U001.md#bridge-inequality) | The bridge formula conditional on A.1, with the factor at infinity from printed p. 27. |
| support | [Torsion comparison](../audits/literature/DH24b/Yin_U001.md#dh24b-u001) | Exclusion of Salem inputs and status of the proposed distance bound only. |
| support | [Spectral plane](../literature/pdf/Ope26o.pdf#page=6) | Theorem 2.1, algebraic closure, base-two units, products and placements. |
| support | [Collapsed rectangles](../literature/pdf/Ope26o.pdf#page=7) | Discussion of (2.2) and the rank, support and triangle formulas (2.3)–(2.4). |
| support | [Character price](../literature/pdf/Ope26o.pdf#page=8) | Theorem 2.2 and pp. 8–10, conditional swap argument for the full split character table. |
| support | [List test](../literature/pdf/Ope26o.pdf#page=11) | Lemma 3.1, pp. 11–12, three sites, map rank, size threshold and prescribed height. |
| support | [Packing](../literature/pdf/Ope26o.pdf#page=36) | Theorem 8.1 and pp. 36–38, base field of the prescribed factors. |
| support | [Return to base](../literature/pdf/Ope26o.pdf#page=37) | Why packing auxiliary scalars does not descend a non-base target. |
| support | [Place conventions](../literature/pdf/Ope26k.pdf#page=5) | A1, pp. 5–7, field, grouped sites and coefficient norms. |
| support | [Geometric and local rules](../literature/pdf/Ope26k.pdf#page=6) | A.1(1)–(2), homogeneous geometry, direct sums, movement and local contractions. |
| support | [Joint convexity](../literature/pdf/Ope26k.pdf#page=8) | Consistent spectral functionals on lists with repetitions and semiperimeter normalization. |
| support | [Choice of plane](../literature/pdf/Ope26k.pdf#page=11) | Lemma A.5 and A3 on pp. 11–12, choice of homogeneous plane, with the conclusion of A.1 on p. 25. |
| support | [Separation formula](../literature/pdf/Ope26k.pdf#page=26) | Proposition A.12, pp. 26–27, dimension per side, extra legs, logarithm bases, losses and insertion norm. |
| review | [R1797](../audits/reviews/Yin_R_G1797_v1.md#finding) | Independent whole proof of the arithmetic comparisons and the conditional price and bridge calculations. The section heading was disambiguated after review, preserving the statement anchor and mathematics. |

## Current assessment

[Selected decision](#decision-dyadic-units-and-bridge)
