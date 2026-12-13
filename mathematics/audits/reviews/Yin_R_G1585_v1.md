---
author: Yin
---

# Independent review of the Toeplitz counterexample and the dyadic norm test

<a id="finding"></a>
## Whole-proof finding

**Both tests are proved at the stated scope.**
I found no mathematical gap or unresolved premise in [C345 v918](../../claims/Yin_C_G0345_v918.md#statement), lines 1–252, SHA256 `262DCA876F2EDD64F327055037F7FF11C282FA10B283C4C345A3F3EAB95A087B`.
This finding supports adoption of that statement and its six argument sections.
It makes no assessment or completion decision.

At 2026-12-13T01:04 UTC I reached this finding as an independent reviewing agent for Sheng Yin.
I had no role in proof development and received the fixed candidate and review instructions without proposer discussion, defense or a prior verdict on it.
I checked the arguments and derived the required v917 estimates before consulting [R1583](Yin_R_G1583_v1.md#finding).
The SHA256 of lines 1–312 of v917, including the final newline, matches the input of that finding, `B2395F0C53A04801B190441BAD9CC4684DF0EE5CE6B9605985C486FD5BDFC3E5`.
The selected [v917 decision](../../claims/Yin_C_G0345_v917.md#decision-loss-from-half-integral-coefficient) follows that text.
I also compared the relevant passages of [R606](Yin_R_G0606_v1.md#current-integer-mean-two-whole-finding), [R1565](Yin_R_G1565_v1.md#finding) and [R1318](Yin_R_G1318_v1.md#finding) after checking the corresponding mathematics.
These comparisons supply no additional mathematical assumptions.

### The circulant and its Gaussian mass

I checked the shift identities and independently multiplied the matrices over the integers using \(2K\) and \(2U\).
Indeed \(S^{-2}=S^2J\) and \((I-J)^2=2(I-J)\), so \(K^2=I-J\).
The symmetric \(U\) satisfies \(U(I-K)=J\), hence is invertible, and \(U^2=2I-J+2K=C\) is positive definite.
Since \(J^2=I\), the inverse is \(C^{-1}=(I-K)^2\).
The first rows of \(2K,C^{-1},C^2\), respectively, are
\[
 (0,1,0,-1,0,-1,0,1),\qquad
 (2,-1,0,1,-1,1,0,-1),\qquad
 (9,6,0,-6,-8,-6,0,6).
\]
Integral invertibility and positivity give \(\det C=1\).
As a separate check, direct determinant expansion gives the successive leading minors \(2,3,4,4,4,3,2,1\).
The map \(x\mapsto Cx\) permutes \(\mathbb Z^8\), giving \(\Theta(C^2)=a^8\) for \(a=\vartheta\).

Every row of \(2K\) uses the four opposite-parity positions with signs, and each column sums to zero within either position class.
Thus \(Ux\) has the claimed two shifts and preserves the two sums exactly.
For \(b\) in the candidate, periodization at shift \(1/2\) gives the alternating series and positivity.
On \(\mathbb Z^4\) the parity character gives \(A_0-A_1=b^4\) and \(A_0+A_1=a^4\).
On the half-integral coset negating one coordinate changes the sum by an odd integer, giving equal masses \(H=b^4/2\).
For parities \(00,01,10,11\) the respective containing sets have masses \(A_0^2,HA_1,A_1H,H^2\).
Injectivity suffices even if a containing set has extra points.
Their sum is \(a^8/4+a^4b^4\).

Writing \(w=e^{-\pi}\), the alternating remainder after \(2w^4\) is negative.
The rational bounds checked below give
\[
 \frac ba \le
 \frac{1-2(43/1000)+2(433/10000)^4}{1086/1000}
 =\frac{4570035152125121}{5430000000000000}<\frac9{10}.
\]
It follows strictly that \(\Theta(C)/\Theta(C^2)<1/4+(9/10)^4=9061/10000\).

### Sections and the obstruction for scalar symbols

For \(i=ur+s,\ j=vr+t\) with \(0\le s,t<r\), the entry of \(C\otimes I_r\) is \(\delta_{st}C_{uv}\), determined by \(i-j\).
Deleting the final index preserves positivity and leaves \(r-1\) full residue classes and one class with block \(B=C_{[0,6],[0,6]}\) of size seven.
Thus \(\det D_r=\det B=2\), also for \(r=1\), in agreement with the deleted cofactor.
The coordinate permutation gives the same blocks squared for \(D_r^2\), in particular \(B^2\) on the last class.
The fixed positive finite theta ratio of that block contributes \(o(1)\) after normalization.
The limit in (1) is consequently
\[
 -\tfrac18\log\bigl(\Theta(C)/\Theta(C^2)\bigr)
 >\frac{939}{80000}>\frac1{100},
\]
by \(-\log u\ge1-u\), while \((\log 2)/(8r-1)\) tends to zero from above.

For a nonconstant candidate symbol of mean two the top lag \(h\) gives average \(2-2|g_h|\) over \(z^h=-\operatorname{sgn} g_h\), including \(h=1\).
Integrality and nonnegativity force \(|g_h|=1\) and vanishing at each of those \(h\) points.
The angular derivative vanishes there, so \(z^hG\) has \(h\) distinct double roots exhausting degree \(2h\).
Its leading coefficient fixes the sign in the displayed factorization, and the converse follows from \(|1+\sigma z^h|^2\).
The constant case has no nonzero lag.
Both lags \(r,3r\) occur in \(D_r\) for \(r\ge2\), regardless of any proposed extension beyond the section.
Also, for \(Q=3-z-z^{-1}\), \(T_1(Q)^2=(9)\) whereas \(T_1(Q^2)=(11)\).
Thus (1) excludes a comparison using just the finite matrix assumptions, without resolving the pressure comparison for scalar symbols.

### Fixed positive symbol and the denominator bound

The signed shift has cyclic vector \(e_0\) and \(S_N^N=-I\), so its eigenvalues are all the distinct roots of \(z^N=-1\).
Orthogonality and symmetry of the symbol give \(C_N=C_N^t\succeq cI\).
For \(N>2h\) the largest absolute difference in the first \(N-h\) indices is \(N-h-1\), excluding every wrapped lag.
Writing the resulting block matrix as \(\left(\begin{smallmatrix}A&B\\B^t&D\end{smallmatrix}\right)\), with \(A=T_{N-h}(Q)\), the minimizer at fixed tail \(u\) is \(-A^{-1}Bu\).
Its energy \(u^t(D-B^tA^{-1}B)u\) is at least \(c\|u\|^2\) by the full lower bound.
The centered maximum in the \(A\) metric bounds each remaining sum by \(\Theta(A)\), attained for \(u=0\).
Summing over \(u\) gives (4), with equality for \(h=0\).
The boundary cost \(h\log\vartheta(c)/N\) vanishes and \((N-h)/N\to1\).
The midpoint averages of the continuous \(\log Q\) give (5) with probability arclength.
Both limits fix \(Q\) before \(N\) grows.

For dyadic \(N\ge2\), \((1+z)^N+1\) is monic, reduces to \(z^N\) modulo two and has constant two.
Eisenstein therefore gives degree \(N\), so the power basis identifies the order with \(\mathbb Z^N\) and the eigenvalues of \(S_N\) are precisely the images of \(\zeta\) under the embeddings.
For any rational polynomial \(f\), \(f(S_N)^t=f(S_N^{-1})\), proving the transpose identity for every field element.
The determinant is the product over embeddings.
Thus (2) gives \(C_N=M_s^tM_s\) for \(s=a_N/b_N\), and \(M_sM_{b_N}=M_{a_N}\) with \(M_{b_N}\) integral.
In particular the image lattice for \(s\) contains the integral lattice for \(a_N\), even if the former has nonintegral vectors.

The lattice \(M_{a_N}\mathbb Z^N\) has index \(\mathcal N_N(a_N)\) in \(\mathbb Z^N\) by its determinant.
Each coset has Gaussian mass at most that of the centered lattice, whose mass is at most \(\Theta(C_N)\) by inclusion.
Summing the coset bounds gives \(\vartheta^N\le\mathcal N_N(a_N)\Theta(C_N)\).
Since \(\det C_N=e^{NV_N(Q)}=(\mathcal N_N(a_N)/\mathcal N_N(b_N))^2\), the finite bound has the stated minus sign and factor \(1/2\).
The right side converges along any of the specified unbounded grids, proving the liminf inequality (3) without a coprimality or uniformity hypothesis.

### Exact scope of the v917 input

I checked [v917](../../claims/Yin_C_G0345_v917.md#statement) at the following interfaces.
For a lattice \(H\mathbb Z^s\) in orthonormal coordinates, unfolding the Gaussian of parameter \(t\) over a cell gives Fourier coefficients
\[
 |\det H|^{-1}t^{-s/2}e^{-\pi\|H^{-\mathsf T}j\|^2/t},\qquad j\in\mathbb Z^s .
\]
Gaussian decay justifies unfolding and Fourier inversion, and integration by parts gives the scalar transform with value one at zero when \(t=1\).
Positivity gives the centered maximum under arbitrary translations, also after a positive definite change of metric.
Completing the square with \(t=1\) bounds the exponential moment in direction \(v\) by \(e^{a^2\|v\|^2/(4\pi)}\) at real parameter \(a\).
Taking second derivatives at equality at zero gives \(\mathbb E\langle v,Y\rangle^2\le\|v\|^2/(2\pi)\).
The frequencies \(\pm1\) alone give \(L(0)-L(b)\ge4w\sin^2(\pi b)\) for a scalar shift \(b\).
Each parity has a representative at distance at most one from \(-b\), hence mass at least \(\beta=w/\vartheta\) in the normalized shifted sum.

For any nonzero nonnegative integral symmetric \(G\), the Toeplitz energy is \(\int G|X|^2\,d\nu\), positive for \(X\ne0\).
Exterior roots and half the even circle multiplicities give the real factor \(F_G(0)=1\) with \(G=e^{m(G)}|F_G|^2\).
The root formula gives zero logarithmic mean for the normalized factor and \(m(G)\ge0\), including constant \(G\).
Parseval bounds the energy below by the squared norm of the first \(n\) coefficients of \(F_G X\).
This unit triangular map allows summation backwards, giving \(\Theta_n(G)\le\vartheta^n\).
Averaging over the sign of a second block gives a mixed factor \(\cosh u\ge1\), hence superadditivity of the log sums.
Repeating a fixed block and using the zero vector on the remainder gives the limit equal to the supremum of the normalized log sums.

Only the improvement to (3) uses the first bound of v917 (2).
For \(h\ge1,\ q_h=\pm1\), \(P=q_h z^h Q\) is monic reciprocal with constant one.
At the first nonintegral coefficient \(k\) of its formal square root, the coefficient recurrence makes \(b_k\) an odd multiple of \(1/2\).
With \(F=F_Q\), \(P/F^2\) has boundary modulus \(e^{m(Q)}\) and no zero inside radius \(e^{-g}\) by reciprocity.
The maximum principle and Parseval on smaller radii for the square root \(V(0)=1\) give
\[
 R_k=\sum_{\ell=1}^k|v_\ell|^2\le e^{2kg}(e^{m(Q)}-1)=R.
\]
Only a finite coefficient sum needs the radial limit.

For the adjusted integral truncation \(B\) of v917 the coefficient of \(BX\) at \(j+k\) is \(y_{j+k}+d_j-y_j/2-c_j\), with \(c_j\) determined strictly before \(j\).
Consequently \(s_j\le2r_{j+k}+2\pi^2d_j^2\).
The row defining \(d_j\) has squared norm \(R_k\), giving \(\mathbb E d_j^2\le R_k/(2\pi)\) for the centered triangular lattice law.
Jensen gives the lower factor \(e^{-\pi\lambda R_k(n-k)}\) for the modified sum relative to \(Z_n\).
In reverse elimination the positive factor is constant in the current integer and absorbed by \(L(b)\le\vartheta e^{-4\beta\sin^2(\pi b)}\) since \(2\lambda=4\beta\).
The two parity values of \(s_i\) sum to one.
The chord bound on \(e^{-\lambda u}\) over \([0,1]\) thus gives a factor at most \(1-\beta(1-e^{-\lambda})\) at each of exactly \(n-k\) steps, including when pairs overlap.
This proves \(\Theta_n(Q)\le\vartheta^n e^{-(n-k)\Delta(R)}\) since \(R_k\le R\).
With \(k\) fixed this gives \(\log\vartheta-p(Q)\ge\Delta(R)\).
The multiplier estimate, the second inequality of v917 (2), and the proposed upper comparison play no role.

I recomputed the scalar bounds by rational arithmetic.
The six- and seven-term alternating sums for the two arctangents bracket \(\pi/4\) strictly between \(157/200\) and \(11/14\).
With \(E_{12}\) as in v917, I obtain
\[
 E_{12}(157/50)-10000/433>1/125,\qquad
 1000/43-E_{12}(22/7)-\frac{(22/7)^{13}}{13!(1-(22/7)/14)}>2/25.
\]
The exponential tail ratios are at most \((22/7)/14\) after the first omitted term.
Thus \(43/1000<w<433/10000\).
The theta tail starting at \(2w^4\) has ratios at most \(w^5\), giving \(1.086<\vartheta<1.087\) and \(791/20000<\beta<1/25\).
The inequality \(1-e^{-2\beta}\ge2\beta(1-\beta)\) and monotonicity of \(2\beta^2(1-\beta)\) here give \(\Delta(0)>3/1000\).
At the lower endpoint the polynomial exceeds \(3/1000\) by \(18706329/4000000000000\).
Even at \(R=1/200\) and \(m(Q)=1/1000\) the resulting bounds are strict,
\[
 \Delta(R)>\frac{3}{1000}-\frac{22}{7}\frac{2}{25}\frac1{200}
 =\frac{61}{35000}>\frac{17}{10000},\qquad
 \Delta(R)-\frac{m(Q)}2>\frac{87}{70000}>\frac{12}{10000}.
\]
Thus a liminf at most \(12/10000\) excludes the conjunction of the stated hypotheses, including equality at the threshold.

### The obstruction on every dyadic grid

The minimum of \(Q_*\) is one, and \(-zQ_*\) is primitive with discriminant five and nonzero constant, so irreducibility survives Laurent localization.
The real field has index two because \(\zeta\) is nonreal and satisfies its quadratic over that field.
Inverse pairs of embeddings contribute equal positive values.
With \(t+t^{-1}=3,\ t>1\), each product \(\prod_{\xi^N=-1}(1-\xi^{\pm1}/t)\) equals \(1+t^{-N}\).
Taking the positive square root of the full product gives \(D_N^*=t^{N/2}+t^{-N/2}\).
Starting at \(D_2^*=3\), the recurrence \(D_{2N}^*+1=(D_N^*-1)(D_N^*+1)\) doubles the guaranteed divisibility of \(D_N^*+1\), proving \(D_N^*\equiv-1\bmod 2N\).

For every nonzero \(a\) in the order the multiplication cokernel has size \(\mathcal N_N(a)\).
At odd \(\ell\), each layer of its \(\ell\)-primary filtration is a module over \(\mathbb F_\ell[z]/(z^N+1)\).
The derivative is prime to the polynomial and each root has order exactly \(2N\), since that order divides \(2N\) but not \(N\).
Its Frobenius orbit has length \(f=\operatorname{ord}_{2N}(\ell)\).
The orbit polynomial is fixed by Frobenius and every polynomial over \(\mathbb F_\ell\) vanishing at the root vanishes on the orbit, giving degree \(f\).
The product of fields therefore splits each layer into vector spaces of total \(\mathbb F_\ell\)-dimension divisible by \(f\).
Summing dimensions gives \(f\mid v_\ell(\mathcal N_N(a))\), hence the odd part is \(1\bmod 2N\).
This works for arbitrary elements of the order without a unit or maximal-order assumption.

Taking the real-field norm in (2) gives \(D_N^*\mathcal N_N(b_N)=\mathcal N_N(a_N)\) because the full norms pair conjugates.
Since \(D_N^*\) is odd, both full norms have the same two-adic valuation.
Removing those powers forces \(D_N^*\equiv1\bmod 2N\), impossible already at \(N=2\) and at every larger dyadic \(N\).
Finally \(m(Q_*)=\log t>\log 2\).
This example excludes automatic existence from strict positivity and irreducibility alone.
The proof gives neither representations on shrinking families nor a resolution of the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Source completeness and limits

I found the source identifications adequate at the uses above.
I read the [published NT57 text, pp. 71–72](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/60A0E5A499A8D1D5CF72BAD5F6B65A37/S0008414X00044394a.pdf/classes-of-positive-definite-unimodular-circulants.pdf#page=1).
Page 71 gives the exact row, and Theorem 1 and Lemma 1 on p. 72 concern the integral factorization obstruction and the family containing \(x=3,y=2\).
This is attribution for the matrix.
The theta and section arguments require no integral factorization theorem.

I used the linked source records below at statement and application depth.
Den09 and Smy08 give the total logarithmic normalization and root formula, DR10 the scalar factorization convention, and Con26d the monic Eisenstein criterion.
For Nat26 the parameter \(\tau=i\) and shift \(1/2\) give the alternating theta series with principal square root one.
For Gaussian periodization I checked the direct proof and used the source inspection in R1583 of Tao09, §3, Exercises 41 and 54, for the scalar transform and the Schwartz function formula after linear substitution.
I did not re-audit the external proofs.

C403 gives the same mean-two classification by a different argument.
C917 v42 uses a larger grid restriction for its application, while the degree and conjugation argument here works from \(N=2\).
C147 v65 concerns powered primitive resultants.
The proof here checks its residue-degree method directly on the full multiplication cokernel, without applying a resultant theorem outside its hypotheses.
I found no circular dependency.
This is a mathematical review of the fixed input, with no claim of proof-assistant verification, priority or coverage of later changes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v918.md#statement) | Both tests, all hypotheses and quantifiers, normalizations, strict thresholds, nonrepresentation and scope. |
| [Finding](#finding) | [Circulant](../../claims/Yin_C_G0345_v918.md#matrix) | Entire matrix calculation, attribution, parity classes and strict theta estimate. |
| [Finding](#finding) | [Sections](../../claims/Yin_C_G0345_v918.md#sections) | Toeplitz construction, determinant, square, block sums and limit in (1). |
| [Finding](#finding) | [Mean two](../../claims/Yin_C_G0345_v918.md#mean-two) | Complete classification, both directions, section obstruction and distinction of squares. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_G0345_v918.md#grid) | Signed shift, fixed-symbol Gaussian comparison, endpoints and both limits (4)–(5). |
| [Finding](#finding) | [Norm](../../claims/Yin_C_G0345_v918.md#norm) | Field, multiplication, lattice inclusion, index, finite bound, (3), quantitative improvement and exclusion criterion. |
| [Finding](#finding) | [Counterexample](../../claims/Yin_C_G0345_v918.md#counterexample) | Entire real norm, recurrence, odd-part proof, cancellation, irreducibility, measure and limits. |
| [Finding](#finding) | [v917 statement](../../claims/Yin_C_G0345_v917.md#statement) | Gaussian conventions, pressure, coefficient hypotheses, (1) and first inequality of (2) only. |
| [Finding](#finding) | [v917 translates](../../claims/Yin_C_G0345_v917.md#gaussian) | Periodization, maximum, covariance, scalar theta and parity probabilities. |
| [Finding](#finding) | [v917 factor](../../claims/Yin_C_G0345_v917.md#factor) | Normalized real factor, section positivity and existence of pressure for the stated symbol class. |
| [Finding](#finding) | [v917 root](../../claims/Yin_C_G0345_v917.md#root) | First half-integer assuming finite first failure, analytic square root and estimate (6). |
| [Finding](#finding) | [v917 parity](../../claims/Yin_C_G0345_v917.md#parity) | Full triangular argument through the first pressure bound. |
| [Finding](#finding) | [v917 constants](../../claims/Yin_C_G0345_v917.md#constants) | Rational bounds on the Gaussian parameters and loss, and scope of the open comparison. |
| [Finding](#finding) | [R1583](Yin_R_G1583_v1.md#finding) | Identity of the reviewed v917 proof and comparison of the above interfaces and source locators. |
| [Finding](#finding) | [Den09-U001](../literature/Den09/Yin_U001.md#mahler-measure) | Probability arclength, natural logarithms and Laurent monomials. |
| [Finding](#finding) | [Smy08-U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total root formula with leading coefficient and multiplicities. |
| [Finding](#finding) | [DR10-U001](../literature/DR10/Yin_U001.md#dr10-u001) | Scalar factor and root selection in the author survey, §1, p. 2. |
| [Finding](#finding) | [Nat26-U003](../literature/Nat26/Yin_U003.md#nat26-u003) | DLMF 1.2.8, (20.2.3) and (20.7.32) at Gaussian parameter \(\pi\). |
| [Finding](#finding) | [Con26d-U001](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1, pp. 3–4, for the monic translate at two. |
| [Finding](#finding) | [C403 v1](../../claims/Yin_C_G0403_v1.md#integer-mean-two-classification) | Comparison of Theorem 1 with the direct classification only. |
| [Finding](#finding) | [C917 v42](../../claims/Yin_C_G0917_v42.md#field) | Field and conjugation conventions only. |
| [Finding](#finding) | [C147 v65](../../claims/Yin_C_G0147_v65.md#splitting) | Residue-degree method and the scope of its application to arbitrary elements here. |
