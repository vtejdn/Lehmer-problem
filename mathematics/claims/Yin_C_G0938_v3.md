---
author: Yin
---

# The Mahler measure of a complement and the degree supplied by radicals of units in a fixed field

<a id="statement"></a>
## Completing the nonzero residues of a prime field

Let \(p\) be an odd prime, put \(N=p-1\), and let \(Q\in\mathbb Z[T]\) be monic of degree \(N\) with
\[
                         \bar Q=T^N-1\quad\text{in }\mathbb F_p[T].
\]
These are the [affine blocks of C938 v2](Yin_C_G0938_v2.md#statement).
For a nonzero polynomial \(F=a\prod_i(T-x_i)\) use the [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization)
\[
                 m(F)=\log|a|+\sum_i\log\max(1,|x_i|),
\]
with natural logarithms and multiplicities.
For an algebraic integer \(x\) let \(P_x\) be its monic minimal polynomial and put \(m(x)=m(P_x)\).

Write \(Q=EUR\), where \(E\) is the product of all monic cyclotomic factors and \(U,R\) are any two monic integral factors partitioning the remainder.
Allow either of them to equal \(1\).
Put \(s=\deg(UR)\) and \(r=\deg R\).
Assume \(s>0\), since \(s=0\) gives \(Q=T^N-1\) by the [cyclotomic divisor calculation](Yin_C_G0938_v2.md#cyclotomic).

**The complement.**
Uniformly over all such choices as \(p\to\infty\),
\[
                  m(R)\ \ge\ \frac{r}{s}\log p-o(\log p).             \tag{1}
\]
Taking \(U=1\) gives \(m(Q)\ge(1-o(1))\log p\).
The leading constant for the whole block is sharp.
Indeed \(T^N+p-1\) satisfies the congruence and all its roots have modulus \((p-1)^{1/N}>1\), so its measure is \(\log(p-1)\).

**Radicals over a fixed field.**
Fix a number field \(L\subset\overline{\mathbb Q}\) of degree \(D\) and a real number \(B>0\).
Require each irreducible factor of \(U\) to have a root \(z\) with \(z^v\in\mathcal O_L^\times\) for some positive integer \(v\) depending on the root.
Let \(\mathcal E_{L,B}\) consist of the odd primes for which some \(Q,E,U,R\) as above satisfy this requirement and
\[
               m(U)\le B\log p,\qquad
               \frac{\deg U}{s}\ge\frac1{\log p}.
\]
Then for \(X\ge3\),
\[
             \#\{p\in\mathcal E_{L,B}\mid p\le X\}
                     \ll_{L,B}(\log X)^{D+13}.                         \tag{2}
\]
For \(p\notin\mathcal E_{L,B}\), if \(U\) satisfies the root condition and \(m(U)\le B\log p\), then
\[
                        m(R)\ge(1-o(1))\log p.                         \tag{3}
\]
If \(L\) is the splitting field of a fixed monic minimal polynomial \(P\) of a nontorsion algebraic unit, infinitely many primes splitting completely in \(L\) lie outside \(\mathcal E_{L,B}\) and admit a block divisible by \(P\).
The root condition allows nontorsion products of rational powers of the roots of \(P\), including ratios and arbitrary roots of unity as multipliers.
One power clears the denominators and a further power removes the torsion multiplier.

<a id="origin"></a>
## The reverse comparison

At 2026-12-27T04:58 UTC the main researcher for Sheng Yin asked whether one could complete the residues of a hypothetical shrinking record at small total cost under the [individual Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) and the [joint contract](../tasks/Yin_T_G0002_v1.md#contract).
As the strategy delegate I proposed the confluent comparison and the restriction on the degree supplied by radicals, and at 2026-12-27T05:06 UTC the main researcher assigned me their proof development.
The [earlier whole block bound](Yin_C_G0938_v2.md#block) has leading constant \(1/4\).
Here the cyclotomic nodes alone receive growing multiplicity, so the estimate can charge a selected complement.
The [fixed unit direction argument](../ledger/Yin_L_G0450_v1.md#unit-ray-saturation) concerns factor counts.
For (2) we use all unit directions of bounded measure in the same field and count the residue roots forced by a full power substitution.

<a id="confluent"></a>
## Giving multiplicity to the cyclotomic roots

By [C938 v2 on cyclotomic divisors](Yin_C_G0938_v2.md#cyclotomic), \(Q\) is squarefree with no zero root and \(E\mid T^N-1\) over \(\mathbb Z\).
Thus the polynomial
\[
                     C=(T^N-1)/E
\]
is a product of distinct \(\Phi_e\) with \(e\mid N\), has degree \(s\) and is coprime to \(UR\).
Cancelling \(\bar E\) gives \(\bar C=\bar U\bar R\).
In particular, the roots of \(\bar C\) contain every element of each multiplicative order they meet in \(\overline{\mathbb F}_p^\times\).
Indeed each \(\bar\Phi_e\) here has precisely the roots of order \(e\), since \(p\nmid N\).

If \(r=0\) then (1) holds directly.
For \(r\ge1\) the identity \(C=UR+pH\) with \(H\in\mathbb Z[T]\) gives
\[
              |\operatorname{Res}(R,C)|
                =p^r|\operatorname{Res}(R,H)|\ge p^r.
\]
We used evaluation at the roots of the monic \(R\), coprimality with \(C\) and integrality of the resultant.
Write \(\tau(N)\) for the number of positive divisors of \(N\).
By [C938 v2, equation (6) and the estimates following (7)](Yin_C_G0938_v2.md#block),
\[
  \log|\operatorname{disc} C|\ge s(\log s-D_N),\qquad
  D_N=\log\tau(N)+
       \sum_{\substack{q\mid N\\q\ {\rm prime}}}\frac{\log q}{q-1}
       =o(\log p).                                                    \tag{4}
\]

Give every root of \(C\) multiplicity \(k\ge1\) and every root of \(R\) multiplicity one, and put \(n=ks+r\).
For a node \(x\) of multiplicity \(b\) take the \(b\) columns with entries
\[
            \binom{i}{j}x^{i-j},\qquad 0\le i<n,\quad 0\le j<b,
\]
where the entry is zero for \(i<j\).
All nodes are distinct before the assignment of multiplicities.
By the [normalized confluent Vandermonde identity of C230 v1, equation (2)](Yin_C_G0230_v1.md#direct-confluent-vandermonde), the absolute determinant is
\[
 |\operatorname{disc} C|^{k^2/2}
 |\operatorname{disc} R|^{1/2}
 |\operatorname{Res}(R,C)|^k.
\]
At a root of \(C\) the norm of column \(j\) is at most \(n^{j+1/2}\) since \(\binom{i}{j}\le n^j\).
The \(k\) exponents \(j+1/2\) at this node sum to \(k^2/2\).
At a root \(x\) of \(R\) the norm is at most \(\sqrt n\max(1,|x|)^{n-1}\).
Hadamard's inequality and \(|\operatorname{disc}R|\ge1\) therefore give
\[
 kr\log p+\frac{k^2}{2}\log|\operatorname{disc} C|
       \le \frac{sk^2+r}{2}\log n+(n-1)m(R).
\]
Using (4), dividing by \(ks\) and using \(r\le s\) and \(n\le(k+1)s\), we obtain
\[
 \left(1+\frac1k\right)m(R)\ge
 \frac rs\log p-\frac k2\bigl(D_N+\log(k+1)\bigr)-\frac{\log n}{2k}.     \tag{5}
\]
Here the coefficient on the left was increased using \(m(R)\ge0\).
For all sufficiently large \(p\) take
\[
                  k=\left\lfloor
                     \sqrt{\frac{\log p}{1+D_N}}\right\rfloor .
\]
Then \(k\to\infty\), \(kD_N=o(\log p)\) and \(k\log(k+1)=o(\log p)\).
Since \(s<p\), also \(\log n/k=o(\log p)\).
Dividing (5) by \(1+1/k\) proves (1) uniformly, because \(0\le r/s\le1\).

<a id="compression"></a>
## Removing the power substitution from one factor

We use the [logarithmic unit lattice in every signature, Con26 U002](../audits/literature/Con26/Yin_U002.md#con26-u002) for full rings of integers.
Write \(w_F\) for the number of roots of unity of a number field \(F\).
In \(L\) the logarithmic vector of a unit \(u\) has entries \(\log|\sigma u|\) at real places and \(2\log|\sigma u|\) at complex places, one from each conjugate pair.
The sum of its entries is zero and the sum of the positive entries is \([L:\mathbb Q(u)]m(u)\), since every embedding of \(\mathbb Q(u)\) occurs that many times.
Thus for \(M\ge1\) every unit with \(m(u)\le M\) has vector in the box \([-DM,DM]^{r_1+r_2}\), where \(r_1,r_2\) are the numbers of real and complex places of \(L\).
The lattice points have a fixed positive separation and each has \(w_L\) preimages.
Covering the box by cubes of diameter smaller than this separation gives
\[
             \#\{u\in\mathcal O_L^\times\mid m(u)\le M\}
                           \ll_L M^D.                                  \tag{6}
\]
In particular there is a constant \(\delta_L>0\) with \(m(u)\ge\delta_L\) for every nontorsion unit of \(L\), by finiteness at \(M=1\) and the zero measure characterization.
If there are no such units, the radical condition forces \(U=1\) and (2) is immediate.

Let \(P_z\) be a factor of \(U\) with \(z^v\in\mathcal O_L^\times\) for some \(v\ge1\).
Then \(z\) and its inverse are integral, and \(z\) is nontorsion because all cyclotomic factors were removed.
Among such \(v\) choose one minimizing \([\mathbb Q(z^v):\mathbb Q]\) and set \(K=\mathbb Q(z^v)\subset L\).
For every \(n\ge1\) the field \(\mathbb Q(z^{vn})\) lies in \(K\) and has degree at least the minimum, so it equals \(K\).

Use the primitive direction in the unit group as in the [minimal field comparison of C345 v771](Yin_C_G0345_v771.md#prior).
In the free abelian group of units of \(K\) modulo roots of unity, divide the coordinates of the class of \(z^v\) in a basis by their positive greatest common divisor \(g\).
The resulting vector is primitive, since integer elementary basis operations reduce it to a basis vector by the Euclidean algorithm.
Choosing a representative \(\alpha\in\mathcal O_K^\times\) gives
\[
                 z^v=\xi\alpha^g,\qquad \xi^{w_K}=1.
\]
For every \(n\ge1\), \((\alpha^n)^{gw_K}=z^{vnw_K}\) generates \(K\).
Hence \(\mathbb Q(\alpha^n)=K\) for all these \(n\), and no quotient of distinct conjugates of \(\alpha\) is torsion.
Indeed such a quotient would give two embeddings agreeing on a positive power that generates \(K\).

Put \(f=\gcd(v,g)\), \(b=v/f\) and \(a=g/f\).
Then \(\zeta=z^b/\alpha^a\) satisfies \(\zeta^f=\xi\), so \(\zeta\) is a root of unity, possibly outside \(L\).
The two hypotheses on \(\alpha\) and \(\gcd(a,b)=1\) now allow [C345 v336, equation (1)](Yin_C_G0345_v336.md#statement) with \(\beta=z\).
Its [norm identity](Yin_C_G0345_v336.md#norm) and [descent over the abelian compositum](Yin_C_G0345_v336.md#descent) give positive integers \(\ell,h,j\) such that
\[
 \begin{gathered}
 b=\ell h,\qquad h\mid w_K,\qquad
 \gamma=z^\ell,\qquad \gamma^h=\zeta\alpha^a,\qquad
 P_z(T)=P_\gamma(T^\ell),\\
 K\subset\mathbb Q(\gamma),\qquad
 e=[\mathbb Q(\gamma):\mathbb Q]=[K:\mathbb Q]hj,\qquad
 m(z)=aj\,m(\alpha).
 \end{gathered}                                                       \tag{7}
\]
In particular \(e\le A_L m(z)\) with \(A_L=Dw_L/\delta_L\).
The unit \(u=\alpha^a\in L\) is nontorsion and \(m(u)=a\,m(\alpha)=m(z)/j\), since powering preserves the degree of \(\alpha\).

Although \(\zeta\) need not lie in \(K\), it lies in \(\mathbb Q(\gamma)\) by (7).
For \(c=\operatorname{ord}(\zeta)\) we therefore have \(\varphi(c)\le e\) by the [degree of a cyclotomic field](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
As in the [order bound of C345 v336](Yin_C_G0345_v336.md#finite), one has \(\varphi(n)^2\ge n/2\) for every \(n\ge1\).
Indeed the prime power contribution to \(\varphi(n)^2/n\) at \(q^j\) is \(q^{j-2}(q-1)^2\), at least one except for \(2^1\), where it is \(1/2\).
Consequently \(c\le2e^2\).

<a id="orders"></a>
## The complete inverse image of a residual order

Choose a common reduction into \(\overline{\mathbb F}_p\) for \(z\) and all the conjugates of \(u\).
For example, the ring they generate over \(\mathbb Z\) is finite as a module by integrality, and its ideal generated by \(p\) is proper since \(1/p\) is not integral.
A maximal ideal containing it gives a finite residue field.
The images of the units are nonzero.
Let \(t\) be the multiplicative order of \(\bar\gamma\).
Write
\[
                          \theta_z=\frac{\deg P_z}{s}=\frac{\ell e}{s}.
\]
The polynomial \(\overline{P_z}\) divides \(\bar C\), so it is squarefree.
In particular \(p\nmid\ell\), since otherwise the derivative of \(\overline{P_\gamma}(T^\ell)\) would vanish identically.

We claim that \(\bar C\) contains every root \(y\) such that \(y^\ell\) has order \(t\).
Choose an exponent \(a_0\) coprime to \(t\) with \((y^\ell)^{a_0}=\bar\gamma\), using the fact that both elements generate the group of \(t\)-th roots of unity.
For \(t=1\) take \(a_0=1\).
Choose a positive integer \(a_1\) congruent to \(a_0\) modulo \(t\) and to one modulo every prime dividing \(\operatorname{ord}(y)\) but not \(t\).
The Chinese remainder theorem gives such a choice and \(\gcd(a_1,\operatorname{ord}(y))=1\).
Then \(y^{a_1}\) is a root of \(\overline{P_\gamma}(T^\ell)=\overline{P_z}\).
It has the same order as \(y\), proving the claim by the [complete orders in \(\bar C\)](#confluent).

Each of the \(\varphi(t)\) elements of order \(t\) has exactly \(\ell\) distinct preimages since \(p\nmid\ell\).
Thus
\[
                \ell\varphi(t)\le s,\qquad
                t\le 2(e/\theta_z)^2.                                \tag{8}
\]
The factor \(\ell\) on the left accounts for the whole degree gained from the power substitution.

By (7) the identity \(u^c=\gamma^{hc}\) holds in characteristic zero.
Reducing this identity gives \(\bar u^{ct}=1\), even if \(p\mid c\).
This uses neither preservation of the order of \(\zeta\) under reduction nor complete splitting of \(p\) in \(L\).
With \(q=ct\) we obtain
\[
 \begin{gathered}
 p\mid N_{L/\mathbb Q}(u^q-1)\ne0,\qquad
 1\le q\le 4e^4/\theta_z^2
             \le 4A_L^4\,m(z)^4/\theta_z^2,\qquad m(u)\le m(z).
 \end{gathered}                                                       \tag{9}
\]
Indeed the norm is the product over all embeddings of \(L\), and the factor \(u^q-1\) reduces to zero in the chosen reduction.
The product is a rational integer and is nonzero because \(u\) is nontorsion.

<a id="exceptions"></a>
## Counting the exceptional primes

Suppose \(m(U)\le M\) and \(\deg U/s\ge\eta\), where \(M\ge1\) and \(0<\eta\le1\).
Choose one eligible root \(z\) for each irreducible factor of \(U\).
Then \(\sum_z\theta_z\ge\eta\) and \(\sum_z m(z)=m(U)\le M\).
Some factor must satisfy \(\theta_z\ge\eta m(z)/M\), since otherwise \(\sum_z\theta_z<\eta m(U)/M\le\eta\).
For this factor (9) yields a nontorsion unit \(u\in L\) with \(m(u)\le M\) and
\[
           p\mid N_{L/\mathbb Q}(u^q-1),\qquad
           1\le q\le 4A_L^4 M^4/\eta^2.                               \tag{10}
\]

We adapt the product of norms in the [corrected Lemma 6 of BV19b U001](../audits/literature/BV19b/Yin_U001.md#corrected-lemma-6-and-its-proof), now summing over the units in (6).
For each \(u\) and \(q\) the elementary estimate \(|x^q-1|\le2\max(1,|x|)^q\) gives
\[
  \log |N_{L/\mathbb Q}(u^q-1)|
   \le D\log2+q[L:\mathbb Q(u)]m(u)
   \le D(\log2+qM).
\]
Here the index counts repetitions of each conjugate of \(u\).
Take the product of the absolute norms over all nontorsion units in (6) and positive integers \(q\le Y\), with \(Y=\max(1,4A_L^4 M^4/\eta^2)\).
This positive integer has at most its natural logarithm divided by \(\log2\) distinct prime divisors.
By (6) their number is
\[
                    \ll_L M^D(Y+MY^2)\ll_L M^{D+9}\eta^{-4}.
\]
For \(p\le X\) in \(\mathcal E_{L,B}\) take \(M=\max(1,B\log X)\) and \(\eta=1/\log X\).
Indeed \(B\log p\le M\) and \(1/\log p\ge\eta\).
This gives (2) with the same product for all choices of blocks up to \(X\).
Outside the exceptional set one has \(r/s=1-\deg U/s>1-1/\log p\) under the stated measure bound, proving (3) by (1).

<a id="splitting"></a>
## Splitting primes and the limitation for shrinking records

Let \(P=P_x\) for a fixed nontorsion algebraic unit \(x\) and take \(L\) to be its splitting field.
The [individual factor construction in C938 v2](Yin_C_G0938_v2.md#universality) gives infinitely many eligible primes before the exclusion in (2).
Its attributions are the [primitive element theorem of Milne, Theorem 5.1 and Remark 5.2](../audits/literature/Mil22/readme.md#simple-extension) and [Schur's prime divisor theorem and complete splitting in Wallisser, §4, Propositions 1 and 2](../audits/literature/Wal05/readme.md#splitting).
Infinitude alone would allow all those primes to lie in the exceptional set.

Here \(L\) is precisely the fixed Galois closure of \(\mathbb Q(x)\).
We use the two established inputs retained in [BV19b U001 for the implication from Theorem 4(b) to (a), source p. 4](../audits/literature/BV19b/Yin_U001.md#theorem-4b-implies-a).
Primes splitting completely in this fixed closure have positive natural density among the primes by Chebotarev, and the number \(\pi(X)\) of primes up to \(X\) satisfies \(\pi(X)\gg X/\log X\).
In particular (2) removes only \(o(\pi(X))\) primes.
For any remaining completely split odd prime away from \(\operatorname{disc}P\), reduction at a prime of \(L\) above it sends all roots of \(P\) to distinct elements of \(\mathbb F_p^\times\), since they are units and the product of their squared differences is nonzero modulo \(p\).
Thus \(\bar P\mid T^N-1\).
Lifting the complementary monic quotient to an integral monic polynomial and multiplying by \(P\) gives a block \(Q\) as required.
This proves the assertion for infinitely many primes outside \(\mathcal E_{L,B}\).

For these primes a collection of factors obtained from radicals of units in \(L\) with total measure at most \(B\log p\) leaves the cost (3) on the other positive factors.
The constants and the exponent in (2) depend on the fixed field.
The argument leaves open a choice of exceptional primes as the record and its field vary, as well as constructions using other factors.
It yields no uniform lower bound for the individual \(m(P)\) in the unrestricted Lehmer problem.

## Assessment history

### Decision complement-rate

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:17 |
| status | proved |
| reason | I accept the proof after R2262. The confluent determinant charges the degree outside the chosen factors with leading constant one for the full block. Complete residual orders pay for all inverse images of a power. The count of exceptional primes uses a fixed unit lattice and does not apply uniformly to moving fields. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C938 v3](#statement) | The complement estimate, its sharp total rate and the exceptional primes for radicals over a fixed field. |
| argument | [Complement](#confluent) | The determinant with increasing multiplicity on the cyclotomic nodes. |
| argument | [Compression](#compression) | The fixed unit lattice and the degree after removing a power substitution. |
| argument | [Residual orders](#orders) | Counting full fibers of the power map. |
| argument | [Exceptions](#exceptions) | The unit norm and prime count. |
| argument | [Split primes](#splitting) | The scope of the conclusion for a prescribed unit. |
| dependency | [C938 v2](Yin_C_G0938_v2.md#statement) | The original affine realization. |
| dependency | [C938 v2](Yin_C_G0938_v2.md#cyclotomic) | Reduction of cyclotomic factors. |
| dependency | [C938 v2](Yin_C_G0938_v2.md#block) | The partition after removal and the cyclotomic discriminant estimate. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure and the zero case. |
| dependency | [C230 v1](Yin_C_G0230_v1.md#direct-confluent-vandermonde) | The normalized determinant. |
| dependency | [Con26 U002](../audits/literature/Con26/Yin_U002.md#con26-u002) | Unit lattice and torsion. |
| dependency | [C345 v771](Yin_C_G0345_v771.md#prior) | Passage to a primitive lattice direction. |
| dependency | [C345 v336](Yin_C_G0345_v336.md#statement) | Power substitution and the remaining degree. |
| dependency | [C345 v336](Yin_C_G0345_v336.md#norm) | Norm identity. |
| dependency | [C345 v336](Yin_C_G0345_v336.md#descent) | Abelian descent. |
| dependency | [C345 v336](Yin_C_G0345_v336.md#finite) | Order bound with Euler totient. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Degree of a cyclotomic field. |
| dependency | [BV19b](../audits/literature/BV19b/Yin_U001.md#corrected-lemma-6-and-its-proof) | Norm product comparison. |
| dependency | [BV19b](../audits/literature/BV19b/Yin_U001.md#theorem-4b-implies-a) | Density for a fixed splitting field and prime count. |
| dependency | [C938 v2](Yin_C_G0938_v2.md#universality) | Monic lift of the residual complement. |
| review | [R2262](../audits/reviews/Yin_R_G2262_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-complement-rate)
