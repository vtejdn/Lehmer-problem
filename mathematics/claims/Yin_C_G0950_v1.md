---
author: Yin
---

# Separation of integral characteristic polynomials by singular values and polar spectra

<a id="origin"></a>
## Can small perturbations produce small positive measure?

For [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common question](../tasks/Yin_T_G0002_v1.md#contract), the strategy delegate for Sheng Yin tested the following construction in draft D37 on 28 December 2026 UTC.
Start with a unitary matrix \(V\) whose characteristic polynomial is integral.
Perturb it in arbitrary rank to a complex matrix \(A\) with integral characteristic polynomial and an eigenvalue outside the unit circle.
The two matrices need not preserve a common lattice.
A perturbation tending to zero in trace norm would force the whole positive logarithmic Mahler measure to tend to zero.
I retain the delegate's comparison of polar spectra and proof by a square wave.
Using the same determinant majorant as an analytic denominator, I extend the comparison to pairs of arbitrary matrices, including singular matrices.
This also gives a test at two powers of the same matrix.

The [signed matching construction](Yin_C_G0942_v1.md#statement) bounds the expansion of a summand in a sum of two lattice maps.
Here we control the expansion of the resulting matrix and the spectrum of its polar factor.
The [angular comparison](Yin_C_G0917_v15.md#comparison) already treats the directions of the eigenvalues of \(A\).
For a nonnormal matrix those directions may differ from the eigenvalues of its unitary polar factor.
For example \(\begin{pmatrix}1&1\\0&1\end{pmatrix}\) has both eigenvalues one, while its polar factor is \(5^{-1/2}\begin{pmatrix}2&1\\-1&2\end{pmatrix}\), as multiplication on the left by the adjoint of this polar factor gives a positive definite matrix.

<a id="polar"></a>
## Comparing the characteristic polynomial with that of the polar factor

Use normalized Haar measure \(\omega\) on the unit circle and natural logarithms.
For an invertible complex matrix \(A=US\) with \(U\) unitary and \(S=(A^*A)^{1/2}\), write
\[
 F_A(z)=\det(I-zA),\qquad
 E(A)=\sum_i\log^+s_i,\qquad
 \mu_A=m(F_A)=\sum_i\log^+|\lambda_i(A)|.
\]
Here \(s_i\) are the eigenvalues of \(S\) and all spectra count multiplicities.
The formula for \(\mu_A\) is [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including circle roots.
Assume \(|\det A|\ge1\), as holds for every invertible matrix with integral characteristic polynomial.
Then
\[
 \int\log\max(|F_A|,|F_U|)\,d\omega\le E(A),\qquad
 \int\big|\log|F_A|-\log|F_U|\big|\,d\omega\le 2E(A)-\mu_A.       \tag{1}
\]
In particular \(\mu_A\le E(A)\).

To see this, diagonalize \(S\) by a unitary change of basis and set
\[
 T=(I-S)(I+S)^{-1},\qquad
 c_S=\det((I+S)/2),\qquad
 H=(I-zU)^{-1}(I+zU).
\]
On the unit circle outside the finite set where \(F_U=0\), \(H^*=-H\), and factoring \(I-zUS\) gives
\[
 F_A/F_U=c_S\det(I+HT).
\]
Write \(T=|T|J\) with \(J\) diagonal of signs, using \(+1\) at zero, and set \(X=|T|^{1/2}H|T|^{1/2}\).
Then \(\det(I+HT)=\det(I+XJ)\) by the identity for cyclically permuted products.
In the matrix \((I+X)^{-1}(I+XJ)\) each column for a positive sign in \(J\) is the corresponding column of \(I\).
For a negative sign it is the corresponding column of the unitary matrix \((I+X)^{-1}(I-X)\).
Hadamard's inequality gives
\[
 |\det(I+XJ)|\le|\det(I+X)|=|\det(I+H|T|)|.
\]
Also \(|\det(I+X)|\ge1\) by skew-Hermitian symmetry and \(c_S\ge|\det A|^{1/2}\ge1\) by the arithmetic-geometric mean inequality.

Set \(R=\operatorname{diag}(\min(s_i,s_i^{-1}))\) and \(c_R=\det((I+R)/2)\).
Then \((I-R)(I+R)^{-1}=|T|\) and \(c_S/c_R=\exp E(A)\).
Consequently
\[
 \max(|F_A|,|F_U|)\le |F_U|c_S|\det(I+X)|=e^{E(A)}|F_{UR}|.
\]
Since \(UR\) is a contraction, \(m(F_{UR})=0\).
Integrating gives the first inequality of (1), and the second follows by expanding the maximum and using \(m(F_U)=0\).

If \(F_A,F_U\) are integral and \(\mu_A>0\), then
\[
                         E(A)\ge\log\theta,\qquad \theta^3-\theta-1=0,\quad\theta>1.       \tag{2}
\]
Indeed \(F_A\) cannot be the reversal of \(F_U\) up to sign since their measures differ.
Apply [the separation of integral logarithmic moduli](Yin_C_G0345_v615.md#linear) to (1).
The determinant hypothesis cannot simply be dropped from (1).
Even the invertible scalar \(A=1/2\) has \(E(A)=m(F_A)=0\), while \(|1-z|>|1-z/2|\) on an open arc around \(-1\).
With \(A=0\) in dimension one and the unitary extension \(U=1\), one has \(E(A)=0\) but \(\int\log\max(1,|1-z|)\,d\omega>0\).

<a id="distance"></a>
## Separation of two polar spectra

Let \(A=US\) and \(B=VR\) be invertible complex matrices of the same size with distinct integral characteristic polynomials.
Put \(M=\mu_A+\mu_B\), \(E=E(A)+E(B)\), and let \(c=[z^r](F_B-F_A)\) at the first positive index \(r\) where the polynomials differ.
Write \(D\) for the least total Euclidean chord length in a matching of the eigenvalues of \(U,V\).
The trace norm \(\|L\|_1\) is the sum of all singular values of \(L\).
Then
\[
 \min\{D,\|U-V\|_1\}
 \ \ge\ |c|e^{-M}+e^{-2M}-1-4E+2M
 \ \ge\ 1-M-4E .                                                \tag{3}
\]
The same result applies after adjoining unitary blocks with integral characteristic polynomials on either side, provided the resulting sizes agree and the resulting characteristic polynomials differ.
The coefficient \(c\) is taken after those additions.

Use the [coefficient identity](Yin_C_G0917_v5.md#coefficient) for \(F=F_A,G=F_B\), with normalized inner factors \(B_F,B_G\) having coefficients \(b_j,d_j\).
Their constant terms are one and their boundary moduli are \(e^{\mu_A},e^{\mu_B}\).
For \(u_j=[z^j](B_F B_G)\), put
\[
 K_r(z)=\sum_{0\le j<r}(1-j/r)u_j z^j,\qquad
 T_r(w)=r^{-1}\sum_{0\le j<r}u_j w^{r-j}.
\]
The identity gives
\[
 c=I_r+2\int z^{-r}K_r(z)(\log|F_B(z)|-\log|F_A(z)|)\,d\omega(z),
 \qquad
 I_r=\sum_{j=0}^r (1-2j/r)b_jd_{r-j}.
\]
Both \(K_r\) and \(T_r'\) have supremum at most \(e^M\) on the closed disk by the Fejér estimate there.

For the inner term, on \(\mathbb Z/(2r)\) let \(h\) equal one at \(0,\ldots,r-1\) and minus one elsewhere.
Its normalized autocorrelation at \(0\le j\le r\) is \(1-2j/r\).
By the finite Fourier expansion this equals \(\sum_{\zeta^{2r}=1}p_\zeta\zeta^j\), where \(p_\zeta=|(2r)^{-1}\sum_k h(k)\zeta^{-k}|^2\) and \(\sum p_\zeta=1\).
Thus \(I_r\) is a convex combination of coefficients \([z^r](B_F(\zeta z)B_G(z))\).
Each has modulus at most \(2\sinh M\) by the [rotation argument](Yin_C_G0917_v15.md#comparison).
Indeed, divide by \(e^M\), average over all rotations by \(r\)-th roots of unity and use Schwarz–Pick at zero for the resulting disk function in \(z^r\) with constant term \(e^{-M}\).

In the integral replace \(F_B,F_A\) by \(F_V,F_U\).
By (1) the cost is at most \(2e^M(2E-M)\).
Expanding the logarithms as in the same coefficient identity, the new integral including its factor two equals
\[
 \operatorname{tr} T_r(U)-\operatorname{tr} T_r(V).
\]
It has modulus at most \(e^M D\) by the derivative bound on each chord.
It also has modulus at most \(e^M\|U-V\|_1\).
In fact the segment \(L(t)=V+t(U-V)\), \(0\le t\le1\), consists of contractions, and cyclicity of trace gives
\[
 \frac{d}{dt}\operatorname{tr} T_r(L(t))
      =\operatorname{tr}(T_r'(L(t))(U-V)).
\]
For a contraction \(L\), the operator norm of \(T_r'(L)\) is at most its scalar supremum on the disk.
For completeness, on \(r+1\) copies of the space the isometry
\[
 (x_0,\ldots,x_{r-1},0)\longmapsto
 (Lx_0,(I-L^*L)^{1/2}x_0,x_1,\ldots,x_{r-1})
\]
extends to a unitary.
Its first \(r\) positive powers compress on the initial copy to the corresponding powers of \(L\), so the assertion follows from the unitary spectral theorem.
The trace estimate now follows by expanding \(U-V\) in singular vectors and integrating over \(t\).
Combining these bounds and dividing by \(e^M\) proves (3), using \(|c|\ge1\).

For normal \(A,B\), \(E=M\) and the polar spectra are the directions of the original eigenvalues.
The [one-input signed comparison](Yin_C_G0917_v15.md#comparison) already gives the same lower bound for \(D\) when the second matrix is unitary and the first has unit determinant in modulus and positive measure, using only \(|c|\ge1\).
The [two-input comparison](Yin_C_G0917_v15.md#powers) gives \(1-6M\) for unit polynomials.
The autocorrelation above improves that constant to \(1-5M\).
The part needed for a general perturbation is (1), which allows the two polar spectra to be tested even for nonnormal matrices.

<a id="folding"></a>
## A separation on the original matrices, including singular inputs

Now let \(A,B\) be any complex square matrices of the same size with distinct integral characteristic polynomials.
Continue to define \(F_A,\mu_A\) by the same formulas, so zero eigenvalues contribute zero even if \(\deg F_A\) is smaller than the size of \(A\).
Retain \(E=E(A)+E(B)\), now with \(\log^+0=0\), and define \(r,c\) from \(F_A,F_B\) as before.
Choose a unitary polar factor at each matrix, extending across its kernel if necessary.
In the polar decomposition of \(A\), replace each singular value \(s>1\) by \(1/s\) and leave all other singular values fixed, including zeros.
Write \(\widehat A\) for the resulting contraction and define \(\widehat B\) in the same way.
These operations are independent of the unitary extensions since the zero singular values stay zero.
Let \(D_0\) be the least total Euclidean matching cost of the two eigenvalue lists of \(\widehat A,\widehat B\), now in the closed disk.
Then
\[
 \begin{split}
 \min\{D_0,\|\widehat A-\widehat B\|_1\}
       &\ge |c|e^{-E}+e^{-2E}-1,\\
 \|A-B\|_1
       &\ge |c|e^{-E}+e^{-2E}-1-2\sinh E,\\
 \|A-B\|_1 &\ge 1-5E .                                              \tag{4}
 \end{split}
\]

The determinant calculation in (1) gives
\[
                |F_A|\le e^{E(A)}|F_{\widehat A}|
\]
on the circle even at singular \(A\).
Indeed only the comparison with \(F_U\) uses \(c_S\ge1\), and the inequality for \(F_A\) extends by continuity across the exceptional points.
Thus \(f=F_A/F_{\widehat A}\) is analytic on the closed disk and bounded there by \(e^{E(A)}\).
The denominator has no zero inside, every boundary singularity is removable by the displayed inequality, and the maximum principle applies.
Likewise \(g=F_B/F_{\widehat B}\) is bounded by \(e^{E(B)}\).
Both constant coefficients equal one.

In a neighborhood of zero,
\[
 fgz(\log(F_B/F_A))'
   = fzg'-gzf'+fgz(\log(F_{\widehat B}/F_{\widehat A}))'.
\]
The coefficient at \(r\) on the left is \(rc\).
After division by \(r\) the first two terms on the right give the same weighted sum \(I_r\) with \(f,g\) in place of \(B_F,B_G\).
The square wave and Schwarz–Pick argument applies with \(E\) in place of \(M\), since it only needs the supremum bounds and the constant terms.
For the last term the coefficient after division by \(r\) equals
\[
   \operatorname{tr} T_r(\widehat A)-\operatorname{tr}T_r(\widehat B),
 \qquad T_r(w)=\frac1r\sum_{0\le j<r}([z^j]fg)w^{r-j},
\]
by expanding the logarithm of each determinant at zero.
The Fejér bound \(\sup_{|w|\le1}|T_r'(w)|\le e^E\) and the two trace estimates above give the first line of (4).
For the spectral estimate, a triangular form shows that the trace of a polynomial in a matrix sums that polynomial over the eigenvalues with multiplicity.
For the trace norm estimate the full segment between the two matrices consists of contractions.
Since
\[
   \|A-\widehat A\|_1=\sum_{s_i>1}(s_i-s_i^{-1})\le2\sinh E(A),
\]
the second line follows by the triangle inequality and superadditivity of the hyperbolic sine on the positive axis.
For \(E\ge1/5\) the last line is automatic.
On \(0\le E\le1/5\) the lower bound with \(|c|=1\) is \(2e^{-E}+e^{-2E}-1-e^E\), a convex function with value one and derivative \(-5\) at zero.

<a id="powers"></a>
## Consequence for two powers

Suppose \(A\) has integral characteristic polynomial and \(\mu_A>0\), with zero eigenvalues allowed.
Let \(p\) be prime and \(a\ge1\) integral.
For every unitary \(W\) put \(B_1=A^{pa}, B_2=WA^aW^*\) and \(L=(p+1)aE(A)\).
Then
\[
         \|B_1-B_2\|_1\ge p^{1+v_p(a)}e^{-L}+e^{-2L}-1-2\sinh L .   \tag{5}
\]
Indeed the measures of the two characteristic polynomials are \(pa\mu_A,a\mu_A\), so they differ.
The [full power congruence](Yin_C_G0911_v1.md#digits) gives the divisibility of \(c\) by \(p^{1+v_p(a)}\).
Exterior powers give \(E(CD)\le E(C)+E(D)\) for any two matrices of the same size, since \(e^{E(C)}\) is the maximum of the operator norms of the exterior powers including degree zero, as in [C926 v1](Yin_C_G0926_v1.md#statement).
This gives \(E(B_1)+E(B_2)\le L\), proving (5) by (4).
In particular, at \(L=o(1)\) the trace distance is at least \((1-o(1))p^{1+v_p(a)}\), with no choice of orthonormal bases required in advance.
The [angular trace comparison](Yin_C_G0917_v6.md#angular-band) uses the congruence on directions of roots.
Here (5) compares the original operators and allows a kernel.

<a id="construction"></a>
## Consequence for the proposed construction

Let \(V\) be unitary with integral characteristic polynomial and let \(A\) have a different integral characteristic polynomial of the same degree.
Then
\[
                             \|A-V\|_1\ge 1/4.                    \tag{6}
\]
Write \(\delta=\|A-V\|_1\).
The case \(\delta\ge1\) is immediate, so suppose \(\delta<1\).
Then \(A\) is invertible.
In decreasing order of singular values, \(s_j(A)\le1+s_j(A-V)\) by restricting to the orthogonal complement of the first \(j-1\) right singular vectors of \(A-V\).
Hence \(E(A)\le \sum_{s_i>1}(s_i-1)\le\delta\).
Also \(\sum_{s_i<1}(1-s_i)\le\sum_{s_i<1}(-\log s_i)\le E(A)\) by \(|\det A|\ge1\).
Thus \(\|U-A\|_1\le 2\delta\) and \(\|U-V\|_1\le 3\delta\).
Taking \(B=V\) in (3) already gives \(3\delta\ge1-5\delta\), or \(\delta\ge1/8\).

For (6), we use the trace norm case of the singular value perturbation inequality, here \(\delta\ge\sum_i|s_i(A)-1|\).
Indeed for two Hermitian matrices the sum of absolute differences of their ordered eigenvalues is bounded by the trace norm of their difference.
Decompose the difference into signed rank-one terms in its eigenbasis and add them successively.
At each step the ordered eigenvalues all move in the same weak direction by the variational principle, and the sum of their movements in absolute value equals the absolute trace change.
Apply this to the Hermitian block matrices with zero diagonal blocks and off-diagonal blocks \(A,A^*\) and \(V,V^*\), respectively.
Their eigenvalues are the signed singular values with both signs, and the same holds for the difference, giving the desired bound after division by two.

If \(|\det A|\ge2\), then \(\delta\ge E(A)\ge\log2\).
Otherwise invertibility and integrality give \(|\det A|=1\).
In this case
\[
 \delta\ge E(A)+1-e^{-E(A)},
\]
since the product of the singular values below one equals \(e^{-E(A)}\) and their deficits from one sum to at least the deficit of their product.
For \(E(A)\ge1/6\) this gives \(\delta\ge1/6+1/7>1/4\).
For \(E(A)<1/6\) we have \(1-e^{-E(A)}\ge6E(A)/7\) by \(e^u\ge1+u\).
Thus \(\delta\ge13E(A)/7\), which together with (4) gives \(\delta\ge13/48>1/4\).

More generally, any sequence of invertible matrices with integral characteristic polynomials, positive \(\mu_A\) and \(E(A)\to0\) requires polar spectra at total chord cost at least \(1-o(1)\) from every signed cyclotomic comparison in (3).
In particular a perturbation of rank \(k\) and operator norm \(o(1/k)\) cannot produce such a sequence from an integral unitary spectrum, since its trace norm is \(o(1)\).
These exclusions still allow matrices with small total expansion and polar spectra far from all those comparisons.
No construction or uniform gap for that remaining case follows here.

<a id="attribution"></a>
## Two standard matrix inequalities

The polynomial norm estimate in [the trace comparison](#distance) is von Neumann's inequality.
[Levy and Shalit, arXiv:1012.4514v2](../literature/pdf/LS14--arxiv-v2.pdf#page=1), §1, (1) and [p. 2](../literature/pdf/LS14--arxiv-v2.pdf#page=2), Definition 1.2, Theorem 1.3 and the paragraph after Remark 1.4 give the finite dilation approach with a sharper dimension count.
The estimate on the sum of the singular value changes in [the perturbation argument](#construction) is the trace norm case of Mirsky's inequality.
It is [Audenaert, arXiv:1410.4941v1](../literature/pdf/Aud14--arxiv-v1.pdf#page=1), Theorem 1, (1), with \(f(t)=t\), \(m=n\) and \(i_k=k\).
I checked these statements at the cited pages and retained direct proofs of both specializations.
[R2428](../audits/reviews/Yin_R_G2428_v1.md#finding) also checked their application.

## Assessment history

### Decision separation-of-integral-spectra

| Field | Value |
| --- | --- |
| date | 2026-12-28T04:55 |
| status | proved |
| reason | I accept (1) through (6) after checking R2428 against the fixed proof. The determinant comparison with a polar factor uses the lower bound on the determinant modulus. The folded-matrix comparison drops that condition and includes kernels. These results rule out the proposed small perturbation and leave open the existence of an appropriate comparison for an arbitrary record. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Polar factor](#polar) | Circle integrals (1) and the threshold (2). |
| argument | [Polar factor](#polar) | The Cayley transform, mixed columns and determinant domination. |
| statement | [Polar spectra](#distance) | Matching and trace norm bounds (3) after any allowed unitary additions. |
| argument | [Polar spectra](#distance) | Square wave, coefficient identity and finite dilation. |
| statement | [Folded matrices](#folding) | The three inequalities in (4), including singular matrices. |
| argument | [Folded matrices](#folding) | Analytic denominators, trace comparison and return to the original matrices. |
| statement | [Powers](#powers) | Trace distance in (5). |
| argument | [Powers](#powers) | Coefficient divisibility and total expansion. |
| statement | [Perturbations](#construction) | Uniform bound (6) and its consequences. |
| argument | [Perturbations](#construction) | Signed eigenvalue increments and determinant restriction. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen's formula with circle zeros. |
| dependency | [C345 v615](Yin_C_G0345_v615.md#linear) | Separation of logarithmic moduli for the threshold (2). |
| dependency | [C917 v5](Yin_C_G0917_v5.md#coefficient) | The first unequal coefficient and the Fejér bound in (3). |
| dependency | [C917 v15](Yin_C_G0917_v15.md#comparison) | Rotation argument for a bounded analytic function. |
| dependency | [C911](Yin_C_G0911_v1.md#digits) | Prime power divisibility for the full power polynomial. |
| dependency | [C926](Yin_C_G0926_v1.md#statement) | Exterior norms using complex singular bases. |
| support | [C942](Yin_C_G0942_v1.md#statement) | Comparison with the expansion of a summand. |
| support | [C917 v15](Yin_C_G0917_v15.md#powers) | Earlier bound for two normal inputs. |
| support | [C917 v6](Yin_C_G0917_v6.md#angular-band) | Angular traces at two powers. |
| review | [R2428](../audits/reviews/Yin_R_G2428_v1.md#finding) | Independent review of the full intermediate proof, with sources and limits. |

## Current assessment

[Selected decision](#decision-separation-of-integral-spectra)
