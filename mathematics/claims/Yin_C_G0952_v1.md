---
author: Yin
---

# How often must a commutator expand when three spectra have small height?

<a id="origin"></a>
## A test on integral matrices with prescribed spectra

A research delegate for Sheng Yin developed the argument in working draft D47 on 28 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
I also asked whether adding generators can avoid a common eigenline while keeping short words small.

The [two-dimensional height comparison](../strategies/Yin_S_G0002.md#affine-growth-route) needs matrices whose joint growth at all places is small and whose group is not virtually solvable.
The [Hadamard pair](../ledger/Yin_L_G0451_v1.md#same-field-hadamard-pair) incurs a cost at places over \(2\), and a [conjugator in the reciprocal field](../ledger/Yin_L_G0451_v2.md#all-finite-place-cross-ratio) still has to control the exceptional archimedean places.
We can prescribe integral spectra for two matrices and their product directly from the input.
This removes all finite-place costs.
For every irreducible pair with the indicated small heights, the same commutator expands at a positive proportion of the complex embeddings.
For several generators a separate test uses just two families of positive words in the presence of a generator with a nontorsion eigenvalue.

<a id="input"></a>
## Prescribing three spectra from the full orbit

Use the [absolute logarithmic Weil height](../audits/literature/BGH21/Yin_U001.md#normalization) \(h\) and natural logarithms.
Write \(T(x)=x+x^{-1}\) and \(H(W)=h(\lambda)\) for either eigenvalue \(\lambda\) of \(W\in\mathrm{SL}_2(\overline{\mathbb Q})\), since \(h(\lambda^{-1})=h(\lambda)\).
All averages and probabilities over embeddings count every embedding into \(\mathbb C\) of a common number field containing the displayed algebraic data.
Enlarging that field repeats each term equally often.

For a [shrinking strict record](Yin_C_G0933_v35.md#records) of degree \(d\) and positive total logarithmic Mahler measure \(\mu\), let \(\alpha_1,\ldots,\alpha_d\) be the conjugates of the generating unit.
They have \(h(\alpha_i)=\mu/d\).
Every product \(v=\xi\prod_i\alpha_i^{a_i}\), with \(\xi\) torsion and integral exponents of either sign, is a unit with
\[
        h(v)\le\frac{\mu}{d}\sum_i|a_i|,\qquad
        |\log|\sigma v||\le 2\mu\max_i |a_i|
        \quad\text{for every embedding }\sigma.
\]
The second bound uses the permutation of the whole orbit and the sum of the absolute radial logarithms.
Bounded exponents on all \(d\) conjugates give uniform convergence of the absolute radial logarithms to zero.
For the height condition alone any total absolute exponent \(o(d/\mu)\) suffices.

Choose any three nonzero algebraic numbers \(x,y,z\), with \(x,y\) nontorsion, and set \(t=T(x)\), \(s=T(y)\), \(u=T(z)\).
The matrices
\[
 A=\begin{pmatrix}t&-1\\1&0\end{pmatrix},\qquad
 B=\begin{pmatrix}0&z\\-z^{-1}&s\end{pmatrix},\qquad
 AB=\begin{pmatrix}z^{-1}&tz-s\\0&z\end{pmatrix}
\]
have the prescribed traces \(t,s,u\) and determinant one.
For units \(x,y,z\) all entries of the matrices and their inverses are algebraic integers.
Thus every word preserves the standard lattice over every finite completion.
This construction corrects one sign in [Goldman's formula (9), p. 6 of arXiv:math/0402103v2](../audits/literature/Gol04/readme.md#edition).
With his \(\zeta=z^{-1}\), the printed off-diagonal entries of the second matrix are \(z,z^{-1}\), so its determinant is \(-1\) and the product has trace \(z-z^{-1}\).
Changing the lower left entry to \(-z^{-1}\) gives the displayed matrices.
I checked the sign directly in the [rendered formula](../literature/pdf/Gol04--arxiv-v2.pdf#page=6) on 28 December 2026 UTC.
The correction concerns this realization only.

For any realization of these traces define
\[
  [A,B]=ABA^{-1}B^{-1},\qquad
  F=t^2+s^2+u^2-tsu-4=\operatorname{tr}[A,B]-2.                 \tag{1}
\]
This is the commutator identity with two subtracted from the trace, as in [Goldman, (8), p. 5 and Lemma 5, p. 9](../audits/literature/Gol04/readme.md#edition).
Indeed, substitute \(A^{-1}=tI-A\), \(B^{-1}=sI-B\), then use \(\operatorname{tr}(A^2B)=tu-s\), \(\operatorname{tr}(AB^2)=su-t\) and \(\operatorname{tr}((AB)^2)=u^2-2\).
In a basis where \(A=\operatorname{diag}(x,x^{-1})\) and \(B=(b_{ij})\), direct multiplication gives \(F=-(x-x^{-1})^2 b_{12} b_{21}\).
Thus \(F=0\) exactly when the pair has a common eigenline.
Equivalently \(u=T(xy)\) or \(u=T(x/y)\), since these are the two roots of the quadratic (1) with \(F=0\).

<a id="density"></a>
## A positive proportion of expanding commutators

Consider any sequence with \(F\ne0\), \(x,y\) nontorsion and \(h(x)+h(y)+h(z)\to0\).
The numbers need neither be integral nor multiplicatively independent, and \(z\) can be torsion.
Then
\[
 \liminf\Pr_\sigma\{\Re\,\sigma F\ge 1/128\}
       \ \ge\ c_0=\frac{\log 4-1}{\log 1536}>0,\qquad
 \liminf H([A,B])\ \ge\ \frac{c_0}{2}\operatorname{arcosh}(1+1/256).
                                                                    \tag{2}
\]
In particular the exceptional archimedean places cannot be confined to a set of vanishing proportion.

For a given embedding set \(R=\sum_{v=x,y,z}|\log|\sigma v||\), counting the three positions separately.
Write \(\theta,\phi,\psi\) for the arguments of \(\sigma x,\sigma y,\sigma z\), and \(F_0\) for (1) at \(t_0=2\cos\theta\), \(s_0=2\cos\phi\), \(u_0=2\cos\psi\).
The product formula gives \(\mathbb E R\le 2(h(x)+h(y)+h(z))\).
It also gives
\[
             \mathbb E\log|\sigma F|\ge-4(h(x)+h(y)+h(z)).
\]
Indeed, the Laurent expansion of \(F\) has integer coefficients and its individual exponents have absolute value at most two.
At each finite place the logarithm is bounded above by twice the sum of the three absolute radial logarithms there.
The sum of the weighted absolute logarithms over all places equals twice the height for each coordinate.

At the angular point we have
\[
      F_0=(u_0-t_0s_0/2)^2-4\sin^2\theta\sin^2\phi,\qquad |F_0|\le24 .
\]
Let \(f(a)=\max\{|\sin a|,1/4\}\), \(D=4 f(\theta)^2 f(\phi)^2\) and \(E=\{F_0\ge1/64\}\).
Then \(D\ge1/64\) and \(|F_0|\le D\,1536^{\boldsymbol 1_E}\), by the preceding lower bound for \(F_0\) on the negative side.
The sum of absolute Laurent coefficients before collection is at most \(24\).
Each monomial changes from its phase by at most \(e^{2R}-1\), so
\[
 |\sigma F-F_0|\le24(e^{2R}-1),\qquad
 \log|\sigma F|\le \log D+\boldsymbol 1_E\log 1536+3072R .
\]
For the second inequality divide by \(D\,1536^{\boldsymbol 1_E}\) and use \(1+1536(e^{2R}-1)\le e^{3072R}\).

By [Bilu's Theorem 1.1 in dimension one](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures), \(\theta\) and \(\phi\) each approach uniform measure on the circle, since nontorsion points avoid every proper algebraic subgroup of \(\mathbb G_m\).
The test \(\log f\) is bounded and continuous.
For a uniform angle \(a\), \(\mathbb E\log|\sin a|=-\log 2\) by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) applied to \(1-z^2\).
On \([0,\pi/2]\) use \(\sin a\ge2a/\pi\) to bound the increase from truncation by
\[
             \frac2\pi\int_0^{\pi/8}\log\frac{\pi}{8a}\,da=\frac14 .
\]
It follows that \(\limsup\mathbb E\log D\le1-\log4\), giving \(\liminf\Pr(E)\ge c_0\).
The probability of \(24(e^{2R}-1)>1/128\) tends to zero by the bound on \(\mathbb E R\).
This proves the first inequality in (2).
For a commutator eigenvalue \(\lambda\) we have \(\Re T(\sigma\lambda)\le2\cosh(\log|\sigma\lambda|)\).
Apply \(\mathbb E|\log|\sigma\lambda||\le2h(\lambda)\) to obtain the second inequality.

<a id="positive"></a>
## Expansion using only positive powers

The same hypotheses give absolute constants \(N\ge1\) and \(c>0\) such that, eventually, some \(1\le m,n\le N\) satisfy
\[
        \Pr_\sigma\{\Re\operatorname{tr}\sigma(ABA^mB^n)>2+1/128\}
                       \ \ge\ c .                                    \tag{3}
\]
The choice from this fixed list may depend on the input.
By the two separate uniform angle limits we can choose \(\delta>0\) so that \(\limsup\Pr_\sigma\{|\sin\theta|<\delta\ \text{or}\ |\sin\phi|<\delta\}<c_0/4\).
In the angular three-torus let \(K\) consist of those triples where both sines have modulus at least \(\delta\) and \(F_0\ge1/64\).
This compact set has lower limiting probability at least \(3c_0/4\).

At any point of \(K\), use the displayed realization of \(A,B\) with \(x,y,z\) equal to the three phases.
Each of \(A,B\) is diagonalizable with eigenvalues on the unit circle.
Positive powers of each approximate its inverse, since arbitrarily large positive powers of a unit complex number approach one by the pigeonhole principle.
Thus \(\operatorname{tr}(ABA^mB^n)\) can approach \(2+F_0\) there.
This trace is a polynomial in \(t,s,u\) independent of the realization.
Indeed, reduce \(m,n\) to \(0,1\) by Cayley–Hamilton and use the traces of \(AB,A^2B,AB^2,(AB)^2\) above.
Continuity gives a neighborhood in \((\mathbb C^\times)^3\) where the same positive exponents give real part greater than \(2+1/128\).
A finite subcover of \(K\) bounds all chosen exponents by some \(N\).
Compactness gives a fixed positive distance from \(K\) to the complement of the union of those neighborhoods.
Since \(\mathbb E R\to0\), the actual triples \((\sigma x,\sigma y,\sigma z)\) lie in that union on at least \(c_0/2\) of the embeddings eventually.
Pigeonholing over \(m,n\) proves (3), for example with \(c=c_0/(2N^2)\).
By the argument for the second half of (2), the selected positive word has height bounded below.

<a id="words"></a>
## Many generators and two families of positive words

The qualitative short word conclusion is already known in every fixed dimension.
[Breuillard, Corollary 1.7, p. 1061](../audits/literature/Bre11/readme.md#edition) gives a positive height bound for some eigenvalue of a positive word of bounded length in any finite subset of \(\mathrm{GL}_r(\overline{\mathbb Q})\) containing the identity and generating a group which is not virtually solvable.
Both constants depend only on the dimension.
The following argument identifies specific words and the alternatives for their common lines in dimension two.

There is an absolute \(\epsilon>0\) with the following property.
Let \(\mathcal S\) be any finite subset of \(\mathrm{SL}_2(\overline{\mathbb Q})\), and let \(A\) in the group it generates have a nontorsion eigenvalue \(x\).
Suppose
\[
   H(A)<\epsilon,\qquad
   H(A^jD)<\epsilon
       \quad(0\le j\le7,\quad D\in\mathcal S\cup\mathcal S^2).          \tag{4}
\]
Then the group preserves one eigenline of \(A\) or the unordered pair of its eigenlines.
If every generator has a nontorsion eigenvalue, there is a common eigenline.
When \(A\) is a generator, all words in (4) are positive of length at most nine.
These conclusions hold without integrality.

To prove this choose one \(D\) and an eigenvalue \(v_j\) of each \(A^jD\).
Cayley–Hamilton gives the six equations
\[
      T(x) T(v_j)=T(v_{j-1})+T(v_{j+1})\qquad (1\le j\le6).          \tag{5}
\]
They cut out a fixed closed variety in \(\mathbb G_m^9\).
By the [toric Bogomolov theorem in Bilu, Theorem 5.1](../audits/literature/Bil97/Yin_U001.md#torus-bogomolov-complement), every sufficiently small point of that variety lies in a torsion translate of a subtorus contained in the variety.
Indeed, its projective height in that theorem is at most \(h(x)+\sum_{j=0}^7h(v_j)<9\epsilon\).
Choose \(\epsilon\) with \(9\epsilon\) below the positive lower bound off the translates, or take any positive \(\epsilon\) if their complement is empty.
This choice works simultaneously for every \(D\) and every size of the generating set.

Parametrize such a translate by its torus coordinates \(X\).
The coordinate functions have the form \(x=\xi X^a\), \(v_j=\eta_j X^{b_j}\) with torsion coefficients and integral exponent vectors.
Here \(a\ne0\) since the chosen point has \(x\) nontorsion.
Equation (5) now holds identically as a Laurent polynomial.
If \(b_j\notin\{0,a,-a\}\) for some interior \(j\), the left side has four distinct monomials with exponents \(\pm(a+b_j),\pm(a-b_j)\).
There are at most four monomials on the right, so they agree term by term, including coefficients.
The two inverse terms in \(T(v_{j+1})\) must form one of the opposite pairs.
Thus \(T(v_{j+1})\) equals \(T(xv_j)\) or \(T(x/v_j)\) at the chosen point.
By (1) the pair \(A,A^jD\) has a common eigenline, which is also invariant under \(D\).

Suppose \(D\) preserves neither eigenline.
We have \(b_j\in\{0,a,-a\}\) for \(1\le j\le6\).
For \(2\le j\le5\), a value \(\pm a\) would produce a nonzero coefficient at \(2a\) on the left of (5), absent on the right.
Thus \(T(v_j)\) is constant for \(2\le j\le5\).
For \(j=3,4\) the right side is constant and \(T(x)\) is nonconstant, so \(T(v_3)=T(v_4)=0\).
In the eigenbasis of \(A\) the equations \(x^jD_{11}+x^{-j}D_{22}=0\) at these two consecutive indices force \(D_{11}=D_{22}=0\).
Consequently \(D\) interchanges the two lines.

We have shown that every generator and every product of two generators is upper triangular, lower triangular or anti-diagonal in this same basis.
An upper triangular generator with nonzero upper right entry multiplied by a lower triangular generator with nonzero lower left entry has both off-diagonal entries and the lower right entry nonzero.
Multiplying that upper triangular generator by an anti-diagonal one gives both off-diagonal entries and the upper left entry nonzero.
Both products are excluded.
Interchanging the two basis vectors gives the same conclusion for a lower triangular generator.
Thus either all generators preserve a common line or every generator is diagonal or anti-diagonal.
An anti-diagonal matrix of determinant one has eigenvalues \(\pm i\), giving the final assertion.

<a id="torsion"></a>
## When all generators have torsion eigenvalues

For the same \(\epsilon\), assume \(H(W)<\epsilon\) for every word of length at most \(44\) in \(\mathcal S\cup\mathcal S^{-1}\).
The generated group preserves a line, preserves an unordered pair of lines, or is finite.
These alternatives all imply virtual solvability.
Indeed, a line stabilizer is triangular in an adapted basis, the pointwise stabilizer of two distinct projective points is diagonal and has index at most two in the setwise stabilizer, and the trivial subgroup has finite index in a finite group.

If some word \(A\) of length at most six has a nontorsion eigenvalue, apply (4), since \(7\cdot6+2=44\).
Suppose then that every word of length at most six has torsion eigenvalues, and suppose there is no common line.
Choose a nonscalar generator \(P\).
There is a positive word \(Q\) of length at most two such that \(P,Q\) have no common eigenline.
If \(P\) has only one eigenline, some generator moves it.
If it has two, either some generator moves both or there are two generators each fixing only one of them, and fixing different ones.
Their product moves both by the triangular multiplication above.

At every embedding the four traces \(t,s,u,2+F\) of \(P,Q,PQ,[P,Q]\) respectively are real in \([-2,2]\), because the commutator has length at most six.
For this pair the expression \(F\) of (1) is nonzero even when \(P\) has a repeated eigenvalue.
In that case take \(P=\pm\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\), giving \(F=Q_{21}^2\ne0\) by (1).
Thus \(F<0\) at every embedding.
The identity
\[
       F=(u-ts/2)^2-(4-t^2)(4-s^2)/4
\]
for these three traces shows \(|t|<2\), excluding the repeated eigenvalue case.
Diagonalize \(P=\operatorname{diag}(p,p^{-1})\) at the embedding, with \(|p|=1\) and \(p\ne\pm1\).
Reality of \(s,u\) gives \(Q_{22}=\overline{Q_{11}}\), and \(F=-(p-p^{-1})^2Q_{12}Q_{21}<0\) gives \(Q_{12}Q_{21}<0\).
A diagonal change of basis equalizing the moduli of these entries makes \(Q_{21}=-\overline{Q_{12}}\).
Thus \(P,Q\) belong to \(\mathrm{SU}(2)\) in this basis.

The matrices \(I,P,Q,PQ\) form a complex basis of \(M_2(\mathbb C)\), since the first two span the diagonal matrices and the last two have independent off-diagonal parts.
The matrix of the nondegenerate pairing \((U,V)\mapsto\operatorname{tr}(UV)\) on that basis is real, since every such product belongs to \(\mathrm{SU}(2)\).
Every generator has real trace pairing with the four basis elements by the word length bound.
Its coefficients in the basis are therefore real.
This puts the generator in the real linear space of matrices \(\left(\begin{smallmatrix}a&b\\-\bar b&\bar a\end{smallmatrix}\right)\), and determinant one puts it in \(\mathrm{SU}(2)\).
Undoing this common conjugation bounds the entries of all group elements at that embedding.

To prove finiteness, take a fixed number field \(K\) containing all the generators and choose an ordering of the generators.
The traces of each generator and of every product of two are algebraic integers by the torsion hypothesis.
Inverses can be removed by \(U^{-1}=(\operatorname{tr}U)I-U\).
Every word lies in the \(\mathcal O_K\)-span of the finitely many ordered products with no repetitions.
Indeed, reduce squares by Cayley–Hamilton and reorder adjacent inverted letters by
\[
 UV+VU=(\operatorname{tr}U)V+(\operatorname{tr}V)U+
       \big(\operatorname{tr}(UV)-\operatorname{tr}U\operatorname{tr}V\big)I ,
\]
which follows by polarizing Cayley–Hamilton.
Each step reduces the length or reduces the inversion count at fixed length.
Thus one nonzero integer clears all entry denominators.
After clearing it every entry is an algebraic integer of bounded degree with all conjugates bounded.
Only finitely many such entries exist, by bounding the integer coefficients of their monic minimal polynomials.
This proves the assertion.

<a id="examples"></a>
## Two limits on what the short words can force

Take nontorsion units \(x\) with \(h(x)\to0\), for instance the [Salem family of C345 v967](Yin_C_G0345_v967.md#salem), whose total logarithmic measures tend to \(\log\theta>0\) while the degrees grow, where \(\theta>1\) satisfies \(\theta^3-\theta-1=0\).
For each such unit put
\[
 A=\begin{pmatrix}x&0\\0&x^{-1}\end{pmatrix},\qquad
 B=\begin{pmatrix}x&x^{-1}-x\\0&x^{-1}\end{pmatrix},\qquad
 C=\begin{pmatrix}x&0\\x-x^{-1}&x^{-1}\end{pmatrix}.
\]
The pairs \(A,B\) and \(A,C\) fix the first and second coordinate lines respectively, and \(B,C\) fix the line through \((1,1)\).
All entries are integral, and every signed word of length at most two has eigenvalues \(x^j,x^{-j}\) with \(|j|\le2\), by triangularizing its two letters together.
Yet the group is not virtually solvable.
Here is a direct verification.
Every subgroup of finite index contains \(A^m,B^m,C^m\) for some common positive \(m\), by the permutation action on its cosets.
Then \(B^m A^{-m}\) and \(C^m A^{-m}\) are nonidentity upper and lower unipotents respectively, by the same formulas with \(x^m\) in place of \(x\).
If this subgroup were solvable, some derived word would be identically the identity on it.
The derived words start with one variable and recursively take the commutator of two copies on disjoint variables.
For arbitrary products of the two unipotents with arbitrary integral powers substituted for the variables, the identity is a polynomial identity in all the powers, since powers of each unipotent depend linearly on the exponent.
Vanishing on the full integer grid implies vanishing for all complex exponents.
Hence this identity would hold on the group generated by every upper and lower unipotent over \(\mathbb C\).
That group is \(\mathrm{SL}_2(\mathbb C)\) by elementary elimination.
Indeed, for the elementary upper and lower matrices \(U(a),L(b)\) with off-diagonal entries \(a,b\), the product \(U(a)L(-1/a)U(a)\) is \(\left(\begin{smallmatrix}0&a\\-1/a&0\end{smallmatrix}\right)\), giving both row interchanges up to sign and, by products, all determinant-one diagonal matrices.
The group equals its commutator subgroup, since commutators of \(\operatorname{diag}(2,1/2)\) with \(U(a)\) and \(L(b)\) give \(U(3a)\) and \(L(-3b/4)\).
It cannot satisfy a derived word identity, because the values of the word at depth \(k\) generate the \(k\)-th derived subgroup by the commutator product identities and conjugation invariance of the set of values.
This proves the claimed obstruction to using only pairs.

For the other limit keep \(A\) and take just \(J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\) as the second generator.
Since \(J^2=-I\) and \(JAJ^{-1}=A^{-1}\), every signed word of length at most \(k\) is \(\pm A^j\) or \(\pm A^jJ\) with \(|j|\le k\).
Its eigenvalues are units of height at most \(kh(x)\), tending to zero for every fixed \(k\).
There is no common line, but the diagonal subgroup has index two.

<a id="limits"></a>
## What remains for the record problem

For integral spectra, both reciprocal eigenvalues are units, so \(H(W)=\tfrac12\mathbb E_\sigma|\log|\sigma\lambda||\).
Consequently prescribing small spectra on the indicated words forces the stated alternatives even when the number of generators varies.
If the intended bound uses the [all-place joint spectral height](../ledger/Yin_L_G0451_v1.md#source-scope-and-height-conventions) of a generating set, a positive word of length \(k\) has \(H(W)\) at most \(k\) times that height.
At each place this follows by repeating the word and comparing its eigenvalue growth with the maximal norm of all words of the same length.
For a signed word the same comparison uses the symmetric generating set.
In particular (3) bounds the joint spectral height of \(\{A,B\}\) below by \(c\operatorname{arcosh}(1+1/256)/(4+4N)\) even for the positive semigroup.

The three prescribed spectra in the [integral construction](#input) can be taken from any shrinking strict record without choosing a target polynomial.
The missing implication is that their commutator, or the additional words in (4) for several generators, must have small height for a reason peculiar to shrinking total measure.
All the obstructions here use only small absolute heights and therefore apply to the fixed positive limiting measures in the examples as well.
The full radial bound in the input does give uniform control at every embedding for bounded exponents.
It gives no automatic control of the nonmonomial traces of products, as (2) shows.
For instance, a contradiction would follow from a construction on shrinking records with \(F\ne0\), the three heights tending to zero and \(\Pr_\sigma\{\Re\,\sigma F\ge 1/128\}\to0\).
These tests supply no such bound and no sequence of positive total measures tending to zero.

I use the two papers by Goldman and Breuillard for comparison.
The calculations above give the needed matrix facts directly.
The two applications of Bilu use the previously inspected statements at their recorded scope.

## Assessment history

### Decision commutators

| Field | Value |
| --- | --- |
| date | 2026-12-28T05:53 |
| status | proved |
| reason | I accept the density and word bounds together with their stated alternatives and examples. Small total measure on its own has supplied no upper bound for the additional words. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Input](#input) | Three prescribed spectra, integral matrices for unit inputs and the trace test. |
| argument | [Input](#input) | All-place estimates on products, determinants and (1). |
| statement | [Commutators](#density) | The two lower limits in (2) for arbitrary joint orbits. |
| argument | [Commutators](#density) | Product formula, two marginal distributions and radial truncation. |
| statement | [Positive words](#positive) | Uniform finite list and lower bound (3). |
| argument | [Positive words](#positive) | Compactness, radial transfer and selection of one word at a time. |
| statement | [Several generators](#words) | Common line or invariant unordered pair under (4). |
| argument | [Several generators](#words) | Torsion translates, six identities and simultaneous preservation. |
| statement | [Torsion spectra](#torsion) | Signed word length 44 and the finite alternative. |
| argument | [Torsion spectra](#torsion) | Short irreducible pair, simultaneous compactness and uniform denominators. |
| argument | [Examples](#examples) | The length-two failure and the pair of lines. |
| argument | [Limits](#limits) | All-place height comparison and required additional control. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Absolute height and local weights. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Unit inputs for strict records. |
| dependency | [Bil97](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Equidistribution in dimension one. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen with zeros on the circle. |
| dependency | [Bil97](../audits/literature/Bil97/Yin_U001.md#torus-bogomolov-complement) | Height off torsion translates in the fixed nine-coordinate variety. |
| dependency | [C345 v967](Yin_C_G0345_v967.md#salem) | Salem family of positive limiting total measure. |
| dependency | [L451 v1](../ledger/Yin_L_G0451_v1.md#source-scope-and-height-conventions) | Definition of the joint spectral height only. |
| support | [L451 v1](../ledger/Yin_L_G0451_v1.md#same-field-hadamard-pair) | Earlier dyadic cost for comparison. |
| support | [L451 v2](../ledger/Yin_L_G0451_v2.md#all-finite-place-cross-ratio) | Comparison with reciprocal conjugators. |
| support | [Gol04](../audits/literature/Gol04/readme.md#edition) | Comparison with formulas (8) and (9) and the irreducibility criterion, checked here directly. |
| support | [Bre11](../audits/literature/Bre11/readme.md#edition) | Earlier qualitative bound for words of bounded length. |
| review | [R2435](../audits/reviews/Yin_R_G2435_v1.md#finding) | Independent review of all steps, direct mathematical inputs and the scope of the comparisons. |

## Current assessment

[Selected decision](#decision-commutators)
