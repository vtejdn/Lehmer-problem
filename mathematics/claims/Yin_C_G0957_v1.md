---
author: Yin
---

# Strict decrease under rational isometries on a degree record

<a id="origin"></a>
## Can a rational isometry lower the measure of a strict degree record?

A strategy delegate for Sheng Yin developed the argument in working draft D53 on 28 December 2026 UTC for the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [operator test in S39](../strategies/Yin_S_G0039.md#mechanism) asks when the output still has a root outside the unit circle.
The input is one irreducible polynomial and a rational change of its multiplication operator.
The arithmetic condition on the change is integrality of the resulting characteristic polynomial.
This differs from the [prescribed target construction in C951](Yin_C_G0951_v1.md#criterion), which permits a larger ambient space and starts with a second polynomial.

<a id="selection"></a>
## Selecting the record

Use the [strict records of C933 v35](Yin_C_G0933_v35.md#records).
Write \(\mathfrak m_d\) for the least positive logarithmic Mahler measure through degree \(d\).
At a step
\[
  0<\mu=\mathfrak m_d<\mathfrak m_{d-1},\qquad \mu<\log\theta_0,
  \qquad \theta_0^3-\theta_0-1=0,\quad\theta_0>1,
\]
choose a monic minimizer \(P\) minimizing in addition
\[
                         s(P)=\sum_{P(x)=0}|x|^2 .
\]
The cited argument gives finiteness of the choices, irreducibility, reciprocity, roots that are algebraic units and preservation of degree by every positive power of a root.
A failure of the gap still gives infinitely many such choices with \(\mu\to0\).
The extra comparison involves real algebraic numbers only.
The [large degree argument](#large) will remove this extra selection.

Let \(K=\mathbb Q(\alpha)\) for a root of \(P\), write \(M_v\) for multiplication by \(v\) on \(K\) and set \(A=M_\alpha\).
Fix a Euclidean metric on \(K\otimes_{\mathbb Q}\mathbb R\) making \(A\) normal.
In the complexification with coordinates indexed by embeddings \(\alpha\mapsto x\), the metric is Hermitian with diagonal weights \(w_x>0\), \(w_{\bar x}=w_x\), since the eigenvalues are simple.
Conversely all such weights work.
Let \(U\in\operatorname{GL}_{\mathbb Q}(K)\) be isometric for this metric and put
\[
                          Q(z)=\det(zI-UA).
\]
If \(Q\in\mathbb Z[z]\), then precisely one of the following holds.

1. \(U=M_v\) for a root of unity \(v\in K\), and \(m(Q)=\mu\).
2. \(U\) does not commute with \(A\), and every root of \(Q\) is a root of unity.

No semisimplicity of \(UA\) is claimed in case 2.

<a id="proof"></a>
## The secondary minimum and the simultaneous conjugates

For any monic reciprocal irreducible input of positive measure, the singular values of \(UA\) are the numbers \(|x|\).
If \(UA\) has \(j\) exterior eigenvalues counted with multiplicity, their product is an eigenvalue of \(\bigwedge^j UA\) by triangularization.
Its absolute value is bounded by the product of the \(j\) largest singular values, whence \(m(Q)\le\mu\).
Also an orthonormal triangularization of \(UA\) gives
\[
               s(Q)\le\operatorname{tr}((UA)^*UA)
                    =\operatorname{tr}(A^*A)=s(P).
\]
Equality requires the strictly upper triangular entries to vanish, hence \(UA\) to be normal.

If \(Q\) is integral and \(m(Q)>0\), minimality through degree \(d\) first forces \(m(Q)=\mu\).
The secondary choice forces equality in the trace bound.
Thus \(UAA^*U^*=A^*A=AA^*\), so a nonzero entry \(U_{xy}\) in embedding coordinates requires \(|x|=|y|\).
For any element \(g\) of the splitting-field Galois group, \(g(U_{xy})=U_{gx,gy}\) follows by changing the rational power basis to embedding coordinates.
This acts on entries of \(U\) and does not require the metric to be algebraic.

Partition the roots by equality of the functions
\[
                       g\longmapsto {\bf1}_{|gx|>1}.
\]
The classes are transitively permuted, so they have common size \(h\).
For a class \(B\) put \(\gamma_B=\prod_{x\in B}x\).
These units form one orbit with a common repetition count \(t\) for each distinct value.
Within a class the roots are either all exterior or all of modulus at most one.
Consequently
\[
     0<\mu=\sum_B\log^+|\gamma_B|=t\,m(\gamma_B),\qquad
                  [\mathbb Q(\gamma_B):\mathbb Q]\le d/h ,
\]
where the measure of a number is that of its minimal polynomial.
This excludes torsion and handles coincident products.
If \(h>1\), the strict step is contradicted even when \(t=1\).
Thus the classes are singletons and the covariance of every nonzero \(U_{xy}\) forces \(x=y\).
It follows that \(U\) commutes with \(A\).

Commutation gives \(U=M_{U(1)}\) since powers of \(\alpha\) span \(K\).
In this case \(v=U(1)\) has all conjugates of modulus one by isometry, and it is integral since \(v\alpha\) is a root of \(Q\) and \(\alpha\) is a unit.
Such a \(v\) is torsion because the positive powers have bounded degree and bounded integral minimal polynomial coefficients.
Conversely an isometric multiplication preserves every modulus in the product \(UA\).
When \(m(Q)=0\), the roots all have modulus one since \(|\det(UA)|=1\), and the same finiteness argument proves torsion.
This proves the alternatives.

For any strict record before the secondary selection, a noncommuting \(U\) giving integral \(Q\) of positive measure must strictly decrease \(s\) at the same measure.
The class argument itself uses only the strict step.

It also identifies the splitting field of every strict record in this range with the normal closure of \(\mathbb Q(e^\mu)\).
Indeed \(e^\mu\) is the product of the exterior roots up to sign, and this subset uniquely maximizes the absolute product among subsets of its size.
An automorphism fixing all conjugates of \(e^\mu\) stabilizes every translate of that subset, hence fixes every root by the singleton classes.
In particular all tied records have the same splitting field.

<a id="large"></a>
## Strict contraction without an integral output in large degree

For every sufficiently large strict record in the range above, the stronger conclusion is
\[
                UA\ne AU\quad\Longrightarrow\quad m(Q)<\mu
\]
for every rational isometry \(U\), without secondary selection or integrality of \(Q\).
In particular the two alternatives of the first section apply to every such record when \(Q\) is integral.

Write \(B=UA\) and denote the sums of generalized eigenspaces outside and inside the circle by \(V^+(\cdot)\) and \(V^-(\cdot)\).
Suppose \(m(Q)=\mu\) and let \(j=\dim V^+(B)\).
The wedge of a basis of \(V^+(B)\) attains the largest singular value of \(\bigwedge^j B\), by the exterior power bound above with equality.
In an orthonormal eigenbasis of \(A\), the maximizing right singular subspace is spanned by wedges containing every exterior coordinate and no interior coordinate.
Indeed the product must include all factors exceeding one and none smaller than one to attain \(e^\mu\).
Wedging the chosen basis wedge with any exterior coordinate therefore gives zero, so \(V^+(A)\subseteq V^+(B)\).
Since \(|\det B|=1\), the inverse has the same measure.
The same argument for \(B^{-1}=A^{-1}U^{-1}\), whose right singular basis is the \(U\)-image of the one for \(A^{-1}\), gives \(UV^-(A)\subseteq V^-(B)\).
Applying \(B^{-1}\) gives \(V^-(A)\subseteq V^-(B)\).

Choose any eigenvalue \(y\) of \(B\) and a nonzero left eigenvector \(f\) defined over \(\mathbb Q(y)\), possible by rationality of \(B\) and linear elimination.
Let \(S_f\) consist of those roots \(x\) on whose \(A\)-eigenlines \(f\) is nonzero.
The support has at most \([\mathbb Q(y):\mathbb Q]\le d\) distinct translates under the Galois group of a common splitting field.
Every conjugate of \(f\) remains a left eigenvector of \(B\).
A left eigenvector annihilates all generalized eigenspaces at different eigenvalues, so the two inclusions prohibit any translate of \(S_f\) from containing both an exterior and an interior root.
In particular \(S_f\) meets each inverse pair at most once, since any root can be transported to an exterior root.

Use the [alternating factors of C345 v270](Yin_C_G0345_v270.md#statement) and the [two alternatives of C345 v274](Yin_C_G0345_v274.md#statement).
The record is a reciprocal unit of bounded positive measure with no torsion quotient of distinct conjugates by preservation of degree under powers.
The inverse pairs form \(u\) blocks of size \(b=d/(2u)\), with \(u\ll(\log(3d))^{212}\).
Thus we may assume \(b\ge9\) and \(\binom b2>d\).
On the pair labels the group contains independent alternating groups in the blocks.
Passing to the common splitting field retains the full action on the roots of \(P\).

In the first alternative every even set of flips within a block is available.
If the support uses \(k\) labels in that block with \(2\le k\le b-2\), their label orbit has at least \(\binom bk\ge\binom b2\) elements, impossible.
For \(k=b-1,b\) the flips alone give at least \(2^{b-1}>d\) translates since the support has one root per occupied pair.

In the second alternative the roots over each block split into two inverse selections of size \(b\).
The [supported lifts](Yin_C_G0345_v274.md#cycles) act as the natural alternating group on either selection, and all selections are conjugate.
Each selection has product a root of unity by the cited degree and measure bound and the strict step.
Some selection contains an exterior root, hence also an interior root since the product has modulus one.
If two support points belonged to one selection, transport it to this one and then send the ordered points to those two roots by two-transitivity.
This violates the sign restriction.
Thus each block contributes at most two labels, and two are again impossible by the label orbit bound.

In both cases two occupied blocks would give at least \(b^2>d\) translates by independent motion of their single labels.
Hence \(S_f\) is a singleton.
The corresponding left eigenline of \(A\) is a left eigenline of \(B\), so by rationality and transitivity all of them are.
Thus \(B\) commutes with \(A\), proving strict contraction.
This proof used the record hypothesis only to obtain the power condition and torsion of the selection products.

<a id="degeneracy"></a>
## Which isometries force zero measure?

For every proper subfield \(L\) of \(K\), \(N_{K/L}\alpha\) is torsion on any strict record.
Indeed its positive logarithms summed over embeddings of \(L\) are at most \(\mu\) by subadditivity, and its degree is smaller than \(d\).
The step then forces measure zero and the norm is a unit.
For a nonidentity field automorphism \(\sigma\) of order \(q\), an isometry \(U=M_v\sigma\) satisfies
\[
                 (UA)^q=U^q M_{N_{K/K^\sigma}\alpha}.
\]
Here the conjugates over the fixed field are the \(q\) distinct iterates of \(\alpha\), since their orbit polynomial has coefficients fixed by \(\sigma\).
Both factors are diagonal isometries in embedding coordinates.
Thus \(m(Q)=0\) even without integrality of \(Q\).
In particular inversion \(J(\alpha)=\alpha^{-1}\) is always available with equal weights on inverse pairs, but \((JA)^2=I\).

Put \(\tau=\alpha+\alpha^{-1}\), \(F=\mathbb Q(\tau)\), \(\delta=\alpha-\alpha^{-1}\), \(d=2n\).
Then \(K=F\oplus\delta F\), with \(J\) fixing \(F\) and negating \(\delta\).
On the selected record, or any sufficiently large strict record, every \(F\)-linear isometry giving integral \(Q\) is either multiplication or \(M_bJ\).
To prove this, write \(U=M_a+M_bJ\) by its values on \(1,\delta\).
At \(y=x^{-1}\) the block in embedding coordinates is
\[
                       \begin{pmatrix}a_x&b_x\\ b_y&a_y\end{pmatrix},
               \qquad c_x=a_x a_y-b_x b_y ,
\]
where subscripts denote images by embeddings.
Isometry gives \(|c_x|=1\) and \(a_y=c_x\overline{a_x}\) by the inverse matrix.
If any \(y=\bar x\), the equal weights and orthogonal columns give \(2\overline{a_x}b_x=0\), proving the claim by injectivity.

Otherwise all radii differ from one.
Suppose \(b\ne0\), so the map does not commute with \(A\) and \(m(Q)=0\).
The two eigenvalues of each block of \(UA\) have modulus one and product \(c_x\).
For \(\xi^2=c_x\) their sum divided by \(\xi\) is real.
Writing \(z=a_x x/\xi\), this quotient is \(z+\bar z/|x|^2\), so \(z\) is real.
If \(a\ne0\), the element
\[
                              v=\alpha^2 a/J(a)
\]
therefore has image \(v_x=|x|^2\) at every embedding.
Equality \(v_x=v_y\) would persist under every Galois element, hence would give identical exterior membership functions and \(x=y\).
Thus \(v\) generates \(K\) and \(K\) is totally real.
Then \(0<|x^2-1|<1\) for every \(x\), since \(|x|\le e^\mu<\theta_0<\sqrt2\).
This contradicts the nonzero integral norm of \(\alpha^2-1\).
Hence \(a=0\).

For a nonreal trace conjugate there is also a restriction from [C926 v45](Yin_C_G0926_v45.md#statement).
Indeed \(A\) and \(UAU^{-1}\) are normal in the same metric.
Under the large-degree hypotheses there, if a full lattice \(\Lambda\) satisfies \(A\Lambda=\Lambda\) and \(UM_\tau U^{-1}\Lambda\subseteq\Lambda\), then
\[
                       D_P=d|\operatorname{disc}P|^{-1/d}>16u\cosh\mu
\]
forces \(U\) to commute with \(M_\tau\), hence to be \(F\)-linear.
Here \(u\) is the block count in that result.
The [growth estimate in C926 v32](Yin_C_G0926_v32.md#growth) suffices for this inequality along a shrinking sequence with bounded \(u\).
The characteristic polynomial condition alone does not impose these lattice hypotheses in the argument.

<a id="reflection"></a>
## The obstruction for reflections without a common lattice

Noncommuting isometries beyond the inverse pairs exist without a special field hypothesis.
For example, with equal embedding weights take the orthogonal projection \(\Pi(v)=\operatorname{Tr}_{K/\mathbb Q}(v)/d\) onto the rational line and set \(U=I-2\Pi\).
This is rational and fails to commute with \(M_\tau\) when \([F:\mathbb Q]>1\).
It gives \(Q(z)=2zP'(z)/d-P(z)\).

In fact every isometry with \(\operatorname{rank}(I-U)=1\) and integral \(Q\) forces
\[
                           D_P=d|\operatorname{disc}P|^{-1/d}\le2 .
\]
The same holds for \(\operatorname{rank}(I+U)=1\) by replacing \(U\) with \(-U\).
This bound needs only the irreducible monic integral unit input and normality of \(A\).
Indeed a real isometry fixing a hyperplane pointwise acts by minus one on its orthogonal complement.
In an orthonormal eigenbasis of \(A\) write \(U=I-2vv^*\), with \(v^*v=1\), and put \(p_x=|v_x|^2\).
The rank-one determinant formula gives
\[
               Q(z)=P(z)\left(1+2\sum_x\frac{x p_x}{z-x}\right),
                   \qquad Q(x)=2xP'(x)p_x.
\]
This also gives the trace example by \(p_x=1/d\).
Since some \(p_x>0\), \(Q\ne P\), and irreducibility makes the integral resultant nonzero.
The product of the values at the roots gives
\[
       1\le|\operatorname{Res}(P,Q)|
        =2^d|\operatorname{disc}P|\prod_x p_x
        \le (2/D_P)^d
\]
by the arithmetic and geometric mean inequality.
Thus even without a common lattice all such reflections disappear on a shrinking sequence of records by the same [growth estimate](Yin_C_G0926_v32.md#growth).

<a id="real"></a>
## Isometries for totally real trace fields

Suppose now that all conjugates of \(\tau\) are real.
For positive bounded measure, degree preserved by all positive powers and sufficiently large degree as in [C926 v47](Yin_C_G0926_v47.md#statement), every rational isometry \(U\) as above that is not \(F\)-linear has the form
\[
                 U=\pm M_s\operatorname{diag}(T,I)M_s^{-1},
                 \qquad s\in K^\times,
                 \qquad T\in\operatorname{GL}_{\mathbb Q}(F),
\]
where the two coordinates are \(a,b\) in \(a+\delta b\).
The real extension of \(T\) preserves a positive diagonal metric on the real embeddings of \(F\).

Indeed the cited classification gives \(U(s(a+\delta b))=t(Ta+\delta b)\) with \(s,t\in K^\times\).
For each embedding \(i\) of \(F\) with extensions \(x,y=x^{-1}\), write
\[
 p_{s,i}=w_x|s_x|^2+w_y|s_y|^2,\qquad
 q_{s,i}=\operatorname{Re}(\delta_x)(w_x|s_x|^2-w_y|s_y|^2).
\]
The squared norm on the source is
\[
         \sum_i p_{s,i}(a_i^2+|\delta_x|^2 b_i^2)+2\sum_i q_{s,i}a_i b_i .
\]
Compare with the corresponding expression for \(t,Ta,b\) for all real embedding vectors.
The \(b\) terms give \(p_s=p_t\), the \(a\) terms give orthogonality of \(T\) for these weights, and the cross terms give
\[
                 T^{\mathsf T}\operatorname{diag}(q_t)=\operatorname{diag}(q_s).
\]
A nonzero component of \(q_t\) would force one row of \(T\) to be diagonal, hence all rows by rationality and transitivity on the trace embeddings.
Then \(T\) would be multiplication by \(T(1)\in F\), whose real images have modulus one, so \(T=\pm I\), contradicting the failure of \(F\)-linearity.
Thus both \(q\) vectors vanish.
At a real inverse pair, which exists by positive measure, the sum and difference equations give \(|s_x|=|t_x|\).
Since \(x\) is a real embedding this forces \(t/s=\pm1\), as claimed.
The conjugation by \(M_s\) commutes with \(A\) and the overall sign merely negates the resulting eigenvalues.

Conversely, in every degree, any such \(T\) with weights \(p_i\) gives an isometry \(\operatorname{diag}(T,I)\) by assigning each inverse pair weights \(p_i/2,p_i/2\).
The following tests require neither a common invariant lattice nor the large-degree classification.

<a id="strict"></a>
## Strict decrease before imposing integrality

Let \(P\) be any monic integral irreducible reciprocal polynomial with \(m(P)>0\) and totally real trace field.
Write \(H=M_\tau|_F\), self-adjoint in the metric with weights \(p_i\), and set
\[
 B_T=\operatorname{diag}(T,I)A,\qquad
 A=\frac12\begin{pmatrix}H&H^2-4I\\ I&H\end{pmatrix},
 \qquad Q_T(z)=\det(zI-B_T).
\]
For \(T\ne I\) as above,
\[
                              m(Q_T)<m(P).
\]
To see this, work in the trace embeddings with the weighted inner product on each copy of \(F\).
Both \(A\) and \(\operatorname{diag}(T,I)\) preserve the Hermitian form with matrix \(\operatorname{diag}(I,4I-H^2)\) relative to this inner product.
This follows by multiplication using \(H^*=H\).
Its negative index equals the number \(\ell>0\) of exterior roots of \(P\), one per trace outside \([-2,2]\).
The sum of generalized exterior eigenspaces of \(B_T\) is totally isotropic because inverse powers converge to zero there and preserve the form.
Projection to the negative subspace is injective there, since no trace equals \(\pm2\).
Thus its dimension is at most \(\ell\).

Return to the positive metric making \(A\) normal with equal inverse-pair weights.
Equality of measures in the exterior power bound would require dimension exactly \(\ell\), since each of the first \(\ell\) singular values exceeds one.
Moreover the wedge of a basis of the exterior subspace of \(B_T\) would attain the norm of \(\bigwedge^\ell B_T\).
The maximal right singular line is unique and equals the wedge of the exterior eigenspace of \(A\), since the next singular value is at most one.
A nonzero decomposable wedge determines the subspace by testing which vectors wedge to zero with it.
Hence \(\operatorname{diag}(T,I)\) preserves the exterior eigenspace of \(A\).
This space is spanned by \((\delta_x e_i,e_i)\) for the exterior choices \(x\) above their trace coordinates \(i\).
Projection to the second coordinate is injective on the span and is unchanged by \(\operatorname{diag}(T,I)\).
Therefore \(Te_i=e_i\) for at least one \(i\), forcing \(T=I\) by rationality and transitivity.
This proves strictness without the secondary selection.

<a id="test"></a>
## An input test by rational compression and a skew-adjoint operator

Eliminating the lower block of \(zI-B_T\) and multiplying the Schur complement on the right by \(zI-H/2\) gives
\[
                    Q_T(z)=\det\big(z^2I-z(I+T)H/2+T\big).
\]
Put \(W=\ker(I+T)\), \(E=\operatorname{im}(I+T)=W^\perp\), \(r=\dim W\), \(k=\dim E\).
Write \(H'\) for the orthogonal compression to \(E\), \(T'=T|_E\) and
\[
                 C=(I-T')(I+T')^{-1},\qquad \Delta=\det(I+C).
\]
These data are rational since \(W,E\) are complementary rational subspaces.
Here \(C\) is skew-adjoint and \(\Delta\ge1\), with equality exactly for \(C=0\), by pairing imaginary eigenvalues.
The rows over \(W\) contribute \(z^2-1\) each.
Multiplication on the remaining rows by \(I+C=2(I+T')^{-1}\) gives
\[
 \begin{aligned}
           Q_T(z)&=(z^2-1)^r R_T(z),\\
           R_T(z)&=\frac{z^k}{\Delta}
                 \det\big((z+z^{-1})I-H'+(z-z^{-1})C\big),\\
           R_T(\pm1)&=\det(2I\mp H')/\Delta .
 \end{aligned}
\]
Empty determinants are one.
The polynomial \(R_T\) is monic reciprocal by taking the weighted transpose inside the determinant.
Integrality of \(Q_T\) is equivalent to that of \(R_T\) by monic division.
For \(r=0\) the endpoint values are \(P(\pm1)/\Delta\), so coprime \(P(1),P(-1)\) exclude every integral output with \(T\ne I\) in this case.
For \(r>0\) and \(C=0\) this uses the [ordinary trace compression of C904 v122](Yin_C_G0904_v122.md#signatures).
For \(C\ne0\) only the combined determinant needs to be integral.

If the spectrum of \(H'\) lies in \([-2,2]\), every root of \(R_T\) has modulus one.
Indeed a nonzero null vector in the determinant gives real Rayleigh quotient \(t\in[-2,2]\) for \(H'\) and purely imaginary quotient \(ic\) for \(C\).
Thus \((1+ic)z^2-tz+(1-ic)=0\).
Rotating \(z\) by \((1+ic)/\sqrt{1+c^2}\) gives a reciprocal quadratic of trace \(t/\sqrt{1+c^2}\) with unit-circle roots.

Suppose precisely one trace exceeds \(2\) and all others lie in \((-2,2)\).
Then \(m(Q_T)>0\) if and only if \(H'\) has an eigenvalue exceeding \(2\).
Indeed \(H'>-2I\), and the dimension of any subspace on which \(H'-2I\) is nonnegative is at most one by the same property of \(H-2I\).
An eigenvalue above \(2\) therefore gives \(R_T(1)<0\), hence a real root above one.
The converse follows from the Rayleigh quotient test.
For an arbitrary totally real trace signature either negative endpoint remains sufficient.

<a id="example"></a>
## An integral output from a nonintegral compression

Take \(S(X)=X^3-2X^2-7X+1\) and \(P(z)=z^3S(z+z^{-1})\).
The cubic has no rational root and takes alternating signs at \(-2,0,2,5\).
Its trace field is totally real and \(\tau^2-4\) has a negative conjugate, so the reciprocal lift is irreducible.
Use
\[
 H=\frac19\begin{pmatrix}22&3&4\\3&-9&3\\68&51&5\end{pmatrix},\qquad
 T=\operatorname{diag}\left(\frac1{13}\begin{pmatrix}5&12\\-12&5\end{pmatrix},-1\right).
\]
Direct expansion gives \(\chi_H=S\), so a rational cyclic basis identifies \(H\) with multiplication by \(\tau\).
For the metric \(\operatorname{diag}(17,17,1)\), \(H\) is self-adjoint and \(T\) orthogonal.
The metric is therefore diagonal in trace embeddings.
Here \(E\) is the first coordinate plane, \(\chi_{H'}(X)=X^2-13X/9-23/9\) and
\[
          C=\begin{pmatrix}0&-2/3\\2/3&0\end{pmatrix},\qquad
          R_T(z)=z^2\left((z+z^{-1})^2-(z+z^{-1})-3\right).
\]
Thus \(R_T\) is integral with \(R_T(1)=-1\), and the strict decrease applies.
The trace of \(T\) is \(-3/13\), excluding preservation of any full lattice by \(T\) or \(\operatorname{diag}(T,I)\).
This example checks the distinction for this compression only and lies well above the record range under study.

<a id="boundary"></a>
## Remaining search and stopping criterion

For any monic irreducible reciprocal input of positive measure and proposed rational \(U\), test \(UA\ne AU\), compute \(Q\) exactly and solve the linear equations \(U^*\operatorname{diag}(w)U=\operatorname{diag}(w)\) in embedding coordinates with \(w_{\bar x}=w_x\ge1\), where the star here denotes ordinary conjugate transpose.
Rescaling allows the lower bound one and the coefficients are real algebraic after separating real and imaginary parts.
For integral \(Q\), factoring into cyclotomic and remaining factors tests positive measure since \(Q(0)=\pm1\).
A finite test using only polynomial arithmetic takes \(B=d\prod_{j=1}^d(2\binom dj+1)\) and \(N=\operatorname{lcm}(1,\ldots,B)\).
Zero measure is equivalent to \(Q\mid(z^N-1)^d\).
Indeed under zero measure the positive powers of any one root lie among the at most \(B\) roots of all monic integral degree-\(d\) polynomials with unit-circle roots, by taking the full list of powers and using symmetric polynomials.
Repetition bounds its order by \(B\), and the reverse implication is immediate.

A construction passing all these tests with positive measure for some member of every hypothetical shrinking sequence of selected records would prove the unrestricted gap, with no bound on coefficient support.
For totally real traces one can test \(T\ne I\) directly by the determinant and positivity criteria, dispensing with the secondary selection.
The missing step is to produce a rational isometry satisfying integrality and positive measure in the small-measure range.
Inversion, field automorphisms and the entire \(F\)-linear branch cannot supply it on selected records.
For nonreal traces even a common lattice can obstruct the search under the discriminant inequality above.
Further work on this route should isolate an arithmetic source of integral determinants beyond these exclusions or prove that the remaining isometries also force zero measure.

## Assessment history

### Decision strict-isometries

| Field | Value |
| --- | --- |
| date | 2026-12-28T06:51 |
| status | proved |
| reason | I accept the strict comparison because equality of the exterior norms forces every conjugate support to avoid mixed signs. The action on inverse pairs reduces such a support to one root at large degree. The determinant test still requires an arithmetic construction with positive output measure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Selection](#selection) | Alternative for an integral characteristic polynomial at a minimum of the second moment. |
| argument | [Classes](#proof) | Exterior norms, the equality case and products with repeated conjugates. |
| statement | [Large degree](#large) | Strict decrease on every sufficiently large strict record, even for rational output. |
| argument | [Large degree](#large) | Two inclusions of generalized eigenspaces and the Galois orbit of a left eigenvector support. |
| argument | [Degeneracy](#degeneracy) | Norms, automorphisms, the trace-linear case and the nonreal trace restriction. |
| argument | [Reflections](#reflection) | Rank-one formula and the absolute resultant threshold for either sign. |
| argument | [Normal form](#real) | Trace lines, weighted orthogonality and the multiplier ratio. |
| statement | [Strict decrease](#strict) | Positive measure with totally real traces in every degree and nonidentity trace operator. |
| argument | [Strict decrease](#strict) | Negative index and the unique maximizing exterior line. |
| argument | [Test](#test) | Block elimination, endpoints, integrality, and the criterion with one trace above two. |
| argument | [Example](#example) | Rational rotation and integral output after a nonintegral compression. |
| argument | [Finite checks](#boundary) | Rational input and the finite cyclotomic test. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree steps and normalization. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#statement) | Large alternating factors on the inverse pairs. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#statement) | Flip alternatives and the bounds on the selection product. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#cycles) | Action on the canonical selections. |
| dependency | [C926 v45](Yin_C_G0926_v45.md#statement) | Rank and discriminant for the nonreal case with lattice conditions. |
| dependency | [C926 v32](Yin_C_G0926_v32.md#growth) | Discriminant growth along shrinking sequences. |
| dependency | [C926 v47](Yin_C_G0926_v47.md#statement) | Common normality over a totally real trace field. |
| support | [C926 v1](Yin_C_G0926_v1.md#statement) | Singular expansion and the exterior norm. |
| support | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure and Kronecker at the stated scope. |
| support | [C904 v122](Yin_C_G0904_v122.md#signatures) | Comparison with ordinary compression. |
| support | [C951](Yin_C_G0951_v1.md#criterion) | Comparison with a prescribed target in larger dimension. |
| review | [R2444](../audits/reviews/Yin_R_G2444_v1.md#finding) | Isolated independent review of the entire comparison, both signatures, the example, finite tests and direct input scopes. |

## Current assessment

[Selected decision](#decision-strict-isometries)
