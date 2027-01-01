---
author: Yin
---

# Two residue classes and the Wronskian of a signed cubic cofactor

<a id="origin"></a>
## Recovering a trace on the cubic fibers

I developed this candidate for Sheng Yin on 1 January 2027 UTC following my search for [S83](../strategies/Yin_S_G0083.md#inverse) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher suggested testing whether bounded measures of [the three rotations in C1019 v4, (9)](Yin_C_G1019_v4.md#rotation) would bound their joint height.
The cubic equation gives two residue classes exchanged by reversal.
After removing their common divisor, the two rows have equal logarithmic measure tending to infinity on shrinking strict records.
A bounded measure of the cofactor would then require a small Wronskian relative to the degree and would rule out even a rational approximation of bounded height on a fixed initial fraction of the coefficients.

<a id="statement"></a>
## Necessary conditions for bounded cubic cofactor measure

Use natural logarithms and the [Haar probability normalization of Den09, arXiv:0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure), with \(d\nu(e^{it})=dt/(2\pi)\).
For a nonzero polynomial \(G(z)=c\prod_j(z-\beta_j)\) put
\[
 m(G)=\int_{\mathbb T}\log|G|\,d\nu
     =\log|c|+\sum_j\log\max(1,|\beta_j|),\qquad
 \ell(G)=\sum_j|[z^j]G|.
\]
The [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) after removing a power of \(z\).
Multiplicities count and the logarithmic singularities on the circle are integrable.
For a nonzero rational function use the difference of the two logarithmic integrals.
For two nonzero complex polynomials write
\[
 h_\infty(G_1,G_2)=\int_{\mathbb T}\log\max(|G_1|,|G_2|)\,d\nu .
\]
Use the [absolute logarithmic Weil height of BGH21, arXiv:2108.09857v5, §2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization) denoted by \(h\), with \(h(0)=0\).
For a nonzero polynomial over a number field let \(\mathfrak m(G)=\sum_j h(\beta_j)\), the [absolute Mahler height in one variable by C975 v2, (2)](Yin_C_G0975_v2.md#height).

Let \(P\) run along any sequence of monic [strict records as in C933 v35, (9)](Yin_C_G0933_v35.md#records) with \(\mu=m(P)\to0^+\).
Each record attains the least positive \(m\) among all nonzero integer polynomials through its degree, strictly below the minimum through the preceding degree.
Write \(x(z)=z+z^{-1}\), \(G^\sharp(z)=z^{\deg G}G(x(z))\) and \(C_3(X)=X^3-3X\).
On the tail we have \(P=Q^\sharp\) with \(Q\in\mathbb Z[X]\) monic of degree \(N\ge2\), \(N\to\infty\), by the record reduction and [C1019 v1, trace conversion](Yin_C_G1019_v1.md#records).
The polynomial \(P\) is irreducible, its roots are algebraic units of infinite order and every positive power of each root has degree \(2N\).

Use [C1019 v4, (1)–(2)](Yin_C_G1019_v4.md#statement) with \(n=3\).
For a root \(t\) of \(Q\) set \(K=\mathbb Q(t)\), \(\mathcal B_3=\mathbb Z[C_3(t)]\) and
\[
 \Lambda_3=\{r\in K\mid
      \operatorname{Tr}_{K/\mathbb Q}(ru)\in\mathbb Z
                   \text{ for all }u\in\mathcal B_3+t\mathcal B_3\}.
\]
For \(0\ne r\in\Lambda_3\) and the images \(a_i,r_i\) of \(t,r\) at the \(N\) embeddings, take
\[
 T=T_{3,r}=-\sum_i r_i\prod_{j\ne i}(X^2+a_jX+a_j^2-3),\qquad
 F=QT,\quad d=\deg F,\quad D=2d+2,\quad H=(1-z^2)F^\sharp .
\]
All limits below are uniform in the indicated choices of \(r\), with no sign condition or restriction to real embeddings.

Write \(D=3q+b\) with \(q,b\) integers and \(0\le b<3\).
Then \(b\in\{1,2\}\) and there are unique nonzero integral rows
\[
 H(z)=U_0(z^3)-z^b V_0(z^3),\qquad V_0(w)=w^qU_0(w^{-1}).             \tag{1}
\]
Take their gcd \(g\) in \(\mathbb Z[w]\) with positive leading coefficient, including the common content.
Set
\[
 U=U_0/g,\qquad V=V_0/g,\qquad
 A=U(z^3),\quad B=z^b V(z^3),\quad H_*=A-B .
\]
Fix a primitive cube root of unity \(\omega\).
The three rotations \(H_*(\omega^i z)\), \(0\le i<3\), are pairwise coprime and \(P\mid H_*\).
Uniformly over the full lattice with zero removed,
\[
 \boxed{\quad m(U)=m(V)\longrightarrow\infty,\qquad
 h_\infty(H_*,H_*(\omega z))=m(U)+O(1).\quad}                         \tag{2}
\]
In particular \(\ell(U)=\ell(V)\to\infty\).

Put \(\partial=z\,d/dz\), \(W=A\partial B-B\partial A\) and \(J=\operatorname{ord}_0 B\).
There is an absolute constant \(C\) such that
\[
 \boxed{\quad \log J\le m(W)\le
           3m(H_*)+\log D-m(U)+C,\qquad m(H_*)\le\mu+m(T^\sharp).\quad} \tag{3}
\]
For every fixed \(M\ge0\), on choices with \(m(T^\sharp)\le M\) this gives
\[
                  J\le e^{m(W)}\ll_M N e^{-m(U)}=o(N).              \tag{4}
\]

On the same bounded range fix \(0<\delta\le1\).
For any integer \(p\ge\delta N\) and any \(L_1,L_2\in\mathbb C[z]\) of arbitrary degrees with \(L_1(0)=L_2(0)=1\), we have the uniform implication
\[
 \boxed{\quad
 z^p\mid H(z)L_2(z)-H(\omega z)L_1(z)
           \quad\Longrightarrow\quad h_\infty(L_1,L_2)\longrightarrow\infty .
 \quad}                                                               \tag{5}
\]
Thus the infimum of \(\ell(L_1)+\ell(L_2)\) over these approximations tends to infinity as well.

For every root \(\alpha\) of \(P\) the following quotient is a nonzero polynomial and
\[
 \boxed{\quad \mathfrak m\left(
        \frac{U(w)-\alpha^b V(w)}{w-\alpha^3}\right)
                 \longrightarrow\infty .\quad}                       \tag{6}
\]
This holds uniformly in \(\alpha\) and all nonzero \(r\in\Lambda_3\), with no upper bound on \(m(T^\sharp)\).

<a id="rows"></a>
## Separation of the two residue classes

By the [integral representation in C1019 v4](Yin_C_G1019_v4.md#representation), \(T\) is nonzero and integral, and
\[
 F(X)=E_3(C_3(X))-XD_3(C_3(X)),\qquad E_3,D_3\in\mathbb Z[Y],
                  \qquad \deg E_3,\deg D_3<N .
\]
The two possible leading degrees have different residues modulo three, so \(d\equiv0,1\bmod3\) and \(N\le d\le3N-2\).
Consequently \(2N+2\le D\le6N-2\).
With \(w=z^3\) and \(Y=x(w)\), we have \(C_3(x(z))=Y\) and
\[
 H(z)=z^d\big(E_3(Y)+wD_3(Y)\big)
            -z^{d+2}\big(E_3(Y)+w^{-1}D_3(Y)\big).
\]
Here \((1-z^2)x(z)=z^{-1}-z^3\).
The two classes \(d,d+2\bmod3\) are \(0,2\) if \(d\equiv0\) and \(1,0\) if \(d\equiv1\).
In each case these are the classes of \(0,D\).
The constant and leading coefficients of \(H\) are \(a,-a\), where \(a=\operatorname{lc}(F)\ne0\).
The identity \(z^D H(1/z)=-H(z)\) exchanges the classes and proves (1), including the padding to degree \(q\).

Since \(U_0(0)=a\), we have \(g(0)\ne0\).
By the [content formula of Hun74, Lemma III.6.11, pp. 162–163](../audits/literature/Hun74/readme.md#primitive-products), clearing denominators and removing contents gives the same common polynomial factors over \(\mathbb Q\).
Thus \(U,V\) are coprime over \(\mathbb Q\) with joint content one.
Writing \(e=\deg g\), the reverse \(w^eg(1/w)\) divides both \(U_0,V_0\) in \(\mathbb Z[w]\) by reversing their factorizations in degree \(q\).
It divides \(g\) and has degree \(e\), so it is an integer multiple of \(g\).
Reversing twice shows that the multiplier is a sign.
Hence \(V(w)=\pm w^{q-e}U(1/w)\), giving equality of the lengths and of the moduli on the circle.

The polynomials \(A,B\) have no common zero, by coprimality at \(z^3\) and \(A(0)=a/g(0)\ne0\).
We have
\[
 H(\omega^i z)=g(z^3)H_*(\omega^i z)
             =g(z^3)(A(z)-\omega^{ib}B(z))\qquad(0\le i<3).         \tag{7}
\]
The three scalars \(\omega^{ib}\) are distinct, proving pairwise coprimality after division.
In particular \(H_*\) has constant term \(a_*=a/g(0)\), is primitive by disjointness of the supports, and has degree \(D-3e\).
For a permutation \(i,j,k\) of \(0,1,2\), we have \(\omega^{j+k}=\omega^{2i}\).
Thus the factors \(1-\omega^{j+k}z^2\) in [C1019 v4, (9)](Yin_C_G1019_v4.md#rotation) give exactly the three rotations of \(H\) before scalar normalization.
Equations (1) and (7) keep the original integer \(a\) unrestricted.

Put \(y_j=C_3(a_j)\) for \(1\le j\le N\).
For any root \(\alpha\) of \(P\), choose \(s\) with \(a_s=x(\alpha)\).
We have \(E_3(y_s)=a_sD_3(y_s)\) and \(D_3(y_s)=r_s\prod_{j\ne s}(y_s-y_j)\ne0\) by the same representation, since every \(r_s\ne0\) and the \(y_j\) are distinct.
For \(i=1,2\),
\[
 F(x(\omega^i\alpha))=(a_s-x(\omega^i\alpha))D_3(y_s)\ne0 .
\]
Equality of the two traces would make \(\omega^i\alpha\) equal to \(\alpha\) or \(\alpha^{-1}\), impossible since \(\omega^i\ne1\) and \(\alpha\) is nontorsion.
The factors \(1-(\omega^i\alpha)^2\) are nonzero there as well.
Hence \(H(\alpha)=0\), \(H(\omega\alpha)H(\omega^2\alpha)\ne0\) and \(g(\alpha^3)\ne0\).
It follows that \(P\mid H_*\) by monic division, with
\[
                 U(\alpha^3)=\alpha^b V(\alpha^3)\ne0 .             \tag{8}
\]

<a id="height"></a>
## The surviving denominator and the joint height

Write \(\mathcal T\) for the [joint torus height of C904 v284, (1)](Yin_C_G0904_v284.md#statement).
For a pair of integer polynomials it equals \(h_\infty\) minus the logarithm of the joint content, since at each prime the maximum coefficient norm is the norm of that content.
In particular \(\mathcal T(U,V)=m(U)\) by equality of the two boundary moduli.
Also \(\mathcal T(A,H_*)=h_\infty(A,H_*)\), since a prime dividing every coefficient of \(A,H_*\) would divide both \(A,B\).
The power map preserves probability arclength, so \(m(A)=m(B)=m(U)\) and
\[
                 m(U)\le\mathcal T(A,H_*)\le m(U)+\log 2 .
\]
If \(m(U)\) were bounded on some subsequence of choices, apply [C904 v309, (1)–(3)](Yin_C_G0904_v309.md#statement) over \(\mathbb Q\) to \(A/H_*\) with a single denominator.
The primitive integral polynomial \(P\) divides that reduced denominator by (8) and coprimality.
Part (2) gives an integer Laurent multiple of \(P\) of bounded length and (3) bounds \(\mu>0\) away from zero, a contradiction.

I use the [scope recorded in R2861](../audits/reviews/Yin_R_G2861_v1.md#finding) for this last step.
The passage from (2) to (3) in C904 v309 uses the [bounded length divisor theorem of C345 v1004](Yin_C_G0345_v1004.md#statement) at its [stated verification depth](Yin_C_G0345_v1004.md#source).
That theorem uses the first assertion over \(\mathbb Q\) of [ND26, Hexagon 2612.05226v1, Theorem A, p. 2](../audits/literature/ND26/Yin_U005.md#nd26-u005-statement).
The [two-step specialization of Ser26](../audits/literature/Ser26/Yin_U001.md#ser26-u001) uses the [pinned declarations](../audits/literature/Ser26/readme.md#edition) and relies on the [reported external kernel checks and correspondence of the export with that source](../audits/literature/Ser26/Yin_U001.md#verification).
The [local traversal in J218](../computations/programs/Yin_J_G0218/readme.md#results) checks references without type checking.
I reused that evidence without compiling the formal project, repeating the kernel checks or auditing the original proofs anew.

On the unit circle the larger modulus of \(H_*(z),H_*(\omega z)\) is at most \(2|A|\) and at least \(\sqrt3|A|/2\), since their difference has modulus \(\sqrt3|B|=\sqrt3|A|\).
The same bounds hold for the maximum over all three rotations, since each modulus is at most \(2|A|\).
This proves (2), and \(\ell(U)\ge e^{m(U)}\) follows from the circle supremum.
For clarity, multiplication by \(g(z^3)\) increases the archimedean log maximum integral of the rotated pair by \(m(g)\).
It increases the projective joint height by \(m(g)-\log\operatorname{cont}(g)\).
Indeed the two embeddings of \(\mathbb Q(\omega)\) give equal integrals by rotating the circle and exchanging the two entries.
At finite places both members of the original pair have coefficient norms equal to the norm of the content of \(H\), which is \(\operatorname{cont}(g)\) by primitivity of \(H_*\) and the content formula.
For the reduced pair the finite logarithms are zero.
Finally
\[
 m(H_*)=m(H)-m(g)=\mu+m(T^\sharp)-m(g),
\]
since \(F^\sharp=PT^\sharp\) and \(m(1-z^2)=0\).
Here \(m(g)\ge0\), proving the measure bound in (3).

<a id="wronskian"></a>
## The logarithmic derivative of the product of the rotations

We have \(J\ge1\).
The first nonzero term of \(W\) has degree \(J\) and coefficient \(J A(0)[z^J]B\), a nonzero integer of modulus at least \(J\).
The root formula after removing \(z^J\) gives \(m(W)\ge\log J\).

Put \(G=A^3-B^3=\prod_{i=0}^2 H_*(\omega^i z)\) by (7), so \(m(G)=3m(H_*)\).
Differentiation gives
\[
 A\partial G-3G\partial A=-3B^2W,\qquad
 Z=\frac{\partial G}{G}-3\frac{\partial A}{A}
           =-\frac{3B^2W}{AG}.
\]
Thus \(Z\ne0\) and
\[
 m(Z)=\log3+2m(B)+m(W)-m(A)-m(G)
     =\log3+m(U)+m(W)-3m(H_*).                                       \tag{9}
\]
This identity uses additivity even when zeros and poles cancel.

By [C345 v902, (5)](Yin_C_G0345_v902.md#derivatives), for every nonzero polynomial \(R\) of degree at most \(k\), \(k\ge1\), the integral of \(|\partial R/(kR)|^{1/2}\) is bounded by an absolute constant.
Use \(k=3D\) for \(G\) and \(k=D\) for \(A\), since both terms of \(H_*\) have degree at most \(D\) by their disjoint supports.
Subadditivity of the square root gives \(\int |Z/D|^{1/2}\,d\nu=O(1)\).
As \(\log u\le2\sqrt u\) for \(u>0\), we have \(m(Z)\le\log D+O(1)\).
Substitution in (9) gives (3).
Under \(m(T^\sharp)\le M\), use \(D\le6N-2\), \(\mu\to0\) and (2) to get (4).

<a id="taylor"></a>
## The loss in normalizing the resultant

Since \(g(0)\ne0\), the divisibility in (5) holds equally with \(H_*\) in both positions by (7).
Let
\[
 n_*=\deg H_*,\qquad R_1=H_*/a_*,\qquad R_2=H_*(\omega z)/a_* .
\]
Then \(2N\le n_*\le D\) since \(P\mid H_*\).
Both constants are one, and
\[
 0\le \log|a_*|\le m(H_*),\qquad
 m(R_1)+m(R_2)=2\big(m(H_*)-\log|a_*|\big).
\]
The lower bound for the logarithm uses integrality, and the upper bound follows from the root formula at the constant term.

Use the [actual-degree resultant of C917 v87](Yin_C_G0917_v87.md#arithmetic) with the [product convention in JT26, arXiv:2610.33631v1, §2](../audits/literature/JT26/Yin_U001.md#polynomial-conventions).
For \(S=H_*(z)\), \(R=H_*(\omega z)\) and \(n=n_*\), take the Sylvester determinant with columns \(z^jS,z^jR\) for \(0\le j<n\) in degrees below \(2n\).
Reduce the second group of columns modulo \(S\) using the first group.
The first group has a triangular block in degrees \(n,\ldots,2n-1\) with diagonal \(\operatorname{lc}(S)\).
The remaining block represents multiplication by \(R\) modulo \(S\).
List the roots \(\gamma_1,\ldots,\gamma_n\) of \(S\) with multiplicity.
In the basis \(\prod_{k<j}(z-\gamma_k)\), \(1\le j\le n\), multiplication by \(z\) is triangular with diagonal \(\gamma_j\), since multiplying the last basis vector by \(z-\gamma_n\) gives zero modulo \(S\).
The full determinant thus equals \(\operatorname{lc}(S)^n\prod_j R(\gamma_j)\) up to sign, including at repeated roots.
It belongs to \(\mathbb Z[\omega]\) by the original columns and is nonzero by coprimality.
Its squared modulus is a positive integer since \(|u+v\omega|^2=u^2-uv+v^2\) for integers \(u,v\).
Dividing each polynomial by \(a_*\) divides the determinant by \(a_*^{2n_*}\), with \(n_*\) columns from each polynomial.
Consequently, writing \(\log^- u=\max(0,-\log u)\),
\[
             D^{-1}\log^-|\operatorname{Res}(R_1,R_2)|
                    \le (2n_*/D)\log|a_*|\le 2\log|a_*| .             \tag{10}
\]

Apply [C345 v961, (1)](Yin_C_G0345_v961.md#statement) for complex inputs to the coprime \(R_1,R_2\), with degree bound \(D\), agreement order \(p\ge(\delta/6)D\) and approximants \(L_1,L_2\).
The required determinant is \(R_1L_2-R_2L_1\) and exact equality is allowed.
By (10),
\[
 h_\infty(H_*,H_*(\omega z))-\log|a_*|
  = h_\infty(R_1,R_2)
  \ll_\delta 1+2m(H_*)+h_\infty(L_1,L_2).
\]
Now \(m(H_*)\le\mu+M\) and the left side tends to infinity by (2).
This proves (5) and the length assertion follows from \(h_\infty(L_1,L_2)\le\log\max(\ell(L_1),\ell(L_2))\).

<a id="fibers"></a>
## The conjugate targets and the remaining roots

Use \(U,V\) in the variable \(w\).
Equation (8) gives one root \(\alpha^3\) of \(U-\alpha^bV\) for each \(\alpha\).
The \(2N\) numbers \(\alpha^b\) are distinct since the power has full degree.
In particular \(U/V\) is nonconstant and every fiber polynomial here is nonzero.
They are all conjugate because \(P\) is irreducible and \(U,V\) are rational.
Their common absolute Mahler height \(M_f\) equals their mean, since conjugation preserves the absolute heights and multiplicities of the roots.

Apply [C975 v5, (2)](Yin_C_G0975_v5.md#statement) with the \(2N\) distinct nonzero targets \(\alpha^b\).
The height formula gives \(h(\alpha)=\mu/(2N)\) and \(h(\alpha^j)=j h(\alpha)\) for positive \(j\) by taking powers at every place.
The parameters of that result are therefore
\[
 \tau=\frac{b\mu+\log(4N)}{2N}\longrightarrow0,\qquad
 \mathcal T(U,V)=m(U),\qquad m_0=\min(M_f,m(U)).
\]
If \(M_f\) stayed bounded along a subsequence of choices, then \(m_0\) would be bounded and eventually below the required positive constant times \(\log\log(1/\tau)\).
The factor \(\exp(\exp(C'(1+m_0)))\) in that estimate would stay bounded, giving
\[
               |m(U)-M_f|\ll\sqrt{\tau\log(2/\tau)}\longrightarrow0
\]
on the subsequence, contrary to (2).
Thus \(M_f\to\infty\) uniformly.
Dividing by \(w-\alpha^3\) removes exactly one occurrence of the specified root even at higher multiplicity.
Its cost \(h(\alpha^3)=3\mu/(2N)\) tends to zero, proving (6).

<a id="scope"></a>
## The missing estimate for signed weights

The [three-line gaps in C972 v7](Yin_C_G0972_v7.md#statement) and [C978 v8](Yin_C_G0978_v8.md#statement) separate zero from small positive sums under their respective hypotheses.
The [radial comparison in C972 v2, (1)](Yin_C_G0972_v2.md#statement) allows a bounded sum of measures under its normalization and comparison hypotheses.
At radius \(e^{-s}\) and discrepancy order \(j\) its upper bound contains \(\log^+(1/(js))\), which grows as \(s\downarrow0\) at fixed \(j\).
The [three directions in C978 v5](Yin_C_G0978_v5.md#triples) require the sums of measures to tend to zero uniformly over embeddings.
In the [ordered estimate there](Yin_C_G0978_v5.md#ordered) and [the absorption in C972 v1](Yin_C_G0972_v1.md#doubling), the error multiplying the coefficient sum must be sufficiently small for each chosen rank.
A fixed measure bound supplies no such decay.
Also, division by a nonunit \(a_*\) may lose integrality.
The three cube roots alone give \(\tau=\log(6)/3\) in C975 v5, so the argument with \(\tau\to0\) in (6) uses a different set of targets.

The lengths in (2) and (5) concern the two residue classes and the approximants.
The divergence of \(\ell(T^\sharp)\) and that of the [signed minimum \(\eta(Q)\)](Yin_C_G1019_v4.md#finite) remain open here.
A lower bound \(m(W)\ge\log N-O_M(1)\) on the choices with \(m(T^\sharp)\le M\) for each fixed \(M\) would contradict (4) on any such subsequence and hence force \(\eta(Q)\to\infty\).
For a contradiction to the existence of shrinking records one would then still need a signed weight of bounded cost on a subsequence of every shrinking sequence.
The [existing positive gap in C1019 v4, (3)](Yin_C_G1019_v4.md#statement) already suffices with the [stronger supply of weights of vanishing cost](Yin_C_G1019_v4.md#scope).
Neither upper construction follows from these restrictions.

## Assessment history

### Decision signed-rows

| Field | Value |
| --- | --- |
| date | 2027-01-01T03:00 |
| status | proved |
| reason | I accept (1) through (6) at the verification scope in R3142. The rotated inputs exclude the original poles from the two individual rows even when the leading coefficient is not one. The bounded length consequence uses ND26 and the Ser26 verification evidence with the documented reliance on external checks. The Wronskian and normalized Taylor bounds do not prove divergence of the signed minimum. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1019 v6](#statement) | The two reduced rows of the cubic equation, their growing height, companion fibers and the necessary conditions under a bound on the signed cofactor. |
| argument | [Cubic rows](#rows) | The two classes of exponents and the surviving zeros. |
| argument | [Reduced height](#height) | The pole argument after integral division and the scope of the factor estimate. |
| argument | [Wronskian](#wronskian) | The derivative of the rotated product and the first coefficient. |
| argument | [Long initial comparison](#taylor) | The resultant loss with the original leading coefficient retained. |
| argument | [Other zeros in each fiber](#fibers) | The complete target average and subtraction of the specified root. |
| argument | [Limits](#scope) | The distinction between the bounded measure hypothesis and a vanishing upper construction. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The measure normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The formula including boundary roots. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered Jensen computation. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | The height over the common field. |
| dependency | [C975 v2](Yin_C_G0975_v2.md#height) | The sum over roots in one variable. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | The irreducible records and power degrees. |
| dependency | [C1019 v1](Yin_C_G1019_v1.md#records) | The trace conversion. |
| dependency | [C1019 v4](Yin_C_G1019_v4.md#statement) | The full cubic equation at a signed weight. |
| dependency | [C1019 v4](Yin_C_G1019_v4.md#representation) | The two integral polynomials. |
| dependency | [C1019 v4](Yin_C_G1019_v4.md#rotation) | The nonvanishing at every original root. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitive division. |
| dependency | [C904 v284](Yin_C_G0904_v284.md#statement) | Joint torus height. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#statement) | A short integral multiple for a whole denominator factor. |
| dependency | [C345 v1004](Yin_C_G0345_v1004.md#statement) | The bounded length factor gap. |
| dependency | [C345 v1004](Yin_C_G0345_v1004.md#source) | The precise verification scope of this consequence. |
| dependency | [C345 v902](Yin_C_G0345_v902.md#derivatives) | The logarithmic derivative bound. |
| dependency | [C917 v87](Yin_C_G0917_v87.md#arithmetic) | The actual degree of the resultant. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | The polynomial convention used for this resultant. |
| dependency | [C345 v961](Yin_C_G0345_v961.md#statement) | The initial agreement estimate. |
| dependency | [C975 v5](Yin_C_G0975_v5.md#statement) | The average at the varying targets. |
| support | [ND26](../audits/literature/ND26/Yin_U005.md#nd26-u005-statement) | The recorded Theorem A over the rationals. |
| support | [Ser26](../audits/literature/Ser26/Yin_U001.md#verification) | The precise external verification assumptions. |
| support | [C978 v5](Yin_C_G0978_v5.md#triples) | The comparison for measure tending to zero. |
| support | [C972 v2](Yin_C_G0972_v2.md#statement) | The residual cost in the earlier integral estimate. |
| support | [C1019 v4](Yin_C_G1019_v4.md#scope) | The stronger upper bound that is still missing. |
| review | [R3142](../audits/reviews/Yin_R_G3142_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-signed-rows)
