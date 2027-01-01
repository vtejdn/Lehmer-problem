---
author: Yin
---

# A uniform degree bound for products of two inverse images

<a id="origin"></a>
## The loss near the upper endpoint

On 1 January 2027 UTC I developed this project deduction for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [the common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The question arose in [S90](../strategies/Yin_S_G0090.md#mechanism) for [the two inverse images in C1024 v3, (1)](Yin_C_G1024_v3.md#statement).
When \(a/b\) approaches one, the [comparison using the largest modulus](Yin_C_G1024_v4.md#total) loses a factor of order \(1+\log(b/(b-a))\).
A large change in modulus forces a power of one of the two arguments into a short arc.
Counting embeddings in these arcs gives a uniform second moment bound and removes the loss in the degree estimate.

<a id="statement"></a>
## Degree and total logarithmic Mahler measure

Let \(b\ge3,\ 1\le a<b,\ r\ge1\) be integers and put
\[
 c=b-a,\qquad B(X)=X^b-X^a-1,\qquad B^*(X)=1-X^c-X^b,
 \qquad G(X)=X^{b+1}\frac{B(X)}{B^*(X)},\qquad N=r(2b+1)-2.
\]
Let \(x,y,u\) be nonzero algebraic numbers satisfying
\[
 B^*(x)B^*(y)\ne0,\qquad G(x)=G(y)=u,\qquad xy=u^r.                 \tag{1}
\]
Coincident arguments are allowed, and the denominator condition applies even if \(B\) and \(B^*\) have a common factor.
If \(u\) is nontorsion, then its degree \(d=[\mathbb Q(u):\mathbb Q]\) satisfies
\[
                    \boxed{d\ge br/800>N/2000.}                    \tag{2}
\]
For every \(c_0>0\) and every such nontorsion \(u\) we therefore have
\[
              Nh(u)\ge c_0\quad\Longrightarrow\quad
                    m(P_u)\ge c_0/2000.                            \tag{3}
\]

Here \(P_z\) denotes the primitive integer minimal polynomial of an algebraic number \(z\) with positive leading coefficient \(A_z\).
Use natural logarithms and the [Haar probability integral of Den09, arXiv:0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle.
With the [absolute logarithmic Weil height of Smy08, arXiv:math/0701397v2, §1, p. 323, (5)](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) this gives
\[
 m(P_z)=\log A_z+\sum_{P_z(\beta)=0}\log\max\{1,|\beta|\}
       =[\mathbb Q(z):\mathbb Q]h(z).
\]
The sum counts multiplicities.

<a id="units"></a>
## Inversion and the finite places

Since \(B^*(X)=X^bB(1/X)\), each argument \(w=x,y\) satisfies \(B^*(1/w)=w^{-b}B(w)\ne0\) by (1) and \(u\ne0\).
Thus \(G(1/w)=1/G(w)\), and simultaneous inversion of \(x,y,u\) preserves (1).

Work in \(K=\mathbb Q(x,y,u)\).
At a finite place invert the triple if necessary to arrange \(|u|\ge1\), writing the same letters for the resulting entries.
Put \(R=\max\{|x|,|y|\}\), so \(R^2\ge |u|^r\ge1\).
If \(R>1\), at an argument of modulus \(R\) the terms of degree \(b\) strictly dominate all other terms in their respective polynomials \(B,B^*\).
Both polynomial values have modulus \(R^b\).
It follows that \(|u|=R^{b+1}>R^{2/r}\), a contradiction.
Hence \(R=1\) and the product relation forces all three moduli to equal one.
This holds also before inversion, so \(x,y,u\) are algebraic units.

<a id="radial"></a>
## A short arc forced by a large modulus

Give the embeddings \(\sigma:K\hookrightarrow\mathbb C\) equal weight, counting both members of every complex pair.
At each embedding choose \(\epsilon=1\) if \(|\sigma u|\ge1\) and \(\epsilon=-1\) otherwise.
Choose \(X\) of maximal modulus among \((\sigma x)^\epsilon\) and \((\sigma y)^\epsilon\), breaking ties arbitrarily, and put
\[
 R=|X|,\qquad \lambda=b\log R,\qquad Q=b/c.
\]
The product of the two moduli is \(|\sigma u|^{\epsilon r}\ge1\), so \(R\ge1\) and the smaller modulus is at least \(1/R\).
Consequently
\[
 b\bigl|\log|\sigma w|\bigr|\le\lambda\quad(w=x,y),
 \qquad br\bigl|\log|\sigma u|\bigr|\le2\lambda.                    \tag{4}
\]
Since \(|B^*(X)|\le3R^b\) and \(|G(X)|=|\sigma u|^\epsilon\le R^{2/r}\), we have
\[
 |B(X)|\le3R^{2/r-1}\le3R,\qquad
 |1-X^{-c}|=\frac{|B(X)+1|}{R^b}\le4R^{1-b}\le4e^{-2\lambda/3}.      \tag{5}
\]
For \(\lambda\ge1\) the left side in the second estimate is at least
\[
 1-e^{-\lambda/Q}\ge1-e^{-1/Q}\ge\frac1{2Q},
\]
where \(e^t\ge1+t\) and \(Q>1\) give the last inequality.
Thus every embedding, including those with \(\lambda<1\), satisfies
\[
 \lambda\le L:=\tfrac32\log(8Q),\qquad
 \bigl|\log|\sigma(w^c)|\bigr|\le L/Q\quad(w=x,y).                  \tag{6}
\]

Write \(\operatorname{ph}(z)=z/|z|\) for \(z\ne0\).
The triangle inequality gives \(|1-\operatorname{ph}(z)|\le2|1-z|\), and taking inverses preserves the distance of the phase from one.
If \(\lambda\ge s>0\), the argument \(X=(\sigma w)^\epsilon\) has modulus greater than one, so \(w\) is nontorsion.
Using this phase inequality with \(z=X^{-c}\) in (5) shows that at least one nontorsion \(w\) among \(x,y\) satisfies
\[
                |1-\operatorname{ph}(\sigma(w^c))|
                         \le8e^{-2s/3}.                             \tag{7}
\]

<a id="inputs"></a>
## Two estimates over the embeddings

For \(z\in K^\times\) put \(D=[\mathbb Q(z):\mathbb Q]\).
Each embedding of \(\mathbb Q(z)\) extends to exactly \([K:\mathbb Q(z)]\) embeddings of \(K\), since each successive minimal polynomial in a tower of simple extensions has distinct roots in characteristic zero.
Thus the uniform average \(\mathbb E\) over \(K\) gives each conjugate of \(z\) weight \(1/D\).

For every nontorsion algebraic unit \(z\in K\) we use [C855 v2, part A](Yin_C_G0855_v2.md#statement), specifically [(SC16)–(SC20)](Yin_C_G0855_v2.md#raw-p-two-norm-descent), in the form
\[
 \mathcal M_2(z)
 =\left(D\sum_{\tau:\mathbb Q(z)\hookrightarrow\mathbb C}
                   (\log|\tau z|)^2\right)^{1/2}
 =D\bigl(\mathbb E[(\log|\sigma z|)^2]\bigr)^{1/2}
 \ge\frac1{\sqrt{10}}.                                             \tag{8}
\]
In (SC16) the weight of \((\log|z|_v)^2\) inside the square root is \([F_v:\mathbb Q_{v_0}]/D\) for each place \(v\) of \(F=\mathbb Q(z)\) above the rational place \(v_0\).
The finite places contribute zero for a unit, and each complex place accounts for two embeddings.
The [proof in C855 v2](Yin_C_G0855_v2.md#argument) obtains the reciprocal estimate from the capacity bound for radial slits and uses ordinary norm descent and the nonreciprocal estimate to reach (SC20).
The [decision for that version](Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) adopts this argument at the scope of [R1086](../audits/reviews/Yin_R_G1086_v1.md#raw-p2-whole).
In particular (8) applies even when taking a positive power decreases the degree.

For \(z\in K^\times\), [C904 v271, (3)](Yin_C_G0904_v271.md#phases) with coefficient field \(\mathbb Q\) gives
\[
       \left|\mathbb E\operatorname{ph}(\sigma z)\right|^2
                      \le6h(z)+\frac{3\log(2D)}D.                   \tag{9}
\]
There is only one embedding of the coefficient field, and the relative degree in that estimate is \(D\).

<a id="powers"></a>
## The degrees and phases of the powers at each threshold

Fix \(s\ge18\).
If \(\lambda\ge s\) occurs at some embedding, (6) gives \(Q\ge e^{2s/3}/8\).
Assume this inequality for the moment and put \(k=\lfloor e^{s/6}\rfloor\).
Fix a nontorsion \(w\) among \(x,y\) and set \(\xi=\operatorname{ph}(\sigma(w^c))\).
For \(1\le j<k\) put \(z_j=w^{cj}\) and \(D_j=[\mathbb Q(z_j):\mathbb Q]\).
Each \(z_j\) is a nontorsion unit.
Since \(q\mapsto\tfrac32\log(8q)/q\) decreases for \(q\ge1\), (6) gives
\[
 \max_\sigma\bigl|\log|\sigma z_j|\bigr|
 \le jL/Q\le e^{s/6}\frac{s}{e^{2s/3}/8}=8s e^{-s/2}.
\]
The height of a unit is the mean of the positive parts of these logarithms.
Applying (8) separately to each \(z_j\) now gives
\[
 h(z_j)\le8s e^{-s/2},\qquad
 D_j\ge D_*(s):=\frac{e^{s/2}}{8\sqrt{10}\,s}.                       \tag{10}
\]
The function \(D_*(s)\) increases for \(s\ge18\) and \(D_*(18)>2\).
The function \(t\mapsto\log(2t)/t\) decreases for \(t\ge2\), and \(\log(2D_*(s))\le s/2\).
Since \(\xi^j=\operatorname{ph}(\sigma z_j)\), (9) and (10) imply
\[
 \left|\mathbb E\xi^j\right|^2
 \le 48s e^{-s/2}+\frac{3\log(2D_*(s))}{D_*(s)}
 \le (48s+12\sqrt{10}\,s^2)e^{-s/2}
 \le49s^2e^{-s/2}.                                                 \tag{11}
\]

<a id="tail"></a>
## Counting embeddings for the two arguments

For \(|\xi|=1\) set \(H_k(\xi)=k^{-1}\sum_{j=0}^{k-1}\xi^j\).
The quantity \(k|H_k|^2\) is the [Fejér kernel of index \(k-1\) in DTU17, arXiv:1601.03978v3, §2.1, p. 15](../audits/literature/DTU17/readme.md#edition).
For the random phase of the fixed \(w\) above, direct expansion and (11) give
\[
 \mathbb E|H_k(\xi)|^2
 =\frac1k+\frac{2}{k^2}\sum_{j=1}^{k-1}(k-j)\operatorname{Re}\mathbb E\xi^j
 \le\frac1k+7s e^{-s/4}
 \le2e^{-s/6}+7s e^{-s/4}.                                        \tag{12}
\]
Here the off-diagonal weights sum to \((k-1)/k\) and \(k\ge e^{s/6}/2\).
Whenever (7) holds, the bound \(|1-\xi^j|\le j|1-\xi|\) gives
\[
       |1-H_k(\xi)|\le k|1-\xi|\le8e^{-s/2}<1/2.
\]
Thus the probability of (7) for this \(w\) is at most four times the last bound in (12).
The larger argument and the sign of inversion can vary with the embedding.
By (7) the event \(\lambda\ge s\) lies in the union of the events for the nontorsion arguments among \(x,y\), each estimated over the full set of embeddings.
There are at most two such events, even when \(x=y\).
If \(Q<e^{2s/3}/8\), the event \(\lambda\ge s\) is empty by (6).
In all cases
\[
       \Pr(\lambda\ge s)\le8\bigl(2e^{-s/6}+7s e^{-s/4}\bigr)
                           \qquad(s\ge18).                          \tag{13}
\]

<a id="degree"></a>
## The second moment and the degree of the product

Average the identity \(\lambda^2=\int_0^\lambda 2s\,ds\) over the finite set of embeddings.
Using the trivial probability bound up to \(18\) and extending the integrals of the positive terms from (13) down to zero gives
\[
 \begin{aligned}
 \mathbb E\lambda^2
 &\le18^2+32\int_0^\infty s e^{-s/6}\,ds
          +112\int_0^\infty s^2 e^{-s/4}\,ds\\
 &=18^2+32\cdot36+112\cdot128=15812<16000.
 \end{aligned}
\]
The two integrals follow by integration by parts.
As \(u\) is a nontorsion unit, (8) applied to \(u\) and then (4) yield
\[
 \frac1{\sqrt{10}}
 \le d\bigl(\mathbb E[(\log|\sigma u|)^2]\bigr)^{1/2}
 \le\frac{2d}{br}\bigl(\mathbb E\lambda^2\bigr)^{1/2}
 \le\frac{2d\sqrt{16000}}{br}.
\]
This gives \(d\ge br/800\).
Since \(b\ge3\), we have \(N\le(7/3)br\), and hence \(br/800>N/2000\).
This proves (2).

<a id="scope"></a>
## Consequences for total measure

For \(Nh(u)\ge c_0>0\), the identity \(m(P_u)=(d/N)Nh(u)\) and (2) give (3).
The degree bound holds for every allowed \(a,b,r\), including \(c=1\) and sequences with \(c/b\to0\).
The solution \(x=y=u=1\) satisfies (1) for every choice of the parameters and has degree one, so the nontorsion hypothesis in (2) is necessary.
A uniform positive lower bound for \(Nh(u)\) on nontorsion products remains a separate input to (3).
The argument gives no reduction of arbitrary integer polynomials to (1).

## Assessment history

### Decision degree-without-a-logarithmic-loss

| Field | Value |
| --- | --- |
| date | 2027-01-01T09:55 |
| status | proved |
| reason | I accept (2) and (3) after R3258 and R3259. The large modulus at one embedding forces its power into a short arc. Taking the union over both original arguments costs at most a factor two. Each power in the angular estimate uses its actual degree, and the normalization in C855 v2 gives the lower bound again at the actual degree of the product. The second moment estimate of 15812 removes the logarithmic loss without assuming a lower bound for the scaled height. The transfer in (3) requires that additional premise. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1024 v5](#statement) | Uniform degree and transfer to total measure for a nontorsion product with any choice of exponents. |
| argument | [Radial and angular constraints](#radial) | Unit property and choice of the larger argument after inversion at each embedding. |
| argument | [Normalized estimates](#inputs) | Second moment bound for a unit and first angular moment. |
| argument | [Varying powers](#powers) | Degree and height in each term of the geometric sum. |
| argument | [Small arcs](#tail) | Counting embeddings and the effect of the two arguments. |
| argument | [Second moment](#degree) | Integrated tail and lower bound for the actual degree. |
| argument | [Measure consequence](#scope) | Dependence on a separate lower bound for the scaled height. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#statement) | Universal bound for the raw second moment. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#raw-p-two-norm-descent) | Passage to the actual degree including degree drops. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#argument) | Slit capacity and normalization of the bound. |
| dependency | [C904 v271](Yin_C_G0904_v271.md#phases) | Individual angular moments. |
| dependency | [../audits/literature/DTU17/readme.md](../audits/literature/DTU17/readme.md#edition) | Geometric sum kernel. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle measure convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Passage to the one variable root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height versus total measure. |
| support | [R1086](../audits/reviews/Yin_R_G1086_v1.md#raw-p2-whole) | Prior review of the second moment input. |
| support | [C1024 v3](Yin_C_G1024_v3.md#statement) | Common problem for products of two inverse images. |
| support | [C1024 v4](Yin_C_G1024_v4.md#total) | Comparison with the loss near the upper endpoint. |
| review | [R3258](../audits/reviews/Yin_R_G3258_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3259](../audits/reviews/Yin_R_G3259_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-degree-without-a-logarithmic-loss)
