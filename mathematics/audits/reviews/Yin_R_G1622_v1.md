---
author: Yin
---

# Independent review of the signed determinant bounds in C917 v83

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of (1)–(10) and the stated consequences at their exact scopes.**
I found no mathematical gap or unresolved necessary premise in [Yin_C_G0917_v83](../../claims/Yin_C_G0917_v83.md#statement), lines 1–280, SHA-256 `A77F6D0B91ECD11D323E63E7B229A50E545C7C0A9C6BF02911FF9F0291486934`.
For integral Taylor models with \(M=O(1)\), \(n/W\to\infty\) and \(2r\le n\), both signs must eventually occur.
At arbitrary \(r\) the conclusion concerns the regularized determinant.
The citation findings below are separate from mathematical validity.
This finding makes no adoption decision and gives no completion verdict on [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or the [unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract).

At 2026-12-13T03:07 UTC I completed this independent review as a separate Codex agent for Yin, the human record author.
I took no part in development or repair and received the fixed candidate and review scope without proposer discussion or defense.
I examined the statements, arguments and required dependency premises and formed my findings before consulting the earlier review findings.
The bindings cover the inspected versions and ranges only.

### The logarithmic derivative and the two volume estimates

For a constant-one polynomial each factor \(1-z/\rho\) contributes \(\log^+(1/|\rho|)\) to the total logarithmic measure.
This gives \(M\ge0\), including common factors with both costs retained.
Write \(f=L/t=(\partial\log X-\partial\log Y)/(bt)\).
Each signed root occurrence contributes \(z/(z-\rho)\) before scaling and sign.
At a surviving pole the net multiplicity is nonzero and the pole is simple.
One normalized factor per such pole gives a coprime presentation \(f=A/B\) with \(B(0)=1\) and \(m(B)\le M\).
For \(f=0\) use \((0,1)\).

I checked [v79 (4)](../../claims/Yin_C_G0917_v79.md#actual) for complex data.
With \(J(u)=(1+u)/(1-u)\), the contribution is \((1-J(z/\rho))/2\) for \(|\rho|\ge1\) and \((1+J(\rho/z))/2\) otherwise.
On the circle the second kernel is the conjugate of \(J(\bar\rho z)\).
In the open disk the respective analytic arguments \(z/\rho\) and \(\bar\rho z\) have modulus below one, and \(\Re J(u)=(1-|u|^2)/|1-u|^2\).
Separate the two polynomials and the two modulus ranges, removing the signs and possible conjugations, and take the absolute value of the remaining real constant.
The resulting five functions \(Z_i\) have nonnegative real parts and their values at zero sum to
\[
 \frac{\deg X+\deg Y+|\deg X-\deg Y|}{2bt}\le V/t .
\]
Almost everywhere \(1+|f|^2\le 1+5\sum_i|Z_i|^2\le\prod_i|1+\sqrt5 Z_i|^2\).
Each factor inside the absolute value has neither zero nor pole in the open disk.
Subtracting the polynomial Jensen formulas gives its mean log modulus \(\log(1+\sqrt5 Z_i(0))\le\sqrt5 Z_i(0)\).
Boundary roots and poles contribute only integrable logarithmic singularities.
Factoring out \(|B|\) therefore gives \(h_2(A,B)=m(B)+\tfrac12\int\log(1+|f|^2)\,d\nu\le\epsilon(t)\).
These steps require no coefficient integrality.

In [v77](../../claims/Yin_C_G0917_v77.md#corner) the upper volume estimate works at **every** length \(m\ge1\).
For the reduced pair the boundary sum \(|A|^2+|B|^2\) is strictly positive.
In the [scalar factor construction](../../claims/Yin_C_G0345_v366.md#factor) at power one, clearing the Laurent pole pairs the roots by reciprocal conjugation.
Taking the exterior half and adjusting the positive scale gives a polynomial \(D\) zero-free on the closed disk with that squared modulus.
Constant boundary data use the positive square root.
Thus \(\log|D(0)|=h_2(A,B)\).
Orthogonality and truncation make \(C_m(A/D,B/D)\) a contraction.
Right multiplication by \(T_m(D)\) costs \(|D(0)|^m\) in volume, whereas \(C_m(A,B)=C_m(f,1)T_m(B)\) has triangular factor of determinant one.
This proves (5) at both \(n\) and \(2n\), regardless of the degrees of the actual pair.

For the lower estimate used only in the product argument, let \(P,Q\) be the fitted coprime pair of maximum degree \(r>0\) and put \(s=n-2r\ge0\).
The last \(r\) rows of each half of \(C_n(P,Q)\) vanish in its first \(s\) columns.
In the last \(2r\) columns the entry \(P_{r+i-j}=P_{(2r-1-j)-(r-1-i)}\) and its \(Q\) counterpart give the padded Sylvester determinant in modulus by transposition and reversal.
Summing squared full column minors containing those rows retains this squared modulus times the squared volume of untruncated multiplication by the pair on degrees below \(s\).
Indeed the first \(s\) columns have both outputs of degree below \(n-r\), and all supplementary minors occur.
At shift \(j<s\) the residual norm after projection on preceding columns is the minimum over monic polynomials \(u\) of degree \(j\) of \(\|(Pu,Qu)\|_2\).
The geometric mean bound gives at least \(\exp(h_2(P,Q)+m(u))\ge\exp h_2(P,Q)\).
This accounts for exactly \(s\) copies of the height.

### The signed data in the two sections

The scalar bounds on \(g,\ell,\Lambda\) follow from \(\max(1,s)\le\sqrt{1+s^2}\le1+s\le\sqrt{2(1+s^2)}\).
For positive semidefinite \(U,V\), dividing \(\det(I+U+V)\) by \(\det(I+U)\) leaves the determinant of \(I+V^{1/2}(I+U)^{-1}V^{1/2}\) by reversing the two adjoint factors.
This is at most \(\det(I+V)\) since the inverse is bounded by the identity and factoring out the smaller positive square root proves determinant monotonicity.
For \(R=(F+F^*)/2\),
\[
 (F^*F+FF^*)/2-R^2=(F-F^*)^*(F-F^*)/4 .
\]
The product bound and the equal singular spectra of \(F,F^*\) give (3).

In singular vector bases the norm of the \(j\)-th exterior power is the product of the largest \(j\) singular values, attained on an orthonormal frame.
Maximizing also over \(j=0\) gives \(\exp\Lambda\), so composition gives subadditivity of \(\Lambda\) and projection and inclusion cost zero.
This includes rectangular maps, with zero exterior maps beyond the rank.
For sums, each mixed term on a frame has volume bounded by the two separate volumes multiplied together, by projecting one group off the other.
There are \(2^j\le2^n\) terms, proving (4).

The reduced finite divisor and \(H(0)=1\) determine \(H\), including \(H=1\) for the empty divisor.
They give the degree difference \(d_0\) and coefficients \(-\sum_x w_x\bar x^j\) of \(\partial\log H\) for \(j>0\).
Since \(G/H=1+cz^n+O(z^{n+1})\), the derivative discrepancy begins with \(nc z^n\).
In the first section \(F_n\) the diagonal vanishes and the strictly lower entries are the negatives of those of \(D_0\).
Real weights give the conjugate upper entries in \(D_0\).
Thus \(D_0=(d_0/t)I-2R_0\) and
\[
 Q_0\le g(R_0)+\tfrac n2\log2\le2n\epsilon(t)+\tfrac n2\log2 .
\]
The matrix of columns \(v_x\) is the adjoint of the row matrix in [v80](../../claims/Yin_C_G0917_v80.md#vandermonde), so the Gram determinants agree.
For \(r\le n\) the Vandermonde columns are independent by their first \(r\) rows.
On the orthogonal complement of their span \(R_0\) equals \(d_0/(2t)\) times the identity, proving (7).
On the span each eigenvalue \(\lambda\) contributes at most \(\log(1+|\lambda|)+\log(1+|d_0|/(2t))\) to \(\ell(D_0/2)\).
If \(2r\le n\), the \(n-r\) complementary terms of \(Q_0\) cover all \(r\) extra terms.
This proves \(\ell(D_0/2)\le Q_0\) also at equality.

In the lower left block the coefficient indices \(n+i-j\) range from \(1\) to \(2n-1\).
The model entries are \(-C_{ij}\), since \(\bar x^i x^j=\bar x^{i-j}\).
Above the diagonal all discrepancies vanish, and the diagonal is \(nc/t\).
Put \(E=n\log(n|c|/t)\).
The log absolute determinant is bounded by \(\Lambda(Y_1+C)\) even when \(E<0\).
Compression from length \(2n\) and the unitary diagonal in \(C=P_1U_1P_1^*\) give
\[
 E-n\log2-2n\epsilon(t)\le\Lambda(C)
 \le2\Lambda(P_1)=\Lambda(T)\le\ell(T).
\]
Here the positive eigenvalues of \(T\) are the squared nonzero singular values of \(P_1\).
No restriction on \(r\) enters (8).

### Separate signs, regularization and canonical angles

For \(D=A-B\) the identity \(I+A+B=I+2A-D_++D_-\) gives the first comparison with \(2(I+A)+D_-\).
Interchanging \(A,B\) gives the other one.
Factoring out two and using the determinant product bound gives
\[
 \ell(A+B)-n\log2\le
 \min\{\ell(A)+\ell(D_-/2),\,\ell(B)+\ell(D_+/2)\}.
\]
For \(A=A_+, B=A_-\) and \(2r\le n\), each of \(\ell(D_-/2),\ell(D_+/2)\) is at most \(\ell(D_0/2)\le Q_0\).
Thus **each** \(\ell(A_\pm)\) is at least \(E-2n\log2-2n\epsilon(t)-Q_0\ge K_t\).

For every \(r\), the added scalars give \(B_+-B_-=-2R_0\) and \(B_++B_-=T+|d_0|I/t\).
The positive and negative spectral parts of the difference act on orthogonal subspaces.
Their two costs at scale \(1/2\) therefore sum to \(Q_0\).
Adding the comparisons and subtracting one \(\ell(B_++B_-)\) gives
\[
 \mathcal J_t\ge\ell(B_++B_-)-2n\log2-Q_0
 \ge E-4n\epsilon(t)-\tfrac72 n\log2 .
\]
This proves (2) even for \(r>n\).
The scalar addition can make both regularized matrices nonzero for a one-sign divisor.

In orthonormal coordinates on the joint span let \(Q=[Q_+,Q_-]\) as in v83.
For \(r\le n\) independence makes this square matrix invertible.
Factoring the two node matrices separately leaves
\[
 e^{-\mathcal A_n}=|\det Q|^2
 =\det\begin{pmatrix}I&C_1\\ C_1^*&I\end{pmatrix}
 =\det(I-C_1^*C_1)=\prod_{i=1}^{\min(r_+,r_-)}\sin^2\theta_i,
 \qquad C_1=Q_+^*Q_- .
\]
Indeed block elimination gives the third equality and the singular values of \(C_1\) are the cosines of the principal angles.
Any excess dimensions contribute factors one.
There is no common nonzero vector, so no cosine is one.
An empty side gives \(\mathcal A_n=0\).

On that span \(QJQ^{-1}\) fixes the range of \(A_+\) and negates the range of \(A_-\), so multiplying \(D_0\) on the left gives \(T\).
Both \(D_0\) and \(T\) vanish on the orthogonal complement.
The inequality \(\|Q_+u+Q_-v\|\le\|u\|+\|v\|\) gives \(\|Q\|\le\sqrt2\).
Reciprocal singular values give \(\Lambda(Q^{-1})=\Lambda(Q)-\log|\det Q|\).
Consequently the cost of \(QJQ^{-1}\) is at most \(r\log2+\mathcal A_n/2\).
For \(2r\le n\), the at most \(r\) nonzero singular values of \(D_0\) give \(\Lambda(D_0)\le r\log2+\ell(D_0/2)\le r\log2+Q_0\).
Using (8) yields
\[
 \mathcal A_n/2\ge E-(n+2r)\log2-2n\epsilon(t)-Q_0
 \ge E-\tfrac52 n\log2-4n\epsilon(t).
\]
This completes (1).
For \(r=0\), \(T=C=D_0=0\) and the empty determinants give one, so (8) already suffices.
For \(n=1\) the sparse case is necessarily empty and the unrestricted comparison still applies.

### Multiplicities and the product formula

Successive division by already determined integral Euler factors leaves an integral unit.
The negative of its next coefficient uniquely specifies the next exponent, also for negative powers by formal inversion.
Only finitely many factors affect each coefficient.
Thus at \(e_n\ne0\) the prefix has \(c=-e_n\).
At a primitive \(q\)-th root the order is \(\sum_{j<n,\ q\mid j}e_j\) because the corresponding binomial zeros are simple.
Zero sums disappear and the other sums occur once per primitive node.
The two signs in (9) refer to these surviving orders.

At \(t=W\) let \(P_\pm\) consist of the corresponding columns of \(P_1\).
The determinant of \(I+A_\pm\) equals that of \(I+P_\pm^*P_\pm\).
Orthogonalizing the columns of the stack of \(I\) and \(P_\pm\) bounds this Gram determinant by the product of its diagonal entries.
For \(n\ge W\) each entry \(1+n|w_x|/W\) is at most \(2n|w_x|/W\).
Taking logs gives (9) for each side, including \(n=W\) and the empty product.

For \(n>2r\), the product \(B_0\) of the surviving normalized cyclotomic factors is squarefree with constant one and leading coefficient of modulus one.
For \(r>0\), \(U=B_0\partial\log H\) has degree at most \(r\) and \(U(x)=w_x x B_0'(x)\ne0\), so the fitted pair is coprime.
In the padded Sylvester determinant, the first \(r\) monomials followed by the \(r\) shifts of \(B_0\) form a basis of determinant \(\operatorname{lc}(B_0)^r\).
The remaining determinant is multiplication by \(U\) modulo \(B_0\), diagonal in evaluation coordinates.
Thus even for a degree drop of \(U\),
\[
 S=|\mathcal S_r(U,B_0)|=\prod_x |U(x)|
   =|\operatorname{disc} B_0|\prod_x|w_x|.
\]
Every pairwise distance enters twice, including pairs from different cyclotomic factors.
The linear discriminant is one, and for \(r=0\) use \(U=0,B_0=1,S=1\).

Write \(h=h_2(U/W,B_0)\) and \(a=\log(n/W)\).
At \(t=W\) the scaled derivatives agree through degree \(n-1\) and both denominators have constant one.
Scaling the numerator contributes exactly \(W^{-r}\) to the Sylvester determinant.
The two volume bounds give
\[
 (n-2r)h+\log S-r\log W\le g(F_n)\le n\epsilon(W)
\]
with \(F_n\) at \(t=W\).
For the empty case this holds directly with \(h=0\).
The polynomial \(AB_0-BU/W\) begins with \(nc z^n/W\).
Removing \(z^n\) and applying Jensen and the pointwise two-column determinant bound gives \(a\le a+\log|c|\le\epsilon(W)+h\).
This recovers [v79 (1)](../../claims/Yin_C_G0917_v79.md#comparison) on precisely the needed inputs, without a general descent or denominator lemma.
Adding (9) over the two signs gives
\[
 \log S\ge\log|\operatorname{disc}B_0|+(2n-r)a+2n\log|c|
       -8n\epsilon(W)-(5n+r)\log2 .
\]
Combining with \((n-2r)a+\log S\le(2n-2r)\epsilon(W)+r\log W\) and dropping \(2n\log|c|\ge0\) yields all coefficients in (10), in particular \(3n-3r\) and \(10n-2r\).
The strict length hypothesis in (10) is \(n>2r\).

### Limits, deletion and applications

For integral Taylor \(H\), \(|c|\ge1\).
If \(M=O(1)\) and \(n/W\to\infty\), then \(\epsilon(W)\le M+\sqrt5\) and \(K_W\ge n(a-O(1))\).
Thus for \(2r\le n\) neither sign can be empty eventually.
For \(r=o(n)\), \(r_\pm(a+\log2)=o(na)\), so the liminf of \(\mathcal A_n/(na)\) is at least two and the liminf of each multiplicity sum divided by \(na\) is at least one.
The loss \(n\log2\) in (2) is also \(o(na)\), giving \(\liminf\mathcal J_W/(na)\ge1\) without a rank assumption.

The [v81 comparison](../../claims/Yin_C_G0917_v81.md#block) can use all exponents \(+1\).
For block length \(t\), \(L=\max(2,\lceil(\log t)^{1/4}\rceil)\), \(Q=1024Lt\), \(N=LtQ\), the full grids have \(r\le S=o(N)\) in that notation.
With \(M'=N+r\), the arcs at reduced \(a'/d\), \(d\le t\), start at \(a'/d+1/(d(Q+t))\) and have length \(k_d/(128M')\), \(k_d=\lfloor t/d\rfloor\).
The congruence \(a'q\equiv-1\bmod d\) selects at least \(k_d\) denominators in the block with distinct primitive nodes inside, since their offsets from the left endpoint are at most \(t/(dQ(Q+t))<k_d/(128M')\).
Each arc ends before \(a'/d+1/(dt)\), ensuring disjointness up to the endpoint one.
The divisor sum for \(\varphi\) and \(k_d\ge t/(2d)\) give \(\sum_{d\le t}\varphi(d)k_d^2\ge t^2 H_t/8\), where \(H_t\) is the harmonic sum.
Thus [v80 (1)](../../claims/Yin_C_G0917_v80.md#comparison) gives \(\log E_N\ge H_t/(2^{21}L^2)\to\infty\).
This illustrates large prediction energy with one sign only.
The example supplies no late discrepancy at small cost, and the angle assertion uses its defined range \(r\le n\).

Deleting any subset gives \((G-H)/H_0\) with the same leading term.
For \(H_0=P/Q\), both \(P,Q\) have constant one and zero measure, and \(XQ^b,YP^b\) represent \((G/H_0)^b\).
Keeping the displayed products adds \(b v_0\) to total degree, hence \(v_0\) to \(V\), even if cancellation becomes possible.
Recompute the signed matrices, scalar imbalance and rank from the remaining nodes, imposing \(2r\le n\) there only for (1).
The complex height proof still applies, also when all nodes are deleted.
For an Euler prefix the original \(c\) stays integral, although the new series need not be integral.

For the full unrotated lists \(F_j=\prod_\beta(1-\beta^j z)\), all conjugates are nonzero and \(m(F_j)=j\mu\).
Integrality follows from symmetry.
For \(b=p^k>1\), the map raising the roots of a monic polynomial to \(p\)-th powers has coefficient polynomials \(u_i^p+pH_i(u)\) in the original coefficients, by elementary symmetry and reduction modulo \(p\).
It fixes integral vectors modulo \(p\), and binomial expansion gains one power of \(p\) on differences divisible by \(p^s\), \(s\ge1\).
Iterating \(k\) times after the first congruence and reversing coefficients gives \(F_{pb}\equiv F_b\bmod p^{k+1}\).
Division by \(F_b\) gives \(1+p^{k+1}Z\), \(Z\in z\mathbb Z[[z]]\), in the desired orientation.
For \(j\ge1\),
\[
 v_p\!\left(p^{(k+1)j}\binom{1/b}{j}\right)=j-v_p(j!)\ge1
\]
since every \(1-ib\) is a unit at \(p\) and \(\sum_{\ell\ge1}\lfloor j/p^\ell\rfloor<j\), also for \(p=2\).
At every other prime coefficient recursion divides by a unit.
Thus the unique constant-one root over \(\mathbb Q[[z]]\) is integral.
This uses only the arithmetic in [v41](../../claims/Yin_C_G0917_v41.md#applications), without its small fixed window.

The unit is nontorsion, so \(\mu>0\).
Indeed if all conjugates had modulus at most one, the full monic power polynomials would stay in a finite coefficient box and their roots would include all powers of the unit.
Degree preservation makes \(F_{pb},F_b\) squarefree reversals of irreducibles, and their different measures exclude association.
A simple divisor of their quotient rules out a rational \(b\)-th root.
Finitely many occupied Euler orders would give a rational function, so one may choose \(n\ge d\) for each input.
The full degrees give \(V=2d/b\).
Since \(b\to\infty\), the bound \(M=(p+1)b\mu=O(1)\) implies \(\mu\to0^+\).
The coefficient bounds \(\binom di e^\mu\) force \(d\to\infty\), whence \(n/W\ge\min(d,b/2)\to\infty\) even for varying primes.
Along any such subsequence one chosen order per input with the proposed fixed saving \(\eta>0\) would contradict the regularized lower limit.
No such upper estimate is proved, and neither alternative of Lehmer's problem follows.

### Dependency checks and source attribution

After my own checks I compared [R1609](Yin_R_G1609_v1.md#finding), [R1607](Yin_R_G1607_v1.md#finding) and the [boundary factor review](Yin_R_G0562_v371.md#sylvester-row-integral-review) at the indicated volume, derivative and product arguments.
The current v79 includes the Fatou citation discussed in R1609.
The explicit cyclotomic denominator here already has unit constant.
I checked the current v77 range and minor dimensions directly.
I compared the [Euler](Yin_R_G1522_v1.md#finding), [power](Yin_R_G1563_v1.md#finding), [congruence](Yin_R_G1544_v1.md#finding) and [root](Yin_R_G1497_v1.md#finding) findings and the [arc](Yin_R_G1613_v1.md#finding) and [consecutive-order](Yin_R_G1614_v1.md#finding) findings at the specific inputs listed below.
I also compared the [coefficient lift](Yin_R_G0562_v1967.md#finding), [iteration](Yin_R_G1126_v1.md#finding), [matrix congruence](Yin_R_G0562_v206.md#uniform-radical-bound) and [factor recursion](Yin_R_G0562_v1869.md#finding) at those steps.

I used v80's disjoint-arc lower bound for the comparison only.
Its translated disk argument gives \((1+2/(\exp(1)-1))\log X\ge(2\log(128/(2\pi))-3-2\exp(-3))\sum_I k_I^2/(128M')\) for the squared norm \(X\) of each admissible polynomial.
The right coefficient exceeds \(11/5\) and the left coefficient is smaller.
No prediction estimate is a premise of (1)–(10).

I accept the recorded Den09 normalization, Hay59 centered formula (1.2) with boundary zeros, DR10 scalar factor attribution and Smy08 discriminant convention at the scopes below.
The full-power and root attributions are [Mazur–Petrenko, Theorem 1.1(ii), p. 184](../../claims/Yin_C_G0345_v206.md#congruence) at exponent parameter \(k+1\) and [Pomerat–Straub v1, Theorem 1.1 and Proposition 1.2, pp. 1–2](../../claims/Yin_C_G0858_v4.md#root-test) with witness one.
The actual arithmetic arguments were checked above.

**Citation follow-up for v83.**
The following established steps lack explicit source locators in the candidate.
I checked the matrix statements at the indicated passages on 2026-12-13 UTC and used existing source inspections for the other identifications.

- Lines 107–112 and 128 are instances of Fischer's determinant inequality.
  For \(D=[U^{1/2},V^{1/2}]\) use the two diagonal blocks of \(I+D^*D\), whose determinant is \(\det(I+U+V)\).
  For mixed volumes use the Gram matrix of the combined independent vectors, with dependent lists giving zero volume directly.
  Line 241 uses Hadamard's inequality on \(I+P_\pm^*P_\pm\).
  [Nayak, arXiv:1704.05421v2, §1, pp. 1–2, Theorem 1.1](https://arxiv.org/pdf/1704.05421#page=2) gives both statements for complex positive definite matrices.
- The fixed-\(j\) product estimate behind lines 119–122 is Horn's singular value inequality in [Kösters and Tikhomirov, arXiv:1506.04436v2, §6.1, Theorem 6.1, p. 30](https://arxiv.org/pdf/1506.04436#page=30).
  The source uses square matrices.
  Padding compatible rectangular maps with zero rows and columns to the same size preserves the product up to zero padding and leaves \(\Lambda\) unchanged.
- For lines 229–244, [Sokal v2, §1, p. 3, before Conjecture 1.4 and footnote 1](https://arxiv.org/pdf/1106.1003#page=3) uses \(c_q=-e_q\), [Bell, pp. 3 and 6, Theorem 7](../literature/Bel17/Yin_U001.md#bel17-u001) gives the cyclotomic factorization and integrality, and [Milne v5.10, p. 58, Propositions 4.35(b) and 4.36](https://www.jmilne.org/math/CourseNotes/FT.pdf#page=58) identifies the monic product formulas after a possible sign normalization.
  I reused the precise source checks in [R1614](Yin_R_G1614_v1.md#finding).
  The Kronecker implication for the unit in lines 274–277 is the irreducible nonzero case in [Smy08, p. 322](../literature/Smy08/Yin_U001.md#smy08-height-normalization).

For the principal-angle interpretation in this review I checked [Zhu and Knyazev, arXiv:1209.0523v2, Definition 2.1 and Theorem 2.1, p. 3](https://arxiv.org/pdf/1209.0523#page=3) for complex orthonormal bases of possibly unequal sizes.
The candidate itself uses the Gram ratio directly.
These identifications leave no mathematical dependency open.
Bibliographic registration of the three newly located matrix references and citation edits lie outside this review.
I did not re-audit the original source proofs, establish priority or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [The entire candidate](../../claims/Yin_C_G0917_v83.md#statement) | All hypotheses, normalization and costs, finite tests (1)–(2), both signs, arithmetic, deletion and the conditional application. |
| [Finding](#finding) | [Signed Grams](../../claims/Yin_C_G0917_v83.md#signed-grams) | Divisor, distinct counts, conjugation, rank, Gram orientation and the empty determinant. |
| [Finding](#finding) | [Regularization](../../claims/Yin_C_G0917_v83.md#regularized) | Choice of side, scalar imbalance, all scales, rank ranges and constants. |
| [Finding](#finding) | [Matrix estimates](../../claims/Yin_C_G0917_v83.md#matrix-bounds) | Entire proof of (3)–(5), including the derivative input at both lengths. |
| [Finding](#finding) | [Singular value costs](../../claims/Yin_C_G0917_v83.md#matrix-sums) | All three functions, rectangular products, compression, determinant order and mixed volumes. |
| [Finding](#finding) | [Successive blocks](../../claims/Yin_C_G0917_v83.md#blocks) | Proof of (6)–(8), kernel multiplicity, endpoint, shifted entries, determinant and unitary phases. |
| [Finding](#finding) | [Separate signs](../../claims/Yin_C_G0917_v83.md#separate) | Both individual determinants in (1), orthogonal spectral parts and (2) for unrestricted rank. |
| [Finding](#finding) | [Relative position](../../claims/Yin_C_G0917_v83.md#angle) | All determinant and inverse identities, rank and norm losses, angle term in (1) and empty sides. |
| [Finding](#finding) | [Euler applications](../../claims/Yin_C_G0917_v83.md#multiplicities) | Cancellation, both bounds (9), padded determinant, (10), all lower limits and the one-sign comparison. |
| [Finding](#finding) | [Deletion and powers](../../claims/Yin_C_G0917_v83.md#deletion) | Every subset, complex transformed data, all degree costs, full prime powers, occupied orders and subsequence quantifiers. |
| [Finding](#finding) | [v79 hypotheses](../../claims/Yin_C_G0917_v79.md#statement) | Actual and model normalizations and (1) for the integral prefix at strict length. |
| [Finding](#finding) | [v79 derivative](../../claims/Yin_C_G0917_v79.md#actual) | Full argument of (4) at arbitrary scale, including zero derivative and boundary poles, also after deletion. |
| [Finding](#finding) | [v79 product](../../claims/Yin_C_G0917_v79.md#resultant) | Explicit reduced cyclotomic denominator and (6), including a degree drop and the empty case. |
| [Finding](#finding) | [v79 mismatch](../../claims/Yin_C_G0917_v79.md#comparison) | Volume and first coefficient steps giving (1) for unit constant denominator. |
| [Finding](#finding) | [v79 powers](../../claims/Yin_C_G0917_v79.md#powers) | Full unrotated lists, nonrationality, growth of the degree and the Euler specialization. |
| [Finding](#finding) | [v77 volumes](../../claims/Yin_C_G0917_v77.md#statement) | Taylor section conventions, graph volume, padded determinant and both sides of (1) as used. |
| [Finding](#finding) | [v77 volume proof](../../claims/Yin_C_G0917_v77.md#corner) | Selected minors and monic distances for the fitted pair, upper estimate at all lengths for the actual pair. |
| [Finding](#finding) | [C345 v366](../../claims/Yin_C_G0345_v366.md#factor) | Scalar factor at power one for the reduced pair, including constant boundary data. |
| [Finding](#finding) | [v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) | Existence, uniqueness and finite truncation of the integral Euler expansion. |
| [Finding](#finding) | [C904 v176](../../claims/Yin_C_G0904_v176.md#integrality) | Successive removal of integral binomial factors only. |
| [Finding](#finding) | [v41 lists](../../claims/Yin_C_G0917_v41.md#statement) | Definition of the full conjugate lists and the unit hypothesis. |
| [Finding](#finding) | [v41 arithmetic](../../claims/Yin_C_G0917_v41.md#applications) | Measures and integral root with both correction factors one. |
| [Finding](#finding) | [v25 prime powers](../../claims/Yin_C_G0917_v25.md#mixed) | Congruence (16) and integral extraction for the inverse quotient. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Full multiplicity congruence (3) and coefficient reversal. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Universal powering polynomials and the gain of one digit. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Characteristic polynomial congruence and companion matrix specialization. |
| [Finding](#finding) | [C858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one at a prime power and recursion at the other primes. |
| [Finding](#finding) | [v80 Gram convention](../../claims/Yin_C_G0917_v80.md#vandermonde) | Adjoint conversion of node rows to v83 columns, exponent interval and empty set. |
| [Finding](#finding) | [v80 inequality](../../claims/Yin_C_G0917_v80.md#comparison) | Disjoint-arc bound (1) for the comparison only. |
| [Finding](#finding) | [v80 arc proof](../../claims/Yin_C_G0917_v80.md#lower) | Translated Jensen estimate, summation and constants for (1). |
| [Finding](#finding) | [v81 example](../../claims/Yin_C_G0917_v81.md#block) | The case of (2) with the prescribed starting order, full grids and growing prediction energy. |
| [Finding](#finding) | [v81 arcs](../../claims/Yin_C_G0917_v81.md#arcs) | Reduced fractions with offset numerator one and disjointness. |
| [Finding](#finding) | [v81 harmonic sum](../../claims/Yin_C_G0917_v81.md#totient) | Totient identity and the lower estimate giving (2). |
| [Finding](#finding) | [v81 Euler prefix](../../claims/Yin_C_G0917_v81.md#prefix) | Same-sign realization of the example and its limited scope. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithm, probability arclength and one-variable root formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen with multiplicities and boundary zeros, applied separately to rational factors. |
| [Finding](#finding) | [DR10 U001](../literature/DR10/Yin_U001.md#dr10-u001) | Scalar Fejér–Riesz statement and reciprocal conjugate pairing. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Discriminant convention only, with degrees zero and one handled directly. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive roots, divisor factorization and monic integrality. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Kronecker at a nontorsion algebraic unit and fixed-degree coefficient bounds. |
