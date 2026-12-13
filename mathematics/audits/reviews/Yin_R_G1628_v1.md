---
author: Yin
---

# Independent whole-proof review of the weighted Taylor section estimate

## Finding

**I recommend acceptance of [C0917 v87](../../claims/Yin_C_G0917_v87.md#statement) for (1)–(15) and the stated consequences, with the additive terms in the lower estimates retained.**
I found no mathematical gap or unresolved premise at this scope.
The half in line 12 is a coefficient of \(t\) in a lower estimate with a loss.
A bound by \(t/2\) alone would be false, even for a single integral pair.
The proof gives a necessary divergence and a sufficient test for the gap.
The construction of bounded witnesses and the [unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) remain open here.

At 2026-12-13T03:59 UTC I completed this review as a separate Codex reviewer for Yin, the human record author.
I had no part in development or repair and received the fixed input and requested scope without proposer discussion or defense.
I examined lines 1–369 of the 20,072-byte working file, SHA-256 `8D0ED1E4F6D6CF765C39B863771E6D529DA18E8A925FF14DB72B37FD33B3DFB4`.
I formed my findings from the candidate and the requisite mathematical passages before consulting the earlier project findings identified below.
This is a mathematical proof review without proof-assistant verification, adoption or Task decision.

### Boundary data and the meaning of the length bound

For \(h(x)=\max(1,|x|)\), the identity
\[
 |1-xz|=h(x)|1-xz/h(x)^2|\qquad (|z|=1)
\]
and the mean \(\log h(x)\) for the first log modulus give exactly the constant \(e^{m(P)}=|P(0)|\prod_x h(x)\).
This removes the scalar phase for arbitrary complex coefficients.
The reflected bases have modulus at most one.
For each factor \(1-uz\) the analytic logarithm vanishing at zero, together with the real logarithm of the positive scalar, determines the normalized powers.
The normalization is preserved under products and further positive real powers.
Multiplicity within either list is unrestricted.
The logs \(p,q\) are integrable even at circle roots, while the two continuous moduli have no simultaneous boundary zero.
Thus \(F\) is continuous and (1) follows by bounding the Euclidean norm between the maximum and \(\sqrt2\) times the maximum.
The means and Fourier coefficients here use integrable representatives.

For a pair of degrees at most \(d\) with weights \(1/b\), one has \(V\le 2d/b\).
At \(N\ge2d/b\), \(N\ge1\), the coefficient \(1-V/(2N)\) in (4) is at least \(1/2\).
The term \(-V\bar q/(2N)\) stays in the estimate, and for complex entries the full resultant term in (2) must also be accounted for.
There is no degree bound on a list product from a bound on each factor alone without counting the weights.

To check the qualification in line 12, take \(P=1,\ Q=(1-z)(1-Hz)\) for an integer \(H>1\), \(b=1,\ d=2,\ N=4\).
The first four coefficients of \(O=1/[H(1-z)(1-z/H)]\) are bounded by \(1/(H-1)\).
Testing \(D=1\) gives \(\log\rho_4\le 2/(H-1)^2\).
On \(|\theta|\le 1/(2(H+1))\), \(|Q(e^{i\theta})|\le1/2\), so \(t\ge(\log2)/(2\pi(H+1))\).
For large \(H\) this rules out the stronger reading \(\log\rho_4\ge t/2\).
It is consistent with (4) and (14).

### Normalization, compression and the commutator (lines 98–182)

For the fixed exponentially decaying Fourier data the Laurent series converge on an annulus.
Compactness and positivity on the circle put \(e^{2p}+e^{2q}\) in the right half-plane on a smaller annulus, giving the same type of decay for \(F\).
The real part of \(\mathcal H g\) on the circle is \(g\) for each of these real data.
Consequently \(A,B,O\) and their inverses are analytic past the closed disk, \(B=AO\), \(A(0)=e^{\bar q-\bar F}\), and \(|A|^2+|B|^2=1\).
Pointwise Cauchy–Schwarz bounds the multiplication row on the two copies of \(H^2\).
Its product with its adjoint satisfies
\[
 \|T(A)^{-1}\|^{-2}I\le Z\le I .
\]
For analytic multipliers \(P_N T(f)=P_N T(f)P_N\), so the compression of each row product equals the product of the truncated matrix and its adjoint.
Factoring \(T_N(A)\) on the left and its adjoint on the right gives (6).
Writing the next principal section in blocks with last column \((v,a)\), the determinant ratio is \(a-v^*Z_N^{-1}v\in(0,1]\).

On the full space of nonnegative modes, multiplication of \(Z\) by \(T(1/B)\) on the left and \(T(1/A)^*\) on the right gives \(T(A/B)+T(B/A)^*\).
The symbol is
\[
 A/B+\overline{B/A}=(|A|^2+|B|^2)/(\bar A B)=1/(\bar A B).
\]
The rightmost multiplier \(1/B\) preserves the space, so the compression of this symbol is \(T(1/A)^*T(1/B)\).
Undoing the two multiplications gives exactly (7).
This step needs the full multiplication before compression, since a finite intermediate projection could discard higher modes.

With \(L=T(\beta)\), \(M=-T(\alpha)^*\), the four exponentials at \(x=1\) are \(T(B),T(1/A)^*,T(1/B),T(A)^*\) in this order.
For row \(i\) and column \(j\), the full convolution for \(T(\alpha)^*T(\beta)\) runs over intermediate indices \(m\le\min(i,j)\) in \(\beta_{i-m}\overline{\alpha_{j-m}}\), by writing \(m=i+j-k\) for the original summation index \(k\ge\max(i,j)\).
The reversed product keeps only \(m\ge0\) in this sum.
The minus in \(M\) leaves the omitted \(m=-l<0\) terms with **positive** sign in \(LM-ML\).
They decay exponentially in \(i+j\).
On the diagonal \(i+l=k\) has exactly \(k\) solutions with \(i\ge0,\ l\ge1\), giving (8).
Taking traces of the two individual products separately would be unjustified.

### The limit and the bound at every length (lines 184–216)

For this fixed input a single circle of radius \(r>1\) bounds all four scalar exponentials for parameters in \([0,1]\).
The coefficient bound \(C r^{-n}\) bounds each triangular matrix entry by \(C r^{-|i-j|}\), also after taking adjoints.
Splitting off half an exponent using the triangle inequality and summing the remaining geometric tail gives the stated product bounds.
In particular, a factor with decay in \(i+j\) retains this type of decay under the surrounding multiplications.
With this factor present the absolute diagonal sums over all intermediate indices converge, justifying cyclic permutations and integration.

Differentiating \(e^{xL}e^Me^{-xL}e^{-M}\) and multiplying by its inverse on the right gives the conjugate by \(e^{xL}\) of \(L-e^MLe^{-M}\).
The derivative of \(e^{yM}Le^{-yM}\) is the conjugate of \(ML-LM\).
The subtraction therefore gives the displayed integral with \(LM-ML\), whose trace is (8) for every \(x\).
Multiplication back by \(Z(x)\) and integration from \(Z(0)=I\) give uniform exponential decay in \(i+j\) for \(Z'\) and \(Z-I\).

Write \(\|K\|_a=\sum_{i,j}|K_{ij}|\).
The two discarded tails for \(W_N-Z\) and \(W_N'-Z'\) are \(O(e^{-cN})\) in this norm for some \(c>0\), uniformly along this path.
It dominates operator norm.
The inverse exponential product is bounded uniformly in \(x\), so the inverse series applies to all sufficiently large \(N\) along the entire path.
In particular the absolute trace error is bounded by
\[
 \|W_N'-Z'\|_a\|W_N^{-1}\|
 +\|Z'\|_a\|W_N^{-1}-Z^{-1}\|\longrightarrow0 .
\]
Here the entry bound for a bounded operator is its operator norm.
The finite determinant derivative applies to \(\log|\det|\) along the invertible path, with no positivity assumption in its interior or choice of complex log.
The complement of the first \(N\) positions contributes zero to the trace.
The endpoint is positive definite, so integration gives
\[
 \lim_N\log\det Z_N
 =4\Re\sum_{k\ge1} k\,\widehat{(p-F)}(k)\overline{\widehat{(q-F)}(k)}
 =2[p-F,q-F].
\]
Both analytic coefficients were doubled, and the real pairing counts both signs.
Equation (6) divides this limit by two after centering \(\log J_N\).
The endpoint determinant ratios proved above now give (5) and the lower bound for **every** \(N\), including those outside the path argument.
The only uniformity needed for that argument is in the path parameters at a single fixed smooth input.

### Smoothing, reflected distances and energy (lines 218–279)

Fix \(s>0\) and put \(r=e^{-s}\) in this calculation.
Each damped reflected factor has an analytic log on a disk of radius greater than one, with real log of the scalar at zero.
Taking real parts preserves the means and recovers those logs by \(\mathcal H\).
Thus the smoothed quotient really is \(O(rz)\), including its phase.
For \(k>0\) the coefficient of \(\log|1-ru z|\) is \(-(ru)^k/(2k)\).
Multiplication by \(|k|\) on both sides of the Fourier series gives half the difference between one and the Poisson kernel at \(r\bar u\).
This verifies both identities in (9) with precisely the conjugation shown, also for nonreal coefficients.

For bases \(x,y\) write \(u=x/h(x)^2,\ v=y/h(y)^2\).
On the same side of the circle the normalized distance \(|x-y|/(h(x)h(y))\) is \(|u-v|\), and
\[
 |1-u\bar v|^2-|u-v|^2=(1-|u|^2)(1-|v|^2)\ge0.
\]
On opposite sides the normalized distance is \(|1-u\bar v|\) directly.
These comparisons include equality of a modulus with one.
The [calculation in C0926 v10](../../claims/Yin_C_G0926_v10.md#reflected) uses a particular damping radius, but its scalar identity is valid for every \(0<\lambda<1\).
Here evaluation at \(r\bar v\) introduces a second \(r\), so use \(\lambda=r^2\) and \(z=u\bar v\) in
\[
 |1-\lambda z|^2-\lambda|1-z|^2=(1-\lambda)(1-\lambda|z|^2).
\]
The loss is at most \(s\) per pair.

For degrees \(d_i,e_j\), evaluation at \(1/x\) cancels the denominators \(\prod_x |x|^{e_j}\) against the leading coefficient factor in the ordinary resultant.
This leaves \(|P_i(0)|^{e_j}|Q_j(0)|^{d_i}\prod_{x,y}|x-y|\).
The extra power of the leading coefficient in [C0147 v96](../../claims/Yin_C_G0147_v96.md#projection) belongs to its homogenized determinant and is absent here.
The evaluation identity agrees in modulus with the Sylvester determinant.
Indeed, reducing the \(d_i\) shifted \(Q_j\) columns modulo \(P_i\) leaves multiplication by \(Q_j\) on the quotient and a triangular block of \(e_j\) leading coefficients from the shifted \(P_i\) columns.
Evaluation diagonalizes the quotient block for simple roots, and continuity at fixed degrees includes repeated roots.
With a constant row one obtains the modulus of that constant to the degree of the other row, including the empty determinant for two constants.

The \(e_j\) evaluations of the damped \(P_i\) log contribute \(e_j m(P_i)\) and the sum of \(\log|1-r^2u\bar v|\).
After subtracting \(e_j\sum_x\log h(x)+d_i\sum_y\log h(y)\) in the comparison, the lower bound is
\(\log|\operatorname{Res}(P_i,Q_j)|-d_i m(Q_j)-s d_i e_j\).
All cross distances are nonzero before reflection.
Summing with the positive weights \(a_i b_j\) proves (10), including the scalar terms.
The calculation only needs the pairwise inequality, with no discriminant or simplicity assumption.

Expanding the pairing with \([p_s,q_s]=(V_P\bar q-\Sigma_P q_s)/2\) gives the two negative mean terms totaling \(-V\overline{F_s}/2\) and the full \(\mathcal D(F_s)\).
The remaining terms are
\[
 \tfrac12\big(\Sigma_P(F_s-q_s)+\Sigma_Q F_s+V_P\bar q\big)
 \ge \tfrac12(\mathcal R-sV_P V_Q)
\]
because \(F_s\ge q_s\) makes the first sum nonnegative and \(F_s\ge p_s\) gives \(\Sigma_Q F_s\ge\Sigma_Q p_s\) by positivity of the kernels, to which (10) applies.
This verifies (11), including cancellation of \(V_P\bar q\).
By (5) its lower estimate holds for the centered determinant at any **fixed finite** \(N\).
As \(s\downarrow0\) the individual moduli converge uniformly on the circle by continuity of positive real powers at zero.
The limiting sum of squared moduli has a positive minimum, so \(F_s\to F\) uniformly even though the separate logarithms can be singular.
The coefficient of \(z^k\) in \(O(rz)\) is \(r^k[z^k]O\), giving convergence of each finite matrix and its positive graph determinant.
Every finite subsum of \(\mathcal D(F_s)\) converges to the corresponding subsum for \(F\).
Taking the supremum of those limits gives \(\mathcal D(F)\le\liminf_s\mathcal D(F_s)\).
The other terms converge to finite values, proving finiteness and the left side of (2) even for \(N<V/2\).
There is no energy convergence assumption or limiting commutator at a circle zero.

### Minima and the accumulated loss (lines 281–311)

The stacked matrix has full column rank from its identity block.
The square matrices \(I+T^*T\) and \(I+TT^*\) have the same eigenvalues \(1+s_j(T)^2\), so both graph determinant conventions agree.
In reverse order, column \(N-j\) after subtraction of later columns has the common initial shift \(N-j\) and then all possible pairs \((D,T_j(O)D)\) with \(D(0)=1\).
The positive definite quadratic form has a unique minimum on this affine space.
The product of successive distances gives (12).
Truncating both components of an admissible pair at the next shorter length can only decrease its norm, giving \(\rho_j\le\rho_{j+1}\) and the middle bound in (2).

The first \(N\) coefficients of \(A/A(0)\) give the first \(N\) of \(B/A(0)\) after truncated multiplication.
Orthogonality and the boundary normalization give total squared norm \(|A(0)|^{-2}\) before truncation.
The resulting upper bound passes to unsmoothed inputs by the continuous ratio \(J_N/J_{N-1}\), with \(J_0=1\).
Comparison of the endpoints gives (3).
Every integer resultant is nonzero here, so all weighted log contributions are nonnegative for integral entries.
Writing the lower bound divided by \(N\) as
\[
 (1-V/(2N))(\bar F-\bar q)-V\bar q/(2N)
       +(\mathcal R/2+\mathcal D(F))/N
\]
shows exactly where \(N\ge V/2\) is needed in (4), with equality allowed.
For \(V=0\) both entries are constant products, possibly empty, and \(J_N=(1+|O|^2)^{N/2}\), \(\rho_N=(1+|O|^2)^{1/2}\), \(\mathcal R=\mathcal D(F)=0\).

The partial sum in (13) is \(N(\bar F-\bar q)-\log J_N\).
Its increments are nonnegative and (2) bounds it by \(V\bar F/2-\mathcal R/2-\mathcal D(F)\).
This proves summability and convergence of the minima in logarithms for each fixed input.
For the exponentially decaying Fourier data of (5) the sum is exactly \(-[p-F,q-F]\).
The proof uses neither that equality at circle roots nor a uniform rate for varying data.

### The unrotated premise (lines 335–337)

I checked [v41 (1)–(2)](../../claims/Yin_C_G0917_v41.md#statement) for positive integers \(b\to\infty\), the original integral polynomials of constant one, the full integral unit series, a surviving nontorsion zero or pole, and one common integer power \(p\ge2\) per input sending each negative exterior occurrence to a positive one.
This last test is before cancellation, allows repeated images and permits varying \(p\).
The bound \(M_0<(\log2)/8\) is strict.
The proof of v41 does not use a Taylor volume lower bound from v87.

If \(m(X-Y)/b\) stayed bounded on a subsequence, [successive formal binomial removal](../../claims/Yin_C_G0917_v22.md#euler) would give integral exponents \(e_n\) with infinite support by nontorsion.
At fixed occupied rank the hypotheses of [v29 (A)](../../claims/Yin_C_G0917_v29.md#bounds) hold with its own retained product and \(\Lambda=e^{M_0}\).
The common deletion \(k_0\) forces the retained list to be nonempty at \(n=n_{k_0+1}\), so \(D=n/\log b\ge1/(10M_0)>1\) eventually with \(M_0\) chosen positive.
For each fixed \(T>k_0\), [v29 (18)](../../claims/Yin_C_G0917_v29.md#ranks) gives \(n_T-n\le C_TD\) since \(n_T\le2n\) eventually.
The fixed count meets [v28 (2)–(3)](../../claims/Yin_C_G0917_v28.md#statement), giving bounded earlier mass and [one interpolation through \(2n\)](../../claims/Yin_C_G0917_v28.md#reflection).
The [column at \(d\)](../../claims/Yin_C_G0147_v130.md#coordinates) comes from \(-2\log|1-e^{2\pi i d x}|\), whose positive coefficients are \(1/k\) at \(kd\) and zero elsewhere.
Its absolute integral is independent of \(d\).
Subtracting the interpolation from the sum of these columns with weights \(e_d\) through \(n\) supplies the signed data for [v34 (1)–(2)](../../claims/Yin_C_G0917_v34.md#statement).

For \(h=\lfloor\sqrt{nD}\rfloor\) we have \(h/D\to\infty\), \(h/n\to0\).
Removing all earlier columns leaves only first harmonics through \(n+h-1\).
The omitted exterior terms with \(nu_j<\alpha_0\log b\) cost at most \(2M_0 b^{\alpha_0(1+h/n)-1}=o(1)\) for fixed \(0<\alpha_0<1\) by [v26 (8)](../../claims/Yin_C_G0917_v26.md#test).
In [v41 (8)](../../claims/Yin_C_G0917_v41.md#witness), the negative logarithmic derivative contributes the signed difference of the two powers divided by \(bn\).
The shift therefore leaves \((1+l/n)e_{n+l}\) for \(0\le l<h\), with nonzero constant.
Conjugation gives real coefficients.
The positive-part cutoff has uniformly bounded kernel norm in \(L^1\) by [v25](../../claims/Yin_C_G0917_v25.md#interpolation), and each [boundary term \(zD_j'/D_j\)](../../claims/Yin_C_G0917_v29.md#derivative) is a positive Poisson kernel of mean one.
At \(\alpha_0=1/2\) the clearing product has at most \(2M_0D\) zeros and center modulus at least \(e^{-M_0}\).
The cleared numerator has bounded \(H^1\) norm and the meromorphic witness has actual pole mass at most \(M_0\).

The [pole rectangles](../../claims/Yin_C_G0917_v41.md#exclusion) with real part in \([v_-,v_+]\) use threshold \(v_-n/R\).
Dividing by \(\log b\) gives \(v_-D/R\to\infty\) on each subsequence with \(1\le R=o(D)\), and \(v_->1\) for the upper rectangles at \(R=D\).
Thus v34 applies with fixed positive margin and aperture.
For \(v_+<1\) at \(D\) one may instead take \(v_+<\alpha_0<1\), excluding all poles while retaining the same coefficients and horizon.
This is the permitted replacement in [v40 (4)](../../claims/Yin_C_G0917_v40.md#statement).
Its bound \(L_*\) is independent of each fixed interval multiple \(C\).
Taking \(T>k_0+L_*\) first and \(C>1+C_T\) second gives more than \(L_*\) units of mass in the indicated interval, a contradiction.
This checks the quantifiers even for bounded \(D\), with no threshold uniform over growing ranks.

### Scaling, first crossing and the gap implication (lines 313–369)

The primitive common divisor can be signed to have constant one.
The reduced cofactors \(P,Q\) are integral of constant one and coprime over \(\mathbb C\), by factorization over \(\mathbb Z\) and a Bézout identity over \(\mathbb Q\).
Thus \(0\le m(P)\le m(X)\), \(0\le m(Q)\le m(Y)\).
The reflection and cancellation in [v86](../../claims/Yin_C_G0917_v86.md#reflection) preserve the boundary quotient in modulus.
Scaling both weights from \(1/b\) to \(\lambda/b\) gives \(O^\lambda,\lambda V,\lambda t,\lambda m(Q)/b\) for the quotient, degree, positive mean and denominator mean.
The positive center fixes the power.
This gives both factors of \(\lambda\) in the loss of (14), with the upper error still \((\log2)/2\).
The same lower bound holds for the normalized log volume.

The surviving divisor makes \(X-Y\ne0\).
Its zero at the origin may be removed without changing its circle modulus.
Integrating \(|X-Y|\le 2\max(|X|,|Y|)\) gives \(t\ge(m(X-Y)-m(Y)-\log2)/b\), which tends to infinity by v41.
Each factor \(1-xz\) has circle supremum at most \(2h(x)\), so the log maximum for the reduced pair is at most \(m(P)+m(Q)+(\deg P+\deg Q)\log2\).
Subtracting \(m(Q)\) and dividing by \(b\) gives \(t\le m(P)/b+V\log2\), forcing \(V\to\infty\).
At the lengths of (15), (4) gives
\[
 \log\rho_N(O^\lambda)\ \ge\ N^{-1}\log J_N(O^\lambda)
 \ \ge\ \frac{\eta\lambda}{1+\eta}t
       -\frac{\lambda M_0}{(1+\eta)b}.
\]
This proves divergence for every such sequence using only finite inequalities.
At \(N=\lambda V/2\) the coefficient vanishes, and no divergence follows there from (14).

At the first dyadic \(b=2^k\) with \(b\mu\ge u_0\), eventually \(k\ge1\), \(b\to\infty\), and \(u_0\le b\mu<2u_0\).
The full lists give integral constant-one \(F_j\) of degree \(d\) and measure \(j\mu\), counting all collisions.
For [v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed), the characteristic-polynomial congruence at two with exponent parameter \(k+1\) on the integral companion matrix gives \(F_{2b}\equiv F_b\bmod 2^{k+1}\) after coefficient reversal.
Division by either formal unit preserves congruence to one for the ratio in either direction.
In the binomial expansion of its root, the scaled multiplier at order \(l\ge1\) has valuation
\[
 v_2\left(2^{(k+1)l}\binom{1/b}{l}\right)=l-v_2(l!)\ge1.
\]
Every numerator \(1-ib\) is odd, and the sum of the floors \(\lfloor l/2^j\rfloor\) for \(j\ge1\) is less than \(l\).
At odd primes coefficient recursion divides by a unit.
Thus the rational constant-one root is integral.
This is the root before reflection.

With the [corrections of v86](../../claims/Yin_C_G0917_v86.md#criterion) write \(X=A^b F_{2b},\ Y=D_0^b F_b\) for arbitrary constant-one integral cyclotomic products \(A,D_0\).
The root acquires the integral unit series \(A/D_0\), and the measures remain \(2b\mu,b\mu\) with sum \(<6u_0<(\log2)/8\).
Their difference excludes a torsion-only divisor, and every negative exterior base has its square on the original positive list.
These are the [v41 application](../../claims/Yin_C_G0917_v41.md#applications) hypotheses for every sequence of choices, without degree preservation under powers.
In particular, a bounded subsequence of the normalized infima in v41 (3) would give contradicting choices within one of each unnormalized infimum, at cost at most \(1/b\) after normalization.
For greatest common divisor degree \(g\) the corrected \(V\) equals \((2d+b\deg A+b\deg D_0-2g)/b\).
For \(A=D_0=1\) this is at most \(2d/b\).
With \(\eta=1\), the threshold \(\lambda V\) is met by \(\lceil 2d/b\rceil\) at \(\lambda=1\) and by \(\lceil cd/b\rceil\) at \(\lambda=c/2\) for each fixed \(c>0\).
The latter tests \(O^{c/2}\).
Arbitrary corrections require the recomputed degree threshold, and unrelated reducible pairs still require all the v41 hypotheses.

Failure of the [full gap](../../tasks/Yin_T_G0002_v1.md#contract) gives integer polynomials with positive log measures tending to zero.
Below \(\log2\) the absolute leading and lowest nonzero coefficients are integers between one and \(e^{m(f)}<2\).
Removing zero roots and adjusting sign leaves a monic polynomial with unit constant term.
Some irreducible factor has positive measure at most \(m(f)\) by additivity and nonnegativity.
It gives a nontorsion algebraic unit, so bounded admissible pairs along a subsequence of every such shrinking family at the specified powers and lengths would contradict (15).
This covers the polynomial objective of [G0001](../../tasks/Yin_T_G0001_v1.md#contract) only as a sufficient condition.

### Evidence and source completeness

I found the substantive attributions supported at the scopes above.
I checked the following fixed inputs and distinguished the theorem used for divergence from the comparisons and source identifications.

- The proof through line 240 of [v41](../../claims/Yin_C_G0917_v41.md#decision-fixed-positive-window) matches the 13,546-byte digest input of [R1563](Yin_R_G1563_v1.md#finding).
  I rely on its independent coverage of the underlying fixed-rank, angular and meromorphic estimates within its bindings, after checking the v41 argument and the hypotheses and conclusions used there.
  I did not repeat every earlier proof in that chain.
  The first 35,016 bytes of [v25](../../claims/Yin_C_G0917_v25.md#decision-integral-determinant) match [R1544](Yin_R_G1544_v1.md#finding).
  The full-power application uses its congruence and extraction, without its small-window growth hypothesis.
- I inspected the current [v86 text](../../claims/Yin_C_G0917_v86.md#decision-reflected-least-squares) directly and compared [R1626](Yin_R_G1626_v1.md#finding), whose input predates the introductory qualification and added references.
  I used the definitions, elementary reduction and arithmetic setup.
  The earlier [padded Sylvester estimate](../../claims/Yin_C_G0917_v86.md#comparison) describes the previous method only.
  I checked the scalar comparison from [C0909 v1](../../claims/Yin_C_G0909_v1.md#transfer) through C0926 v10 and the actual-degree conversion in C0147 v96 against [R1620](Yin_R_G1620_v1.md#finding) and [R1349](Yin_R_G1349_v1.md#finding).
  The [polynomial energy](../../claims/Yin_C_G0147_v96.md#sections) and [C0345 v379](../../claims/Yin_C_G0345_v379.md#identity) are comparisons only.
  For polynomial entries the former uses the outer factor of the squared row norm, with \(S=2\mathcal D(F)\) in v87 notation.
  The latter concerns a whole-plane log maximum and a homogeneous resultant.
  Its open decision creates no premise here.
- I checked [Deift, Its and Krasovsky, DIK13, arXiv:1207.4990v3, §3, pp. 20–21](https://arxiv.org/pdf/1207.4990#page=20), from the formula after (76) through (81).
  The formula has bounded operators, trace-class \(LM-ML\) and the displayed exponential order with positive trace sign.
  Absolute summability here also implies trace class by summing matrix units.
  The Basor–Helton argument there compresses a multiplicative commutator.
  This is accurate attribution, while v87 establishes the normalized row factorization and its finite determinant limit locally.
  I did not use a general Fredholm determinant theorem.
- In the retained editions I checked [Den09 v1, §1, p. 1](../literature/Den09/Yin_U001.md#mahler-measure) for Haar probability and total log measure, [Hay59, Part I, §1.2, p. 4, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) for a nonzero center including boundary zeros, and [ABR01, pp. 12–15, 1.15–1.17, 1.20–1.21](../literature/ABR01/readme.md#selected-poisson-attribution) for positivity, unit mass and continuous harmonic reproduction in dimension two.
  Only the damped logs require harmonic reproduction in (10).
  [Par88, p. 15, Definition 2.2 and Lemma 2.3](../literature/Par88/Yin_U001.md#hardy-spaces) agrees with the coefficient normalization.
  The [Syn26 Sylvester definition](../../literature/pdf/Syn26/bezout-20261010.html#UResultantThe_sylvester_matrix) gives the two blocks of shifted columns over the integers at the actual degrees.
  The [root-product convention](../literature/JT26/Yin_U001.md#polynomial-conventions) agrees in absolute value regardless of column order.
- I checked [Hun74, III.6.11–14, pp. 162–164](../../literature/pdf/Hun74.pdf#page=188) for primitive factorization over \(\mathbb Z\), [MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) for the full characteristic polynomial, and [Pomerat and Straub, PS24 v1, Theorem 1.1 and Proposition 1.2, pp. 1–2](https://arxiv.org/pdf/2406.12010v1#page=1) for the prime-power and local criteria.
  In the congruence-to-one case the extracted series in their test is itself one modulo \(2^{k+1}\).
  In the [local matrix proof](../../claims/Yin_C_G0345_v206.md#congruence), reduction of each exterior power matrix to nonnegative residues modulo \(2^{k+1}\) lets its power trace count based closed walks.
  Walks of length \(2^{k+1}\) other than doubled walks have full orbit size under rotation, giving the same congruence for every signed characteristic coefficient.
  The [local root test](../../claims/Yin_C_G0858_v4.md#root-test) gives the valuation used above.

I accept the classical inputs for these uses after checking the indicated statements and matching their hypotheses to the local calculations.
I have not audited the external proofs in full or assessed priority.
No later change of statement, proof or dependency is covered by this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v87 statement](../../claims/Yin_C_G0917_v87.md#statement) | Entire fixed statement, normalization, length summary with additive loss, (1)–(4) and all consequences through (15). |
| [Finding](#finding) | [v87 weighted entries](../../claims/Yin_C_G0917_v87.md#weighted-entries) | Arbitrary finite lists, positive real weights, coprimality, scalar and empty cases, means, boundary zeros and (1). |
| [Finding](#finding) | [v87 energy](../../claims/Yin_C_G0917_v87.md#energy) | Both Fourier signs, graph and minimum, every finite length, energy finiteness, resultant signs, (2)–(4) and comparison scope. |
| [Finding](#finding) | [v87 smooth proof](../../claims/Yin_C_G0917_v87.md#smooth) | Analytic logs and inverses, row and column normalization, (5)–(7), endpoint monotonicity and factor order. |
| [Finding](#finding) | [v87 commutator](../../claims/Yin_C_G0917_v87.md#commutator) | DIK13 attribution, exponential entries, (8), cyclicity, inverse and trace convergence, real log determinant, factor two and all compressions in (5). |
| [Finding](#finding) | [v87 arithmetic proof](../../claims/Yin_C_G0917_v87.md#arithmetic) | (9)–(11), Poisson evaluations, damping, all degree and weight factors, lower semicontinuity at fixed length and the lower bound in (2). |
| [Finding](#finding) | [v87 minima](../../claims/Yin_C_G0917_v87.md#minima) | Reverse distances, truncation, upper bounds, (3)–(4), (12)–(13) and both fixed-input conclusions. |
| [Finding](#finding) | [v87 powers](../../claims/Yin_C_G0917_v87.md#powers) | Whole argument for (14)–(15), varying lengths, all fixed positive parameters, normalized volumes, both ceilings, arbitrary corrected degrees and conditional gap implication. |
| [Finding](#finding) | [v86 normalization](../../claims/Yin_C_G0917_v86.md#statement) | Integral primitive reduction, polynomial constants and finite matrix conventions. |
| [Finding](#finding) | [v86 reflection](../../claims/Yin_C_G0917_v86.md#reflection) | Positive center, factorization, multiplicities, cancellation and boundary modulus. |
| [Finding](#finding) | [v86 minimum](../../claims/Yin_C_G0917_v86.md#least-squares) | Coefficient metric, affine minimum and distinction from the previous degree bound. |
| [Finding](#finding) | [v86 kernel](../../claims/Yin_C_G0917_v86.md#outer) | Disk Poisson convention, polynomial log means and coefficient norm. |
| [Finding](#finding) | [v86 earlier argument](../../claims/Yin_C_G0917_v86.md#comparison) | Location of the padded rational determinant in the previous estimate only. |
| [Finding](#finding) | [v86 criterion](../../claims/Yin_C_G0917_v86.md#criterion) | Original lists, full formal root, all corrections and reduction from the unrestricted gap to unit minima. |
| [Finding](#finding) | [v41 statement](../../claims/Yin_C_G0917_v41.md#statement) | (1)–(2) with the original occurrence condition and strict mass bound, and (3)–(4) at two. |
| [Finding](#finding) | [v41 initial indices](../../claims/Yin_C_G0917_v41.md#indices) | Integral Euler list, fixed deletion, additive spacing and both interpolation ranges. |
| [Finding](#finding) | [v41 witness](../../claims/Yin_C_G0917_v41.md#witness) | Taylor horizon, sign and cutoff, norm bounds, degree, reality and pole mass. |
| [Finding](#finding) | [v41 exclusion](../../claims/Yin_C_G0917_v41.md#exclusion) | Subsequence scales, critical rectangles, change of witness and order of quantifiers in the contradiction. |
| [Finding](#finding) | [v41 full powers](../../claims/Yin_C_G0917_v41.md#applications) | Dyadic specialization, multiplicities, infimum over corrections, strict crossing bound and surviving divisor. |
| [Finding](#finding) | [v25 adjacent powers](../../claims/Yin_C_G0917_v25.md#mixed) | (16) and integral root for the two orientations at the prime two. |
| [Finding](#finding) | [v25 dyadic convention](../../claims/Yin_C_G0917_v25.md#dyadic) | Full conjugate list and first dyadic power only. |
| [Finding](#finding) | [C0911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient congruence (3) with full multiplicities. |
| [Finding](#finding) | [C0345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Integral matrix congruence at the prime two and coefficient reversal. |
| [Finding](#finding) | [C0858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one, dyadic binomial valuation and integrality at the other primes. |
| [Finding](#finding) | [C0926 v10](../../claims/Yin_C_G0926_v10.md#reflected) | Scalar reflected distance and damping only, applied to each cross pair at radius \(e^{-2s}\). |
| [Finding](#finding) | [C0909 v1](../../claims/Yin_C_G0909_v1.md#transfer) | Both sides of the unit circle and the normalized distance. |
| [Finding](#finding) | [C0147 v96 resultant](../../claims/Yin_C_G0147_v96.md#projection) | Evaluation, multiplicities and removal of the extra leading coefficient power. |
| [Finding](#finding) | [C0147 v96 energy](../../claims/Yin_C_G0147_v96.md#sections) | Comparison of polynomial outer energy and normalization only. |
| [Finding](#finding) | [C0345 v379 identity](../../claims/Yin_C_G0345_v379.md#identity) | Identification of the whole-plane comparison only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms and total circle probability mean. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros at nonzero center value. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, unit mass, positivity and reproduction on the smoothed data. |
| [Finding](#finding) | [Par88](../literature/Par88/Yin_U001.md#hardy-spaces) | Nonnegative Fourier modes and coefficient norm. |
| [Finding](#finding) | [JT26 convention](../literature/JT26/Yin_U001.md#polynomial-conventions) | Absolute resultant with actual degrees and all repeated roots. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14 on primitive products and factorization over the integers and rationals. |
| [Finding](#finding) | [MP10](../../literature/pdf/MP10.pdf#page=2) | Theorem 1.1(ii) at the integral companion matrix with parameter \(k+1\). |
| [Finding](#finding) | [Individual question](../../tasks/Yin_T_G0001_v1.md#contract) | Polynomial objective and total normalization only. |
| [Finding](#finding) | [Full gap](../../tasks/Yin_T_G0002_v1.md#contract) | Scope and direction of the sufficient test only, without completion review. |
