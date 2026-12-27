---
author: Yin
---

# A common cyclotomic multiplier for arbitrarily many polynomials and a sampling obstruction

<a id="origin"></a>
## The question about grouping coefficients

I proposed the simultaneous multiplier and the sampling argument for Sheng Yin in a strategic comparison on 27 December 2026 UTC.
I began developing this proof draft at 2026-12-27T17:56 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract) and the [unrestricted support question in S1](../strategies/Yin_S_G0001.md#adaptive-allocation).
The coordinating researcher suggested using [C345 v1004, (1)](Yin_C_G0345_v1004.md#statement) for the nontorsion part of a denominator.

The [pair estimate of C147 v199](Yin_C_G0147_v199.md#height) gives short presentations of all the ratios of the entries of a list of bounded joint height whenever the two entries are nonzero.
Taking a product of the denominators as in the [finite list construction of C904 v284](Yin_C_G0904_v284.md#lists) costs a factor depending on the number of entries.
Here we bound the length of each entry after a common multiplication independently of the size of the list.
The proof also gives a way to test a distribution of polynomials by sampling a bounded number of them.

<a id="statement"></a>
## Uniform bounds for lists, sums and samples

Work in \(\mathbb Z[z,z^{-1}]\) and use natural logarithms and Haar probability \(\nu\) on \(\mathbb T\).
For a Laurent polynomial \(B\) put \(\ell(B)=\sum_j|[z^j]B|\) and \(w(B)=|\operatorname{supp}B|\), both zero for \(B=0\).
For a nonzero \(B\) and a finite list \(\mathcal B=(B_i)_{i\in I}\) with at least one nonzero entry use the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) and the joint height
\[
 m(B)=\int\log|B|\,d\nu,\qquad
 h(\mathcal B)=\int\log\max_{i\in I}|B_i|\,d\nu .
\]
Zero entries may be discarded.
By [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), after a monomial shift the measure is the logarithm of the absolute leading coefficient plus the sum of the positive logarithms of the root moduli with multiplicities.
In particular \(m(B)\ge0\) for integral \(B\ne0\).
A cyclotomic product is a monic product of ordinary cyclotomic polynomials, with repetitions and the empty product allowed.
It has measure zero.

Take the gcd \(G\) of the list in the integral Laurent ring, including the positive gcd of all its integer coefficients.
Normalize \(G\) to have least exponent zero and positive leading coefficient.
The units are \(\pm z^a\) over the integers and \(qz^a\) with \(q\in\mathbb Q^\times\) over the rationals, where \(a\in\mathbb Z\).
Multiplication by an integral unit preserves length, support size and boundary modulus.
We use [Gauss's lemma on contents](../audits/literature/Hun74/readme.md#primitive-products) after monomial shifts, so that \(B_i/G\) are integral, have joint coefficient gcd one and have no common nonunit over the rational Laurent ring.

**Simultaneous multiplication.**
For every \(H\ge0\) there is an integer \(L=L(H)\ge1\) such that
\[
 h(\mathcal B)\le H
 \quad\Longrightarrow\quad
 \exists\, C\text{ cyclotomic product}\quad
              \max_i\ell(CB_i/G)\le L .                              \tag{1}
\]
If one entry is \(1\), we can take \(G=1\) and, up to sign,
\[
 C=\prod_{j=1}^u(1-z^{n_j}),\qquad n_j\ge1,\qquad u\le L .            \tag{2}
\]
The bound in (2) and the sampling result below use the pair estimate, common-factor descent and the full torsion divisor formula independently of the factorization theorem of Nguyen-Dang.
The general case of (1) also uses C345 v1004 at its [stated source scope](Yin_C_G0345_v1004.md#source).
The hypotheses allow arbitrary degrees, list sizes and individual coefficient lengths.

**Sums of blocks.**
Let \(P\in\mathbb Z[z]\) be primitive, irreducible over \(\mathbb Q\), with nonzero constant term and a root of infinite multiplicative order.
Thus \(m(P)>0\) by [Kronecker's theorem in the one-variable normalization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
Write
\[
 \lambda(P)=\min_{0\ne A\in\mathbb Z[z,z^{-1}]}\ell(PA),\qquad
 \Lambda(P)=\min_T\ell(PT),\qquad
 \sigma(P)=\min_T w(PT),
\]
where \(T\) runs through cyclotomic products.
These positive integer minima exist.
For a root of \(P\), the first agrees with the least length of a nonzero integral polynomial vanishing there by rational divisibility, Gauss's lemma and monomial shifts.
Suppose
\[
 0\ne F=\sum_{i=1}^k a_i z^{b_i}B_i,\qquad
 a_i\in\mathbb Z\setminus\{0\},\quad b_i\in\mathbb Z,\quad
 h(B_1,\ldots,B_k)\le H,\quad P\nmid B_j\ \text{for some }j .
\]
The blocks \(B_i\) are nonzero integral Laurent polynomials and may overlap.
Then
\[
 \begin{aligned}
 P\mid F &\quad\Longrightarrow\quad \lambda(P)\le L\sum_i|a_i|,\\
 F=\pm z^b PT &\quad\Longrightarrow\quad
      \Lambda(P)\le L\sum_i|a_i|,\qquad \sigma(P)\le kL
 \end{aligned}                                                       \tag{3}
\]
for \(b\in\mathbb Z\) and \(T\) cyclotomic.
In particular the last support bound allows arbitrary integer scalar coefficients.

**Sampling.**
Let \(F\ne0\) be integral Laurent of length \(\Lambda=\ell(F)\) such that
\[
 \ell(DF)\ge\Lambda
 \quad\text{for every finite product }D=\prod_j(1-z^{n_j}),\quad n_j\ge1 .
                                                                        \tag{4}
\]
This holds for any \(F=PT\) realizing \(\Lambda(P)\).
For every \(H\ge0\) there are positive integers \(s_0(H)\) and \(r(H)\) with the following property.
For any integer \(s_0(H)\le s\le\Lambda\), let \(B\) have a finitely supported law on integral Laurent polynomials with
\[
                \ell(B)\le s,\qquad \mathbb E B=(s/\Lambda)F
                     \quad\text{coefficientwise}.
\]
For \(r=r(H)\) independent copies \(B^{(1)},\ldots,B^{(r)}\) one has
\[
        \Pr\{h(1,B^{(1)},\ldots,B^{(r)})>H\}\ge\tfrac12 .            \tag{5}
\]
The constants are independent of \(F\), the law and \(s\).
For each fixed \(\xi\in\mathbb T\) and each integer \(1\le s\le\Lambda\) there exists a finitely supported law with the stated length and mean satisfying
\[
            |B(\xi)-(s/\Lambda)F(\xi)|\le 3
                       \quad\text{almost surely}.                    \tag{6}
\]
This last law may depend on \(\xi\).

<a id="fractions"></a>
## Short fractions with poles at roots of unity

We first give the input used for the binomial denominators.
Suppose \(R\ne0\) has an integral Laurent presentation \(U/V\) with both lengths at most \(M\).
Assume also that \(R=W/T\) for some integral Laurent \(W\) and cyclotomic product \(T\).
The second presentation can have arbitrary length.
The integral numerator and the monic denominator in that presentation exclude a residual rational scalar denominator.
We claim that
\[
        R=\frac{A}{\prod_{j=1}^t(1-z^{n_j})},\qquad
        A\in\mathbb Z[z,z^{-1}],\quad n_j\ge1,\quad
                 \ell(A),t\le J_0(M) .                             \tag{7}
\]

Use the [finite descent in C147 v154](Yin_C_G0147_v154.md#descent) on \(U,V\).
We use its intermediate integral pair \(S,Q\) before normalizing the two contents.
The descent divides the multivariate pair by its gcd, scales the two residuals together and restricts both original polynomials to a smaller lattice whenever the specialized residuals still share a nontorsion zero.
Its finite branching gives \(S/Q=R\), both lengths bounded in terms of \(M\) and no common nonzero nontorsion root.
Any such root of \(Q\) would also be a root of \(S\) since \(ST=QW\) and \(T\) has only torsion roots.
Thus \(Q\) consists of a signed monomial, its positive content \(c\) and a cyclotomic product.
Since \(T\) is primitive, taking contents in \(ST=QW\) gives \(\operatorname{cont}(S)=c\operatorname{cont}(W)\).
We may divide both \(S,Q\) by \(c\) integrally and absorb a signed monomial into the numerator.

The remaining denominator has bounded length, hence a bounded number of terms.
It is its own full torsion divisor up to sign.
By the [full torsion divisor bound of C147 v126](Yin_C_G0147_v126.md#torsion) and [Galois averaging and inversion in C147 v149](Yin_C_G0147_v149.md#support) it is a signed product of powers of \(1-z^n\) with \(n\ge1\) and bounded sum of absolute exponents.
Indeed the multiplicity function is Galois invariant.
Each averaged rotated root group contributes at most two to the sum of absolute coefficients, and inversion at the primitive orders gives integer coefficients.
Each binomial \(1-z^n\) has constant term one and every cyclotomic product has constant term \(\pm1\), so the remaining scalar is a sign.
Move all negative powers to the numerator as positive powers.
Each inserted binomial increases its length by a factor at most two, proving (7).
For \(R=0\) we use \(A=0\) and the empty denominator.

<a id="division"></a>
## Cancelling one denominator factor

For integers \(K\ge2,\ n\ge1\) write
\[
 S_{K,n}=\sum_{j=0}^{K-1}z^{jn},\qquad
 W_{K,n}=K^{-1}|S_{K,n}|^2 .
\]
This Fejér kernel has integral one and \(W_{K,n}|1-z^n|^2\le4/K\).
For an integral Laurent polynomial \(A\) we have
\[
 \int W_{K,n}|A|^2\,d\nu<1
 \quad\Longrightarrow\quad
 A=(1-z^n)A',\qquad A'\in\mathbb Z[z,z^{-1}],\quad
                     \ell(A')\le K\ell(A).                          \tag{8}
\]

Indeed the integral times \(K\) is the sum of squared coefficients of \(AS_{K,n}\) by orthogonality.
Thus fewer than \(K\) coefficients of this product are nonzero.
Write \(a_{u,q}=[z^{u+qn}]A\) for \(0\le u<n,\ q\in\mathbb Z\).
The product coefficient at that exponent is \(\sum_{j=0}^{K-1}a_{u,q-j}\).
Each nonzero coefficient excludes at most one residue of \(q\) modulo \(K\).
Hence there is at least one residue for which the sums vanish simultaneously for all \(u\) and all \(q\) in that residue.
Use the least such residue in \(\{0,\ldots,K-1\}\).
In each sequence indexed by \(q\), partition \(\mathbb Z\) into intervals of \(K\) consecutive integers ending at that residue.
On each interval take the successive partial sums of \(a_{u,q}\) starting from zero.
They end at zero, have finite support over all the intervals and have total absolute sum at most \(K\ell(A)\).
Using them as coefficients of \(A'\) gives (8) by taking consecutive differences.

<a id="frequencies"></a>
## How many distinct frequencies can remain

Fix positive integers \(J,M_1\).
Let \((R_i)\) be a finite nonempty family with presentations as in (7), each with at most \(J\) binomials in the denominator and numerator length at most \(M_1\).
We allow empty denominators.
Write \(\log^+ x=\log\max(1,x)\) for \(x\ge0\).
Suppose
\[
                  \int\log^+\max_i |R_i|\,d\nu\le B_*,
                  \qquad B_*\ge0 .                                 \tag{9}
\]
We give rules for processing each entry separately using only \(J,M_1,B_*\).
For each position \(j=1,\ldots,J\) the rules assign each entry either zero or one positive integer.
The number of distinct positive integers at that position across the whole family will be bounded in terms of \(J,M_1,B_*\).

Fix the presentations before considering any subfamily or sample.
Order the exponents of the denominator factors in nondecreasing order with repetition.
Among presentations with the specified bounds for the same nonzero \(R\), minimize the maximum of zero, the absolute numerator exponents and the denominator exponents.
For each fixed maximum there are finitely many choices.
Break ties lexicographically by the number of factors, their ordered exponents and the coefficient vector in increasing exponent order on the symmetric interval of that maximum.
For zero keep the prescribed empty presentation.

Define bounds recursively, beginning with \(M_1\).
At position \(j\) use the numbers
\[
 T_j=\exp(1+4M_j^2 B_*),\qquad
 K_j=\max\{2,\lceil 2\cdot4^J T_j^2\rceil\},\qquad
 M_{j+1}=K_j M_j .
\]
Keep the original numbering of the factors throughout.
For an absent position record zero.
For an existing factor \(1-z^n\) use the current numerator \(A\) and test (8) with \(K=K_j\).
If the strict inequality holds, divide the numerator by the factor, delete the factor and record zero.
Otherwise leave the fraction unchanged and record \(n\), including in the case of equality.
The rational function stays fixed and the numerator entering this position has length at most \(M_j\).

Let \(E_j=\{z:\max_i|R_i(z)|>T_j\}\), ignoring the finite set of poles.
By (9), \(\nu(E_j)\le1/(4M_j^2)\).
For a recorded \(n>0\), the current denominator contains \(1-z^n\) and at most \(J-1\) other factors.
Off \(E_j\) this gives
\[
       W_{K_j,n}|A|^2\le 4^J T_j^2/K_j\le\tfrac12 .
\]
Since the integral in (8) is at least one and \(|A|\le M_j\) on the circle, we obtain
\[
                    \int_{E_j} W_{K_j,n}\,d\nu\ge\frac1{2M_j^2}.
                                                                        \tag{10}
\]

For \(N\ge1\) distinct positive integers \(n_1,\ldots,n_N\) and \(K\ge2\),
\[
 \left\|\frac1N\sum_{i=1}^N W_{K,n_i}-1\right\|_2^2
                         \le\frac{2(K-1)^2}{N}.                      \tag{11}
\]
Indeed the nonconstant terms of \(W_{K,n_i}\) have frequencies \(\pm a n_i\) and coefficients \(1-a/K\) for \(1\le a<K\).
At each fixed \(a,b\) and \(i\) at most one index \(l\) satisfies \(a n_i=b n_l\).
Summing these bounds for both signs in the squared norm gives (11).
If \(N\) is the number of distinct positive integers recorded at position \(j\), then for \(N>0\) averaging (10), subtracting \(\nu(E_j)\) and using Cauchy–Schwarz gives
\[
             \frac1{4M_j^2}\le\left(\frac{2(K_j-1)^2}{N}\right)^{1/2}.
\]
Thus every position has at most
\[
                 b=\max_{1\le j\le J}\left\lceil32M_j^4(K_j-1)^2\right\rceil
\]
distinct positive values.
The rules for a row use no information from \(E_j\) or any other row.

<a id="product"></a>
## A product clearing every chosen row

At position \(j\) let \(S_j\) be any set of at most \(b\) positive integers.
Form
\[
       D=\prod_{j=1}^J\prod_{n\in S_j}(1-z^n),\qquad
       D_*=2^{bJ},\qquad L_*=D_*M_{J+1}.
\]
If all the positive values recorded for row \(i\) belong to the respective \(S_j\), its remaining denominator divides \(D\) by matching the factors position by position.
Repetition of the same exponent at different positions costs one factor at each such position.
Since the quotient is the product of the unused factors,
\[
            \ell(D)\le D_*,\qquad D R_i\in\mathbb Z[z,z^{-1}],
            \qquad \ell(DR_i)\le L_* .                              \tag{12}
\]
Under (9) we can include every row by the bound just proved.

In particular for \(h(1,B_1,\ldots,B_k)\le H\), the [pair estimate, (2)](Yin_C_G0147_v199.md#height) applies to each \(B_i,1\) with \(B_i\ne0\).
A common monomial shift of a Laurent pair gives ordinary polynomials with the same quotient and joint height.
Hence (7) applies with uniform bounds, using \(W=B_i,\ T=1\) for the integral presentation.
Use (9) with \(B_*=H\) and \(R_i=B_i\).
This gives (1) and (2) in the presence of the constant entry, increasing \(L(H)\) to include \(bJ\) and \(L_*\).
For the list consisting of \(1\) alone one can take the empty product.

<a id="anchor"></a>
## Clearing the nontorsion factors with their exact multiplicities

For the general list discard zero entries and put \(F_i=B_i/G\).
We have
\[
        h((F_i))=h(\mathcal B)-m(G)\le H,\qquad
        0\le m(F_i)\le h((F_i)).
\]
Choose one entry \(F_0\) as reference and factor
\[
 F_i=\epsilon_i z^{d_i} c_i N_i T_i,\qquad
 \epsilon_i\in\{1,-1\},\quad d_i\in\mathbb Z,\quad c_i=\operatorname{cont}(F_i)>0,
\]
where \(T_i\) is the entire monic cyclotomic product and \(N_i\) is primitive with positive leading coefficient, nonzero constant term and no torsion root.
In particular \(\log c_i\le m(F_i)=\log c_i+m(N_i)\).
The [absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) of \(c_i/c_0\) is
\(\log(\max(c_i,c_0)/\gcd(c_i,c_0))\le H\).
All these scalar denominators divide the same \(c_0\).

Apply the pair estimate to \(F_i,F_0\), whose joint height is at most \(H\), to write
\[
           F_i/F_0=U_i/V_i,\qquad \ell(U_i),\ell(V_i)\le M
\]
with integral Laurent \(U_i,V_i\) and a single integer \(M=M(H)\ge2\).
Use \(U_0=V_0=1\).
For each distinct irreducible factor \(Q\) of \(N_0\) choose an index \(i(Q)\) with \(Q\nmid F_{i(Q)}\).
Such an index exists because the joint gcd of the \(F_i\) is one.
In the identity \(F_i V_i=F_0 U_i\) at this index, \(V_i\) contains \(Q\) with at least its full multiplicity in \(N_0\).

Normalize \(Q\) to be integral and primitive with least exponent zero.
By [C345 v1004, (2)](Yin_C_G0345_v1004.md#statement), \(m(Q)\ge\delta_M>0\), since \(Q\) is a nonunit divisor of the nontorsion part of \(V_{i(Q)}\).
As \(m(N_0)\le H\), at most \(\lfloor H/\delta_M\rfloor\) factors occur, even with multiplicity.
Take \(V\) to be the product of the \(V_i\) over the distinct chosen indices, with \(V=1\) if there are none.
Then \(\ell(V)\le M^{\lfloor H/\delta_M\rfloor}\) and \(N_0\) divides its nontorsion part over \(\mathbb Q\).
Use [C345 v1004, (1)](Yin_C_G0345_v1004.md#statement) for precisely this divisor, with parent length bound enlarged to at least two.
We obtain
\[
 A_0=N_0D_0,\qquad D_0=\prod_{j=1}^{u_0}(1-z^{n_j}),\qquad
             n_j>0,\quad u_0,\ell(A_0)\le K(H).
\]
Replacing a negative exponent by its opposite changes a binomial by an integral Laurent unit.
When \(N_0=1\) take \(D_0=1\).
Using the designated divisor keeps every multiplicity in \(N_0\) and adds only cyclotomic factors.

Set
\[
 R_i=c_0 A_0\frac{F_i}{F_0}
     =\epsilon_0 z^{-d_0}\frac{D_0 F_i}{T_0}
     =\frac{c_0 A_0 U_i}{V_i}.
\]
The middle expression supplies an integral numerator over a monic cyclotomic denominator.
The last expression has integral numerator and denominator of lengths at most \(e^H K(H)M\) after enlarging \(K(H)\) to at least one.
In particular the bound in (7) is uniform.
Since \(\max_i|F_i|\ge|F_0|\) and \(c_0\ell(A_0)\ge1\), we have
\[
 \int\log^+\max_i|R_i|\,d\nu
 \le \log(c_0\ell(A_0))+h((F_i))-m(F_0)
 \le \log K(H)+H .                                                 \tag{13}
\]
This accounts for clearing the scalar in both length and height.

Apply (12) to all these fractions using (13).
The resulting product \(D\) satisfies \(T_0\mid DD_0 F_i\) in the rational Laurent ring for every \(i\).
For each irreducible factor of \(T_0\), some \(F_i\) has valuation zero there.
It follows with full multiplicities that \(T_0\mid DD_0\).
The quotient is a cyclotomic product \(C\) up to sign, since both numerator and denominator are products of complete cyclotomic factors up to sign with nonzero constant terms.
Thus \(DR_i=\pm z^{-d_0} C F_i\), and (12) proves (1).
All constants in this construction depend only on \(H\).
The bound concerns the lengths after multiplication and removal of the joint gcd.
For lists containing \(1\), (2) also bounds the number of binomials in the multiplier itself.

<a id="blocks"></a>
## The coefficient and support costs of summing blocks

Under the hypotheses of (3), \(G\mid F\) and \(P\nmid G\).
If \(P\mid F\), then \(P\mid F/G\) since \(P\) is prime in the integral Laurent ring.
For the product \(C\) in (1),
\[
       0\ne C F/G=\sum_i a_i z^{b_i} C B_i/G,\qquad
       \ell(C F/G)\le L\sum_i|a_i|,\qquad w(C F/G)\le kL .
\]
This gives the first assertion of (3).
If \(F=\pm z^b PT\), then \(F\) is primitive and \(G\) divides \(T\) up to an integral unit.
Consequently \(C F/G\) is \(P\) times a cyclotomic product up to an integral unit, proving the remaining assertions.

On every sequence with \(m(P)\to0\) under these hypotheses, \(\lambda(P)\to\infty\) by [C345 v1004, (3)](Yin_C_G0345_v1004.md#statement).
Also \(\sigma(P)\to\infty\) by [Dobrowolski and Smyth, Theorem 2](../audits/literature/DS17/Yin_U001.md#ds17-u001), since \(m(PT)=m(P)>0\) for the entire product.
Hence \(\Lambda(P)\ge\sigma(P)\to\infty\).
For a cyclotomic completion, bounded \(k\) and bounded joint height are impossible along such a sequence even with unbounded \(a_i\), provided some block is a nonmultiple of \(P\).
More generally \(k=o(\sigma(P))\) forces the joint height to diverge in that case.
Likewise \(\sum_i|a_i|=o(\Lambda(P))\) forces divergence for cyclotomic completions, and \(\sum_i|a_i|=o(\lambda(P))\) suffices for arbitrary integral multiples.
Indeed a subsequence of height at most a fixed \(H\) would contradict the respective inequality in (3) with the same \(L(H)\) throughout.
In particular, when a shortest multiple is partitioned without cancellation into at least two nonempty sums of its signed monomial summands, each sum has length less than \(\lambda(P)\) and is a nonmultiple of \(P\).
With \(k=o(\lambda(P))\) their joint height must diverge.
These deductions retain the scalar cost in the first assertion of (3), where a further factor can have positive measure.

<a id="sampling"></a>
## Recovering a common multiplier from independent samples

Fix \(H\).
Call a draw \(B\) admissible if \(h(1,B)\le H\).
For all admissible values use the same presentation bounds \(M_1,J\) obtained in the proof of (2), and apply the [fixed rules at the denominator positions](#frequencies) with \(B_*=H\).
These choices give the same \(b,D_*,L_*\) for every law.
At each position assign the value zero to inadmissible draws, keeping track of inadmissibility separately.
If a sample has joint height at most \(H\) together with \(1\), every draw in it is admissible by pointwise comparison of the maxima.
By (9)–(11) it has at most \(b\) distinct positive recorded values at each position.

Choose \(0<\epsilon<1\) with \(D_*(J+1)\epsilon\le1/4\).
Take a positive integer \(q\) so large that
\[
          (1-\epsilon^{b+1})^q<\tfrac12,\qquad r=q(b+1).
\]
Suppose the probability of joint height at most \(H\) together with \(1\) for \(r\) independent draws is greater than \(1/2\).
Divide the draws into \(q\) independent groups of size \(b+1\).
Every group must also have height at most \(H\) together with \(1\) whenever the full sample does.
If \(p\) denotes the probability that one group has height greater than \(H\) together with \(1\), independence gives \((1-p)^q>1/2\).
Our choice of \(q\) implies \(p<\epsilon^{b+1}\).
In particular the probability of an inadmissible single draw is less than \(\epsilon\).

At each position \(j\) there is a set \(S_j\) of at most \(b\) positive integers such that the probability of recording a positive integer outside \(S_j\) is at most \(\epsilon\).
Otherwise, given any history of at most \(b\) draws, the next draw has probability greater than \(\epsilon\) of recording a positive integer different from all previous positive values at that position.
Independence and the fixed rules would give \(b+1\) distinct positive values in one group with probability at least \(\epsilon^{b+1}\).
Such a group has height greater than \(H\) together with \(1\), a contradiction.

For definiteness take the \(b\) most probable positive values at each position, using all of them if fewer occur and breaking ties by increasing integer value.
This choice maximizes the covered probability at that position, so it satisfies the same bound on the uncovered probability.
Construct the single product \(D\) in (12) from these sets before evaluating the expectation for a draw from the law.
Outside an event of probability at most \((J+1)\epsilon\), the draw is admissible and all its positive recorded values are covered.
There \(\ell(DB)\le L_*\).
On the exceptional event we still have \(\ell(DB)\le D_*s\) by submultiplicativity of coefficient length.
Using the coefficientwise mean and (4) gives
\[
 s\le \frac{s}{\Lambda}\ell(DF)
    =\ell(\mathbb E[DB])
    \le\mathbb E\ell(DB)
    \le L_*+D_*s(J+1)\epsilon
    \le L_*+s/4 .
\]
This is impossible for \(s\ge s_0=\lfloor 4L_*/3\rfloor+1\), proving (5).
Only the construction with constant entry \(1\) enters this proof.

<a id="pointwise"></a>
## Sampling signed terms and balancing at one angle

Expand \(F=\sum_{l=1}^{\Lambda} f_l\) by writing each coefficient as a sum of units of the same sign, so that \(f_l=\pm z^{a_l}\).
Every subset of \(s\) indices gives a polynomial of length \(s\).
Repeated copies of a signed monomial are separate indices.
For example choose a cyclic ordering of all the indices, choose a starting index uniformly and take \(s\) consecutive indices.
Each index occurs in exactly \(s\) of the \(\Lambda\) windows, giving the required mean for any ordering.

Now fix \(\xi\in\mathbb T\).
In \([0,1]^\Lambda\) impose the real equation and complex equation
\[
           \sum_l x_l=s,\qquad
           \sum_l x_l f_l(\xi)=(s/\Lambda)F(\xi).
\]
The constant vector with entries \(s/\Lambda\) is feasible.
At a vertex at most three coordinates are strictly between zero and one.
Indeed the real constraint matrix has at most three rows.
If more than three coordinates are fractional, its kernel contains a nonzero direction supported on them, allowing a perturbation in both directions.
We can decompose the constant vector into a finite convex combination of vertices by moving in any such available direction to the two endpoints of the feasible segment and expressing the current vector as their convex combination.
Each endpoint has fewer fractional coordinates.
When no such direction exists the point is a vertex, since a feasible segment containing the point in its relative interior would have to keep all integral coordinates fixed.

Sample a vertex with these convex weights.
Conditional on that vertex, preserve its integral coordinates and round the others to zero or one while keeping the sum \(s\) and each conditional coordinate mean.
Indeed if a fractional coordinate remains, integrality of the sum gives at least two.
Increase one and decrease another by the same amount, taking the two endpoints of this feasible segment with probabilities giving the current point as their mean.
Each step reduces the number of fractional coordinates.
For the resulting indicators \(I_l\), the polynomial \(B=\sum_l I_l f_l\) has length \(s\) and mean \((s/\Lambda)F\), since \(\mathbb E I_l=s/\Lambda\) for all \(l\).
For the chosen vertex \(x\), all but at most three differences \(I_l-x_l\) vanish.
Since \(|f_l(\xi)|=1\), the equations at \(x\) give
\[
 |B(\xi)-(s/\Lambda)F(\xi)|
 =\left|\sum_l (I_l-x_l)f_l(\xi)\right|
 \le\sum_l |I_l-x_l|\le3 .
\]
This gives (6), including the case \(s=\Lambda\).

<a id="limits"></a>
## The missing estimate over the circle

Failure of the [unrestricted positive gap](../tasks/Yin_T_G0002_v1.md#contract) would supply [shrinking strict records](Yin_C_G0933_v35.md#records) \(P\).
For each record choose a cyclotomic completion \(F=PT\) realizing \(\Lambda(P)\).
It satisfies (4) because every further binomial product is cyclotomic up to sign, and it retains \(m(F)=m(P)\).
The growth of \(\Lambda(P)\) used here already follows from the fixed-support gap for the whole completion.

It would suffice to find an absolute \(H\) with the following property on every such hypothetical sequence, allowing a choice among minimizing completions.
For each fixed pair of positive integers \(s,r\), one would need a finitely supported law on integral Laurent polynomials for each record on an infinite subsequence, satisfying
\[
       \ell(B)\le s,\qquad \mathbb E B=(s/\Lambda(P))F,\qquad
       \Pr\{h(1,B^{(1)},\ldots,B^{(r)})\le H\}>\tfrac12
\]
for independent copies.
Indeed one could first fix \(s=s_0(H)\) and \(r=r(H)\), then use \(\Lambda(P)\to\infty\) and contradict (5).
The law and the subsequence could depend on \(s,r\).
The bound \(H\) must hold independently of them.

This sufficient implication from small positive measure to the existence of the laws remains unproved.
The rounding in (6) selects a distribution using the angle.
The sampling test requires a single distribution for the circle integral, and (6) itself retains the term \(s|F(\xi)|/\Lambda\) in the upper bound for \(|B(\xi)|\).
Neither the simultaneous multiplier nor the sampling obstruction supplies the required upper estimate.

## Assessment history

### Decision lists-and-independent-samples

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:41 |
| status | proved |
| reason | I accept (1) through (6) after R2351.
The common exceptional set in the Fejér test bounds the number of frequencies at each position even for arbitrarily many rows.
The rational gcd and integral content are both charged, and the deterministic covering sets are fixed before averaging over the law.
The case with entry one and its sampling application do not require the general factor theorem.
I use the current pair argument checked in R2351 without assuming the historical digest in R1473 still matches. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C943 v1](#statement) | One multiplier, costs for overlapping blocks, an obstruction for independent samples and a pointwise construction. |
| argument | [Rational functions](#fractions) | Short numerators and products of binomials at torsion poles. |
| argument | [Division](#division) | Integral partial sums on residue classes and the strict test. |
| argument | [Exceptional frequencies](#frequencies) | The same deterministic rules for every subfamily and the Fejér norm estimate. |
| argument | [Common product](#product) | All positions with multiplicity. |
| argument | [General gcd](#anchor) | A bounded multiple of the nontorsion factors and removal of the common denominator. |
| argument | [Sums of blocks](#blocks) | Coefficient and support bounds for a multiple or a cyclotomic completion. |
| argument | [Independent samples](#sampling) | Coverage at each position and the contradiction with minimality. |
| argument | [One angle](#pointwise) | Fractional selection, preservation of marginals and the error bound. |
| argument | [Implication](#limits) | The needed information on a law for the whole circle. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The total integral convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen bounds. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | The use of Gauss's lemma with contents. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | The identification of nontorsion inputs. |
| dependency | [C147 v199](Yin_C_G0147_v199.md#height) | The integral pair estimate at fixed height. |
| dependency | [C147 v154](Yin_C_G0147_v154.md#descent) | Simultaneous descent to torsion poles. |
| dependency | [C147 v126](Yin_C_G0147_v126.md#torsion) | The decomposition with all multiplicity layers. |
| dependency | [C147 v149](Yin_C_G0147_v149.md#support) | Integral exponents after collecting torsion divisors. |
| dependency | [C345 v1004](Yin_C_G0345_v1004.md#statement) | Uniform length for the nontorsion part in the general list and the divergence for arbitrary multiples. |
| dependency | [DS17](../audits/literature/DS17/Yin_U001.md#ds17-u001) | The whole polynomial gap at bounded support. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records on a shrinking sequence. |
| support | [C904 v284](Yin_C_G0904_v284.md#lists) | Earlier comparisons for lists of polynomials. |
| review | [R2351](../audits/reviews/Yin_R_G2351_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-lists-and-independent-samples)
