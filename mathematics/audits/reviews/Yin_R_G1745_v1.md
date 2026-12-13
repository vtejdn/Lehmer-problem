---
author: Yin
---

# Independent whole-proof review of Taylor expansion and signed energy

<a id="finding"></a>
## Whole-proof finding

**I recommend adoption of [C917 v147](../../claims/Yin_C_G0917_v147.md#statement) at its stated scope.**
I found no mathematical gap or unresolved necessary premise in (1)–(8), the assertions about column choices or either counterexample.
In particular, a uniform bound \(\Lambda(A)=O(d(1+M)+sd^2+E_-(2s))\) fails even at \(s=1/(2d)\), while (4) holds.
The examples leave open the corresponding question for irreducible nontorsion units of small positive measure retaining every power degree.

At 2026-12-13T11:54 UTC I completed this review as a separate Codex reviewer for Sheng Yin, the human record author.
I took no part in proof development or repair and received the fixed input and scope without proposer discussion or defenses.
I checked lines 1–281 of the 17,934-byte working file, SHA-256 `5C6B12FA1F8F48B92B56B0CA162A39AE3E1D6393AEFCE6C159D03515755DD7BA`.
I formed my findings from the candidate, mathematical arguments and source premises before comparing earlier project findings.
This is a mathematical proof review, without proof-assistant verification, adoption, or a completion judgment on [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

### Full degree, reflection and matrix conventions

The [v146 hypotheses](../../claims/Yin_C_G0917_v146.md#data) allow reducible polynomials, roots on the circle, and any admissible \(q\ge1\).
Odd degree would give the common root \(-1\), so \(d\) is even and at least two.
The two matrices for multiplication by \(R,R^{-1}\) modulo \(z^d\) in increasing monomial order are inverse unit lower triangular matrices, with entries \(a_{i-j},b_{i-j}\) below the diagonal.
All nonconstant coefficients are multiples of \(q\) since the two differences from one are \((Q-P)/P\) and \((P-Q)/Q\).
Neither irreducibility nor a maximal modulus of congruence is needed.

Inversion preserves each root set, so the factorization by bases \(\gamma\) uses the roots themselves with the given constant.
For \(a=\max(1,|\gamma|)\), \(|1-\gamma z|=a|1-\gamma z/a^2|\) on the circle.
The product of the \(a\)'s is \(e^{m(B)}\), with total natural logarithmic measure.
This gives \(B^\flat=e^{-m(B)}B^\#\), and the reflected quotient with boundary modulus \(|R|\) is \(O=Q^\#/P^\#=e^{m(Q)-m(P)}f\).
Only \(R\) and \(f\) are normalized to one at zero in general.
The logarithms of the original moduli have only integrable logarithmic singularities on the circle.
The disk logarithm of \(f\) vanishes at zero and has coefficients \(-Z_n/n\) by the power series of each factor.
Reflected coincidences cause no difficulty since the lists keep multiplicity and \(|Z_n|\le2d\).
All positive-depth energy series converge absolutely.
The difference precedes the square, so the lower bound for a union in C926 v18 is inapplicable here.

For \(n\) columns, padding the singular list with zeros if necessary, the gap \(\Gamma-\Lambda\) is between zero and \(n(\log2)/2\) by the ratio of \(\sqrt{1+x^2}\) to \(\max(1,x)\).
In singular bases the exterior norms are products of the largest singular values, with empty product one.
Maximizing gives \(e^\Lambda\), and the operator norm is submultiplicative at each order.
For invertible \(D\), \(\Lambda(D)-\Lambda(D^{-1})=\log|\det D|\).
Ordinary transposition preserves singular values, while Gram matrices use the adjoint.

### The two lengths in the lower bound

The graph in (5) has \(2d\) rows and \(d\) columns.
In reverse order the distance at column \(d-n\) is exactly \(\rho_n(R)\), since the common shift leaves all constant-one first components \(D\) of length \(n\) and second components \(RD\bmod z^n\).
The identity block gives full rank and a coercive strictly convex squared norm on the affine constraint.
Truncating both components preserves feasibility and cannot increase the norm.
Thus the product is \(J_d(R)\), the minima increase weakly, and both constant coefficients are one.

For [v94 (2)](../../claims/Yin_C_G0917_v94.md#statement) take \(X=Q,Y=P,b=1,V=2d,N=d/2\).
Use the minimizing \(D\) and \(C=T_N(R)D\) as denominator and numerator respectively.
The denominator is a unit at zero, \(C(0)=1\), \(C/D\equiv R\bmod z^N\), and \(W\le2N-2\).
The log maximum height \(h_0\) of this pair satisfies
\[
  0\le h_0\le\tfrac12\log(\|C\|_2^2+\|D\|_2^2)=\log\rho_N(R)
\]
by the constant terms, the pointwise squared Euclidean bound, concavity and monomial orthogonality.
No integrality or coprimality of \(C,D\) is assumed.
This works also for \(N=1\).

I checked the transfer in v94 (1)–(2) at these inputs.

* The discrepancy \(R/(C/D)\) agrees with one to order at least \(N\).
  Its Euler logarithmic derivative \(L\) vanishes to that order, with at most simple poles.
  The interior depths of the distinct factors, including cancellations, total at most \(M+2h_0\).
  In [v79](../../claims/Yin_C_G0917_v79.md#actual) the constant and four signed radial groups for \(L/N\) have total unsigned center value at most \((V+W)/N\).
  The disk kernels have nonnegative real part before signs and boundary conjugation.
  Cauchy–Schwarz and the five factors \(1+\sqrt5 Z_l\) of v94 (7) therefore give the integrated positive logarithm at most \(5\log(1+(V+W)/N)\) by centered Jensen and concavity.
* Put \(U_*=1+M+2h_0+5\log(1+(V+W)/N)\).
  Multiplying \(L/(Nz^N)\) by one disk factor at each distinct interior divisor point clears its poles in the disk and gives the majorant in v94 (5), also valid for \(L=0\).
  Its harmonic term \(U\) includes all the indicated Green functions and has \(U(0)\le U_*\).
  With \(a(z)=\log(1/|z|)\), the level band \(1/4\le U/(Na)\le1/2\) stays away from zero, the poles and the unit circle.
  The first nonzero homogeneous harmonic term of \(U-vNa\) at a critical point of value \(v\) has gradient of order \(k-1\) with nonzero leading modulus for some \(k\ge2\).
  Division by \(Na\) preserves the leading gradient up to a nonzero factor, so the critical points are isolated and finite on the compact band.
  This permits a regular level \(1/4<\tau_0<1/2\).
  On the chosen component the Green function \(a-U/(\tau_0N)\) has negative outward derivative, including at holes.
  Excision at zero gives the boundary probability of v94 (6), with mean of \(a\) at most \(4U_*/N\).
  The real log discrepancy has gradient modulus \(|L/z|\), and \(|L|\le N|z|^{N/2}\) there.
  Its second moment is at most \(2N^2\int_0^1 r^{N-1}\log(1/r)\,dr=2\).
* Restoring the reflected factors costs at most \(M+m(C)+m(D)\) in absolute Green means, while the model boundary absolute log has mean \(2h_0-m(C)-m(D)\).
  This leaves \(\sqrt2+M+2h_0\) for the mean of \(|\log|O||\).
  Reversing the coordinates within each row block in v94 (10) identifies the row distance with the affine minimum, and complex duality gives its supremum formula.
  After dividing the tested analytic combination by \(z^{j-1}\), the regularized log submean costs \((j-1)4U_*/N\), the preceding absolute log mean and \((\log 2)/2\) from a pair of combined squared norm at most one.
  The vanishing constraints remove the pole at zero, and the regularization parameter tends to zero after the estimate.
  Thus \(\log\rho_j(O)\le(\log2)/2+\sqrt2+M+2h_0+4(j-1)U_*/N\).

The arithmetic step uses [v87 (4)](../../claims/Yin_C_G0917_v87.md#energy) at \(j=2d\) with weights one and denominator mean \(m(P)\).
I checked the determinant input as follows.
For fixed smoothing in v87, the normalized analytic factors \(A_0,B_0\) satisfy \(B_0=O_s A_0\) and \(|A_0|^2+|B_0|^2=1\) on the circle.
The row times its adjoint is an invertible positive contraction whose compression determinant is \(|A_0(0)|^{2j}J_j(O_s)^2\) by triangularity.
Schur complements in \((0,1]\) make these determinants nonincreasing.
The full operator factorization uses \(A_0/B_0+\overline{B_0/A_0}=1/(\bar A_0 B_0)\), with analytic \(1/B_0\) acting first.
The missing negative modes in the commutator give the positive sign and \(k\) copies of \(\beta_k\bar\alpha_k\) at frequency \(k\) in v87 (8).
Exponential decay for fixed smoothing makes the derivative and the path minus identity summable in absolute entries uniformly along the path.
The extended finite compressions therefore have uniformly convergent inverses for large sizes, justifying integration of the real log determinant derivative.
The trace has real part \(2[p_s-F_s,q_s-F_s]\) in the notation of v87, so taking log volume leaves one copy of this pairing.

The two radial factors in the Poisson evaluation give \(e^{-2s}\), with loss at most \(s\) per cross pair by the reflected distance inequality.
Thus the cross sum is at least \(\log|\operatorname{Res}(Q,P)|-d\,m(P)-sd^2\).
The \(d\,m(P)\) cancels inside v87 (11).
At fixed length the log Euclidean norm converges uniformly because the two original moduli have no simultaneous circle zero, and the nonnegative energy is lower semicontinuous by finite subsums.
The actual-degree resultant of the original integral pair is a nonzero integer.
No such floor is applied to the reflected pair or the approximant.
Writing \(\bar F=\int\log\sqrt{|Q|^2+|P|^2}\,d\nu\), we have \(\bar F\ge m(P)+t_R\).
Dropping the nonnegative terms in v87 (2) gives
\[
 \log\rho_j(O)\ge j^{-1}\log J_j(O)
 \ge (1-d/j)\bar F-m(P)\ge t_R/2-m(P)/2 ,
\]
retaining the separate denominator loss.

Combining the two estimates with \(V/N=4\), \(j-1\le V\), \(m(P)\le M\) and \(1+(V+W)/N\le7\) yields
\[
 t_R\le 68\log\rho_N(R)+C(M),\qquad
 C(M)=\log2+2\sqrt2+32+160\log7+35M .
\]
Indeed \(4+16V/N=68\) and \(3+8V/N=35\).
At least \(d/2\) terms in (5) dominate \(\rho_N(R)\), and the rest are at least one.
Consequently
\[
 \Lambda(A)\ge \frac d{136}\big(t_R-C(M)\big)-\frac d2\log2 .
\]
This proves the claimed absolute error at length \(d\) without either the divergence hypotheses or the integer presentation result of v94.

### Hankel matrices and the two block sizes

For each root \(x\) of \(P\), the residue of \(R\) is \(Q(x)/P'(x)\).
By reciprocity the Laurent series of \(R\) at infinity is its Taylor series at zero evaluated at \(1/z\).
Thus \(H_+\) is the transpose Vandermonde times the diagonal of \(Q(x)/(qP'(x))\) times the Vandermonde.
The squared Vandermonde cancels \(\prod_x P'(x)\) up to sign, giving \(|\det H_+|=|\operatorname{Res}(P,Q)|/q^d\).
The same holds after swapping, and for \(K\) by unimodularity.
These determinants are positive in modulus and at least one by integrality.

The lower-left \(d\)-by-\(d\) block of \(T_{2d}(R)\) has entry \(a_{d+i-l}\), hence is \(qH_+J\), using coefficients through \(2d-1\).
The inverse has block \(qH_-J\).
Block inversion and \(JAJ=A^t\) give
\[
 H_-=-A^{-1}H_+A^{-t},\qquad H_-A^t=-K,\qquad AH_-=-K^t .
\]
Consequently \(A^{-1}=K H_+^{-1}\) and \(A=-K^tH_-^{-1}\).
Since \(\Lambda(A^{-1})=\Lambda(A)\), the two product bounds allow the minimum in (1).

The first \(d\) columns of the inverse form a \(2d\)-by-\(d\) matrix.
Right multiplication by \(A\) preserves their volume and gives the stack of \(I\) and \(qH_-JA=-qKJ\).
The Gram determinant is \(\det(I+q^2K^*K)\) by unitary reversal.
Thus (3) at \(h=d,b=1\) gives the upper bound in (2), and \(\Lambda(K)\le\Lambda(qK)\le\Gamma(qK)\) since \(q\ge1\).
This controls the graph of \(qK\) and leaves the cost of the inverse Hankel matrix in the estimate of \(\Lambda(A)\).

### Selected columns, finite determinants and all exterior orders

After unchanged factors cancel, \(B/B^\flat\) is analytic across the closed disk with constant one and boundary modulus \(e^{m(B)}\).
Circle integration and coefficient projection bound its size-\(n\) multiplier norm by \(e^{m(B)}\).
The determinant is one, so both expansions are at most \(nm(B)\), even if the inverse germ has poles inside the disk.
Commutation modulo \(z^n\) puts the quotient of the two multipliers on the left of the selected columns, in either orientation.
The exterior norm bound and its reverse therefore cost at most \(nM\) once for the whole selection.

Damping is conjugation by \(\operatorname{diag}(e^{-si})_{0\le i<n}\).
For fixed column set \(L_0\) of size \(h\) and row set \(I_0\), the exponent difference \(\sum I_0-\sum L_0\) is bounded above by the sum of the largest \(h\) indices minus that of the smallest \(h\), exactly \(h(n-h)\).
Summing squared minor moduli and taking the square root gives the stated cost \(sh(n-h)\).
All column subsets have full rank, since the Taylor matrices are unit triangular.
At \(h=n\) the damping cost vanishes, and the empty selection, if included, has volume one.

For \(n=2d\), projecting the infinite shifts to the given coefficients cannot increase their volume.
Orthogonalization across intervals only decreases the product of the within-interval distances.
A common shift is isometric, leaving a Gram determinant of size \(l\) for each interval of length \(l\).
The [finite estimate in C926 v12](../../claims/Yin_C_G0926_v12.md#analytic-factor) is used at the level of its analytic argument.
Neither its special square root nor its evaluation-matrix hypotheses are needed for this part.

For \(g=f^{\pm1}\), \(g_s\) is analytic and nonvanishing on \(|z|<e^s\), with constant one.
The real function \(L_s=2\Re\log g_s\) has mean zero and both \(L_s,e^{L_s}\) are integrable.
The Gram determinant is \(D_{l-1}(e^{L_s})\) up to transposing the matrix in [Simon, arXiv:math/0402110v1, pp. 1–3, Theorem 1.1 (1.5)](https://arxiv.org/pdf/math/0402110#page=3).
Subtracting preceding shifts leaves a monic polynomial times \(g_s\).
Reversing and conjugating that polynomial preserves boundary modulus and gives a product with constant one, hence norm at least one.
The determinants are therefore nondecreasing and bounded by the fixed-symbol limit.
The Fourier coefficients at positive frequencies \(k\) are \(\mp e^{-sk}Z_k/k\), without an extra factor of two.
Thus each log volume is at most \(\tfrac12\sum_{k>0} k|\widehat L_s(k)|^2=E_-(2s)/2\).
Summing over \(b\) intervals proves (3), and hence (2) and the upper half of (1).

I also verified the stated second route.
For a polynomial of degree \(p\) with constant one and no zeros in the closed disk, convolution in size \(l+p\) contains all \(l\) complete shifts.
The Schur complement equates their squared volume to the last \(p\)-row Gram determinant of the inverse convolution.
Completing the inverse-coefficient sums from \(1-p\le h\le l\) to \(h\ge1-p\) adds positive semidefinite terms.
For the polynomial \(\prod_i(1-\bar b_i z)\), the resulting inverse-weight determinant is \(\prod_{i,j}(1-\bar b_i b_j)^{-1}\).
The kernel Gram determinant contributes the squared Vandermonde, which cancels against the change of basis by reversed complementary products.
Continuity handles repeated nodes, and the constant polynomial gives one.
Expanding the logarithm gives the same positive-frequency sum.
Taylor polynomials of \(g_s\) converge uniformly on any fixed closed disk of radius between \(1\) and \(e^s\).
Their ratios to \(g_s\) tend uniformly to one there, giving eventual nonvanishing, convergence of the normalized logarithms and a common geometric coefficient bound.
This justifies passage in the weighted series and in the finite Gram entries.
Neither argument requires a rate uniform in \(s,d,l\) or the pair.

For (4), use \(n=d\) and the operator norm on each whole exterior space.
The two diagonal exterior norms have product \(e^{sh(d-h)}\), maximized at the middle order with exponent \(s\lfloor d^2/4\rfloor\).
Since \(\log|f_s|\) is harmonic on a neighborhood of the closed disk, its boundary values \(u\) reproduce it by Poisson integration and \(\int u=0\).
The multiplier of [v86 (9)](../../claims/Yin_C_G0917_v86.md#outer) with log modulus \(-\mathcal P u_+\) and its product with \(f_s\) are contractions by integration on smaller circles and passage to the limit.
The first truncated multiplier has determinant \(e^{-d\int u_+}\), so its inverse costs exactly \(d\int u_+\).
Now \(\int u_+=\|u\|_1/2\le\|u\|_2/2\), and the two Fourier signs of the real part give
\(\|u\|_2^2=\tfrac12\sum_{k\ge1}e^{-2sk}|Z_k|^2/k^2\).
This gives \(d/(2\sqrt2)\) in (4), with \(dM\) for reflection.
The square root is bounded by \(\sqrt{E_-(2s)}\) since \(k^{-2}\le k^{-1}\).

### The irreducible obstruction

For each fixed \(r\ge1\) the successive strict lower bounds on the odd primes are feasible by unboundedness of the primes.
Here \(N>1\) is odd and squarefree.
Both primitive sets have \(d=\varphi(N)=\prod_i(p_i-1)\) simple elements and are closed under inversion without fixed points.
Their monic polynomials have constant one and are reciprocal, integral and irreducible.
Negation maps the primitive \(2N\)-th roots bijectively to the primitive \(N\)-th roots.
Squaring does too, since among the two square roots of a primitive \(N\)-th root exactly one has order \(2N\).
The sets are disjoint, \(P(-z)=Q=P_{[2]}\) by even degree, and \(q=2\) works.
The resultant for \(2N>N>1\) has modulus \(2^{\varphi(N)}\), so \(\tau=M=0\) and the three forms have absolute determinant one.

The integral power basis identifies the field and polynomial discriminants for \(\Phi_N\).
Negation preserves the absolute discriminant.
The stated \(D_B/d\) follows by subtracting \(\log N-\sum_{p\mid N}\log p/(p-1)\) from \(\log d\).
Both \(\sum_{p\mid N}\log(1-1/p)\) and the correction sum tend to zero at fixed \(r\).

For either original polynomial the [C926 v18 distance argument](../../claims/Yin_C_G0926_v18.md#distances) uses only a separable monic integral list here.
Expanding the energy gives \(d\) diagonal contributions \(-\log(1-e^{-t})\).
The \(d(d-1)\) ordered off-diagonal terms cost at most \(td(d-1)/2-\log|\operatorname{disc}B|\) by \(|1-e^{-t}x\bar y|\ge e^{-t/2}|x-y|\) on the circle.
Since \(1-e^{-t}\ge te^{-t}\),
\[
 E_B(1/d)\le D_B+1+(d-1)/2\le D_B+d .
\]
Thus \(D_B\le d\) gives \(E_-(1/d)\le2(E_P+E_Q)\le8d\) at that depth.
The constant is independent of \(r\) after choosing \(T\) for each \(r\).

For (7), dividing the two Möbius products at \(z,-z\) gives exactly the indicated difference because all \(a\mid N\) are odd.
Only finitely many circle points need be omitted.
The real function \(u\) changes sign under \(z\mapsto-z\), is nonconstant, and has finite fourth moment since \(\int_0^1|\log x|^4\,dx<\infty\).
For distinct divisors the largest differing prime exceeds \(T\) times the product of all earlier selected primes.
For any fixed nonzero integer frequency vector, all terms below its largest active divisor have combined absolute value at most that divisor times the vector's \(\ell^1\) norm divided by \(T\).
Thus the character integral eventually vanishes, with no assertion for frequencies varying arbitrarily with \(T\).
The product Fejér kernels of [C147 v11](../../claims/Yin_C_G0147_v11.md#sampling) approximate the continuous clipped test uniformly in each fixed dimension by unit mass and vanishing mass outside each neighborhood of the identity.
Each marginal under either law is Haar.
The two truncation errors are therefore individually bounded by \(2^r\int(|u|-B)_+\,d\nu\), which tends to zero for fixed \(r\).
This gives the limit of \(\int|\log|R||\,d\nu\) without presuming independence at finite \(T\).

For \(l=2^r\), centering eliminates every singleton in the fourth-moment expansion, leaving \(lw+6\binom l2v^2\), with second moment \(lv\).
Hölder with exponents \(3/2,3\) on \(|W|^{2/3}|W|^{4/3}\) gives
\[
 \mathbb E|W|\ge\frac{(lv)^{3/2}}{\sqrt{lw+3l(l-1)v^2}}
 \ge\frac{v^{3/2}}{\sqrt{w+3v^2}}\sqrt l .
\]
The mean of (7) vanishes, so \(t_R=\tfrac12\int|\log|R||\,d\nu\).
For each successive \(r\), choose \(T\) so this integral is at least \(\mathbb E|W|/2\), \(D_P\le d\) and \(d\) increases.
The resulting \(t_R\gg2^{r/2}\) has an absolute implied constant.
At \(s=1/(2d)\) we have \(\Gamma(qK)\le d/2+4d\) by (2), whereas (1) gives \(\Lambda(A)\gg d\,2^{r/2}\) for large \(r\).
This proves (6), contradicts the proposed absolute bound even with an extra \(O(d)\), and forces **both** inverse Hankel expansions divided by \(d\) to diverge by the minimum in (1).

### Doubling and arbitrary selections

The right factor after \(\operatorname{diag}(A,A)\) is \(I_{2d}+U\) with only one nonzero block \(U_{21}=qKJ\).
Its inverse is \(I_{2d}-U\) since \(U^2=0\).
The \(2d\) singular values of \(U\) are those of \(qK\) and \(d\) zeros.
In [v83 (4)](../../claims/Yin_C_G0917_v83.md#matrix-sums), the wedge of the images of an orthonormal \(k\)-frame under a sum expands into \(2^k\) terms.
Projection bounds each term in norm by the product of the two individual expansion factors, and the triangle inequality bounds the volume by the sum of those norms.
A maximizing right singular frame suffices.
Using \(k\le2d\) bounds both shear expansions by \(2d\log2+\Lambda(qK)\).
Apply product subadditivity to the factorization and to its rearrangement using the inverse shear.
Since the repeated diagonal has expansion \(2\Lambda(A)\) and \(\Lambda(qK)\le\Gamma(qK)\), this proves (8) with bounded error per degree on the examples.

At a maximizing exterior order \(h\) of \(A\), the exterior matrix is square of size \(m=\binom dh\), with entries the \(h\)-minors.
Its operator norm is at most its Frobenius norm, at most \(m\) times the largest absolute entry.
The selected minor extends to size \(d\) by using the same \(d-h\) indices for rows and columns in the second block.
The upper-right block is zero and that principal submatrix of \(A\) is unit triangular, so the modulus is unchanged.
This also respects the empty-minor convention at either endpoint.
The corresponding \(d\)-column log volume is at least \(\Lambda(A)-\log m\ge\Lambda(A)-d\log2\).
By (3) it is at most \(d/2+4bd\).
Hence selections achieving the lower order require \(b\gg 2^{r/2}\), whereas a single initial block has log volume \(O(d)\).
All roots in the example become one at power \(2N\).
The exclusion in v147 lines 265–266 concerns a uniform deduction of the proposed bound from the listed data alone.

### Fixed positive measure

I checked the degree-ten input of [C226 v1](../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control) directly.
Writing \(L(z)=z^5 g(z+z^{-1})\) gives
\[
 g(x)=x^5+x^4-5x^3-5x^2+4x+3 .
\]
Modulo two it has no linear factor and its remainder modulo \(x^2+x+1\) is \(x\), proving irreducibility in degree five.
At \(-2,-3/2,-1,0,1,2,3\) the signs are \(-,+,-,+,-,-,+\), with \(g(-3/2)=3/32\).
Thus four roots are in \((-2,2)\) and one is in \((2,3)\).
For a root \(x\), \(x^2-4\) is negative at a real embedding, so the lift has degree ten.
There is just one expanding conjugate, and no torsion conjugate by irreducibility.
The expanding conjugate is alone over its \(k\)-th power for every \(k\ge1\) by modulus.
The fiber size is the extension degree over the power field, hence one.
This verifies the [v146 power hypothesis](../../claims/Yin_C_G0917_v146.md#powers), including distinct squares, and different maxima separate the two irreducible lists.
The identity \(L(z)L(-z)=L_{[2]}(z^2)\) also gives integral coefficients and \(L_{[2]}\equiv L\bmod2\).
Neither list intersects either torsion set.

The products are consequently simple coprime monic reciprocal polynomials of degree \(d'=d+10\), with constant one, the squaring relation, \(q=2\) and \(M'=3m(L)>0\).
The positive-part map is 1-Lipschitz and the additional log modulus is integrable, so its fixed \(L^1\) norm bounds the change in \(t_R\).
At \(t=1/d'\) the original energy bound becomes
\[
 E_B(t)\le D_B+d\log(d'/d)+d/d'+d(d-1)/(2d')=O(d)
\]
since \(d\log(1+10/d)\le10\).
The extra signed moments have modulus at most \(20\), contributing at most \(-400\log(1-e^{-1/d'})=O(\log d')\) in their own energy.
The combined squared modulus costs at most twice the sum of the squares.
Thus \(E'_-(1/d')=O(d')\) and the lower estimate at the **new** degree forces \(\Lambda(A')/d'\to\infty\).
At \(s=1/(2d')\) the proposed right side is \(O(d')\).
The variant requires neither \(\tau'=0\) nor a negation identity for the enlarged pair.
It has a fixed nontorsion factor and does not provide an irreducible positive-measure example.

### Source completeness and earlier findings

I found the substantive inputs identified and applicable at the scopes above.
I accept the classical statements used here at statement and application depth, without a new audit of the original external proofs or a claim of priority.
I checked the following passages and supply explicit locators for the elementary determinant steps as well.

* [Den09 v1, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) uses Haar probability and the total log integral.
  Its sentence on normalized height is unnecessary.
  [Hay59, p. 4, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) includes the boundary case for Jensen.
  [ABR01, p. 4, (1.1)–(1.2)](../../literature/pdf/ABR01.pdf#page=12) applies on the smooth excised region with outward normal, and [pp. 12–15, 1.15–1.21](../literature/ABR01/readme.md#selected-poisson-attribution) give the Poisson convention.
  For circle singularities v86 passes by domination using \(\sqrt r|1-\beta z|\le |1-r\beta z|\le2\) for \(|\beta|=|z|=1\), \(1/2\le r<1\).
* [Tro22, §2.5, Proposition 2.36, p. 18](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=31) gives products at distinct indices.
  The fixed-order product inequality for square matrices agrees with [KT18, §6.1, Theorem 6.1, p. 30](https://arxiv.org/pdf/1506.04436#page=30).
  For lines 144–147 and 261, [Kni14, arXiv:1306.0062v3, Theorem 7, p. 16](https://arxiv.org/pdf/1306.0062#page=16) gives the squared-minor sum by taking \(F=\bar V,G=V\) for the selected \(n\)-by-\(h\) matrix and the top coefficient of degree \(h\).
  [Nay18, arXiv:1704.05421v2, Theorem 1.1, p. 2](https://arxiv.org/pdf/1704.05421#page=2) applies to the positive definite Gram matrix partitioned by disjoint intervals.
  These identify the exterior-coordinate and projection calculations.
* I checked the determinant index, Fourier convention and limit in Sim05b above.
  The polynomial alternative uses [Kra99, arXiv:math/9902004v3, (2.7), p. 6](https://arxiv.org/pdf/math/9902004#page=6) with \(X_i=1/\bar b_i,Y_j=-b_j\) and row multipliers \(X_i\), initially for distinct nonzero nodes.
  The lower determinant in v87 is proved there locally, separately from this strong Szegő estimate.
* [Bell, pp. 3, 6–7](../literature/Bel17/Yin_U001.md#bel17-u001) gives the primitive-root description, divisor factorization, integrality, irreducibility and power basis.
  I checked [the discriminant on p. 7](../literature/Bel17/Yin_U002.md#bel17-u002) with the corrected basis attribution in U001.
  [Louboutin, p. 75](../literature/Lou97/Yin_U001.md#lou97-u001) has prime quotient two here.
  The count per unit in the p. 76 correction is one since \(N\) is odd, consistent with the final exponent \(d\).
  The product approximation needs only the fixed-dimensional kernel argument, and the moment interpolation uses [Keh25, Proposition 3.57(1), p. 40](../../literature/pdf/Keh25.pdf#page=40) on the probability space.

After forming my findings I compared [R1744](Yin_R_G1744_v1.md#finding) on v146.
The initial v146 input matched its digest.
I rechecked the relevant passages after a concurrent addition of three attribution lines on Cauchy inversion.
Omitting those lines from the updated proof reproduces the earlier digest, and v147 does not use that inversion formula.
I compared [R1647](Yin_R_G1647_v1.md#finding), [R1628](Yin_R_G1628_v1.md#finding), [R1609](Yin_R_G1609_v1.md#finding), [R1626](Yin_R_G1626_v1.md#finding) and [R1622](Yin_R_G1622_v1.md#finding) on the transfer, determinant, derivative groups, multipliers and exterior bounds.
The current arguments retain the denominator term and the derivative normalization.
For the two finite determinant arguments and the separable-list estimate I compared [R1625](Yin_R_G1625_v1.md#finding), [R1337](Yin_R_G1337_v1.md#finding), [R1327](Yin_R_G1327_v1.md#finding) and [R1642](Yin_R_G1642_v1.md#finding).
The relevant parts of [R1460](Yin_R_G1460_v1.md#finding) and [R1263](Yin_R_G1263_v1.md#finding) are the separation and product approximation, without any primitive-orbit sampling theorem.
I compared [R1126](Yin_R_G1126_v1.md#finding) for the first digit and [R513](Yin_R_G0513_v1.md#current-joint-minor-finding) and [R523](Yin_R_G0523_v1.md#current-excess-two-salem-finding) for the Lehmer input.
R513 is a self-review.
No classification, numerical root test, or computation of the two-prime certificate is needed for the direct check above.
These comparisons concern only the specified interfaces.
The conclusion rests on the inspected mathematics and makes no selection of a Claim assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v147 data](../../claims/Yin_C_G0917_v147.md#data) | Full polynomial class, total logarithmic measure, Taylor dimensions, volume and the singular-value conventions. |
| [Finding](#finding) | [Signed moments](../../claims/Yin_C_G0917_v147.md#energy) | Reflection, multiplicities, both energy definitions, convergence and the normalized disk logarithm. |
| [Finding](#finding) | [Whole statement](../../claims/Yin_C_G0917_v147.md#statement) | All hypotheses and assertions of (1)–(4) for every positive depth, the comparison of sums and failure of the proposed uniform bound. |
| [Finding](#finding) | [Lower estimate](../../claims/Yin_C_G0917_v147.md#lower) | Entire proof of (5) and the lower half of (1), including both lengths, arithmetic input, coefficient 68 and absolute error. |
| [Finding](#finding) | [Mixed block](../../claims/Yin_C_G0917_v147.md#blocks) | Signs, inverse products, graph determinant and both inequalities in (2), yielding the upper half of (1). |
| [Finding](#finding) | [Selected columns](../../claims/Yin_C_G0917_v147.md#columns) | Both orientations and all column and interval counts in (3), reflection, minors, projection and both determinant arguments. |
| [Finding](#finding) | [All exterior orders](../../claims/Yin_C_G0917_v147.md#all) | Full proof of (4), middle order, analytic contraction, inverse determinant, mean and Fourier factors. |
| [Finding](#finding) | [Irreducible examples](../../claims/Yin_C_G0917_v147.md#obstruction) | Entire construction and (6)–(7), powers, resultants, discriminants, uniform constants, truncation, moments, limits and both inverse forms. |
| [Finding](#finding) | [Double section](../../claims/Yin_C_G0917_v147.md#doubling) | Both sides of (8), selection and extension of the minor, lower bound on interval count and logical limit of the obstruction. |
| [Finding](#finding) | [Positive measure](../../claims/Yin_C_G0917_v147.md#positive) | Entire reducible variant, power degrees, coprimality, new depth, measures, signed moment cost, divergence and remaining domain. |
| [Finding](#finding) | [C917 v146 hypotheses](../../claims/Yin_C_G0917_v146.md#data) | Coprimality, even full degree, orders, congruence and simple reciprocal lists. |
| [Finding](#finding) | [C917 v146 forms](../../claims/Yin_C_G0917_v146.md#forms) | Coefficient indexing, normalization of both signs, mixed orientation and resultant excess. |
| [Finding](#finding) | [C917 v146 (2)](../../claims/Yin_C_G0917_v146.md#statement) | Invertibility, transpose and determinant identities used in (1), (2), (6) and (8) of v147. |
| [Finding](#finding) | [C917 v146 trace](../../claims/Yin_C_G0917_v146.md#trace) | Unit triangularity, divisibility, signed residue expansion and actual-degree determinant. |
| [Finding](#finding) | [C917 v146 blocks](../../claims/Yin_C_G0917_v146.md#mixed) | Two size-d blocks in each section, reversal and inversion only. |
| [Finding](#finding) | [C917 v146 power lists](../../claims/Yin_C_G0917_v146.md#powers) | First and second powers of the degree-ten unit, distinctness, disjointness and congruence. |
| [Finding](#finding) | [C917 v77](../../claims/Yin_C_G0917_v77.md#statement) | Truncated multiplication in the increasing orthonormal monomial basis only. |
| [Finding](#finding) | [C917 v83](../../claims/Yin_C_G0917_v83.md#matrix-sums) | Singular sums, exterior product bound and (4) applied in dimension twice the common degree. |
| [Finding](#finding) | [C917 v86 reflection](../../claims/Yin_C_G0917_v86.md#reflection) | Reflected polynomial, positive constant, boundary modulus and cancellation. |
| [Finding](#finding) | [C917 v86 minimum](../../claims/Yin_C_G0917_v86.md#least-squares) | Complex coefficient constraint, existence, norms and graph convention. |
| [Finding](#finding) | [C917 v86 (9)](../../claims/Yin_C_G0917_v86.md#outer) | Poisson hypothesis, boundary singularities, both contractions and the inverse expansion. |
| [Finding](#finding) | [C917 v86 comparison](../../claims/Yin_C_G0917_v86.md#comparison) | Graph loss, unit triangular changes and determinant cost of the reflected factors. |
| [Finding](#finding) | [C917 v94 (2)](../../claims/Yin_C_G0917_v94.md#statement) | Integral entries, exponent one, original germ, model height, degree ratio and absolute constants. |
| [Finding](#finding) | [C917 v94 domain](../../claims/Yin_C_G0917_v94.md#discrepancy) | Majorant, order of agreement, regular boundary and distinct depths. |
| [Finding](#finding) | [C917 v94 moments](../../claims/Yin_C_G0917_v94.md#green) | Boundary probability, second moment and five-group estimate. |
| [Finding](#finding) | [C917 v94 transfer](../../claims/Yin_C_G0917_v94.md#transfer) | Signs and cancellation of the two model measures. |
| [Finding](#finding) | [C917 v94 functional](../../claims/Yin_C_G0917_v94.md#row) | Row reversal, submean and minimizing pair substitution. |
| [Finding](#finding) | [C917 v94 resultant](../../claims/Yin_C_G0917_v94.md#arithmetic) | Derivation of (2) with denominator loss, before any divergence application. |
| [Finding](#finding) | [C917 v79](../../claims/Yin_C_G0917_v79.md#actual) | Radial kernels and signs in the logarithmic derivative estimate only. |
| [Finding](#finding) | [C917 v87 (4)](../../claims/Yin_C_G0917_v87.md#energy) | Two weight-one entries, reflected minimum at length twice the degree and denominator loss. |
| [Finding](#finding) | [C917 v87 compression](../../claims/Yin_C_G0917_v87.md#smooth) | Normalized row, determinant, monotonicity and factor order. |
| [Finding](#finding) | [C917 v87 limit](../../claims/Yin_C_G0917_v87.md#commutator) | Commutator sign, Fourier multiplicity and passage from compressions to the real trace. |
| [Finding](#finding) | [C917 v87 crossing](../../claims/Yin_C_G0917_v87.md#arithmetic) | Damped evaluation, original resultant and fixed-length passage through circle zeros. |
| [Finding](#finding) | [C917 v87 distances](../../claims/Yin_C_G0917_v87.md#minima) | Reverse column product and comparison with the last minimum. |
| [Finding](#finding) | [C926 v12 (8)](../../claims/Yin_C_G0926_v12.md#analytic-factor) | Analytic constant-one case of the finite Toeplitz bound, monotonicity and polynomial approximation only. |
| [Finding](#finding) | [C147 v84](../../claims/Yin_C_G0147_v84.md#section) | Complementary Gram determinant for a polynomial with no closed-disk zeros. |
| [Finding](#finding) | [C147 v74](../../claims/Yin_C_G0147_v74.md#covariance) | Inverse-weight Gram determinant and repeated-node continuity. |
| [Finding](#finding) | [C926 v18 convention](../../claims/Yin_C_G0926_v18.md#energy) | Unsigned list moments, ordered pairs and depth compared with the signed difference. |
| [Finding](#finding) | [C926 v18 (4)](../../claims/Yin_C_G0926_v18.md#distances) | Separable-list upper bound at both depths, with the original degree on the diagonal and in the discriminant. |
| [Finding](#finding) | [C147 v189 separation](../../claims/Yin_C_G0147_v189.md#resultants) | Subset product method only, with the different prime choice checked in v147. |
| [Finding](#finding) | [C147 v189 approximation](../../claims/Yin_C_G0147_v189.md#estimate) | Character test and truncation method only, with Haar marginals here. |
| [Finding](#finding) | [C147 v11](../../claims/Yin_C_G0147_v11.md#sampling) | Product Fejér approximation in fixed dimension. |
| [Finding](#finding) | [C226 v1](../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control) | Exact degree-ten polynomial, expanding conjugate and full power degree only. |
| [Finding](#finding) | [C911 v1 (3)](../../claims/Yin_C_G0911_v1.md#digits) | First binary digit for full squared-root lists only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total log integral on the probability circle, with no division by degree. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula including circle zeros and poles. |
| [Finding](#finding) | [ABR01 p. 4](../../literature/pdf/ABR01.pdf#page=12) | Green identity with outward normal on the excised smooth domain. |
| [Finding](#finding) | [ABR01 pp. 12–15](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, positivity, unit mass and continuous harmonic reproduction. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive sets, factorization, integrality, irreducibility and integral basis. |
| [Finding](#finding) | [Bel17 U002](../literature/Bel17/Yin_U002.md#bel17-u002) | Cyclotomic discriminant and conversion to polynomial discriminant with the basis attribution corrected in U001. |
| [Finding](#finding) | [Lou97 U001](../literature/Lou97/Yin_U001.md#lou97-u001) | Theorem at indices twice the odd conductor and the odd conductor, with exponent the common degree. |
| [Finding](#finding) | [Keh25 p. 40](../../literature/pdf/Keh25.pdf#page=40) | Proposition 3.57(1) with conjugate exponents three halves and three. |
