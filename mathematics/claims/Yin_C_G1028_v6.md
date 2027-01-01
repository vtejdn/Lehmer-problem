---
author: Yin
---

# How large can the prime be in a cyclotomic correction of a logarithmic derivative?

<a id="origin"></a>
## Comparing the reduction with the residues in characteristic zero

On 1 January 2027 UTC I proposed these tests as a strategy delegate for Sheng Yin and developed the argument on assignment in [S94](../strategies/Yin_S_G0094.md#mechanism) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher suggested testing long gaps against the exact differential residues in the original presentation.
The [shortened presentation](Yin_C_G1028_v3.md#statement) gives a cover by groups of roots of unity after reduction, and the [bound for a single coset](Yin_C_G1028_v4.md#consequences) forces at least one group to be large.
Two conjugates that reduce into the same group give the upper bound.
I then keep the original presentation, differentiate inside its short blocks and compare the two ends of a minimal vanishing sum.
Eliminating the prime between two conjugates gives an equation over a field of degree at most the square of the original degree.

<a id="statement"></a>
## Bounds for the prime, the exponent gaps and the exterior moduli

Use natural logarithms and probability arclength \(\nu\) on the unit circle as in [Den09, arXiv:0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial \(F(X)=c\prod_i(X-z_i)\) and a rational function \(Z\), put
\[
 m(F)=\int\log|F|\,d\nu=\log|c|+\sum_i\log^+|z_i|,
 \qquad I(Z)=\int\log^+|Z|\,d\nu,\qquad
 \log^+x=\log\max(1,x)\quad(x\ge0).
\]
The [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows by removing zeros at the center and applying [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
Count roots with multiplicity, clear Laurent shifts by a monomial and disregard the finite set of poles on the circle in \(I\).
Write \(\ell(F)\) for the sum of absolute coefficients of a Laurent polynomial.
Use the [absolute logarithmic Weil height of Smy08, arXiv:math/0701397v2, §§1–4, pp. 322–327](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(h_{\rm abs}(z)=m(P_z)/\deg P_z\) for the primitive integer minimal polynomial \(P_z\) with positive leading coefficient.

Let \(\mathfrak m_j\) be the least positive \(m\) among nonzero integer polynomials of degree at most \(j\).
Consider any sequence of monic [strict records](Yin_C_G0933_v35.md#records) \(P\) of degree \(d\) with
\[
           0<\mu=m(P)=\mathfrak m_d<\mathfrak m_{d-1},
           \qquad \mu\longrightarrow0,\qquad h=\mu/d .
\]
On a tail \(P\) is irreducible and reciprocal of even degree with constant term one, and every positive power of any root has degree \(d\).
Let \(\Omega\) be its root set.
For each input take a prime \(p>d\), a product \(C\) of cyclotomic polynomials up to sign, allowing repetitions and the empty product, and \(E\in\mathbb Z[X^{\pm1}]\).
With bars denoting reduction modulo \(p\), require
\[
 R=dP-XP',\qquad \frac{\bar E}{\bar C}=\frac{\bar R}{\bar P}
       \quad\text{in }\mathbb F_p(X),\qquad
 f=\frac{E}{pC}-\frac{R}{pP},\qquad y=\log p .
\]
Assume for some fixed \(0<\epsilon<1/8\) that
\[
                      H=\mu+I(f)\le(1/8-\epsilon)\log\log\log d .       \tag{1}
\]
All conclusions are on a tail, with \(p,E,C\) allowed to vary.

**Range of the prime.**
For every fixed \(0<\delta<1\) we have
\[
           \boxed{\quad \exp((\log d)^{1-\delta})< y\le d^{3+o(1)} .\quad}        \tag{2}
\]

**A relation from the original function.**
There are integral Laurent polynomials \(A,B\) with
\[
 \begin{gathered}
   B(\alpha)=pA(\alpha)\ne0\quad(\alpha\in\Omega),\\
   q=|\operatorname{supp} A|+|\operatorname{supp} B|
           \le(\log d)^{o(1)},\qquad
   J=\log\big(2\ell(A)+2\ell(B)\big)\le(\log d)^{1+o(1)} .
 \end{gathered}                                                        \tag{3}
\]
The terms of \(B\) and \(-pA\) have separate labels even at a shared exponent.
Their sum at \(\alpha\) has no vanishing nonempty proper sublist.
The conclusions below hold for every minimal vanishing sublist meeting both rows in the [construction](#mixed).
Let \(W\) be the maximum exponent minus the minimum in the union of the two supports of this sublist.
Write \(G\) for the largest difference between consecutive distinct exponents in the union.
Then
\[
 \boxed{\quad y-J\le Wh\le(q-1)(y+J),\qquad
           \frac{W}{q-1}\le G\le\frac{y+J}{h} .\quad}                 \tag{4}
\]
In particular \(W>0\) and \(W\le d^{4+o(1)}\).

**Two tests on the exterior roots.**
For \(F=A,B\) write \(n_F^-=\min\operatorname{supp} F\) and \(n_F^+=\max\operatorname{supp} F\).
Put
\[
 m_-=n_A^- -n_B^-,\qquad m_+=n_B^+ -n_A^+,\qquad
 t_\gamma=\log|\gamma|\quad(\gamma\in\Omega).
\]
Choose either end.
The offsets at the left are \(j-n_F^-\), and at the right they are \(n_F^+-j\), for each \(j\in\operatorname{supp} F\) in its own row.
If \(0\le a<b\) and both rows have no offsets in \((a,b]\) at the chosen end, then with the corresponding sign
\[
       \boxed{\quad \sum_{t_\gamma>0}
           \min\big(|y-m_\pm t_\gamma|, b t_\gamma\big)
                       \le 2a\mu+2dJ .\quad}                          \tag{5}
\]
Give each exterior root weight \(t_\gamma/\mu\) and denote this probability by \(\omega\).
With \(Q=(y/J)^{1/(2q+2)}\) and \(u_\pm=m_\pm h/y\), we have \(Q\to\infty\) and
\[
      \boxed{\quad
       \omega\left\{\gamma:\left|\frac{h}{t_\gamma}-u_\pm\right|>
                         Q^{-1/2}\right\}\le 4Q^{-1/2}
                      \quad\text{for both signs} .\quad}             \tag{6}
\]
Thus \(u_- - u_+\to0\) and every subsequence has a further one with \(u_\pm\to u\in[0,1/2]\).
Along this further subsequence a set of \((u+o(1))d\) exterior roots carries weight \(1-o(1)\).
For \(u>0\) these roots have \(t_\gamma/h\to1/u\) uniformly.

**Elimination of the prime.**
Fix any \(\alpha,\beta\in\Omega\) from distinct inverse pairs.
Expand
\[
                      B(\alpha)A(\beta)-A(\alpha)B(\beta)=0           \tag{7}
\]
with a separate label for each ordered pair of terms in each product.
Partition this list in any way into nonempty minimal vanishing sublists.
For at least one of the sublists there are terms \(T_i=c_i\alpha^{r_i}\beta^{s_i}\) and \(T_j=c_j\alpha^{r_j}\beta^{s_j}\) with
\[
 \begin{aligned}
    |r_i-r_j|&\ge G,\\
    h_{\rm abs}(T_i/T_j)
        &\ge (1-o(1))Gh-2J
         \ \ge\ (1-o(1))\frac{y}{q-1}.
 \end{aligned}                                                       \tag{8}
\]
The coefficients \(c_i\) include the signs.
The whole list has at most \(q^2\) terms and \(\sum_i|c_i|\le e^{2J}\).

**Restriction for a fixed number of intervals.**
This part is conditional on the [relative Jacobian input](#scope) used in C933 v58.
On any subsequence with \(y\ge d^\kappa\) for one fixed \(\kappa>0\), the union of the supports in (3) cannot be covered by a fixed number of intervals of length \(o(W)\).
More precisely, take any minimal sublist of (7) whose first exponents span at least \(G\).
Write \(D\) for the larger of its two coordinate spans.
Its exponent pairs cannot be covered by a fixed number of squares of side \(o(D)\) parallel to the coordinate axes.
In particular its number of terms tends to infinity.

<a id="inputs"></a>
## The original integral pair and the size of its coefficients

We use [C933 v35, (9) and the norm descent](Yin_C_G0933_v35.md#records) at the [scope of C1028 v1](Yin_C_G1028_v1.md#support).
In particular \(d\to\infty\), all roots are nontorsion units of absolute height \(h\) and distinct roots remain distinct under every positive power.
Here \(\exp\mu\) is eventually below the real root greater than one of \(X^3-X-1\).
This gives reciprocity by [Smy71, printed p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) with the [recorded qualification on the coefficient lemma](../audits/literature/Smy71/Yin_U001.md#smy71-coefficient-lemma).

The congruence gives an integral Laurent polynomial \(Y=(PE-CR)/p\).
We have \(f=Y/(PC)\) and \(pY(\alpha)=C(\alpha)\alpha P'(\alpha)\ne0\) for each \(\alpha\in\Omega\).
Thus the residue of \(f\) at \(\alpha\) is \(\alpha/p\), and that of \(f(X)\,dX/X\) is \(1/p\).
By [C1028 v3, the integral pair](Yin_C_G1028_v3.md#poles), cancellation and a common shift give coprime integer polynomials \(Y_0,D_0\) with \(P\mid D_0\), \(m(D_0)=\mu\) and \(\int\log\max(|Y_0|,|D_0|)\,d\nu=H\).
Indeed \(PC\) is primitive and every cancelled nonconstant factor away from zero is cyclotomic.
The pole estimate of [C1028 v1, (3)](Yin_C_G1028_v1.md#height) gives \(\mu\gg(1+H)^3 e^{-36H}\).
Together with (1), this gives
\[
           1+\mu^{-1}\le(\log d)^{o(1)},\qquad
           k=e^{4H},\qquad k^2\le(\log\log d)^{1-8\epsilon}.           \tag{9}
\]

Apply [C147 v310, (8)](Yin_C_G0147_v310.md#rounding) with the [coefficient and integrality conclusions of C147 v293, (5)](Yin_C_G0147_v293.md#upper) at the identity matrix.
The poles ensure a nonconstant quotient and coprimality permits a common integral multiplier.
As in [C1028 v3, (8)](Yin_C_G1028_v3.md#rows), the resulting presentation \(f=U/V\) has
\[
 s_0=|\operatorname{supp}U\cup\operatorname{supp}V|,\qquad
 \log(2s_0)\ll k^2,\qquad
 J_0=\max\{1,\log(\ell(U)+\ell(V))\}\ll k^2 .                         \tag{10}
\]
Each original row has measure at most \(H\), so the logarithm of the maximum coefficient after multiplication is \(O(1+H)\).
Summing over the supports adds at most \(\log(2s_0)\).
The multiple \(V\) of \(P\) has at least two terms since its roots include \(\Omega\).

<a id="cover"></a>
## The groups covering the reduced roots

Let \(\Lambda\) be the distinct roots of \(\bar P\) in \(\overline{\mathbb F}_p\) and write \(U_T=\{z:z^T=1\}\) there for \(T\) prime to \(p\).
Put \(L=\log(3d(1+y))\).
Use [C1028 v3, (3)](Yin_C_G1028_v3.md#statement) at precision \(1/2\) for the same \(P,p,E,C\).
Write \(E_*,C_*\) for the new admissible pair and \(f_*=E_*/(pC_*)-R/(pP)\).
The integral presentation \(f_*=U_*/V_*\) has denominator support size \(s\) and joint span at most \(N\), where for an absolute \(c\)
\[
        \log(2s)\ll k^2,\qquad N=d(1+y)\exp(c k^2)(2L)^{c k}.
\]
We use the span before common division.
For the [order argument in C1028 v3](Yin_C_G1028_v3.md#period), every \(z\in\Lambda\) has multiplicity in \([1,d]\), hence gives a pole of \(d-X\bar P'/\bar P\) since \(p>d\).
Thus \(\bar C_*(z)=0\) by the congruence for the new pair.
For its order \(a\), that argument gives a factor \(\Phi_{ap^j}\) of \(C_*\) with \(j\ge0\), and \(C_*\) divides \(V_*\) in the Laurent ring.

Fix one exponent \(e_0\) of \(V_*\).
By [C345 v204, the rational relation at a root of unity](Yin_C_G0345_v204.md#orders), a minimal vanishing subsum containing that term at a primitive \(ap^j\)-th root includes a term at another exponent \(e_i\) with
\[
                   a\mid Q_s |e_i-e_0|,\qquad
                   Q_s=\prod_{\substack{\ell\le s\\\ell\ {\rm prime}}}\ell .
\]
This uses the local proof for rational coefficients.
The attribution to Mann's Theorem 1 and the calculation for every ratio are recorded in [Eve99, published edition, §2, pp. 46–48, after (2.1) and in (2.2)–(2.5)](../audits/literature/ND26/Yin_U005.md#nd26-u005-mann).
The original proof by Mann was outside that inspection.
Removing the \(p\)-part of each \(Q_s|e_i-e_0|\) gives a cover of \(\Lambda\) by at most \(s-1\) groups \(U_T\), each with
\[
         T\le d(1+y)\exp\big(c k^2+s\log(2s)\big)(2L)^{c k}.          \tag{11}
\]

Apply [C1028 v4, (4)–(5)](Yin_C_G1028_v4.md#consequences) to \(V\) from (10) with \(s_0,J_0\).
The hypotheses hold by (9)–(10) and the degree of every power.
The auxiliary parameter called \(W\) in that estimate is \((s_0-1)J_0/\mu\).
In (4) above \(W\) always denotes the actual span after selecting terms.
Thus \(|\Lambda|\ge d/(s_0-1)\) and, for each fixed \(0<\eta<1\), a union of \((\log d)^{o(1)}\) such groups with \(T\le d\exp((\log d)^{1-\eta})\) covers only \(o(|\Lambda|)\) roots.
If \(\log y\le(\log d)^{1-\delta}\) infinitely often for some fixed \(0<\delta<1\), then \(L=O(\log d)\) there.
Since \(s\le(\log d)^{o(1)}\), every group in (11) satisfies
\[
       \log(T/d)\le(\log d)^{1-\delta}+(\log d)^{o(1)}
                  \le(\log d)^{1-\delta/2}
\]
eventually on that subsequence.
The cover contradicts the preceding estimate at \(\eta=\delta/2\).
This proves the lower bound in (2).

<a id="prime"></a>
## A short relation between two reductions

One group in (11) contains at least \(d/((s_0-1)(s-1))\) distinct reduced roots.
This tends to infinity, so we can take two distinct members \(x,z\) among those roots with \(z\ne x^{-1}\).
Choose one reduction of all roots of \(P\) above \(p\) into \(\overline{\mathbb F}_p\).
For instance, the ring generated over \(\mathbb Z\) by these integral roots is finite as a module and \(p\) generates a proper ideal since \(1/p\) is not integral.
A maximal ideal containing it gives a finite residue field.
The factorization of \(P\) reduces to that of \(\bar P\), so \(x,z\) have lifts \(\alpha,\beta\in\Omega\) at this same reduction.

Let \(M=\lceil\sqrt T\rceil\).
The \((M+1)^2>T\) products \(x^i z^j\), \(0\le i,j\le M\), belong to \(U_T\).
A collision gives integers \(a,b\) with \(0<\max(|a|,|b|)\le M\) and \(x^a z^b=1\).
The unit \(\xi=\alpha^a\beta^b\) differs from one.
Indeed \(\xi=1\) would give \(|a|h=|b|h\), so \(|a|=|b|>0\).
Since taking that power is injective on \(\Omega\), including the inverses, this would give \(\beta=\alpha^{\pm1}\).

The nonzero algebraic integer \(\xi-1\) reduces to zero, so its monic minimal polynomial has nonzero constant coefficient divisible by \(p\).
Its degree is at most \([\mathbb Q(\alpha,\beta):\mathbb Q]\le d^2\).
The constant coefficient is bounded in absolute value by the multiplicative Mahler measure.
Using \(h_{\rm abs}(\xi-1)\le\log 2+(|a|+|b|)h\) gives
\[
                        y\le d^2\log 2+2d\mu\lceil\sqrt T\rceil .     \tag{12}
\]
This needs only one reduction and permits ramification.

It suffices to consider \(y>2d^2\log 2\).
Then (12) and \(\lceil\sqrt T\rceil\le2\sqrt T\) give \(y\le8d\mu\sqrt T\).
Squaring, using \(\mu\le1\) and (11), and dividing by \(y\ge1\) gives
\[
             y\le 128d^3\exp\big(c k^2+s\log(2s)\big)(2L)^{c k}.
\]
Put \(v=\log y\) and \(\lambda=\log d\).
We have \(L\le \lambda+v+\log 6\) and therefore
\[
            v\le 3\lambda+o(\lambda)+O\big(k\log(\lambda+v)\big).
\]
Here \(k\log(\lambda+v)=o(\lambda+v)\) uniformly since \(\log t/t\) decreases for \(t>e\) and \(k\log \lambda=o(\lambda)\).
Moving the contribution of size \(o(\lambda+v)\) to the left and dividing by \(1-o(1)\) gives \(v\le(3+o(1))\lambda\), proving (2).

<a id="mixed"></a>
## Differentiation within the blocks of the original rows

Return to \(U,V\) in (10).
Put \(\partial=X\,d/dX\), \(l=\operatorname{ord}_P V\ge1\).
The simple pole at every root of \(P\) gives \(\operatorname{ord}_P U=l-1\).
The factor \(P^l\) divides \(V\) integrally by monicity, and its cofactor has nonnegative measure.
Thus \(l\mu\le m(V)\le J_0\) and \(l\le(\log d)^{o(1)}\).
In the coordinate \(X=\alpha e^t\) the leading term of \(f\) is \(1/(pt)\).
The leading coefficients of \(U(\alpha e^t)\) and \(V(\alpha e^t)\) are \(\partial^{l-1}U(\alpha)/(l-1)!\) and \(\partial^l V(\alpha)/l!\).
Their ratio gives [C1028 v3, (9)](Yin_C_G1028_v3.md#rows),
\[
                 \partial^l V(\alpha)=pl\,\partial^{l-1}U(\alpha)\ne0. \tag{13}
\]

Cut the union of the supports at consecutive gaps greater than the [cutoff of C147 v311, (3)](Yin_C_G0147_v311.md#gaps),
\[
            T_*=\left\lceil C_1 d J_0^2\log^7(3dJ_0)\right\rceil
\]
with \(C_1\) sufficiently large and absolute.
Here the degree cutoff is \(d\) and the length bound is \(e^{J_0}\) for each row.
In particular \(T_*\) has no factor involving \(y\).
Write
\[
           (U,V)=\sum_i X^{a_i}(U_i,V_i),
\]
where \(a_i\) is the smallest exponent of the block.
The polynomials in each block have degree at most \(s_0 T_*\) whenever nonzero.
Adding the support of the other row can only merge blocks formed on a single row.
The minimum-order assertion for a single row therefore gives order at least \(l\) for each \(V_i\) and at least \(l-1\) for each \(U_i\) at \(\alpha\), with a zero entry assigned infinite order.
In \((\partial+a_i)^l V_i\) and \((\partial+a_i)^{l-1}U_i\) all lower derivatives vanish at \(\alpha\).
Consequently (13) becomes \(\widetilde B(\alpha)=p\widetilde A(\alpha)\ne0\) for
\[
       \widetilde B=\sum_i X^{a_i}\partial^l V_i,\qquad
       \widetilde A=l\sum_i X^{a_i}\partial^{l-1}U_i .
\]
This holds also for \(l=1\), with \(\partial^0\) the identity.
Differentiation inside each block preserves or deletes each exponent after its shift is restored.
Hence the two rows together have at most \(2s_0\) labels and
\[
 \log\big(2\ell(\widetilde A)+2\ell(\widetilde B)\big)
 \le J_0+\log(2l)+l\log(1+s_0 T_*)\le(\log d)^{1+o(1)} .             \tag{14}
\]

Partition the terms of \(\widetilde B(\alpha)-p\widetilde A(\alpha)\) into minimal nonempty vanishing sublists by successive removal.
At least one meets both rows, since otherwise the terms of \(\widetilde A(\alpha)\) would themselves sum to zero.
Choose any minimal vanishing sublist meeting both rows and retain the corresponding terms of \(\widetilde A,\widetilde B\) as \(A,B\), respectively.
Each row separately gives a nonempty proper sublist, so both evaluated rows are nonzero.
All equalities and nonvanishing assertions transport to every conjugate since the coefficients are rational.
Within either row the retained exponents are distinct and the lengths can only decrease.
This proves (3) and also ensures that every nonempty selection within one row is nonzero at every root of \(P\).

<a id="width"></a>
## The span of the selected terms

For any integral Laurent polynomial \(F\), the product \(\prod_{\gamma\in\Omega}F(\gamma)\) is an integer.
Indeed it is the determinant of multiplication by \(F\) on \(\mathbb Z[X]/(P)\), where \(X\) is invertible since \(P(0)=1\), as seen by evaluation at the distinct complex roots.
A monomial shift preserves its absolute value.
Using (3) and shifting \(B\) to minimum exponent zero gives
\[
                p^d\le \left|\prod_{\gamma\in\Omega} B(\gamma)\right|
                  \le \ell(B)^d \exp\big((n_B^+-n_B^-)\mu\big).
\]
The lower bound uses the nonzero integer product for \(A\).
Since \(n_B^+-n_B^-\le W\), we obtain \(y-J\le Wh\).
By (2) and (3), \(J=o(y)\), hence the selected union contains at least two distinct exponents on a tail.

For the other direction use the [unit gap argument of C345 v250](Yin_C_G0345_v250.md#cuts).
The attribution is to [Len99a, author copy, Proposition 2.3, printed p. 270](../audits/literature/Len99a/readme.md) and the sum over cuts in [AD22, author manuscript, Proposition 3.3, p. 8](../audits/literature/AD22/Yin_U001.md#lacunary).
We give the calculation to track the labels and constants.
At a gap \(v-u>0\) between consecutive distinct exponents, take all the labels at exponents at most \(u\) to form a polynomial \(F\) with the signed coefficients of \(B-pA\).
Minimality gives \(F(\alpha)\ne0\).
The sum of absolute coefficients before any collection is at most \(p e^J\).
At \(|\gamma|\ge1\) use the prefix to bound \(|F(\gamma)|\le p e^J|\gamma|^u\).
At \(|\gamma|<1\) the prefix equals the negative of the tail, giving \(|F(\gamma)|\le p e^J|\gamma|^v\).
Since the sums of positive and negative logarithms are \(\mu\) and \(-\mu\), respectively,
\[
                  0\le\log\left|\prod_\gamma F(\gamma)\right|
                             \le d(y+J)-(v-u)\mu .
\]
There are at most \(q-1\) gaps and their sum is exactly \(W\).
This proves (4), including the case of labels at a common exponent.
The two norm calculations use the original rows and the exact endpoints of the selected terms.
The lower bound of (2) is used here only to ensure that \(y>J\) eventually.
Combining (2)–(4) with (9) gives \(W\le d^{4+o(1)}\).

<a id="radial"></a>
## What a common gap at one end forces

First use left offsets and put \(m=m_-\).
Write \(A=X^{n_A^-}(A_0+A_1)\) and \(B=X^{n_B^-}(B_0+B_1)\), with subscripts zero selecting offsets at most \(a\).
Both initial polynomials contain their constant term and are nonzero on \(\Omega\) by [minimality](#mixed).
All exponents in the tails exceed \(b\).
For an interior root \(z\) put \(t=-\log|z|>0\).
The identity
\[
               B_0(z)+B_1(z)=p z^m(A_0(z)+A_1(z))
\]
gives the two estimates
\[
 \begin{aligned}
 |A_0(z)|&\le \ell(B)e^{mt-y}+\ell(A)e^{-bt}
        \le e^{J-\min(y-mt,bt)} &&(mt\le y),\\
 |B_0(z)|&\le \ell(A)e^{y-mt}+\ell(B)e^{-bt}
        \le e^{J-\min(mt-y,bt)} &&(mt>y).
 \end{aligned}
\]
In each case the other initial value has modulus at most \(e^J\).
The same bound applies to each initial polynomial at circle roots.
At an exterior root \(\gamma\) both initial values have modulus at most \(e^{J+a t_\gamma}\).
The product of the two absolute integer norms is at least one.
Taking logarithms and using the bijection \(z\mapsto z^{-1}\) from interior to exterior roots gives (5) at the left.
Apply this argument to \(A(X^{-1}),B(X^{-1})\) for the right end.
Their identity holds on the same orbit and their left difference is \(-n_A^++n_B^+=m_+\).

<a id="mass"></a>
## Comparing the two scales with the same probability weights

For \(Q\) in (6),
\[
                 \log Q=\frac{\log y-\log J}{2q+2}\longrightarrow\infty
\]
by (2) with \(\delta=1/2\) and (3).
In fact the following calculation needs only this divergence and (5).
Set \(M=y/h\).
At either chosen end the two lists together have at most \(q\) positive offsets.
At least one of the \(q+1\) disjoint intervals \((M Q^{-i-1},M Q^{-i}]\), \(0\le i\le q\), contains none.
Use its endpoints \(a=b/Q\), \(b=M Q^{-i}\) in (5).
Dividing by \(b\mu\) gives
\[
 \int \min\left(\frac{M}{b}\left|\frac{h}{t_\gamma}-u_\pm\right|,1\right)
                      d\omega(\gamma)
       \le \frac2Q+\frac{2J M}{yb}
       \le \frac2Q+2Q^{-q-2}\le\frac4Q .
\]
Here \(1\le M/b\le Q^q\) and \(J/y=Q^{-2q-2}\).
The integrand is at least \(Q^{-1/2}\) on the exceptional set in (6), proving both estimates.

The set \(\mathcal E\) where both errors are at most \(Q^{-1/2}\) has weight at least \(1-8Q^{-1/2}\).
Thus \(|u_- - u_+|\le2Q^{-1/2}\) eventually.
For every subset \(S\) of exterior roots,
\[
                 \int_S \frac{h}{t_\gamma}\,d\omega(\gamma)
                        =\frac{|S|}{d}\le\frac12
\]
by reciprocity.
On \(\mathcal E\) the integrand is positive and within \(Q^{-1/2}\) of each \(u_\pm\).
It follows that \(\liminf u_\pm\ge0\), \(\limsup u_\pm\le1/2\), and \(|\mathcal E|/d\to u\) along any subsequence with \(u_\pm\to u\).
For \(u>0\) inversion of the uniform estimate on \(\mathcal E\) gives the assertion about \(t_\gamma/h\).

<a id="graph"></a>
## Which terms survive the elimination of the scalar

The two nonzero equalities in (3) give (7).
Its two products contribute \(2|\operatorname{supp}A|\,|\operatorname{supp}B|\le q^2\) terms and their coefficient lengths sum to \(2\ell(A)\ell(B)\le e^{2J}\) before collecting.
Make a graph on the \(q\) original labels of (3).
Each term of (7) uses precisely one label in its \(\alpha\)-coordinate.
Join two different labels whenever some minimal sublist in the given partition of (7) uses both in that coordinate.

If \(I\) is a component, the terms with first label in \(I\) are a union of whole vanishing sublists.
Writing \(A_I,B_I\) for the corresponding restrictions of the two original rows, we have
\[
           0=B_I(\alpha)A(\beta)-A_I(\alpha)B(\beta)
             =A(\beta)\big(B_I(\alpha)-pA_I(\alpha)\big).
\]
Since \(A(\beta)\ne0\), minimality in (3) forces \(I\) to be the entire graph.
Across a largest gap of the ordered distinct exponents there is therefore an edge.
The two terms giving this edge belong to one minimal sublist and have \(|r_i-r_j|\ge G\).

Use [C933 v58, (H)](Yin_C_G0933_v58.md#galois) on the two inverse pairs represented by \(\alpha,\beta\).
Its [strict record hypothesis (13)](Yin_C_G0933_v58.md#records) holds on the tail used here.
Writing \(b_0\to\infty\) for the block size there, the character inequality with at most two labels gives, for every \(a,b\in\mathbb Z\),
\[
 h_{\rm abs}(\alpha^a\beta^b)\ge
           \frac{b_0-2}{b_0-1}\max(|a|,|b|)h .                         \tag{15}
\]
This part uses the [Galois actions and the norm descent in C933 v58](Yin_C_G0933_v58.md#inputs), independently of the Jacobian estimate.
In particular there are no torsion quotients between distinct roots by the power degrees.
At measure ceiling one the [independent alternating actions](Yin_C_G0345_v270.md#statement) give \(b_0\gg d/\log^{212}(3d)\).
In the [oriented alternative](Yin_C_G0345_v274.md#fields) the torsion of the block products uses strict minimality, as checked for (H) in [R1999](../audits/reviews/Yin_R_G1999_v1.md#finding).
We retain the group theoretic inputs at the scope of those arguments without a new check of the classification results.
Since \(h_{\rm abs}(c_i/c_j)\le2J\) for the nonzero integer coefficients here, the height inequality for products gives
\[
 h_{\rm abs}(T_i/T_j)\ge
       \frac{b_0-2}{b_0-1}G h-2J
       \ge\frac{b_0-2}{b_0-1}\frac{y-J}{q-1}-2J .
\]
This proves (8) since \(qJ=o(y)\) by (2)–(3).

<a id="clusters"></a>
## A fixed number of groups of nearby exponents

Suppose \(y\ge d^\kappa\) along a subsequence for a fixed \(\kappa>0\).
Take any indicated minimal sublist with coordinate diameter \(D\ge G\), measured in the maximum norm, and set \(\mathcal H=Dh\).
From (4),
\[
             \mathcal H\ge\frac{y-J}{q-1}\ge d^{\kappa-o(1)} .         \tag{16}
\]
Work over \(K=\mathbb Q(\alpha,\beta)\) of degree \(n\le d^2\).
By the [two-generator discriminant bound of C933 v45, (5)](Yin_C_G0933_v45.md#field) for these integral conjugates,
\[
       \delta_K=n^{-1}\log|\operatorname{disc} K|\le\log n+4\mu ,
       \qquad n^{\kappa/4}(1+\delta_K)=o(\mathcal H).
\]
Indeed \(n^{\kappa/4}(1+\delta_K)\ll d^{\kappa/2}\log d\), which is \(o(\mathcal H)\) by (16).
Only the discriminant estimate in that calculation is needed here.

Suppose that a fixed number of squares of side \(o(D)\) suffices on an infinite subsequence.
Translate the two minima to zero by dividing the whole sum by a single monomial value and translate the covering squares by the same vector.
Normalize the exponent pairs by \(D\) to lie in \([0,1]^2\).
Assign each normalized pair to a covering square scaled by \(1/D\) that contains it, and discard empty squares.
Pass to a subsequence with a fixed number of remaining squares and a convergent sequence of chosen points from the pairs assigned to each square.
Combine the squares whose chosen points have the same limit.
This gives a fixed number \(r\) of nonempty groups of diameter \(o(D)\) in the original exponent units, with distinct normalized limits.
There are at least two groups because the normalized diameter is one.

In group \(j\) let \(a_j,b_j\) be the coordinate minima after translation, so that \(0\le a_j,b_j\le D\).
Write the translated integer exponent pairs as \((R_i,S_i)\).
We obtain a zero sum
\[
 \sum_{j=1}^r z_j x_j=0,\qquad
 x_j=\alpha^{a_j}\beta^{b_j},\qquad
 z_j=\sum_{i\text{ in group }j}c_i
                      \alpha^{R_i-a_j}\beta^{S_i-b_j}.
\]
Each \(z_j\) is nonzero since its group is a proper sublist of a minimal vanishing sum.
Let \(w\) be the largest coordinate diameter within any group, so \(w=o(D)\).
All \(z_j\) are algebraic integers.
At each complex embedding \(\sigma\) we have
\[
            |\sigma z_j|\le e^{2J}
              \max(1,|\sigma\alpha|)^w\max(1,|\sigma\beta|)^w .
\]
Thus \(h_{\rm abs}(z_j)\le 2J+2wh=o(\mathcal H)\), independently of the number of original terms in that group.
The \(x_j\) are units of heights at most \(2\mathcal H\).
The normalized minima \((a_j/D,b_j/D)\) have the same limits as the chosen points of their respective groups since \(w/D\to0\).
For \(j\ne l\) the distinct limits and (15) give
\[
                   \liminf \frac{h_{\rm abs}(x_j/x_l)}{\mathcal H}>0 .
\]

Apply [C933 v58, (1)–(2)](Yin_C_G0933_v58.md#statement) with scale \(\mathcal H\), field exponent \(\kappa/4\), tuple \((x_j)_{j=1}^r\) and polynomial \(\sum_j z_j Z_j\) on the fixed support of coordinate vectors.
The nonunit prime weight is zero.
Use its [classification after collecting characters](Yin_C_G0933_v58.md#classification), which permits relations among the other characters of the tuple.
After passing to a further subsequence all character heights divided by \(\mathcal H\) have limits, by the countable extraction there.
The subgroup used for collection consists of the \(a\in\mathbb Z^r\) for which \(h_{\rm abs}(x^a)=o(\mathcal H)\).
No difference of two distinct coordinate vectors belongs to it.
Thus every collected coefficient consists of a single nonzero coefficient times a nonzero character value.
The eventual nonvanishing conclusion contradicts the displayed zero sum.

Finally, if a fixed number \(k_0\) of intervals of length \(o(W)\) covered the original exponents, merge overlapping intervals.
Their total length is \(o(W)\), so at least two are needed and some gap between consecutive occupied exponents is at least \((W-o(W))/(k_0-1)\).
Here we can take \(k_0\ge2\).
The [connected graph](#graph) supplies a minimal sublist with \(W\ge D\ge G\) at this scale.
The products of the original intervals cover its pairs by at most \(k_0^2\) rectangles.
Since \(D\ge G\gg_{k_0}W\), each rectangle lies in a square of side \(o(D)\).
This contradicts the result just proved.

<a id="scope"></a>
## Source qualifications and the remaining range

The pole bound, the block cutoff and the compression retain the [statement-level use of Vou96, author manuscript, §1, pp. 1, 3–4, Theorem and Corollary 2](../audits/literature/Vou96/Yin_U001.md#height).
The inspection covered the statements and their applicability without independent verification of the determinant proof or numerical parameters.
The [compression and order argument](Yin_C_G1028_v3.md#decision-compression-at-the-same-prime) used here shows that each occupied order divides \(Q_s|e_i-e_0|\) for some \(i\).
The later estimates of local residues in that version have additional lifting inputs.
For the [coset estimate](Yin_C_G1028_v4.md#decision-multiplicities-and-cosets) we supplied (4) there directly using (9)–(10) above.
The [review of the presentation in R3296](../audits/reviews/Yin_R_G3296_v1.md#finding) checked the two relevant arguments of C147 v199 directly and left the older digest discrepancy with R1473 unresolved.

The [restriction on a fixed number of groups](#clusters) is conditional on the relative Jacobian inequality used in [C933 v58](Yin_C_G0933_v58.md#inputs).
The input is [Ope26u, family 383, revision 0a7d702ba75db81ba09de7600adeefcd637588c1](../audits/literature/Ope26u/readme.md#edition), [RelativeJacobian.lean, lines 10–12, relativeJacobianBound](../literature/pdf/Ope26u/RelativeJacobian.lean) with [Transfer/JacobianInequalities.lean, lines 42–65, RelativeJacobianBound](../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean).
The [equal-field form (J)](../audits/literature/Ope26u/Yin_U001.md#jacobian) enters at the [recorded statement and applicability depth](../audits/literature/Ope26u/Yin_U001.md#jacobian-evidence).
The external comparison concerned the solution of SharpHigherABC, with no separate challenge comparison for (J).
I have not replayed the proof or checked its transitive dependencies.

If \(y=d^{o(1)}\), then (4) gives \(Dh\le Wh=d^{o(1)}\), while \(n\ge d\).
No fixed positive field exponent meets the cost condition in this application.
Even in (16) the argument takes a fixed number of groups before applying the Jacobian input.
It gives no estimate uniform in a growing list.
Also, for a single exterior root the radial variable \(h/t_\gamma\) equals \(1/d\), which is compatible with the limiting value \(u=0\) in (6).
The remaining question is whether (8) is possible for the actual growing lists from the original correction throughout (2).

## Assessment history

### Decision two-conjugate-test-on-large-primes

| Field | Value |
| --- | --- |
| date | 2027-01-01T12:31 |
| status | proved |
| reason | I accept (2) through (8) under the stated hypotheses and the fixed-cluster restriction with its explicit extra premises after R3302 and R3303. Two noninverse reductions in one group give the upper bound on the prime by a norm estimate in a field of degree at most the square of the original degree. The labelled relation uses the original rows. The connected graph argument preserves a large exponent difference under elimination. Concentration of the radial mass allows a vanishing fraction of exterior roots. Only the exclusion of finitely many clusters invokes the relative Jacobian input, and that part still assumes the stated fixed positive exponent for the prime scale. The statement and source qualifications of that input remain in force. I retain the direct checks of C147 v199 in view of its earlier digest discrepancy. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1028 v6](#statement) | Prime bounds, minimal mixed lists, two radial tests, elimination using two conjugates, and conditional exclusion of a fixed number of clusters in the indicated range. |
| argument | [Fixed inputs](#inputs) | Root and correction hypotheses and sizes in the original sparse presentation. |
| argument | [Orders](#cover) | Separate groups from the compressed rows and exclusion of short periods. |
| argument | [Upper bound](#prime) | Small relation on two reductions and an integral norm at a single prime. |
| argument | [Original rows](#mixed) | Local differentiation with a cutoff independent of the prime. |
| argument | [Span](#width) | Lower bound by the norm and upper bound by the consecutive gaps. |
| argument | [Ends](#radial) | Restrictions from initial parts and the reversed coefficients. |
| argument | [Concentration](#mass) | Joint choice of intervals and distribution of the exterior radial mass. |
| argument | [Elimination](#graph) | Large gap in a connected graph and heights on distinct inverse pairs. |
| argument | [Fixed number of groups](#clusters) | Restriction under the separate Jacobian and field growth hypotheses. |
| argument | [Limitations](#scope) | External evidence and the two uncovered ranges for this test. |
| dependency | [C1028 v3](Yin_C_G1028_v3.md#statement) | Compression with the logarithmic factor in the degree. |
| dependency | [C1028 v3](Yin_C_G1028_v3.md#period) | Individual groups of bounded order. |
| dependency | [C1028 v3](Yin_C_G1028_v3.md#poles) | Signed integral and original pole conditions. |
| dependency | [C1028 v3](Yin_C_G1028_v3.md#rows) | Leading derivative identity. |
| dependency | [C1028 v4](Yin_C_G1028_v4.md#consequences) | Coverage for a suitably short relation. |
| dependency | [C1028 v1](Yin_C_G1028_v1.md#support) | Strict minima and discriminant deficit. |
| dependency | [C1028 v1](Yin_C_G1028_v1.md#height) | Original height bound. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height of algebraic numbers. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Minima and full power degree. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity at sufficiently small measure. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | Scope of the coefficient argument. |
| dependency | [C147 v310](Yin_C_G0147_v310.md#rounding) | Short integral presentation. |
| dependency | [C147 v293](Yin_C_G0147_v293.md#upper) | Coefficient and integrality conclusions for the same multiplier. |
| dependency | [C345 v204](Yin_C_G0345_v204.md#orders) | Rational torsion relations. |
| dependency | [../audits/literature/ND26/Yin_U005.md](../audits/literature/ND26/Yin_U005.md#nd26-u005-mann) | Inspection of Evertse on the attribution. |
| dependency | [C147 v311](Yin_C_G0147_v311.md#gaps) | Minimum of the orders on blocks. |
| dependency | [C345 v250](Yin_C_G0345_v250.md#cuts) | Norm estimate at a cut. |
| dependency | [AD22](../audits/literature/AD22/Yin_U001.md#lacunary) | Source scope on gaps. |
| dependency | [C933 v58](Yin_C_G0933_v58.md#galois) | Height of a character on distinct labels. |
| dependency | [C933 v58](Yin_C_G0933_v58.md#records) | Full degree hypotheses and action. |
| dependency | [C933 v58](Yin_C_G0933_v58.md#inputs) | Qualifications on the group and differential arguments. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#statement) | Independent alternating actions. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#fields) | Inverse pairs and the alternative with oriented blocks. |
| dependency | [C933 v45](Yin_C_G0933_v45.md#field) | Bound for the field of a pair. |
| dependency | [C933 v58](Yin_C_G0933_v58.md#statement) | Field and height requirements for fixed supports. |
| dependency | [C933 v58](Yin_C_G0933_v58.md#classification) | Restriction after removal of slow characters. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Individual degree lower bound at statement scope. |
| dependency | [Ope26u](../audits/literature/Ope26u/Yin_U001.md#jacobian) | Equal-field Jacobian estimate for the conditional restriction. |
| dependency | [Ope26u](../audits/literature/Ope26u/Yin_U001.md#jacobian-evidence) | Verification scope of the Jacobian input. |
| support | [R1999](../audits/reviews/Yin_R_G1999_v1.md#finding) | Review of the character and fixed support inputs. |
| support | [R3296](../audits/reviews/Yin_R_G3296_v1.md#finding) | Rechecked arguments in the earlier denominator estimate. |
| support | [../audits/literature/Ope26u/readme.md](../audits/literature/Ope26u/readme.md#edition) | Recorded revision for the conditional input. |
| review | [R3302](../audits/reviews/Yin_R_G3302_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3303](../audits/reviews/Yin_R_G3303_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-two-conjugate-test-on-large-primes)
