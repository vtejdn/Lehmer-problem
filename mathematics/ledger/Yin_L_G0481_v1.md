---
author: Yin
---

# Cycle products and a delayed change of one companion coefficient

<a id="question"></a>
## Can we preserve the first power sums with bounded Mahler measure?

On 2026-12-26 UTC I tested two constructions as agent-S for Sheng Yin under the [individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [joint Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher suggested using traces of cycle products or a rank-one shear of a companion matrix for the [arithmetic comparison in S25](../strategies/Yin_S_G0025.md#choice) selected in [S1](../strategies/Yin_S_G0001.md#adaptive-allocation).
This is an unreviewed account of two failed approaches.
I checked the calculations while writing, and the independent reviews cited here cover only the earlier inputs.

Take a hypothetical sequence of [strict records](../claims/Yin_C_G0933_v35.md#records) \(P\) of degree \(d\) with \(\mu=m(P)\to0^+\).
Thus \(\mu\) is the smallest positive measure through degree \(d\) and is strictly smaller than the minimum through degree \(d-1\).
By the record argument [checked in R1890](../audits/reviews/Yin_R_G1890_v1.md#records-and-the-variable-rank), \(d\to\infty\) and eventually \(P\) is monic, irreducible and reciprocal with \(P(0)=1\) and even degree.
Use natural logarithms and probability arclength \(\nu\) on the unit circle.
For nonzero Laurent polynomials write the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure), the mean positive part of the logarithm and the [joint height](../claims/Yin_C_G0147_v199.md#height) as
\[
 m(F)=\int\log|F|\,d\nu,\qquad
 H(F)=\int\log\max(1,|F|)\,d\nu,\qquad
 h(F,G)=\int\log\max(|F|,|G|)\,d\nu .
\]
For fixed \(C\ge1\) and \(0<\delta<1\), we sought a polynomial \(Q\) and an integer \(k\) satisfying
\[
 \begin{gathered}
 Q\in\mathbb Z[z],\qquad Q(0)=1,\qquad P\nmid Q,\qquad \deg Q\le Cd,\\
 z^{k+1}\mid P-Q,\qquad \delta d\le k\le d,\qquad m(Q)=O(1).
 \end{gathered} \tag{1}
\]
A reciprocal root of \(Q\) means a number \(\beta\ne0\) with \(Q(1/\beta)=0\).
By Newton's identities, \(z^{k+1}\mid P-Q\) is equivalent to equality of the first \(k\) power sums of the reciprocal roots, counted with multiplicity.
We test the cost of (1) directly, without assuming any estimate for the height of a quotient from its initial coefficients.

<a id="cycles"></a>
## Cycle products on a Salem record

Suppose \(P\) is the minimal polynomial of a Salem number \(\alpha>1\), so \(\mu=\log\alpha\) and only \(\alpha,\alpha^{-1}\) lie off the circle.
A weighted cycle of length \(\ell\) and nonzero weight product \(w\) contributes \(1-wz^\ell\) to \(\det(I-zT)\) for the weighted permutation matrix \(T\).
The surviving terms select either all identity entries or all cycle edges, with sign \((-1)^{\ell-1}(-1)^\ell=-1\) for the latter, as in the scalar case of [C934 v16, (7)](../claims/Yin_C_G0934_v16.md#matrix).
The contribution to \(\operatorname{tr}(T^j)\) is zero unless \(\ell\mid j\), when it is \(\ell w^{j/\ell}\).
The factor has measure \(\log^+|w|=\log\max(1,|w|)\), since its reciprocal roots are all the \(\ell\)-th roots of \(w\).
If the weights are the conjugates of \(\alpha\), each used once, summing \(\log^+|w|\) over the cycles costs at most \(\sum_\gamma\log^+|\gamma|=\mu\).

More generally assume that every reciprocal root \(\beta\) of the integral output \(Q\) satisfies
\[
 \beta^s=\zeta\prod_{P(\gamma)=0}\gamma^{u_\gamma},
 \qquad s\in\mathbb Z_{\ge1},\qquad u_\gamma\in\mathbb Z,\qquad
 \zeta\ \text{a root of unity},
 \tag{2}
\]
with the integers and the twist chosen separately for each root.
This includes repetitions, signs, extraction of roots and cyclotomic padding.
Only the final polynomial has to be integral, whereas [C934 v9](../claims/Yin_C_G0934_v9.md#statement) imposes integrality in the rotation variable as well.
Under (2), all the requirements of (1) except the bound on \(m(Q)\) together force
\[
                  m(Q)\gg_{C,\delta}\frac{d\mu^2}{\log(2d)}
                           \longrightarrow\infty .
 \tag{3}
\]

### Separation on the positive real axis

For a real reciprocal root \(\beta>1\), taking absolute values in (2) gives \(\beta^s=\alpha^{u_\alpha-u_{\alpha^{-1}}}\).
Consequently \(\beta=\alpha^{a/r}\) with \(a,r\) coprime positive integers.
The [norm argument of C345 v336](../claims/Yin_C_G0345_v336.md#norm), checked in [R562 v336](../audits/reviews/Yin_R_G0562_v336.md#cyclotomic-radical-compression-review), applies with twist one.
Every positive power of \(\alpha\) generates \(K=\mathbb Q(\alpha)\) by the record argument, so distinct conjugates have nontorsion quotient.
The class of \(\alpha\) in the unit group of \(K\) modulo torsion is primitive, since divisibility by \(j>1\) would give a unit of degree at most \(d\) and positive measure at most \(\mu/j\).

Now \(E=\mathbb Q(\beta)\) contains \(\mathbb Q(\beta^r)=\mathbb Q(\alpha^a)=K\).
Both \(\beta\) and its inverse are integral since their \(r\)-th powers are units.
Taking the norm of \(\beta^r=\alpha^a\) gives \(N_{E/K}(\beta)^r=\alpha^{a[E:K]}\).
Applying a unit group coordinate that takes the class of \(\alpha\) to one shows that \(r\mid a[E:K]\), hence \(r\mid[E:K]\).
The binomial \(X^r-\alpha^a\) gives \([E:K]\le r\), so \(rd=[E:\mathbb Q]\le\deg Q\le Cd\).
Here the degree bound holds because \(X^{\deg Q}Q(1/X)\) is a monic integer polynomial vanishing at \(\beta\).
As \(P\) is irreducible and reciprocal, \(\beta=\alpha\) would imply \(P\mid Q\).
It follows that
\[
        |\beta-\alpha|\ge|\log\beta-\log\alpha|
                    =\mu |a-r|/r\ge\mu/C .
 \tag{4}
\]

### Signed multiplicity in a conjugation-invariant component

Take \(N=\max(d,\deg Q)\) and form the monic polynomials
\[
 F(X)=X^NP(1/X)=X^{N-d}P(X),\qquad G(X)=X^NQ(1/X).
\]
The agreement at zero in (1) gives equal coefficients through the term \(X^{N-k}\).
Reversal preserves the boundary moduli and padding adds only zero roots.
Write \(L=m(F)+m(G)=\mu+m(Q)\) and let \(p\) count the distinct roots of \(FG\) with modulus greater than \(e^{\mu/2}\).
They include \(\alpha\) and each contributes more than \(\mu/2\) to \(L\), so \(1\le p\le\min(2N,2L/\mu)\).
If \(p>k/2\) we already have \(L>k\mu/4\).

Otherwise put \(n=k-p+1\) and \(\varepsilon=\mu/(32Cp)\), taking \(\mu\le1\).
Apply the [signed count in C345 v137, (6)](../claims/Yin_C_G0345_v137.md#counts) to \(F,G\) in degree \(N\), with \(b=\mu\), \(A=1\) and disk parameter \(\varepsilon\).
Here \(A\) bounds \(\log\alpha\) at the marked root, and the finite estimate allows \(L\) to grow.
Use disks about the \(p\) centers with a common radius in \([\varepsilon,2\varepsilon]\) avoiding tangencies and triple boundary intersections.
Complex conjugation preserves the union and fixes \(\alpha\), so it preserves the connected component through \(\alpha\).
This component lies in \(|X|>e^{3\mu/4}\) and has diameter at most \(4p\varepsilon=\mu/(8C)\).
Since \(\alpha\ge1+\mu\), every real point of the component exceeds one.
The only root of \(F\) there is the simple root \(\alpha\), and (4) excludes every real root of \(G\) there.
The nonreal roots of \(G\) in this component come in conjugate pairs with equal multiplicities.
Thus the signed count \(J\) of roots of \(F\) minus roots of \(G\) is \(1-2j\) for some integer \(j\ge0\), regardless of the distances within a pair.

The signed count estimate [checked in R562 v137](../audits/reviews/Yin_R_G0562_v137.md#exterior-prefix-matching) gives, with an absolute constant \(C_1>1\),
\[
 1\le |J|\le 2N(C_1/\varepsilon)^p e^{L-n\mu/4}.
\]
Since \(n\ge k/2\), this gives
\[
 \frac{k\mu}{8}
 \le \log(2N)+L+p\log(32CC_1p/\mu)
 \ll_C \frac{L}{\mu}\log(2d/\mu).
\]
We used \(N\le Cd\), \(L\ge\mu\), the bound \(p\le 2N\) inside the logarithm and \(p\le 2L/\mu\) outside it.
Thus \(L\gg_C k\mu^2/\log(2d/\mu)\) in both cases.
The [Dobrowolski bound used in C345 v137](../audits/literature/Smy08/Yin_U001.md#smy08-u001) gives \(\mu\gg(\log(2d))^{-3}\) for these nontorsion algebraic integers in large degree.
Thus \(\log(2d/\mu)=O(\log(2d))\) and \(d\mu^2/\log(2d)\to\infty\).
Using \(k\ge\delta d\) and subtracting \(\mu\) gives (3).

Even without (2), a bound \(m(Q)\le B\) in (1) would give \(p=O_B(1/\mu)\) and \(k\mu/(p\log(2N))\to\infty\).
With \(A=B+1\), the [matching argument in C345 v137, (3)](../claims/Yin_C_G0345_v137.md#statement) now gives a component through \(\alpha\) with signed count zero and diameter at most \(\exp(-c k\mu/p)\) for an absolute \(c>0\).
It contains just one root of \(G\) counting multiplicity, necessarily real by conjugation and within \(\exp(-c_{B,\delta}d\mu^2)\) of \(\alpha\).
This distance is eventually less than \(\mu/C\), so (4) forces this positive root to violate (2).

<a id="shear"></a>
## Changing one column of the companion

Return to an arbitrary shrinking sequence of strict records.
Write \(P(X)=X^d+\sum_{j=0}^{d-1}p_jX^j\) and take the [column companion of C917 v214](../claims/Yin_C_G0917_v214.md#costs) in increasing power order, with basis \(e_0,\ldots,e_{d-1}\).
Then \(Ae_j=e_{j+1}\) for \(j<d-1\) and \(Ae_{d-1}=-\sum_{j=0}^{d-1}p_je_j\).
As \(p_0=1\), we have \(e_0^{\mathsf T}A=-e_{d-1}^{\mathsf T}\).
For \(1\le q<d\) and \(c\in\mathbb Z\setminus\{0\}\) the integral shear gives
\[
 B=(I+c e_{d-q}e_0^{\mathsf T})A
   =A-c e_{d-q}e_{d-1}^{\mathsf T}.
\]
Here \(e_0^{\mathsf T}e_{d-q}=0\), and only the last column changes.
Thus
\[
 \det(XI-B)=P(X)+cX^{d-q},\qquad
 Q(z)=\det(I-zB)=P(z)+cz^q
\]
by reciprocity of \(P\).
Newton's identities give \(\operatorname{tr}(B^j)=\operatorname{tr}(A^j)\) for \(1\le j<q\) and \(\operatorname{tr}(B^q)-\operatorname{tr}(A^q)=-qc\).
Thus the delay gives exactly \(k=q-1\) matching orders.
The condition \(P\nmid Q\) holds because \(P\) cannot divide \(cz^q\).

### Cost on the circle

For an integral perturbation \(Q=P+R\) form the Laurent polynomial
\[
 D(z)=R(z)-z^dR(z^{-1})=Q(z)-z^dQ(z^{-1}).
\]
Assume \(D\ne0\).
On the circle, \(D=Q-z^d\overline Q\) gives \(|D|\le2|Q|\), while \(P=z^d\overline P\) gives
\[
 PD=z^d(R\overline P-P\overline R)=z^d(R\overline Q-Q\overline R).
\]
Combining the two bounds yields \(\max(1,|P|)|D|\le2|Q|\max(1,|R|)\).
Taking logarithms and integrating gives
\[
                m(Q)\ge H(P)-H(R)+m(D)-\log2 .                       \tag{5}
\]
The logarithms are integrable, and multiplying \(D\) by a monomial gives a nonzero integer polynomial of the same measure, so \(m(D)\ge0\).
When \(R=cz^q\) and \(2q\ne d\), we have \(D=c(z^q-z^{d-q})\).
The binomial has only roots of unity apart from zero, so \(m(D)=\log|c|=H(R)\).
Hence \(m(Q)\ge H(P)-\log2\), uniformly in \(c\) and \(q\).

By the [irreducible criterion of C147 v199](../claims/Yin_C_G0147_v199.md#criterion) and [R1473](../audits/reviews/Yin_R_G1473_v1.md#finding), \(h(P,U)\to\infty\) for any choice of nonzero integer polynomials \(U\) with \(P\nmid U\).
Indeed a bounded subsequence would give a uniform positive lower bound for \(\mu\) on that subsequence.
Taking \(U=1\) gives \(H(P)\to\infty\).

At \(2q=d\) the monomial change gives \(D=0\) and (5) does not apply.
On Salem records the [bounded-width estimate of C345 v900, (3)](../claims/Yin_C_G0345_v900.md#gap), checked in [R1476](../audits/reviews/Yin_R_G1476_v1.md#finding), covers this case as well.
For a fixed integer \(h_0\ge2\), any nonzero \(U\in\mathbb Z[z]\) of degree at most \(h_0\) and any integer \(j\ge0\), it gives
\[
               m(P+z^jU)\ge h(P,U)-O_{h_0}(1)\longrightarrow\infty .
\]
Indeed \(P\) has just two off-circle roots and \(d-2\) circle roots, while \(\deg U<d\) eventually implies \(P\nmid U\).
The central change takes \(U=c\) and \(j=d/2\).

<a id="scope"></a>
## Remaining scope

The [common metric estimate of C926 v53, (27)](../claims/Yin_C_G0926_v53.md#unrestricted) bounds the joint height using the exterior expansions of both matrices and the rank of their difference.
Here (5) bounds the measure of the changed polynomial directly from below.
It gives no general exclusion for \(D=0\) or for \(D\ne0\) with \(H(R)-m(D)\) large enough to offset \(H(P)\).
The cycle argument uses the full Salem signature and gives no reduction of the unrestricted problem to Salem records.
Neither test supplies (1) on arbitrary shrinking records or decides the joint Task.
