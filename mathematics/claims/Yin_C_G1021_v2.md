---
author: Yin
---

# A uniform Mahler measure gap for factors from mixed trace equations on a cycle

<a id="origin"></a>
## Cancellation at three neighboring vertices

I began writing this candidate for Sheng Yin at 2027-01-01T02:14 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [mixed equation in S85](../strategies/Yin_S_G0085.md#mechanism) poses a problem for a comparison of the heights of neighboring lifts.
The identity \(T(u)T(v)-T(u/v)=T(uv)\) lets two independent variables contribute to a single trace.
The equations at the three contributing vertices impose a further cubic identity.
Its discriminant on a compact torus controls this cancellation even when the cycle length is unbounded.

<a id="statement"></a>
## The gap for each irreducible factor

Put \(T(z)=z+z^{-1}\) and \(C_0=2,\ C_1=X,\ C_{n+1}=XC_n-C_{n-1}\) for \(n\ge1\).
Thus \(C_n(T(z))=T(z^n)\) and \(C_n\) is monic of degree \(n\) for \(n\ge1\).
For integers \(r\ge5\) and \(d\ge3\), consider all complex solutions of
\[
 C_d(x_j)=x_{j-1}x_{j+1}+x_{j-2},
 \qquad j\in\mathbb Z/r\mathbb Z.                                      \tag{1}
\]
Choose either lift \(T(z_j)=x_j\) at each vertex.
All the \(z_j\) are algebraic units.
Write \(h\) for absolute logarithmic Weil height and put
\[
 H(z)=\max_\sigma\bigl|\log|\sigma z|\bigr|,
\]
where \(\sigma\) runs through the complex embeddings of \(\mathbb Q(z)\).
There are absolute constants \(d_0\ge3\) and \(c>0\) such that for every \(r\ge5\), every common exponent \(d\ge d_0\), every solution and every nontorsion lift \(z_j\),
\[
 h(z_j)\ge cH(z_j),\qquad
 m(p_{z_j})\ge c\,\frac{\log 2}{4}.                                    \tag{2}
\]
Here \(p_z\) is the monic minimal polynomial of \(z\) over \(\mathbb Q\) and all logarithms are natural.

More explicitly, let \(P_j\) be the characteristic polynomial of multiplication by \(X_j\) in the integral polynomial ring in the \(r\) variables modulo the equations (1).
Every noncyclotomic irreducible factor over \(\mathbb Z\) of
\[
 L_j(W)=W^{d^r}P_j(W+W^{-1})
\]
has total logarithmic Mahler measure at least \(c(\log 2)/4\) for \(d\ge d_0\).
The constants are independent of the degree and multiplicity of the factor.

<a id="coordinates"></a>
## The coordinate polynomials and their roots

Write the defining relations as \(X_j^d=f_j\), where
\[
 f_j=X_{j-1}X_{j+1}+X_{j-2}+X_j^d-C_d(X_j).
\]
Each \(f_j\) has total degree less than \(d\).
Replacing any factor \(X_j^d\) by \(f_j\) and extending linearly therefore terminates in a sum of monomials with every exponent less than \(d\).

The reduced sum is unique by induction on total degree.
If a monomial admits two distinct first choices \(j,k\), it has the form \(M X_j^d X_k^d\).
After either first replacement every term has smaller degree, so the induction hypothesis allows the other displayed power to be replaced next in each term.
Both choices give the reduction of \(M f_j f_k\).
The resulting linear map fixes the bounded monomials and kills every monomial multiple of a defining relation.
It follows that the monomials with every exponent less than \(d\) form a free integral basis of size \(d^r\) in the quotient.

Over \(\mathbb C\), evaluation at any solution is a nonzero left eigenvector of each multiplication matrix with the corresponding coordinate as eigenvalue.
Conversely, start with any eigenvalue of multiplication by \(X_j\).
Its eigenspace is invariant under all the commuting multiplication matrices.
Successively taking nonzero eigenspaces of their restrictions gives a common eigenvector.
Applying the relations to this vector shows that the joint eigenvalues solve (1).
Hence the roots of \(P_j\) are exactly the possible \(x_j\), as sets.
The polynomial \(L_j\) is integral, monic and reciprocal of degree \(2d^r\) with constant term one, and its roots are precisely the corresponding lifts.
This proves integrality and the unit assertion and identifies each irreducible factor up to sign with a \(p_{z_j}\).

<a id="heights"></a>
## Total measure and the largest logarithmic modulus

With Haar probability measure \(d\omega\) on the unit circle, we use the [Den09 v1 integral normalization, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For \(p(W)=a\prod_\ell(W-\alpha_\ell)\ne0\) the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m(p)=\int\log|p|\,d\omega
      =\log|a|+\sum_\ell\log\max\{1,|\alpha_\ell|\}.
\]
This counts multiplicities and allows zeros on the circle.

Let \(K\) be any number field containing the lifts.
For units the [Bil97 height convention, published edition, p. 465](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) gives
\[
 h(z)=\frac{1}{[K:\mathbb Q]}\sum_{\sigma:K\hookrightarrow\mathbb C}
       \log\max\{1,|\sigma z|\}
     =\frac{1}{2[K:\mathbb Q]}\sum_\sigma\bigl|\log|\sigma z|\bigr|.
\]
All finite places contribute zero and the sum of the signed logarithms is zero by the unit norm.
Each embedding of \(\mathbb Q(z)\) occurs equally often by restriction.
Thus \(h(z)\le H(z)\) and \(m(p_z)=[\mathbb Q(z):\mathbb Q]h(z)\).
For a nontorsion unit the monic integral irreducible \(p_z\) is noncyclotomic and its degree \(n\) exceeds one since the only rational units are \(\pm1\).
By [Dim19, arXiv:1912.12545v1, Theorem 1, p. 1](../literature/pdf/Dim19.pdf#page=1), its largest root modulus is at least \(2^{1/(4n)}\).
We use this [absolute house bound](../audits/literature/Smy08/Yin_U001.md#smy08-house) at statement scope, giving \(nH(z)\ge(\log 2)/4\).
It suffices to bound \(h(z)/H(z)\) from below.

Write \(H_*=\max_j H(z_j)\).
Choose an embedding and a vertex attaining \(H_*\).
At that embedding every \(x_j\) has modulus at most \(2e^{H_*}\), and the reverse triangle inequality on the left of (1) gives
\[
 e^{dH_*}-e^{-dH_*}\le4e^{2H_*}+2e^{H_*}.
\]
Consequently \(e^{(d-2)H_*}\le7\), so
\[
 H_*\le\frac{\log 7}{d-2},\qquad dH_*\le3\log 7.                        \tag{3}
\]

Suppose some lift is nontorsion.
Choose \(i\) minimizing \(\lambda(z)=h(z)/H(z)\) among nontorsion lifts and maximizing \(H(z)\) among the minimizers.
Set \(A=z_i\).
If \(z^m=\xi A^n\) for nonzero integers \(m,n\) and a root of unity \(\xi\), then at every embedding of a common field the absolute logarithms scale by \(|n/m|\).
Hence both \(H(z)\) and \(h(z)\) equal the corresponding quantities for \(A\) multiplied by \(|n/m|\).
We call such \(z\) commensurate with \(A\) modulo torsion.
Every lift commensurate with \(A\) has \(H(z)\le H(A)\) by the choice of \(i\).
Inverting any lift preserves its trace, \(h\) and \(H\).

<a id="first"></a>
## The first torsion translate

For a fixed closed \(V\subset\mathbb G_m^N\) over \(\overline{\mathbb Q}\), [Bil97, published edition, Theorem 5.1, pp. 474–475](../audits/literature/Bil97/Yin_U001.md#torus-bogomolov-complement) gives finitely many maximal torsion translates contained in \(V\).
There is an \(\eta(V)>0\) such that every point of \(V\) of absolute projective height less than \(\eta(V)\) lies on one of them.
If they cover \(V\), take \(\eta(V)=1\).
Zero-dimensional torsion translates are allowed.
We use this theorem and Dim19 at statement and applicability scope without a new audit of their proofs.
For a tuple of units \(v=(v_1,\ldots,v_N)\), its projective height is
\[
 h(1:v_1:\cdots:v_N)
 =\frac{1}{[K:\mathbb Q]}\sum_\sigma
       \log\max\{1,|\sigma v_1|,\ldots,|\sigma v_N|\}
 \le\sum_{j=1}^N h(v_j).
\]
Here \(K\) contains all entries and each maximum in the sum is bounded by \(\prod_j\max\{1,|\sigma v_j|\}\).

Consider the fixed variety \(V_0\) in the four coordinates \(Y,B,C,D\) defined by
\[
 T(Y)=T(BC)+T(B/C)+T(D).                                                \tag{4}
\]
It contains the tuple \(Y=A^d,\ B=z_{i-1},\ C=z_{i+1},\ D=z_{i-2}\) by (1).
Set
\[
 c=\min\{1,\eta(V_0)/(6\log 7)\}.
\]
Suppose \(\lambda(A)<c\) and take \(d\) large enough that \(3\log 7/(d-2)<\eta(V_0)/2\).
By (3) the tuple height is at most
\[
 d h(A)+3H_*\le3(\log 7)\lambda(A)+\frac{3\log 7}{d-2}<\eta(V_0).
\]
This first use of the theorem treats \(Y\) as a coordinate of a fixed variety even though its value is a growing power.

Restrict (4) to a torsion translate containing this tuple.
The character comparison follows the mechanism of [C853 v1, retained argument, §1](Yin_C_G0853_v1.md#1-character-blocks-on-a-torsion-translate).
Parametrize a translate of a subtorus of dimension \(k\) by multiplying its monomial parametrization in \(\mathbb G_m^k\) by a torsion point.
Each coordinate or Laurent monomial restricts to a root of unity times a character with exponent vector in \(\mathbb Z^k\).
Distinct vectors give linearly independent Laurent monomials, and equal vectors give values whose ratio at our point is a root of unity.
The vector of \(Y\) is nonzero since \(A\) is nontorsion, so it differs from the vector of \(Y^{-1}\).
One of the terms on the right of (4) must have that same vector as \(Y\).

Matching \(D^{\pm1}\) would make \(D\) commensurate with \(A\) and give \(H(D)=dH(A)>H(A)\), contrary to the choice of \(i\).
In any other match we may invert \(B,C\) separately so that \(Y\) and \(BC\) have the same vector.
Their values then differ by a root of unity.
If \(B^m C^n\) were torsion for some \((m,n)\ne(0,0)\), we would have \(m\ne n\) since \(BC\) is nontorsion.
Then \(B^{n-m}\) differs from \((BC)^n\) by a root of unity and \(C^{m-n}\) differs from \((BC)^m\) by a root of unity.
Thus each of \(B,C\) is either torsion or commensurate with \(A\).
Since torsion has \(H=0\), this gives the contradiction
\[
 dH(A)=H(BC)\le H(B)+H(C)\le2H(A).
\]

Thus \(B,C\) are independent modulo torsion at the point, and their character vectors on the translate are independent.
The four vectors of \(BC,B/C\) and their inverses are distinct and nonzero.
The terms with the vectors of \(B/C\) and \(C/B\) must cancel against the two terms of \(T(D)\).
Matching their coefficients gives \(D=-B/C\) after a possible inversion of \(D\).
Matching the coefficient of the vector of \(Y\) gives \(Y=BC\) exactly.
At our point we now have
\[
 A^d=BC,\qquad U=B/C=B^2/A^d,\qquad D=-U.                              \tag{5}
\]
Also \(A,B\) are independent modulo torsion, since \((A^m B^n)^d=B^{m+dn}C^m\) can be torsion only for \(m=n=0\).

<a id="cubic"></a>
## The three neighboring equations

Put \(E=z_{i-3},\ G=z_{i-4},\ R=z_{i+2}\) and \(s=(-1)^d\).
The right sides at \(i-1,i+1,i-2\), respectively, are
\[
 P=T(E)-T(A)T(U),\qquad Q=T(B)+T(A)T(R),\qquad Z=T(E)T(B)+T(G).
\]
For \(r=5\) we may take \(E=R\) and \(G=C\) with the chosen orientation of \(C\).
For \(r=6\) we take \(G=R\).
The seven positions from \(i-4\) through \(i+2\) are distinct for \(r\ge7\).
Only the traces enter the equations, so the repetitions are compatible with all the inversions above.
At the point, (1) and (5) give
\[
 P=T(B^d),\qquad Q=T(C^d),\qquad Z=sT(U^d).
\]
For any nonzero \(u,v\) the two values \(T(uv),T(u/v)\) have sum \(T(u)T(v)\) and product \(T(u^2)+T(v^2)=T(u)^2+T(v)^2-4\).
Taking \(u=B^d,\ v=C^d\), we see that \(sZ\) is a root of \(X^2-PQX+P^2+Q^2-4\).
Thus the point \((A,B,U,E,G,R)\) belongs to the fixed variety \(V_s\) in six coordinates defined by
\[
 P^2+Q^2+Z^2-sPQZ=4.                                                     \tag{6}
\]
We impose only (6) on this variety, retaining the powers and any repetitions at the actual point.

Since \(U=-D\), the tuple height is at most \(6H_*\).
Take \(d\) large enough that \(6\log 7/(d-2)<\min\{\eta(V_1),\eta(V_{-1})\}\).
The point lies on one of the finitely many maximal torsion translates for these two varieties.
On each such translate with dependent character vectors for \(A,B,U\), choose one nonzero integer relation \((p,q,k)\) between these vectors.
At a point satisfying (5) this would make
\[
 A^p B^q U^k=A^{p-dk}B^{q+2k}
\]
torsion.
Independence of \(A,B\) at the point forces \(p=dk,\ q=-2k\), hence \(k\ne0\).
Each chosen relation excludes the corresponding translate for all but at most one \(d\).
Choose \(d_0\ge3\) satisfying both preceding height thresholds for all \(d\ge d_0\) and larger than all the finitely many positive exceptional values \(p/k\).
This choice uses only \(V_0,V_1,V_{-1}\).
For \(d\ge d_0\) the translate containing our point therefore has three independent character vectors for \(A,B,U\).

<a id="slice"></a>
## A phase restriction on the compact torus

Fix this translate in \(V_s\).
In its monomial parametrization put every free variable on the unit circle.
On the real universal cover of this compact torus the phases of all coordinates are affine functions of the free angles, with integer linear parts in the original angles.
The three independent integer vectors for \(A,B,U\) are also independent over \(\mathbb R\) by the rank criterion using minors.
We may therefore use real affine coordinates \(a,b,t,w\) on the cover with
\[
 A=e^{\mathrm i a},\qquad B=e^{\mathrm i b},\qquad U=\mathrm i e^{\mathrm i t},
 \qquad \mathrm i^2=-1,
\]
where \(w\) denotes the remaining real parameters.
They range independently over their full real spaces.
The other phases remain affine, and their coefficients in these new coordinates may be nonintegral.
This lift allows the entire slice \(t=0\) to be examined without any primitivity assumption on the character of \(U\).
Every Laurent polynomial identity on the compact part holds on the whole translate, since after parametrization its coefficients are the Fourier coefficients on the unit torus.
In particular we may evaluate such identities at the original algebraic point even if its coordinates have different moduli.

On the compact part \(P,Q,Z\) are real, and (6) gives
\[
 (P^2-4)(Q^2-4)=(2Z-sPQ)^2\ge0.                                        \tag{7}
\]
At \(t=0\) we have \(P=T(E)\), so \(|P|\le2\).
If \(|Q|>2\) there, (7) gives \(P=\pm2\), and \(\cos a\ne0\) since otherwise \(Q=T(B)\).
At this extremum of \(T(E)\) its derivative in \(t\) vanishes.
Since \(P=T(E)+4\cos a\sin t\), we have \(P_t=4\cos a\ne0\).
Thus \(P^2-4\) changes sign across the slice while \(Q^2-4\) stays positive, contradicting (7).
It follows that \(|Q|\le2\) throughout the slice.

We will also use the reverse implication at a crossing.
If \(Q=\pm2\) and \(Q_t\ne0\) at \(t=0\), then \(Q^2-4\) changes sign there.
By continuity and (7), \(P^2-4\) must vanish at the crossing.
We again obtain \(P=T(E)=\pm2\) and \(P_t=4\cos a\).

<a id="phases"></a>
## The two possible phases of the next lift

Write \(R=e^{\mathrm i(\rho+qt)}\), where \(\rho\) is affine in \(a,b,w\) and \(q\) is real.
The slice inequality reads
\[
 |4\cos a\cos\rho+2\cos b|\le2.                                         \tag{8}
\]
If the linear parts of \(a,\rho\) are dependent, \(\rho\) depends only on \(a\).
Varying \(b\) freely in (8) gives \(\cos a\cos\rho=0\) for all \(a\).
Continuity then gives \(\cos\rho=0\) everywhere, so
\[
 R=\eta\,\mathrm i e^{\mathrm iqt},\qquad \eta\in\{1,-1\}.                 \tag{9}
\]

Otherwise complete \(a,\rho\) to real affine coordinates on the slice.
At \(a=\rho=0\), (8) forces \(b=\pi\bmod 2\pi\) for every choice of the other coordinates.
Since \(b\) is affine, their coefficients vanish and
\[
 b=\pi+ma+n\rho\pmod{2\pi}
\]
for real \(m,n\).
Evaluating at \((a,\rho)=(\pi,0),(0,\pi)\) gives \(\cos b=1\) at both points, hence \(m,n\) are odd integers.
At \(\rho=0\) the expression inside the absolute value in (8) is
\[
 4\cos a-2\cos(ma)=2+(m^2-2)a^2+O(a^4).
\]
Its upper bound gives \(m^2\le2\), and setting \(a=0\) gives \(n^2\le2\) in the same way.
Thus \(m,n\in\{1,-1\}\).
Solving for \(\rho\) and, if necessary, inverting \(R\) and changing the sign of \(q\), we get
\[
 R=-AB^\epsilon e^{\mathrm iqt},\qquad \epsilon\in\{1,-1\}.               \tag{10}
\]
Inversion leaves \(Q\) unchanged.

<a id="crossing"></a>
## The sign change when the phase involves \(a\) and \(b\)

In (10) with \(q=0\), the trace product formula gives \(Q=-T(A^2B^\epsilon)\).
This Laurent identity holds on the whole translate.
At the original point \(T(C^d)=Q\), and the roots of \(X^2-T(v)X+1\) are \(v,v^{-1}\).
Since \(T(-v)=-T(v)\), we obtain \(C^d=-(A^2B^\epsilon)^\tau\) for some \(\tau\in\{1,-1\}\).
Using (5) gives \(A^{d^2-2\tau}B^{-d-\epsilon\tau}=-1\), contradicting independence of \(A,B\) for \(d\ge3\).

Suppose now that \(q\ne0\).
Fix \(w\), set \(b=-2\epsilon a\) and differentiate in \(t\) at fixed \(a,b,w\).
Since \(Q=-4\cos a\cos(a+\epsilon b+qt)+2\cos b\), at \(t=0\) we have
\[
 Q=-4\cos^2a+2\cos(2a)=-2,\qquad Q_t=-4q\cos a\sin a.
\]
For \(0<|a|<\pi/2\) the crossing in (7) forces \(P=\pm2\) and \(P_t=4\cos a\).
Along this line at \(t=0\), continuity at \(a=0\) forces the same sign of \(P\) on both sides.
Both factors on the left of (7) vanish at \(t=0\), so their product has quadratic coefficient
\[
 (2P P_t)(2Q Q_t)=128Pq\cos^2a\sin a.
\]
It is negative on one side of \(a=0\).
For such a fixed \(a\) the product is negative for all sufficiently small nonzero \(t\), contradicting (7).

<a id="constant"></a>
## The phase depending only on \(t\)

In (9) with \(q=0\), we have \(Q=T(B)\) on the whole translate.
At the point this gives \(C^d=B^\tau\) for some \(\tau\in\{1,-1\}\), contradicting independence of \(B,C\).

For (9) with \(q\ne0\), set \(b=t=0\).
Then \(Q=2\) and \(Q_t=-4\eta q\cos a\).
Whenever \(\cos a\ne0\), the crossing forces \(P=T(E)=\pm2\).
Equation (6) becomes \((Z-sP)^2=0\), so \(T(G)=Z-2T(E)=(s-2)P\).
For \(s=-1\) this has modulus six, which is impossible on the compact torus.
For \(s=1\) both \(E,G\) take values in \(\{1,-1\}\) on this slice as \(a\) varies in \((-\pi/2,\pi/2)\).
Their affine phases must have zero coefficient of \(a\).
These coefficients are constant on the cover, so \(E,G\) and hence \(Z\) are independent of \(a\) everywhere.

Fix \(b,t,w\) and vary \(X=T(A)\) over \([-2,2]\).
The identity (6) with \(P=T(E)-XT(U)\) and \(Q=T(B)+XT(R)\) holds as a polynomial identity in \(X\).
Its quadratic coefficient gives
\[
 T(U)^2+T(R)^2+sT(U)T(R)Z=0.
\]
Where \(T(U)T(R)\ne0\), this implies \(|Z|\ge2\) by the inequality \(x^2+y^2\ge2|xy|\) for real \(x,y\).
These parameters are dense since \(T(U)T(R)=4\eta\sin t\sin(qt)\) and \(q\ne0\).
At \(X=0\), the quadratic for \(sZ\) has roots \(T(EB),T(E/B)\), both of modulus at most two.
The independence of \(Z\) from \(a\) therefore gives \(|Z|\le2\) everywhere.
By continuity \(Z^2=4\) on the compact part and thus on the whole translate.
At our point \(Z=sT(U^d)\), so \(U^d=\pm1\), contradicting the independence of \(B,C\) in (5).

<a id="scope"></a>
## Uniformity and the remaining exponents

Both phase possibilities contradict \(\lambda(A)<c\) for \(d\ge d_0\).
The minimizing choice of \(A\) gives the height bound for every nontorsion lift in the solution.
For each noncyclotomic irreducible factor of \(L_j\), a root is such a lift in some solution, so \(m(p_z)=[\mathbb Q(z):\mathbb Q]h(z)\) and Dim19 give (2).
The argument gives no numerical values for the constants obtained from the torsion translates.

For bounded cycle length the remaining integers \(3\le d<d_0\) give finitely many coordinate polynomials, so their positive factor measures have a positive lower bound whenever any occur.
For unbounded cycle length and a fixed \(d\) in this range, (3) alone gives no access to the required small tuple heights, and a fixed character relation may be compatible with that exponent.
The uniform gap in that regime remains open in this argument.
The result concerns the coordinate lifts of (1) and supplies no reduction of arbitrary integer polynomials to this family.

## Assessment history

### Decision mixed-cycle

| Field | Value |
| --- | --- |
| date | 2027-01-01T02:39 |
| status | proved |
| reason | I accept (1) and (2) and the factor statement after R3134 and R3135. The first translate allows a genuine two character cancellation. The second uses a fixed variety and finitely many maximal torsion translates, which forces three independent characters before the sign test. The two affine phase alternatives exclude that cancellation on simultaneous solutions. Neither the cycle length nor the factor multiplicity affects the conclusion. The exponent must be sufficiently large. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1021 v2](#statement) | The mixed trace equations for periods at least five and one sufficiently large exponent, including every individual noncyclotomic irreducible factor. |
| argument | [Coordinate algebra](#coordinates) | The integral reduction and the list of lifts. |
| argument | [Selecting a vertex](#heights) | Heights at all embeddings and the ratio at a maximum. |
| argument | [First translate](#first) | The two independent characters left after propagation to one neighbor is excluded. |
| argument | [Neighbor equations](#cubic) | The fixed identity of the next three functions. |
| argument | [Torus slice](#slice) | The real discriminant and the boundary argument. |
| argument | [Phase alternatives](#phases) | The classification without a primitive character assumption. |
| argument | [First sign test](#crossing) | The failure of the varying phase depending on the two freed angles. |
| argument | [Second sign test](#constant) | The remaining phase and the parity restrictions. |
| argument | [Uniformity](#scope) | Changing periods, repeated coordinates and the stated exponent threshold. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The total probability convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The root sum and normalization. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered Jensen computation. |
| dependency | [Bil97](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | The joint height used in the two applications. |
| dependency | [Bil97](../audits/literature/Bil97/Yin_U001.md#torus-bogomolov-complement) | The fixed varieties and finiteness of the maximal translates in Theorem 5.1. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-house) | The house inequality for the degree of the selected unit. |
| support | [C853 v1](Yin_C_G0853_v1.md#1-character-blocks-on-a-torsion-translate) | Character comparison after restriction. |
| review | [R3134](../audits/reviews/Yin_R_G3134_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3135](../audits/reviews/Yin_R_G3135_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-mixed-cycle)
