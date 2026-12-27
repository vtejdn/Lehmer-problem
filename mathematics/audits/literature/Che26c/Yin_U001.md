---
author: Yin
---

# Capped multiplicities and triangular evaluation columns

<a id="che26c-u001"></a>
## Scope of the inspection

On 27 December 2026 UTC for Sheng Yin I checked [Che26c, Hexagon 2612.04014v1](readme.md#edition), §6, pp. 13–15 against the [original](../../../literature/pdf/Che26c--hexagon-2612.04014v1.pdf#page=13).
I read the statement of Theorem 3 on p. 3 and the surrounding §§5–7.
I also inspected rendered pages 1, 3 and 12–15, with particular attention to the exponents of the moduli and the quantifiers for the row sets.
The proof check below accepts Lemmas 2.1, 5.1, 5.2 and 6.1 and the full rank argument through (6.4).
The numerical optimization after (6.4), the other theorems and all companion materials are outside that acceptance.

<a id="growth"></a>
## Growth of the successive sumsets

I also checked [Lemma 2.1 and its proof, p. 4](../../../literature/pdf/Che26c--hexagon-2612.04014v1.pdf#page=4).
For \(n\ge1\), a nonempty list \(S\) of \(k\) elements of an abelian group and a nonempty finite set \(D\) there, the estimate is
\[
             n|nS+D|\le(n+k-1)|(n-1)S+D|.
\]
Use the lexicographically least representation by a multiplicity vector of the list and an ordered element of \(D\).
Deleting an occurrence of any used label keeps the representation least at the new level because a smaller choice would remain smaller on restoring that occurrence.
Count deletions with multiplicity.
Each resulting sum with vector \(w\) can receive at most \(w_i+1\) deletions of label \(i\), since that label and the target determine the source sum.
The total incoming weight is at most \(\sum_i(w_i+1)=n+k-1\).
The full rank argument above the numerical optimization only needs the sizes of the nested sets, while this additional estimate bounds their ratios without using the actual exponents.

<a id="rank"></a>
## Power columns on the interval of the test

I checked [Lemmas 5.1 and 5.2, pp. 12–13](../../../literature/pdf/Che26c--hexagon-2612.04014v1.pdf#page=12) using the [definition of the threshold on p. 3](../../../literature/pdf/Che26c--hexagon-2612.04014v1.pdf#page=3).
Let \(\alpha\) be a nonzero nontorsion algebraic integer of degree \(d\), absolute logarithmic height \(h\) and conjugates \(z_i\).
For \(k\ge2\) and \(Nh\le1/(1024k^2)\), every \(k\) distinct columns \((z_i^j)_i\) with \(0\le j\le N\) are independent over \(\mathbb C\).
If \(N<d\), polynomial division by the minimal polynomial, or ordinary root counting, suffices.

Here are the checks for \(N\ge d\).
For \(1\le b\le N\) let \(y_i\) run over the \(r\) distinct conjugates of \(\beta=\alpha^b\) and put \(w(y)=y/\max(1,|y|)^2\).
The estimate
\[
       \left|r^{-1}\sum_i w(y_i)\right|^2
             \le 2(1+\log r)/r+4bh
\]
for \(r\ge2\) uses the discriminant of the minimal polynomial of \(\beta\).
For the off-diagonal terms one has
\[
  \frac{|y_i-y_j|}{\max(1,|y_i|)\max(1,|y_j|)}
     \le |1-\overline{w(y_i)}w(y_j)|.
\]
For equal sides of the unit circle this follows from the nonnegative product of the two deficits of the squared reflected radii, and for opposite sides there is equality.
For \(0<\rho<1,\ |u|\le1\), squaring gives \(|1-\rho u|^2\ge\rho|1-u|^2\).
Applying these bounds to the expansion of the negative logarithm of \(|1-\rho\overline{w(y_i)}w(y_j)|\), then summing in \(i,j\), gives an upper bound
\[
       r\log(1/(1-\rho))-\tfrac12 r(r-1)\log\rho+2r(r-1)bh .
\]
The three costs are the diagonal, the change of radius and the heights, since the nonzero integral discriminant has absolute value at least one.
The first term of the nonnegative series after summation is \(\rho|\sum_i w(y_i)|^2\).
Taking \(\rho=1-1/r\) gives the displayed estimate.

Set \(\ell=\lceil\log_2(2k)\rceil,\ R=128k^2\ell\).
The relative norm \(\gamma\) of \(\alpha\) down to \(\mathbb Q(\beta)\) satisfies \(\gamma^b=\beta^{d/r}\), so it is nontorsion of height \(dh/r\) and degree \(q\le r\).
Thus its total measure is at most \(dh\le Nh\).
Degree one is excluded by the integer bound \(\log 2\).
If \(2\le q\le r<R\), [Voutier's Corollary 2](../Vou96/Yin_U001.md#height) gives a lower bound greater than \(2/\log^3(3R)\).
This is at least \(1/(864k^2)\), since \(\log(3R)\le 6\ell\) and \(\ell^3\le2^{2\ell-1}<8k^2\).
The cubic inequality starts at \(\ell=2\) with equality and each increment multiplies the left side by at most \(27/8<4\).
The logarithmic bound follows from \(k\le2^{\ell-1}\), \(\ell\le2^\ell\) and \((7+3\ell)\log 2\le6\ell\).
This contradiction gives \(r\ge R\).

Dividing each row by \(\max(1,|z_i|)^N\), take the Gram matrix divided by \(d\).
At positive column difference \(b\), equal embedding counts allow comparison with the average of \(w(y_i)\).
The extra factor in each summand is \(\exp(-2t|\log |z_i||)\) for some \(0\le t\le N\), according to the two exponents and the side of the circle.
The row average of the resulting error is at most \(4Nh\) since \(\sum_i|\log |z_i||\le2dh\) by integrality of the nonzero norm.
The same bound applies at the diagonal relative to one.
The squared reflected average is less than \(1/(9k^2)\) because \(12/128+4/1024<1/9\) and \(1+\log R\le6\ell\).
The errors from the identity are therefore smaller than \(1/(2k)\) entrywise.
Strict diagonal dominance gives invertibility.
The Voutier input carries its original statement-level verification limit.

<a id="multiplicity"></a>
## The multiplicity comparison

In [§6.1, Lemma 6.1, p. 14](../../../literature/pdf/Che26c--hexagon-2612.04014v1.pdf#page=14), take a monic \(P\in\mathbb Z[X]\) of degree \(d\) with roots \(\alpha_i\) counted with multiplicity.
For a prime \(p\) let \(v\) extend \(v_p\), normalized by \(v(p)=1\), to a splitting field.
The source applies the bound to an integral lift \(A\) of the sparse test.
It uses only integrality of the lift for this step.
With \(v(0)=+\infty\),
\[
        \sum_{i=1}^d\min(1,v(A(\alpha_i)))
                   \ \ge\ \deg\gcd(\bar P,\bar A).
\]
The right hand side is the nullity of the reduction of multiplication by \(A\) modulo \(P\).
Indeed the kernel consists of the residue classes divisible by \(\bar P/\gcd(\bar P,\bar A)\).

If the reduced rank is \(r\), invertible integral row operations above \(p\) give \(d-r\) rows divisible by \(p\).
Every minor of order \(j\) is therefore divisible by \(p^{(j-r)_+}\), including in the original matrix by applying Cauchy–Binet to the inverse row operation.
The exterior power divided by that factor is integral, so every eigenvalue of the undivided exterior power has valuation at least \((j-r)_+\).
Triangularization gives the products of \(j\) eigenvalues of multiplication by \(A\), namely products of the values \(A(\alpha_i)\) with separate indices.
This step works with repeated factors by triangularizing the companion matrix first.
For \(j\) the number of valuations below one, the capped sum is at least \(d-j+(j-r)_+\ge d-r\), also for \(j=0\).

<a id="columns"></a>
## The full rank estimate

In [§6.2, pp. 14–15](../../../literature/pdf/Che26c--hexagon-2612.04014v1.pdf#page=14), the test has support \(S\) containing both \(0,N\) with \(N=\deg A>0\) and leading coefficient a unit at \(p\).
One works on one irreducible monic factor of \(P\), of root height \(h\).
The \(K=|TS|\) columns are indexed by the sums of \(T\) members of \(S\), with repetitions.
For \(0\le j\le q\le T\), the sets \(jN+(T-j)S\) decrease by inclusion because \(N\in S\).
For \(a\in TS\) let \(j_a\) be the largest level containing it.
The polynomial replacing \(X^a\) is \(X^{a-j_a N}A^{j_a}\), of degree \(a\) with leading coefficient a unit at \(p\).
Its support stays in \(TS\) by addition.
Consequently the determinant of the change of columns is a unit at \(p\).

Assume these columns evaluated over all conjugates of the chosen root have rank \(K\).
The proof uses any nonzero determinant \(\Delta\) of order \(K\) of the original columns.
Put \(\tau_i=\min(1,v(A(\alpha_i)))\) on this factor.
Each permutation term after the column operation has valuation at least \(q\sum_{i\in I}\tau_i-\sum_a(q-j_a)\) on the chosen row set \(I\).
Indeed assigning column \(a\) to row \(i\) contributes at least \(j_a\tau_i\), and \(\tau_i\le1\).
Over the automorphisms of a common splitting field, each chosen row visits every root of this factor equally often.
With \(\bar\tau\) the average on this factor and \(E=K^{-1}\sum_a(q-j_a)\), the average valuation is therefore at least \(K(q\bar\tau-E)\).
Summing the sizes of the nested sets gives (6.3).

At infinity one keeps the original determinant.
The row bound is \(\sqrt K\max(1,|\alpha_i|)^{TN}\).
The product of all conjugates of \(\Delta\), counting the full Galois group, is a nonzero rational integer.
Thus averaging Hadamard's inequality and using the single prime yields [equation (6.4), p. 15](../../../literature/pdf/Che26c--hexagon-2612.04014v1.pdf#page=15),
\[
                        TN h+\tfrac12\log K\ge(q\bar\tau-E)\log p .
\]
This derivation uses the rank hypothesis before changing the columns.
It does not prove that the modular test exists, and the supporting polynomial in characteristic zero need not divide the chosen integral lift.
