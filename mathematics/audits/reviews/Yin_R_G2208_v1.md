---
author: Yin
---

# Rank and singular expansion at the first squaring in C926 v58

## Finding

**I found no gap in (1) or (2), the auxiliary identities, the cyclotomic example or the conditional application to strict records.**
At the first square under the stated degree and nontorsion hypotheses, \(\operatorname{rank}(U+I)\ge d/4\) and every unimodular integral basis gives total singular expansion at least \(d(\log 2)/8\).
The argument leaves open the strict upper estimate needed for a contradiction on shrinking records.

I completed this independent review for Sheng Yin at 2026-12-26T18:21 UTC.
I worked in a separate Codex context and took no part in proof development or repair.
I checked the entire 20,052-byte working candidate [C926 v58](../../claims/Yin_C_G0926_v58.md#statement), SHA-256 `ED9B81A48E596E382A382116B19D1488F0232DA5C9ED858E6F828DAC5C0F2D50`.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs, with assessment histories excluded.
Only then did I check the applicable selections, source evidence and prior findings at the interfaces below.
I received no proposer discussion or defense and used no earlier conclusion to settle the new rank estimate.
This finding covers the fixed mathematics and its inputs at the stated scopes, without adopting a Claim assessment or reviewing Task completion.

### Orders, signs and Taylor endpoints

Irreducibility and positive measure exclude every torsion root, so inversion pairs the simple roots without fixed points.
The equality of degrees makes \(\mathbb Q(\alpha^2)=\mathbb Q(\alpha)\), giving \(d\) distinct squared conjugates and the monic integral minimal polynomial \(Q\).
Its constant term is one, inversion preserves its roots and \(m(Q)=2m(P)>m(P)\), so the two irreducibles are coprime.
The ring injection \(u_Q\mapsto u_P^2\) intertwines inversion by substitution.
The matrix product uses the separate identification of equal coefficient indices.
The unit inverse from \(F=1+zH_F\) is integral, and \(J_{d-1}\) acts by inversion of the generator followed by multiplication by \(u_F^{d-1}\).
Thus \(JUJ=A^dB^{-d}\) and conjugating this last product by \(A^{-d}\) gives \(B^{-d}A^d=U^{-1}\), with \((A^{-d}J)^2=I\).

Even degree gives \(P(z)P(-z)=Q(z^2)\), so reduction modulo two and injectivity of substitution by \(z^2\) give \(P\equiv Q\).
The column companions coincide modulo two, and their inverses are integral, so \(U\equiv I\bmod 2\).
For \(a=2^j\), the full root lists give modulus \(2^{j+1}\) by the coefficient contraction in C911 v1 (3).
For \(j\ge1\), let \(U_j\) denote the analogous product for the full lists at exponents \(2^j\) and \(2^{j+1}\).
Then \(U_j\equiv I\bmod 4\), so \((U_j+I)/2\) is the identity modulo two even if later powers lose degree as algebraic numbers.
At the first square, the congruence modulo two guarantees integrality of the half-sum and leaves its rank undetermined.

In \(z^df=Fg+v\), coefficients in degrees \(0,\ldots,d-1\) give \(v=-L_Fg\).
In degree \(d+i\) the multiplier of \(g_j\) is zero for \(j<i\), one for \(j=i\), and \(F_{j-i}\) for \(j>i\).
In particular degree \(d\) starts the high block and degree \(2d-1\) gives \(f_{d-1}=g_{d-1}\).
This gives \(C_F^d=-L_F(L_F^{\mathsf T})^{-1}\).
Commutation of the truncated products gives \((L_P^{\mathsf T})^{-1}L_Q^{\mathsf T}=(L_QL_P^{-1})^{\mathsf T}=T^{\mathsf T}\), verifying both signs of (3) and the ranks there.

I checked the skew determinant of C917 v171 (1) directly.
Write \(w_x=Q(x)/P'(x)\) and \(Q/P=1+\sum_x w_x/(z-x)\).
At index zero \(Q(0)/P(0)=1\) cancels the scalar one and gives \(\sum_x w_x/x=0\).
For \(n>0\), expansion at zero and reciprocity at infinity give \(a_n=-\sum_x w_x x^{-n-1}=\sum_x w_x x^{n-1}\).
Hence for \(M_{xi}=x^i,\ H_{xi}=x^{-i}\), \(0\le i<d\),
\[
 \frac{T-T^{\mathsf T}}2=M^{\mathsf T}\operatorname{diag}\big(w_x/(2x)\big)H .
\]
This covers both corner coefficients of index \(d-1\) and the zero diagonal.
Inversion permutes the rows of \(M\) to give \(H\), so \(\lvert\det M\det H\rvert=\prod_x\lvert P'(x)\rvert\).
Since \(\lvert\prod_x x\rvert=1\), the absolute determinant is \(\lvert\operatorname{Res}(P,Q)\rvert/2^d\).
Real skew symmetry and nonsingularity give positive sign.
Removing the factor \(1/2\) in all \(d\) columns and the unimodular factors in (3) gives exactly (4).

### Short support and arithmetic degree

Under \(4r<d\), rational dependence of the first \(r+1\) columns gives the stated \(b\).
For \(c=Tb=-T^{\mathsf T}b\), lower triangularity gives \(\operatorname{ord}_0c=h,\ c_h=b_h\), while upper triangularity gives \(\deg c=s,\ c_s=-b_s\).
These endpoint values force \(h<s\), excluding every monomial, even a nonzero constant.
For \(0\le i\le s\) the transpose equation reads \(c_{s-i}=-\sum_{j=0}^i a_j b_{s-i+j}\), since \(b\) vanishes above \(s\).
Thus the reversed congruence includes \(i=s\), and \(s<d\) gives the forward congruence to the same precision.
The resulting zero coefficients through degree \(s\) include the middle coefficient of the \(J_{2s}\)-invariant expression in (6).
Reflection accounts for every higher degree.

The common divisor has order exactly \(h\).
The reversal \(J_gD\) has degree \(g-h\) and constant coefficient one, so cancellation of \(D J_gD\) in the polynomial ring is valid.
The reduced pair has equal nonzero constants and opposite leading coefficients, forcing \(\ell>0\).
Coprimality gives \(b_\circ\mid J_\ell b_\circ\), equality of degrees gives proportionality, and the involution and (6) give the two opposite signs in (7).
Dividing the polynomial difference in (5) by \(D=z^hD_1\) leaves divisibility by \(z^{d-h}\) because \(D_1(0)\ne0\).
The coefficient \(2\operatorname{lc}(b_\circ)\) in degree \(d+\ell\) is nonzero.
Consequently \(n=d-h,\ w=\ell+h=s-g+h\le s\), and \(n-w=d-h-w\ge d-2r>0\).
Reversing in length \(n+w+1\) removes \(z^n\) and gives \(N=\epsilon J_wW\) of degree at most \(w\), including when \(W(0)=0\).

At a root \(x\) of \(P\) and \(y=x^2\) of \(Q\), both minimal degrees are \(d>\ell\).
Thus neither \(b_\circ(x)\) nor \(c_\circ(y)\) vanishes.
Coprimality and the opposite signs in (8) and (9) give \(N(x)=x^nW(x)\ne0\) and \(N(y)=-y^nW(y)\ne0\).
Hence \(L=N/W\) satisfies \(L(x^2)=-L(x)^2\) at all \(d\) distinct roots of \(P\).
The cleared polynomial \(N(z^2)W(z)^2+N(z)^2W(z^2)\) has degree at most \(4w\le4r<d\), so it vanishes identically.
The strict inequality is essential to this deduction and is used only under the contradiction hypothesis.
The resulting identity \(L(z^2)=-L(z)^2\) holds even if the two polynomials share factors.
At every nonzero finite point the squaring map is unramified, so \(\operatorname{ord}_{\gamma^2}L=2\operatorname{ord}_\gamma L\).
Iterating along preimages makes the signed order divisible by every power of two, forcing it to vanish.
Thus \(L=\lambda z^e\) with \(\lvert e\rvert\le w\), and \(\lambda=-\lambda^2\ne0\) forces \(\lambda=-1\).
The equality \(x^{n-e}=-1\) contradicts nontorsion since \(n-e\ge n-w>0\).

### Integral bases and the cyclotomic test

For each \(G\in\mathrm{GL}_d(\mathbb Z)\), integrality of \(G^{-1}\) preserves the congruence, and similarity preserves both ranks.
Stack \(X=(V-I)/2\) above \(Y=(V+I)/2\) to form the integral matrix \(Z\).
Fix \(r\) independent rows of \(Y\).
Each subset of these rows extends to a basis using only rows of \(X\), since (4) makes \(X\) nonsingular over \(\mathbb Q\).
This includes the empty subset and, if \(r=d\), the entire bottom basis.
The bottom indices distinguish all \(2^r\) choices even if some row vectors coincide across blocks.
Every resulting maximal minor is a nonzero integer.
Cauchy–Binet counts its square once, and direct addition gives
\[
  Z^{\mathsf T}Z
   =\frac{(V-I)^{\mathsf T}(V-I)+(V+I)^{\mathsf T}(V+I)}4
   =\frac{I+V^{\mathsf T}V}{2}.
\]
Thus the determinant carries \(2^{-d}\) relative to \(\det(I+V^{\mathsf T}V)\).
The inequality \((1+\sigma^2)/2\le\max(1,\sigma^2)\) also holds at \(\sigma=1\).
Multiplying over all singular values and taking natural logarithms gives \(2E(V)\ge r\log 2\) in each of the stated bases.

For \(k=3^j\), every proper divisor of \(3k\) divides \(k\), so the quotient defining \(Q\) selects exactly the primitive roots of order \(3k\).
Negation lifts the primitive roots to order \(6k\), and squaring maps them bijectively back.
Cubing lowers the order to \(2k\), with degree \(\varphi(2k)<2k\) even at \(k=1\).
In the paired basis the second columns of \(A^k,B^k\) are respectively \((-1,1)^{\mathsf T}\) and \((-1,-1)^{\mathsf T}\).
Multiplication gives \(C^{-2}D^2=-CD^{-1}=K=\begin{pmatrix}-1&0\\2&-1\end{pmatrix}\).
Thus \(K+I\) is nonzero of rank one and square zero, while \(\det(K-I)=4\).
The \(k\) blocks give \(\operatorname{rank}(U+I)=k\), \(\lvert\det(U-I)\rvert=4^k\) and \(\chi_U(t)=(t+1)^{2k}\) of measure zero.
The geometric multiplicity of \(-1\) is \(k\) and its algebraic multiplicity is \(2k\).
The trace and determinant of \(K^{\mathsf T}K\) are \(6\) and \(1\), giving singular values \(1+\sqrt2,\sqrt2-1\).
Each block contributes \(2\) to the normalized Gram determinant and \(\log(1+\sqrt2)\) to expansion.
This gives equality in the minor bound at \(G=I\) and strict inequality in the comparison with \(e^{2E(U)}\).
The determinant-one block rescalings, transported back by the same permutation, give expansion at most \(k\log(1+2t^{-2})\to0\) for fixed \(k\).

As an endpoint check within this example, \(Q/P\equiv1+2z^k\bmod z^{2k}\).
For \(0\le h<k\), the pair \(b=z^h(1-z^k),\ c=z^h(1+z^k)\) satisfies \(Tb=c=-T^{\mathsf T}b\).
Here \(D=z^h\), \(Qb_\circ-Pc_\circ=-2z^{3k}\), \(W=-2z^{k+h}\) and \(N=2\).
The reversal gives \(L=-z^{-k-h}\) and \(x^{n-e}=x^{3k}=-1\), exactly as permitted by torsion.
This checks the support identities only, since \(4r<d\) fails and for \(h>0\) also \(s>r\).
The example leaves open the spectral behavior on nontorsion records.

### Records and source scope

Write \(M(F)=\exp m(F)\).
For a degree-\(j\) polynomial with \(M(F)\le2\), the coefficient of degree \(j-i\) has modulus at most \(2\binom ji\) by the root product.
This gives finiteness at each bounded degree and the constant two gives a competitor.
Failure of the gap forces a sequence of strict decreases with positive minima tending to zero.
Below \(\log 2\), sign normalization gives a monic minimizer with unit constant term after excluding a removable zero root.
A nontrivial factorization would give a positive lower-degree competitor by additivity.
Smyth's strict threshold then gives reciprocity eventually, with both fixed points of inversion excluded.
For \(K=\mathbb Q(\alpha)\), \(L=\mathbb Q(\alpha^n)\) and \(\gamma=\mathrm N_{K/L}\alpha\), all extensions of a given embedding of \(L\) give the same modulus on \(\alpha\).
Hence \(\log^+\lvert\tau\gamma\rvert=\sum_{\sigma\mid\tau}\log^+\lvert\sigma\alpha\rvert\) for each embedding \(\tau\) of \(L\).
Each embedding of \(\mathbb Q(\gamma)\) occurs \([L:\mathbb Q(\gamma)]\) times, giving \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\) for the minimal polynomial measure of the unit \(\gamma\).
A proper drop gives a lower-degree positive competitor even at equality.
This proves applicability at the first square of the original records.
An upper estimate \(E(G(P)^{-1}UG(P))<d(\log 2)/8\) in some unimodular integral basis on a subsequence of every shrinking record sequence would contradict (2).
No such estimate is established.

I found the source identifications and applicability sufficient at these scopes.
I checked Knill, arXiv:1306.0062v3, p. 1, (1) in the local PDF with \(n=2d,\ m=d,\ F=G=Z\) real.
I used the recorded Bell inspection of the 12 April 2017 notes, pp. 3, 6–7, for primitive roots and irreducibility for all positive orders.
The squaring argument uses only oddness of \(3k\), independently of the squarefree construction in C917 v147.
I used the Smy71 inspection of printed pp. 169–175 for the theorem on p. 169 with \(1<M(P)<\theta_0\) and \(\alpha\ne0,1\).
Its coefficient lemma qualification does not affect that theorem.
I accepted these established inputs without new audits of their original proofs.
R1126, R1769 and R1890 cover the congruence, skew determinant and record descent respectively at the indicated interfaces.
The separate skew inverse sign discussed in R1769 plays no role in the determinant.

For the comparison with C926 v1 (7), take the identifying matrix to be the identity, so the rank-one condition follows from the single differing column of the companions.
The determinant calculation there is algebraic and requires no normality in the coefficient metric.
C926 v53 (23) compares individual expansions in a common metric.
Neither comparison supplies a premise for the new rank bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v58 context](../../claims/Yin_C_G0926_v58.md#origin) | Difference determinant and comparison with individual expansions. |
| [Finding](#finding) | [C926 v58 proposition](../../claims/Yin_C_G0926_v58.md#statement) | Full hypotheses, coefficient identification, ranks and the bound in every integral basis. |
| [Finding](#finding) | [C926 v58 orders](../../claims/Yin_C_G0926_v58.md#orders) | Minimal polynomials, inverses, two identifications, conjugating involution and both dyadic moduli. |
| [Finding](#finding) | [C926 v58 Taylor matrices](../../claims/Yin_C_G0926_v58.md#companions) | Division at both ends, transpose, both signs of (3) and resultant normalization in (4). |
| [Finding](#finding) | [C926 v58 short kernel](../../claims/Yin_C_G0926_v58.md#rank) | Rational dependence, support and both nonzero endpoints in (5). |
| [Finding](#finding) | [C926 v58 reversals](../../claims/Yin_C_G0926_v58.md#reversals) | Central coefficient of (6), common zero factor, exact reduced degrees and opposite signs in (7). |
| [Finding](#finding) | [C926 v58 two orbits](../../claims/Yin_C_G0926_v58.md#powers) | Divisibility and reversal in (8)–(9), nonvanishing, strict degree bound, signed orders and contradiction. |
| [Finding](#finding) | [C926 v58 integral expansion](../../claims/Yin_C_G0926_v58.md#expansion) | Distinct integral minors, Gram determinant, all singular factors and logarithmic constants. |
| [Finding](#finding) | [C926 v58 cyclotomic example](../../claims/Yin_C_G0926_v58.md#calibration) | Orders, square and cube, blocks, (10), equality scope and real rescaling. |
| [Finding](#finding) | [C926 v58 record application](../../claims/Yin_C_G0926_v58.md#scope) | Full polynomial domain, quantifier on subsequences and outstanding upper estimate. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure with multiplicity and leading coefficient, all nonzero integer polynomials and a uniform gap. |
| [Finding](#finding) | [C926 v1 expansion](../../claims/Yin_C_G0926_v1.md#statement) | Euclidean singular values and total logarithmic expansion. |
| [Finding](#finding) | [C926 v1 graph setting](../../claims/Yin_C_G0926_v1.md#graph) | Source and target metrics and the rational identification for comparison with (7). |
| [Finding](#finding) | [C926 v1 transversality](../../claims/Yin_C_G0926_v1.md#transverse) | Comparison only with the rank-one determinant formula (7). |
| [Finding](#finding) | [C926 v53 realizations](../../claims/Yin_C_G0926_v53.md#statement) | Common metric and individual expansions in the comparison. |
| [Finding](#finding) | [C926 v53 minimax](../../claims/Yin_C_G0926_v53.md#minimax) | Content of (23) only, without invoking its bounds. |
| [Finding](#finding) | [C917 v77 truncation](../../claims/Yin_C_G0917_v77.md#statement) | Increasing monomials and multiplication modulo the specified power. |
| [Finding](#finding) | [C917 v146 pair](../../claims/Yin_C_G0917_v146.md#data) | Integral pair, simple roots and congruence hypotheses. |
| [Finding](#finding) | [C917 v146 forms](../../claims/Yin_C_G0917_v146.md#forms) | Taylor expansion at zero of the quotient in the specified order. |
| [Finding](#finding) | [C917 v146 two expansions](../../claims/Yin_C_G0917_v146.md#trace) | Positive indices from zero and infinity, and the residue weights. |
| [Finding](#finding) | [C904 v244 contraction](../../claims/Yin_C_G0904_v244.md#digits) | Powering of full root lists and the increase from one dyadic modulus to the next. |
| [Finding](#finding) | [C911 v1 congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at the first square and at each later dyadic exponent. |
| [Finding](#finding) | [C917 v170 normalization](../../claims/Yin_C_G0917_v170.md#data) | Real reciprocal hypotheses and subtraction of the degree times the logarithm of the modulus. |
| [Finding](#finding) | [C917 v170 determinant](../../claims/Yin_C_G0917_v170.md#inverse) | Vandermonde cancellation for the Hankel determinant only. |
| [Finding](#finding) | [C917 v171 hypotheses](../../claims/Yin_C_G0917_v171.md#statement) | Simple coprime reciprocal pair, equal even degree and integral conditions. |
| [Finding](#finding) | [C917 v171 skew formula](../../claims/Yin_C_G0917_v171.md#skew) | Only the entries and determinant in (1) with modulus two. |
| [Finding](#finding) | [C917 v171 basis change](../../claims/Yin_C_G0917_v171.md#basis) | Negative exponents, degree-zero coefficient, determinant and sign. |
| [Finding](#finding) | [C917 v147 cyclotomic comparison](../../claims/Yin_C_G0917_v147.md#obstruction) | Bijection of primitive roots under squaring and negation only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict minima (9), unit and reciprocal restrictions and norm descent for every positive exponent. |
| [Finding](#finding) | [C231 v1 norm statement](../../claims/Yin_C_G0231_v1.md#statement) | Part D on a degree drop, rechecked from the embedding argument in C933 v35. |
| [Finding](#finding) | [Knill edition](../literature/Kni14/readme.md#edition) | Recorded version and transpose convention for the ordinary Cauchy–Binet formula. |
| [Finding](#finding) | [Knill (1)](../../literature/pdf/Kni14--arxiv-v3.pdf#page=1) | Page 1, all maximal row minors for two identical real matrices. |
| [Finding](#finding) | [Bell U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Pages 3 and 6–7, cyclotomic definition, degree and irreducibility over the rationals. |
| [Finding](#finding) | [Smyth U001](../literature/Smy71/Yin_U001.md#smy71-u001) | Inspection depth and coefficient lemma qualification. |
| [Finding](#finding) | [Smyth theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on p. 169 and positive reciprocity. |
| [Finding](#finding) | [Smyth reuse](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Scope after excluding zero roots and nonunit leading or constant terms. |
| [Finding](#finding) | [C911 v1 decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selection of the coefficient argument and R1126. |
| [Finding](#finding) | [C917 v171 decision](../../claims/Yin_C_G0917_v171.md#decision-skew-principal-minors) | Selection of the skew formula, basis calculation and R1769. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the records argument and R1890. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Full root lists, prime two and the gain at every subsequent step. |
| [Finding](#finding) | [R1769](Yin_R_G1769_v1.md#finding) | Skew entries and determinant in (1), separate from the inverse sign issue. |
| [Finding](#finding) | [R1890 finding](Yin_R_G1890_v1.md#finding) | Scope and independent relationship for C933 v35 (9). |
| [Finding](#finding) | [R1890 records](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Only attainment, reciprocity, extension counts and preservation of degree on original records. |
