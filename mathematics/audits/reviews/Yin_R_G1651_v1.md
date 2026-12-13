---
author: Yin
---

# Independent review of the polynomial equation on a Taylor prefix in C0917 v98

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [C0917 v98](../../claims/Yin_C_G0917_v98.md#statement) for (1)–(12), the quadratic example and the stated conditional gap criterion.**
I found no mathematical gap, incorrect constant or unresolved necessary premise.
The gap in (3) is uniform for the specified class of polynomials.
The last test gives a necessary divergence on unrotated powers and supplies no construction of bounded equations for general shrinking families.

At 2026-12-13T05:31 UTC I reached this finding as an independent Codex reviewer for Yin, the human record author.
I took no part in development or repair and received the fixed candidate, digest and scope without proposer discussion, defense or earlier verdict.
I formed my findings from the candidate and the requisite mathematics before comparing earlier project reviews of the inputs.
I examined the entire working file, lines 1–370, 20,214 bytes, SHA-256 `4AF5E2A52AD54763C1D7E3EAD033D4C631035E208E6EE53C48734DA6288E6D3F`.
This is a mathematical review with the source and reuse limits below.
It makes no Claim or Task decision.

### Boundary data, (4) and factorization (lines 10–40 and 79–123)

The constant terms give an analytic unit germ with the prescribed root and
\(R=z(X'/X-Y'/Y)/b\).
No integrality of the Taylor coefficients of \(G\) is used here.
The [total measure convention](../literature/Den09/Yin_U001.md#mahler-measure) uses natural log and probability arclength in each variable.
At a specialization with nonzero extremes, subtracting \(\log|A_r|\) from \(p_H\) gives the sum of positive log moduli, and subtracting \(\log|A_0|\) gives the sum of their negative parts in absolute value.
These are the two linear-factor forms of [centered Jensen](../literature/Hay59/Yin_U001.md#hay59-u001), including roots on the circle.
Addition gives \(B\) with all \(r\) occurrences.

On the boundary \(\log|A_r|,\log|A_0|\le p_H\le\log\ell(H)\) almost everywhere.
Each lower bound has at worst finitely many logarithmic singularities with integrable square, and each has nonnegative mean by the integer leading coefficient.
This proves the claimed finiteness and \(h\ge0\).
The nonnegative difference \(\log\ell(H)-\log|H|\) thus has finite double integral.
The inner exceptional specializations are null in either order, since one nonzero coefficient polynomial bounds the exceptional set in the other variable.
For fixed interior \(z\) the Poisson kernel is bounded and nonnegative.
Applying the polynomial factor inequality in \(z\) for each nonzero slice and integrating the difference proves \(p_H(z)\le\mathcal P_z p_H\).
In the two extreme logs there is equality since there are no open-disk zeros.
For a circle factor, \(\sqrt t\,|1-\xi\zeta|\le|1-t\xi\zeta|\le2\) for \(|\xi|=|\zeta|=1,\ 1/2\le t<1\) gives dominated radial passage.
Thus \(0\le B(z)\le\mathcal P_z B\), and the sum of squares is bounded by \(B(z)^2\le\mathcal P_z(B^2)\).

Write \(H=c(z)\prod_f f^{e_f}\) with distinct irreducible factors of positive \(w\)-degree.
Both extremes factor without cancellation, so \(c\) and each extreme of every \(f\) are units locally throughout the disk.
The \(f\) are primitive over \(\mathbb Z[z]\) and irreducible over \(\mathbb Q(z)\).
In characteristic zero \(f_w\ne0\) has lower degree, giving separability and \(\Delta\ne0\).
Degrees in either variable add, so \(\deg_z f\le D\) and \(\sum e_f k=r\).
Additivity of the integrable logarithms gives \(h=m(c)+\sum e_f h_f\), with each summand nonnegative by the same coefficient estimate.
The factor \(c\) contributes neither contact at zero nor a root in \(w\).

### The rational product and the center (lines 125–174)

At a simple root the derivative with \(w\) held fixed satisfies
\((\partial_z f)(z,y_i)=-R_i y_i f_w(z,y_i)\).
Consequently \(q(z,y_i)=(R-R_i)y_i f_w(z,y_i)/N\).
In descending powers the \(k-1\) shifted rows of \(f\) have a triangular high block with diagonal \(A\).
Reducing the remaining rows modulo \(f\) leaves multiplication by \(f_w\) on degrees below \(k\), up to transposition with the same basis order.
Evaluation at the simple roots diagonalizes this block.
There is no permutation sign, so
\[
  \Delta=A^{k-1}\prod_i f_w(z,y_i),\qquad
  \prod_i y_i f_w(z,y_i)=(-1)^k C_0\Delta/A^k .
\]
This includes \(k=1\), where \(\Delta=A\).
The same multiplication determinant for \(q\) shows rationality of its product of values even if its degree drops.
Reduction by \(f/A\) introduces only powers of \(A\) in denominators besides those already in \(R\).
At an interior point all roots are locally bounded, and the logarithmic derivative has at most a simple pole, even for multiple or common zeros of \(X,Y\).
The numerator costs at most \(k\) orders there.
Division in (5) can add at most the order of \(\Delta\) since \(A,C_0\) are nonzero.

Choose a small punctured disk excluding all other zeros of \(\Delta\) and all zeros of \(XY\).
Disjoint small circles around simple roots keep one root each under small perturbation of \(z\).
For instance, on each such circle the integral of \(w f_w/f\) divided by \(2\pi i\) gives that root holomorphically by partial fractions.
These local labels give a covering of degree \(k\), so a circuit permutes them and homotopic continuations agree.
With \(a=k!\), the substitution \(z=t^a\) kills this permutation.
The monic polynomials \(f(z,w)/A\) and \(w^k f(z,1/w)/C_0\) have bounded coefficients locally, bounding the branches and their reciprocals.
They extend at zero as analytic units.

Put \(g_0(t)=G(t^a)\) and write \(y_i(t)\) for a lifted branch.
If \(g_0/y_i=1+c t^l+O(t^{l+1})\) with \(l>0,\ c\ne0\), then
\[
 R(t^a)-R_i(t^a)=\frac{t}{a}\frac{(g_0/y_i)'}{g_0/y_i}
                  =\frac{lc}{a}t^l+O(t^{l+1}).
\]
The order \(l\) equals that of \(g_0-y_i\).
A nonmatching constant gives order at least zero for the derivative difference, and an identical branch gives the zero function.
In the nonzero product case,
\[
 a\,\operatorname{ord}_0\mathcal E_f
 \ \ge\ \sum_i\operatorname{ord}_t(g_0-y_i)
 \ =\ a\,\operatorname{ord}_0 f(z,G).
\]
This explains both the division by \(a\) and why no resultant order is lost at zero.
Taking powers \(e_f\) and adding proves (6).
A constant multiple of \(G\) among the branches can also make the product identically zero, which only strengthens the pointwise estimate.

As a check, take \(G=1,\ H=((w-1)^2-z^m)^e,\ N=me\) with \(m\) positive odd and \(e\ge1\).
Here \(A_0=(1-z^m)^e\), each lifted pair is \(1\pm z^{m/2}\), and \(\Delta=-4z^m\) for the irreducible quadratic.
Direct multiplication gives \(\mathcal E_f=-m^2z^m/(4N^2(1-z^m))\).
The order of \(\mathcal E\) is exactly \(me\), even with branching, repeated factors and boundary zeros.

### Pole allowances and constants in (7)–(9) (lines 176–250)

Write \(\Lambda=\log(1+(V+D)/N)\).
For a nonzero polynomial slice of degree \(d_0\) the Euler log derivative divided by \(t>0\) contributes at most \(5\log(1+d_0/t)\) in integrated positive log.
Indeed, with \(K(w)=(1+w)/(1-w)\), a nonzero root \(x\) gives \((1-K(z/x))/2\) for \(|x|\ge1\) or \((1+\overline{K(\bar x z)})/2\) on the circle for \(|x|<1\), before scaling.
Group by sign and range and take the absolute value of the real constant group.
A zero of order \(a\) at zero adds just \(a/t\) to that group for a polynomial.
For signed exponents the five nonnegative-real-part functions have center values with sum at most the total absolute weight divided by \(t\), counting the central order once.
Cauchy–Schwarz and \(|1+\sqrt5 Z|^2\ge1+5|Z|^2\) give the bound by the sum of the five logs of \(|1+\sqrt5 Z|\).
Each \(1+\sqrt5 Z\) has neither zeros nor poles in the disk, so centered Jensen by rational factorization and concavity give the sharper denominator \(\sqrt5 t\) inside the log.
This verifies the extension of [v94 (7)](../../claims/Yin_C_G0917_v94.md#green) to slices vanishing at the center.

The two summands of \(q/f\) cost one \(\log2\) for addition.
The three derivative bounds use \((D,N),(V,N),(k,1)\) as the respective weight and scale bounds.
Exceptional identically zero slices are null, and integrating nonnegative functions gives
\[
   \int J\,d\nu\le \log2+10\Lambda+5\log(1+k).
\]
This covers \(D=0\) or \(V=0\) and uses the degree in \(z\) of each factor only through \(D\).

For a nonzero specialization of \(q\), multiplication of linear factors bounds its coefficient length by \(2^k\exp(m_w(q))\), with \(m_w(q)\le p+J\).
Evaluation at \(y_i\) costs at most another \(\max(1,|y_i|)^k\).
The product therefore costs at most
\(k^2\log2+kJ+2kp-k\log|A|\) in logarithms.
Subtracting the log of the denominator in (5) cancels the last term exactly and leaves \(k^2\log2+kJ+W\).
Applying the evaluation bound to \(wf_w\), of length at most \(k2^k e^p\), gives
\(W\ge-k\log k-k^2\log2\).
Since \(k\log k\le k^2\), the choice \(3k^2\) makes \(L_f\) nonnegative and proves (8) even where the numerator product is zero.
All boundary statements here are almost everywhere.

For a nonzero interior point \(x\), the total pole order is bounded by
\[
 r\,\mathbf1_S(x)+\sum_f e_f\,\operatorname{ord}_x\Delta_f ,
\]
where \(\Delta_f\) denotes the resultant for \(f\).
This permits every coincidence and charges a distinct zero of \(XY\) just once with weight \(r=\sum e_fk\).
The unweighted sum of depths over \(S\) is at most \(M\).
For \(\Delta_f=z^a D_f\) with \(D_f(0)\ne0\), Jensen gives
\[
 \sum_{x\in Z_f}s(x)=m(\Delta_f)-\log|D_f(0)|\le m(\Delta_f).
\]
The sign and coefficient of \(-m(\Delta_f)\) in the mean of \(L_f\) thus pay the full cost even after multiplication by \(e_f\).
Also \(m(C_0)\ge0\).
Using \(\sum e_f k^2\le r^2\) and \(\sum e_f k h_f\le rh\), I obtain
\[
 \begin{aligned}
 U(0)&\le 1+rM+(8+\log2)r^2+2rh+10r\Lambda\\
     &\le 10r(r+h+M+\Lambda).
 \end{aligned}
\]
Here \(\log(1+k)\le k\) and \(r\ge1\).
In particular no height of a resultant survives.

For nonzero \(\mathcal E\) the boundary log is bounded above by \(\sum e_f L_f\).
In the rational factor formula, an interior pole adds its Green function and an interior zero subtracts it with the corresponding order.
Circle factors reproduce exactly by the radial limit already checked.
Keep the subtraction of at least \(Ns\) at zero and drop the other negative terms.
This proves the second part of (9) away from the listed points and zero, including any other zero by continuity.
For the zero product the estimate is immediate and one never integrates its logarithm.

### Single-valued energy and Green's identity (lines 252–311)

The Poisson terms are harmonic on compact subdisks by differentiation of the bounded kernels there against integrable data.
Thus \(U\ge1\) is regular near zero and tends to infinity at each listed point.
The closed band \(1/4\le U/(Ns)\le1/2\) avoids zero, those points and the outer circle by compact margins for each input.
At a critical point of value \(c\) the function \(U-cNs\) is harmonic and nonconstant by the singularity at zero and connectedness of the punctured disk off the finite set.
Its first nonzero homogeneous term is \(\Re(a w^l)\), \(l\ge2\), with gradient length \(l|a||w|^{l-1}\).
Division by \(Ns\) rescales this leading gradient and adds error \(O(|w|^l)\).
Hence the closed critical set in the band is discrete and finite.
The [regular-level construction](../../claims/Yin_C_G0917_v94.md#discrepancy) applies to this \(U\), independently of the shape or number of holes.

For the component containing zero, \(\partial_{\mathbf n}g=-|\nabla g|<0\) on every outer or inner boundary curve.
With \(d\omega=-\partial_{\mathbf n}g\,d\ell/(2\pi)\), [v94 (6)](../../claims/Yin_C_G0917_v94.md#green) reproduces the constant one and then \(U\), giving
\(\int s\,d\omega=U(0)/(\tau N)<4U(0)/N\).
The smooth functions used in this argument extend locally past the closure.
Away from zero the roots of each separate \(f\) are simple and nonzero there.
Intersections between different factors cause no problem since each has its own analytic labels.
Changes of labels preserve the sum \(v\), with \(e_f\) copies of each contribution.
Locally \(\log|y_i|\) is harmonic with gradient norm \(|R_i/z|\), giving precisely the stated Laplacian.

On the common cover of degree \(r!\), divisible by every \(k!\), put \(\alpha=1/(r!)\).
The lifted logarithms of moduli are smooth with bounded first derivatives near zero.
Hence \(v-v(0)=O(|z|^\alpha)\), \(\nabla v=O(|z|^{\alpha-1})\), and the sum-of-squares formula gives \(\Delta_{\rm plane}v=O(|z|^{2\alpha-2})\).
The constants here can depend on the input since the circle shrinks first.
The radial integral against \(g\) is dominated near zero by a constant times \(\int_0^\epsilon t^{2\alpha-1}\log(1/t)\,dt\).
On the small excision circle the outward normal points inward radially, so \(\partial_{\mathbf n}g=1/\epsilon+O(1)\).
The integral of \(g\partial_{\mathbf n}v\) is \(O(\epsilon^\alpha\log(1/\epsilon))\), and that of \(-v\partial_{\mathbf n}g\) tends to \(-2\pi v(0)\).
This gives (10) for \(v\) with no extra mass at the branch point.
In particular one subtracts \(v(0)\ge0\), which need not vanish.
Reproduction of \(\mathcal P(B^2)\) and (4) now give (11) with factor \(1/\pi\).

On \(\Omega\setminus\{0\}\), \(U<Ns/2\).
The geometric mean of the \(r\) absolute normalized differences bounds their minimum by \(e^{-Ns/(2r)}\), also for a zero product.
Squaring the triangle inequality and then using all branch energies avoids any measurable or analytic selection.
Since \(u\) is harmonic with \(u(0)=0\) and \(|\nabla u|=|R/z|\), (10) for \(u^2\) gives the two terms in (12).
The second one is bounded by
\[
  4N^2\int_0^1 t^{N/r-1}\log(1/t)\,dt=4r^2 .
\]
This remains finite for every \(N/r>0\), with no assumption that \(N\ge r\).

### Analytic and arithmetic transfer (lines 41–56 and 313–338)

For \(x=1/\gamma\) in the disk the modulus of the reflected linear factor divided by that of the original is \(|1-\bar x z|/|z-x|\).
Thus \(\log|O|-u\) has signs \(+1/b\) for \(X\) and \(-1/b\) for \(Y\).
Each \(G_x\) is harmonic near the closure and has mean \(s(x)\) under \(\omega\).
With all occurrences counted before cancellation the sum of absolute charges has mean \(M/b\).
Taking the square root in (12) proves the stated bound \(\sqrt2\|B\|_2+2r+M/b\).

For \(F=O\) or \(O^{-1}\), reversing the two blocks of the last row of \([I\ T_j(F)]\) minus an arbitrary combination of earlier rows gives exactly \(D_0,T_j(F)D_0\) with \(D_0(0)=1,\ \deg D_0<j\).
The corresponding complex row distance is the norm on the common kernel of the earlier rows by orthogonal projection.
Thus [v94 (10)](../../claims/Yin_C_G0917_v94.md#row) tests the value at zero of \(C=(P+FQ)/z^{j-1}\), holomorphic throughout the disk.
For \(\epsilon>0\), the Laplacian of \(\frac12\log(|C|^2+\epsilon)\) is \(2\epsilon|C'|^2/(|C|^2+\epsilon)^2\).
On the boundary,
\[
 |C|^2+\epsilon\le e^{2(j-1)s+2|\log|O||}
                      \big(2(|P|^2+|Q|^2)+\epsilon\big).
\]
The Poisson majorants of the two polynomial squares have combined \(\omega\)-mean at most one by orthogonality and the row constraint.
Use (10), log concavity and then the scalar limit \(\epsilon\downarrow0\).
With \(j=\max(1,\lceil V\rceil)\) and \(j-1\le V\) this gives exactly line 327 for both signs, including \(j=1\).

Cancel a primitive common divisor to get a coprime integral pair \(P_0,Q_0\) normalized at zero.
The divisor and cofactors have constant terms of modulus one.
Multiplicativity of reflection with positive values at zero preserves \(O\), and nonnegative measures of the removed factors give \(m(Q_0)\le m(Y)\) and \(m(P_0)\le m(X)\).
For [v87 (4)](../../claims/Yin_C_G0917_v87.md#energy) the weights are \(1/b\) on each side and \(\theta=(\deg P_0+\deg Q_0)/(2bj)\le1/2\).
The actual-degree resultant is a nonzero integer, including the constant cases, so its log divided by \(b^2\) is nonnegative.

I checked the following steps of that lower bound in the current argument.

* With the smooth normalized multipliers of [v87](../../claims/Yin_C_G0917_v87.md#smooth), the row is contractive and the first multiplier invertible.
  The compression determinant is \(e^{-2j(\bar F-\bar q)}J_j^2\) in that notation and successive Schur complements lie in \((0,1]\).
  The full operator factorization uses \(A/B+\overline{B/A}=1/(\bar A B)\), with analytic \(1/B\) acting first.
  In [the commutator](../../claims/Yin_C_G0917_v87.md#commutator) the omitted negative indices enter with positive sign, giving trace \(\sum_{k>0}k\beta_k\bar\alpha_k\).
  Exponential decay for fixed smoothing makes the derivative and difference from identity absolutely summable uniformly along the path.
  Thus the identity-extended compressions converge with their inverses for large sizes, and the integrated real trace tends to \(2[p-F,q-F]\).
  Monotonicity then gives the finite lower bound after halving the log determinant.
* The [root evaluations](../../claims/Yin_C_G0917_v87.md#arithmetic) use \(e^{-s}\bar u\), so the damping on a pair is \(e^{-2s}\).
  Squaring gives \(|1-e^{-2s}z|\ge e^{-s}|1-z|\) for \(|z|\le1\).
  At opposite sides reflection gives the normalized distance exactly, and on the same side the squared excess is \((1-|u|^2)(1-|v|^2)\).
  The loss \(V_P\bar q\) in v87 (10) cancels in (11), leaving \(sV_PV_Q/2\) to tend to zero.
  Coprimality rules out simultaneous boundary zeros, giving uniform convergence of the log Euclidean norm.
  Finite matrices converge entrywise and energy is lower semicontinuous by finite subsums.
  The [reverse column distances](../../claims/Yin_C_G0917_v87.md#minima) multiply to \(J_j\) and increase weakly with length by truncation, so \(\log J_j\le j\log\rho_j\).

For \(t_+=b^{-1}\int\log^+|X/Y|\,d\nu\) this yields
\[
  \log\rho_j(O)\ge(1-\theta)t_+-\theta m(Q_0)/b
                      \ge t_+/2-m(Y)/(2b).
\]
Interchanging entries gives the negative part with loss \(m(X)/(2b)\).
The positive and negative parts sum in mean to \(T\), so substitution gives
\[
 T\le 2\log2+4\sqrt2\|B\|_2+8r+5M/b+16VU(0)/N.
\]
Together with the explicit bound above for \(U(0)\) this proves (1), including \(V=0\).
For (2), truncation in \(z\) preserves the two nonzero constant extremes, \(r\) and the congruence since the germ is regular.
The new degree is below \(N\), height at most \(\log\ell(H)\), and \(0\le B_{\rm new}\le2\log\ell(H)\) since the absolute extreme values are at least one.
Thus \(\Lambda_{\rm new}\le\log(2+C)\) and (2) follows with dependence only on \(C\).
This does not require the original degree in \(z\) to be bounded.

### Original polynomials and the quadratic example (lines 58–71 and 343–359)

If (3) fails for fixed \(\eta,R,L\), take \(0<m(P)\to0\) in the stated class.
With \(X=P,\ Y=1,\ b=1,\ N=\lceil\eta d\rceil\) we have \(V/N\le1/\eta\) and eventually \(M\le1\).
Thus (2) bounds \(\|\log|P|\|_1\) uniformly even for varying equations.
In [v96 (3)](../../claims/Yin_C_G0917_v96.md#statement) take instead \(X=Y=1\), an independent integer tending to infinity in place of \(b\), and the single additional factor \(P\) of weight one.
The entire germ is integral and both main lists are empty.
By Jensen, \(m(P)>0\) with \(P(0)=1\) forces a root in \(0<|z|<1\).
Its multiplicity is a nonzero residue of \(P'/P\) at a nontorsion point.

I checked the [whole-list argument](../../claims/Yin_C_G0917_v96.md#boundary) at this specialization.
Successive removal of binomial powers gives integer Euler exponents \(a_n\).
Finite support would force the rational logarithmic derivative to have poles only at roots of unity.
For \(n>0\), the formal negative log of \(1-\gamma z\) has coefficient \(\gamma^n/n\), whereas \(-2\log|1-\gamma z|\) has circle coefficient \((\gamma/\max(1,|\gamma|)^2)^n/n\).
Hence \(-2\log|P|\,d\nu\) is real even and interpolates \(Ja-r\) at all positive orders with the exact sign in [v95 (1)](../../claims/Yin_C_G0917_v95.md#lists).
The additional list retains every exterior occurrence, is invariant under complex conjugation and has unweighted depth \(\delta=m(P)\to0\).
On a bounded-norm subsequence the variation bound is common to all horizons.
Eventually the auxiliary integer exceeds the v95 threshold and its logarithm exceeds the fixed \(A\).
For each such input let the horizon grow, giving absolute mass at most \(K\) for an infinite list of nonzero integer entries at its occupied indices, a contradiction.

In fact the empty main list permits checking this use already through [v95 (10)](../../claims/Yin_C_G0917_v95.md#spacing).
At fixed occupied rank \(T_0\) the omitted shallow part costs at most \(2e\delta\), and the retained logarithmic derivatives cost at most \(\delta\) after scaling and before multiplication by the clearing product of modulus at most \(e^\delta\).
The resulting successive bound \(W_{T_0}\) on mass can depend on the rank.
The dyadic shallow bands telescope per label and the retained counts satisfy \(\sum_m J_m/m\le2\delta\).
The commutator integrals therefore sum to \(o(1)\) in \(L^1\), and multiplication by the common maximal function of weak type \((1,1)\) gives convergence in measure at this fixed rank.
The smoothed column sum has quadratic norm \(O(W_{T_0})\), so its integral on the exceptional set tends to zero.
This gives a rank-independent variation bound on the first quarter and [v25 (7)](../../claims/Yin_C_G0917_v25.md#interpolation) bounds its integer mass.
After its removal only the first three harmonics of any remaining column can occur.
The main approximant is one, of degree zero, and the extra product differs from one in quadratic norm by at most \(\sqrt{e^{2\delta}-1}\).
The coefficient error is thus \(O(W_{T_0}\sqrt\delta)\) through the inclusive endpoint.
The tolerance in [v25 (9)](../../claims/Yin_C_G0917_v25.md#approximation) depends only on the common variation bound, so the resulting mass bound is independent of \(T_0\).
Fixing a larger rank before taking the limit is impossible.
No angular or pole-transfer extension for the additional list is needed here.

For \(H=w^2-Aw+1\) the two extremes are one and \(\ell(H)=2+\ell(A)\).
Division by the unit \(P\) preserves the order of the congruence with \(P+P^{-1}-A\).
At \(A=2+16z^2\) the discriminant is \(64z^2(1+4z^2)\).
The displayed positive choice of sign follows by division by two, and
\[
 4^n\binom{1/2}{n}
 =2(-1)^{n-1}\binom{2n-2}{n-1}/n
 =2(-1)^{n-1}\left(\binom{2n-2}{n-1}-\binom{2n-2}{n}\right)
\]
for \(n\ge1\).
The simple zeros at \(\pm i/2\) preclude a rational square root.
For instance truncation at odd degree \(d\ge3\) has error of order \(d+2\) against this branch and order one against the other, giving equation order \(d+3\).
This illustrates agreement, with no assertion of small measure or examples for every prescribed fraction.

### Unrotated divergence and what would suffice (lines 361–370)

I used [v41 (1)–(2)](../../claims/Yin_C_G0917_v41.md#statement) with \(b\to\infty\), constant-one integral entries, a full integral unit root, a surviving nontorsion divisor, and \(M\le M_0<(\log2)/8\).
The common power \(p\ge2\) must send each negative exterior occurrence to a positive occurrence on the original lists.
It may vary by input and need not be injective.
Here are my checks on the proof of that premise.

* Failure of divergence gives a subsequence with \(m(X-Y)\le C_0 b\).
  The surviving divisor implies \(X\ne Y\) and infinite Euler support.
  The [v29 deletion](../../claims/Yin_C_G0917_v29.md#bounds) uses \(\Lambda=e^{M_0}\) and its own clearing product.
  At \(n=n_{k_0+1}\) the retained count cannot be zero since \(k_0+1\) occupied entries cost at least \(k_0+1\).
  Hence \(D_*=n/\log b\ge1/(10M_0)>1\) for a positive choice of the stated bound.
  The [rank ratios](../../claims/Yin_C_G0917_v29.md#ranks) give \(n_T-n\le C_TD_*\) eventually for each fixed \(T>k_0\).
  At that fixed initial rank [v28 (2)](../../claims/Yin_C_G0917_v28.md#statement) holds eventually.
  In the [radial estimate](../../claims/Yin_C_G0917_v27.md#statement) the first nonzero coefficient of \(X-Y\) is a nonzero integer, so \(Z_D\le m(X-Y)\) and \(h_{1/n}\ll_{k_0,M_0}1+m(X-Y)\).
  [v26 (3)–(4)](../../claims/Yin_C_G0917_v26.md#reflection) therefore gives one bounded interpolation through \(2n\), including crossings under rescaling.
  In [C0147 v213 (4)](../../claims/Yin_C_G0147_v213.md#statement) the exterior weights are \(\pm1/b\) and the raw depth is at most \(M_0\), so the initial mass is bounded.
  Subtracting the [harmonic columns](../../claims/Yin_C_G0147_v130.md#coordinates) through \(n\) gives the interpolation of the exterior sum for v34.
* At \(h_*=\lfloor\sqrt{nD_*}\rfloor\), \(h_*/D_*\to\infty\) and \(h_*/n\to0\).
  Removing columns strictly before \(n\) leaves only first harmonics up to \(n+h_*-1\).
  For \(0<\alpha_0<1\), the two Poisson modulations cost at most \(2M_0 b^{\alpha_0(1+h_*/n)-1}=o(1)\) on discarded occurrences.
  The minus sign of the retained logarithmic derivatives gives the translated coefficient \((1+l/n)e_{n+l}\) for \(0\le l<h_*\).
  Real symmetry, the bounded derivative cutoff kernel and the unit integral of each Blaschke log derivative give the real pair and uniform numerator norm.
  At \(\alpha_0=1/2\) the denominator has at most \(2M_0D_*\) factors and center modulus at least \(e^{-M_0}\), with actual pole mass at most \(M_0\).
* At scale \(R_*\), a pole in a rectangle with \(\Re s\ge v_->0\) and \(|\Im s|\le T_0\) requires membership in the arc union of [v34 (2)](../../claims/Yin_C_G0917_v34.md#statement) with threshold \(v_-n/R_*\) and any positive aperture at least \(T_0/(2\pi v_-)\).
  The contour count uses the retained occurrences and is integral even at coincidences.
  Its strict bound below one forces a negative neighbor of a positive label, whence powering increases depth by at least \(3/2\) per step outside an exceptional set of measure \(O(1/L)\) for threshold \(L\) and bounded interpolation cost.
  The threshold divided by \(\log b\) tends to infinity on every smaller-scale subsequence and is \(v_->1\) at \(D_*\) for upper rectangles.
  For lower rectangles take a new cutoff above the upper edge and below one, preserving the same Taylor data.
  This is precisely the allowed witness change in [v40 (4)](../../claims/Yin_C_G0917_v40.md#statement).
  Its uniform \(L_*\) is independent of every fixed multiple of \(D_*\), including when \(D_*\) stays bounded.
  Choosing \(T>k_0+L_*\) first and then a multiple larger than \(1+C_T\) contradicts the occupied count.

Returning from rank indices to the notation of v98, the pointwise bound \(|X-Y|\le2|Y|\max(1,|X/Y|)\) almost everywhere gives \(T\ge(m(X-Y)-m(Y)-\log2)/b\to\infty\).
Under \(V=O(N)\), (2) forces \(r(r+\log\ell(H))\to\infty\) for the stipulated equations.

For the first dyadic \(b=2^j\) with \(b\mu\ge u_0\), fix \(0<u_0<(\log2)/48\).
Then \(b\to\infty,\ b\mu<2u_0\) eventually and \(M=3b\mu<6u_0\).
The full reversed characteristic polynomials \(F_{2b},F_b\) have degree \(d\) even after collisions.
The coefficient congruence at \(j+1\) gives \(F_{2b}/F_b\equiv1\bmod 2^{j+1}\).
In extracting the root the multiplier of the \(l\)-th binomial term has valuation \(l-v_2(l!)\ge1\) for \(l\ge1\).
Recursion at odd primes divides by a unit.
Thus the entire germ is integral.
Squaring matches the exterior occurrences and unequal measures force a surviving nontorsion divisor.
Now \(V=2d/b\) and \(V/N\le2/c\) at every fixed \(c>0\) in the claim.
A shrinking sequence for the full problem supplies such unit minima since below \(\log2\) the leading and nonzero trailing coefficients have modulus one and a positive-measure irreducible factor can be selected.
Bounded \(w\)-degree and length with constant nonzero extremes on a subsequence of every such family would contradict divergence.
No such equations are produced.
Interior extreme zeros can obstruct (4) and (11) in general, and the proof uses integer coefficients essentially in the height, pole and resultant estimates.

### Source completeness, reuse and scope of a decision

**Source note for line 107.**
The candidate names Gauss's lemma without a precise local citation there.
I verified [Hungerford, Hun74, III.6.10–14, pp. 161–164](../../literature/pdf/Hun74.pdf#page=187), especially Lemma 6.13 and Theorem 6.14, for the factorization over \(\mathbb Z[z]\), passage to \(\mathbb Q(z)\) and simple roots over a splitting field.
The responsible decision can cite this passage for that input.
I found no remaining source uncertainty affecting the conclusion.
The [resultant convention](../literature/JT26/Yin_U001.md#polynomial-conventions) agrees with (5), whose determinant calculation is local.

I accept the classical inputs at statement and applicability depth.
I checked the retained [Hay59, Part I, §1.2, p. 4, (1.2)](../../literature/pdf/Hay59--tifr17.pdf#page=8) for the centered formula, [Shapiro, Sha23, Theorem 7.36, p. 78](../../literature/pdf/Sha23.pdf#page=78) on bounded punctured-disk functions, [ABR01, p. 4, (1.1)–(1.2)](../../literature/pdf/ABR01.pdf#page=12) on smooth excised domains, and [Mazur–Petrenko, MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) for the integral companion matrix.
I used the recorded [disk root count](../literature/Sha23/Yin_U001.md#rouche-disk) with strict boundary inequality, [Poisson inspection](../literature/ABR01/readme.md#selected-poisson-attribution) for probability and harmonic reproduction, and [Blaschke derivative](../literature/GMR18/Yin_U001.md#gmr18-u001) with all multiplicities.
The Den09 height qualification and Hay59's earlier display issue do not enter these uses.
I did not re-audit entire source proofs, determine priority or perform proof-assistant verification.

I compared the following independent findings after the mathematical checks.

* [R1647](Yin_R_G1647_v1.md#finding) covers the domain, real weights, Green identity, reflection, coefficient and arithmetic arguments of [v94](../../claims/Yin_C_G0917_v94.md#decision-original-germ).
  Its candidate predates the qualifications in lines 68–69 on order and division by \(N\).
  The 17,655-byte proof I read matches the digest recorded in [R1650](Yin_R_G1650_v1.md#finding).
  I checked the actual v79, v86 and v87 passages directly and retained the additive loss in [R1628](Yin_R_G1628_v1.md#finding).
  Its DIK13 §3 through (81) and PS24 v1, Theorem 1.1 and Proposition 1.2 checks supply attribution for the locally proved commutator and root calculations.
* The 15,703-byte [v96 proof](../../claims/Yin_C_G0917_v96.md#decision-vanishing-corrections) matches [R1649](Yin_R_G1649_v1.md#finding).
  For [v95](../../claims/Yin_C_G0917_v95.md#decision-additional-exterior-list), reversing only the locator changes at lines 84 and 340 in memory reproduces the 25,757-byte input of [R1648](Yin_R_G1648_v1.md#finding).
  The links now identify [v29 (12)](../../claims/Yin_C_G0917_v29.md#endpoint) and separate [v40's first error](../../claims/Yin_C_G0917_v40.md#error) from [division](../../claims/Yin_C_G0917_v40.md#inverse).
  I rely on [R1544](Yin_R_G1544_v1.md#finding) for the finite contradiction behind v25 (7), including the one-sided tests, common polynomial in both sieves, period recovery and its Sanders source qualifications.
  The v25 proof and full C0147 v210 and v211 texts match its digests.
* The 13,546-byte [v41 proof](../../claims/Yin_C_G0917_v41.md#decision-fixed-positive-window) matches [R1563](Yin_R_G1563_v1.md#finding).
  I use its independent coverage of the underlying radial, fixed-rank and Laurent arguments at its explicit bindings, with [R1562](Yin_R_G1562_v1.md#finding) on the matching v40 proof.
  In particular [v39 (7)](../../claims/Yin_C_G0917_v39.md#finite) uses the horizon before the first disagreement, while [v39 (6)](../../claims/Yin_C_G0917_v39.md#zero-face) gives the zero face at the pole scale.
  [v37](../../claims/Yin_C_G0917_v37.md#statement) uses the original witnesses for mass and the boundary integral and permits replacements only for exclusion.
  The strict mass threshold in [v36 (2)](../../claims/Yin_C_G0917_v36.md#statement) is retained, and [JKS24, Theorem 1.1(i)](../literature/JKS24/Yin_U001.md#jks24-u001) uses \(1/26\) and distinct integer frequencies after cancellation.
  I checked these interfaces without repeating all earlier proofs or assuming byte identity for every historical input.

For adoption at this scope use the statement including the equation definition and all six argument sections from the root means through the applications.
The finite proof uses the specified parts of v94 and the weighted lower bound, independently of either divergence result.
The polynomial gap uses only the first conclusion of v96 (3).
The last test uses v41 and the full-power and unit reductions.
[C0912 v3](../../claims/Yin_C_G0912_v3.md#sparse-ratio) concerns an exact identity and [v97](../../claims/Yin_C_G0917_v97.md#statement) allows complex linear models with an integral prefix.
These are comparisons only.
This finding gives no completion assessment of [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v98 statement](../../claims/Yin_C_G0917_v98.md#statement) | Complete statement, definitions and normalizations, (1)–(3), absolute and parameter-dependent constants and all subsequent assertions. |
| [Finding](#finding) | [C0917 v98 equation](../../claims/Yin_C_G0917_v98.md#equation) | Degree, nonvanishing, specialization conventions, two means, norm, Taylor order and constant-extreme subclass. |
| [Finding](#finding) | [C0917 v98 roots](../../claims/Yin_C_G0917_v98.md#roots) | All of (4), boundary integrability, Poisson inequalities, irreducible factors, separability, degrees, heights and multiplicities. |
| [Finding](#finding) | [C0917 v98 product](../../claims/Yin_C_G0917_v98.md#product) | Full (5)–(6), sign, rationality, pole orders, continuation, local parameter, infinite orders and product with repetitions. |
| [Finding](#finding) | [C0917 v98 envelope](../../claims/Yin_C_G0917_v98.md#envelope) | Full (7)–(9), both slice derivatives, evaluation bounds, nonnegativity, all charges, cancellation and rational majorization. |
| [Finding](#finding) | [C0917 v98 energy](../../claims/Yin_C_G0917_v98.md#energy) | Full (10)–(12), regular level, orientation, punctured limit, branch energies, pointwise minimum and radial integral. |
| [Finding](#finding) | [C0917 v98 finish](../../claims/Yin_C_G0917_v98.md#finish) | Both reflections, both length bounds, integral reduction, retained losses, constants in (1) and truncation in (2). |
| [Finding](#finding) | [C0917 v98 applications](../../claims/Yin_C_G0917_v98.md#applications) | Proof of (3), quadratic jets, exact series and truncation, unrotated divergence, dyadic scales, conditional criterion and limitations. |
| [Finding](#finding) | [C0917 v94 statement](../../claims/Yin_C_G0917_v94.md#statement) | Germs, reflection, power conventions, degrees and coefficient minima. |
| [Finding](#finding) | [C0917 v94 real weights](../../claims/Yin_C_G0917_v94.md#real-weights) | Euler derivative, simple poles and signed weights before reduction. |
| [Finding](#finding) | [C0917 v94 discrepancy](../../claims/Yin_C_G0917_v94.md#discrepancy) | Rational factor estimate, compact band and regular component for the modified majorant. |
| [Finding](#finding) | [C0917 v94 green](../../claims/Yin_C_G0917_v94.md#green) | (6) with outward normal and (7) for arbitrary real weights, applied also to slices after removing a central monomial. |
| [Finding](#finding) | [C0917 v94 transfer](../../claims/Yin_C_G0917_v94.md#transfer) | Signs and harmonic mean of each reflection charge only. |
| [Finding](#finding) | [C0917 v94 row](../../claims/Yin_C_G0917_v94.md#row) | Reversal, complex row norm and regularized submean estimate for each reflected orientation. |
| [Finding](#finding) | [C0917 v94 arithmetic](../../claims/Yin_C_G0917_v94.md#arithmetic) | Integral pair at length at least the reduced weighted degree, denominator loss and uncorrected full-power length. |
| [Finding](#finding) | [C0917 v79 actual](../../claims/Yin_C_G0917_v79.md#actual) | Nonnegative real parts, signs, boundary conjugation and centering of the five groups. |
| [Finding](#finding) | [C0917 v86 statement](../../claims/Yin_C_G0917_v86.md#statement) | Constant-one primitive factorization and coprime reduction. |
| [Finding](#finding) | [C0917 v86 reflection](../../claims/Yin_C_G0917_v86.md#reflection) | Positive normalization, multiplicativity and preservation of the reflected power. |
| [Finding](#finding) | [C0917 v86 least squares](../../claims/Yin_C_G0917_v86.md#least-squares) | Definition and existence of the complex coefficient minimum. |
| [Finding](#finding) | [C0917 v86 outer](../../claims/Yin_C_G0917_v86.md#outer) | Poisson reproduction for linear factors through circle zeros. |
| [Finding](#finding) | [C0917 v86 criterion](../../claims/Yin_C_G0917_v86.md#criterion) | Extraction of a shrinking family of unit minima from failure of the unrestricted gap. |
| [Finding](#finding) | [C0858 v21 rows](../../claims/Yin_C_G0858_v21.md#rows) | Coefficient functional on the earlier kernel only. |
| [Finding](#finding) | [C0917 v87 statement](../../claims/Yin_C_G0917_v87.md#statement) | Reflected bases and choice of analytic powers. |
| [Finding](#finding) | [C0917 v87 weighted entries](../../claims/Yin_C_G0917_v87.md#weighted-entries) | Equal weights 1/b, actual degrees, resultant and positive-part normalization. |
| [Finding](#finding) | [C0917 v87 energy](../../claims/Yin_C_G0917_v87.md#energy) | Lower side of (2) and (4) and comparison to the minimum at the chosen length. |
| [Finding](#finding) | [C0917 v87 smooth](../../claims/Yin_C_G0917_v87.md#smooth) | Row contraction, finite compression and multiplication identity. |
| [Finding](#finding) | [C0917 v87 commutator](../../claims/Yin_C_G0917_v87.md#commutator) | Trace sign, decay, finite-section limit and factor of two for the lower bound. |
| [Finding](#finding) | [C0917 v87 arithmetic](../../claims/Yin_C_G0917_v87.md#arithmetic) | Damping, cross evaluation, signs, lost degree term and passage past circle zeros. |
| [Finding](#finding) | [C0917 v87 minima](../../claims/Yin_C_G0917_v87.md#minima) | Reverse distances and monotonicity needed for (4). |
| [Finding](#finding) | [C0917 v87 powers](../../claims/Yin_C_G0917_v87.md#powers) | First dyadic crossing with full multiplicities and its fixed threshold. |
| [Finding](#finding) | [C0917 v96 statement](../../claims/Yin_C_G0917_v96.md#statement) | First divergence in (3) for one integral polynomial and empty main lists. |
| [Finding](#finding) | [C0917 v96 costs](../../claims/Yin_C_G0917_v96.md#costs) | Absolute first moment, independent auxiliary parameter and unweighted extra depth. |
| [Finding](#finding) | [C0917 v96 boundary](../../claims/Yin_C_G0917_v96.md#boundary) | Whole-list interpolation, signs, nonzero residue and impossibility of finite Euler support. |
| [Finding](#finding) | [C0917 v95 statement](../../claims/Yin_C_G0917_v95.md#statement) | Infinite-list consequence of (2) with empty main list at fixed variation. |
| [Finding](#finding) | [C0917 v95 lists](../../claims/Yin_C_G0917_v95.md#lists) | Positive frequencies, conjugation, weight one, raw depth and fixed-input horizon limit. |
| [Finding](#finding) | [C0917 v95 cutoff](../../claims/Yin_C_G0917_v95.md#cutoff) | Shallow terms, pole clearing and mass through a fixed rank for the additional list. |
| [Finding](#finding) | [C0917 v95 smoothing](../../claims/Yin_C_G0917_v95.md#smoothing) | Dyadic estimates, commutator and first-quarter uniformity with zero main depth. |
| [Finding](#finding) | [C0917 v95 spacing](../../claims/Yin_C_G0917_v95.md#spacing) | Degree-zero main approximant, inclusive endpoint, variation and stability through (10). |
| [Finding](#finding) | [C0917 v22 euler](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion and unique formal exponents. |
| [Finding](#finding) | [C0147 v130 coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Harmonic columns with the negative-log sign and square-integrable radial limit. |
| [Finding](#finding) | [C0917 v25 finite](../../claims/Yin_C_G0917_v25.md#finite) | Finite contradiction under the displayed cutoff hypotheses, using R1544 for the specified sieve, period and summation inputs. |
| [Finding](#finding) | [C0917 v25 interpolation](../../claims/Yin_C_G0917_v25.md#interpolation) | (7), unrestricted mean, exact integer prefixes and the bounded kernel of the one-sided derivative cutoff. |
| [Finding](#finding) | [C0917 v25 approximation](../../claims/Yin_C_G0917_v25.md#approximation) | Uniform tolerance (9) with an even residual correction and fixed variation bound. |
| [Finding](#finding) | [C0917 v41 statement](../../claims/Yin_C_G0917_v41.md#statement) | All hypotheses for (2), strict window, variable common power and full lists in (3)–(4). |
| [Finding](#finding) | [C0917 v41 indices](../../claims/Yin_C_G0917_v41.md#indices) | Fixed deletion, real measure through twice the endpoint, mass and angular input. |
| [Finding](#finding) | [C0917 v41 witness](../../claims/Yin_C_G0917_v41.md#witness) | Taylor translation, scale, pole orders, real symmetry and analytic norms. |
| [Finding](#finding) | [C0917 v41 exclusion](../../claims/Yin_C_G0917_v41.md#exclusion) | Every smaller-scale subsequence, both kinds of rectangles and order of the final rank choices. |
| [Finding](#finding) | [C0917 v41 applications](../../claims/Yin_C_G0917_v41.md#applications) | Uncorrected powers, integral root, surviving divisor and first crossing. |
| [Finding](#finding) | [C0917 v24 statement](../../claims/Yin_C_G0917_v24.md#statement) | Integer radial cost at fixed occupied rank as used by v29, with R1563 coverage. |
| [Finding](#finding) | [C0917 v27 statement](../../claims/Yin_C_G0917_v27.md#statement) | (4) for the radial mean at the fixed initial count in v28, with R1563 coverage. |
| [Finding](#finding) | [C0917 v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Scaled correction and interpolation through twice the endpoint. |
| [Finding](#finding) | [C0917 v26 test](../../claims/Yin_C_G0917_v26.md#test) | Both Poisson modulations, signs and cost of omitted occurrences. |
| [Finding](#finding) | [C0917 v28 statement](../../claims/Yin_C_G0917_v28.md#statement) | Occupancy condition and absolute mass part of (3) at fixed rank. |
| [Finding](#finding) | [C0917 v28 reflection](../../claims/Yin_C_G0917_v28.md#reflection) | Single real even measure in (6) on the doubled interval. |
| [Finding](#finding) | [C0147 v213 statement](../../claims/Yin_C_G0147_v213.md#statement) | Mass bound (4) for uniformly bounded weights and bounded raw depth at fixed rank, with R1563 coverage. |
| [Finding](#finding) | [C0917 v29 bounds](../../claims/Yin_C_G0917_v29.md#bounds) | First part of (A) with the clearing product itself and uniform deletion. |
| [Finding](#finding) | [C0917 v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) | Boundary Poisson derivative for each occurrence, pole removal and variation. |
| [Finding](#finding) | [C0917 v29 commutator](../../claims/Yin_C_G0917_v29.md#commutator) | Measure maximal estimate and kernel errors in the smoothing argument. |
| [Finding](#finding) | [C0917 v29 endpoint](../../claims/Yin_C_G0917_v29.md#endpoint) | Two modulations in (12) and the residual through the endpoint. |
| [Finding](#finding) | [C0917 v29 spacing](../../claims/Yin_C_G0917_v29.md#spacing) | Fejér approximation, harmonic correction and the bound before the final interval. |
| [Finding](#finding) | [C0917 v29 ranks](../../claims/Yin_C_G0917_v29.md#ranks) | (18) converted to an additive interval for each fixed rank. |
| [Finding](#finding) | [C0917 v34 statement](../../claims/Yin_C_G0917_v34.md#statement) | Inverse angles, threshold, interpolation and uniformity for a common power in (2). |
| [Finding](#finding) | [C0917 v34 contour](../../claims/Yin_C_G0917_v34.md#contour) | Bounds on the selected circle with counts restricted to retained labels. |
| [Finding](#finding) | [C0917 v34 balance](../../claims/Yin_C_G0917_v34.md#balance) | Strict integer count, depth iteration and measure of exceptional arcs. |
| [Finding](#finding) | [C0917 v40 statement](../../claims/Yin_C_G0917_v40.md#statement) | All premises of (4), permitted witness changes and a bound common to fixed multiples. |
| [Finding](#finding) | [C0917 v40 error](../../claims/Yin_C_G0917_v40.md#error) | First disagreement, earlier horizon and derivative error through that coefficient. |
| [Finding](#finding) | [C0917 v40 inverse](../../claims/Yin_C_G0917_v40.md#inverse) | Order of regularization and coefficient limits in the short relation. |
| [Finding](#finding) | [C0917 v40 limit](../../claims/Yin_C_G0917_v40.md#limit) | Reduced Laurent pair, zero face, line, pole mass and boundary integrability, with R1562 and R1563 coverage. |
| [Finding](#finding) | [C0917 v40 length](../../claims/Yin_C_G0917_v40.md#length) | Integer-period estimate at distinct specializations and endpoint after cancellation. |
| [Finding](#finding) | [C0917 v39 statement](../../claims/Yin_C_G0917_v39.md#statement) | Separate hypotheses of (6) and (7) used by v40, with R1563 coverage. |
| [Finding](#finding) | [C0917 v37 statement](../../claims/Yin_C_G0917_v37.md#statement) | Individual hypotheses for exclusion, pole mass and boundary integral, with R1563 coverage. |
| [Finding](#finding) | [C0917 v36 statement](../../claims/Yin_C_G0917_v36.md#statement) | Part 2 at the normalized coprime pair and strict log-measure threshold, with R1563 coverage. |
| [Finding](#finding) | [C0917 v25 mixed](../../claims/Yin_C_G0917_v25.md#mixed) | Full-power congruence (16) and integral root with either orientation at the dyadic exponent. |
| [Finding](#finding) | [C0911 v1 digits](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient congruence for powered lists before degree reduction. |
| [Finding](#finding) | [C0345 v206 congruence](../../claims/Yin_C_G0345_v206.md#congruence) | Exterior power traces, repeated roots and characteristic-polynomial congruence. |
| [Finding](#finding) | [C0858 v4 root test](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one at the prime two and recursion at the other primes. |
| [Finding](#finding) | [C0912 v3 sparse ratio](../../claims/Yin_C_G0912_v3.md#sparse-ratio) | Comparison only with the exact Laurent equation. |
| [Finding](#finding) | [C0912 v3 gap test](../../claims/Yin_C_G0912_v3.md#gap-test) | Context of the exact powered-minimum test only. |
| [Finding](#finding) | [C0917 v97 statement](../../claims/Yin_C_G0917_v97.md#statement) | Comparison only with the complex sparse linear test and its integral-prefix condition. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Probability normalization, total logarithm, product and monomial conventions. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen including circle zeros after removal of any central power. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=187) | III.6.10–14, pp. 161–164, content, primitive irreducibility, polynomial factorization and separability. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Leading coefficient power and root multiplicity convention in the resultant. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Stability of each simple-root count on a small disk in the local check. |
| [Finding](#finding) | [Sha23](../../literature/pdf/Sha23.pdf#page=78) | Theorem 7.36 for the bounded lifted roots and their inverses. |
| [Finding](#finding) | [ABR01 kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Unit disk Poisson kernel, mass and continuous harmonic reproduction. |
| [Finding](#finding) | [ABR01 identity](../../literature/pdf/ABR01.pdf#page=12) | Printed p. 4, (1.1)–(1.2), outward normals on the smooth region after excision. |
| [Finding](#finding) | [GMR18 U001](../literature/GMR18/Yin_U001.md#gmr18-u001) | Single-factor and product derivatives on the unit circle in the v41 argument. |
| [Finding](#finding) | [JKS24 U001](../literature/JKS24/Yin_U001.md#jks24-u001) | Long-average inequality and integer period used in the v40 length bound. |
| [Finding](#finding) | [MP10](../../literature/pdf/MP10.pdf#page=2) | Theorem 1.1(ii) at the dyadic exponent with original matrix dimension. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial question and normalization for scope comparison only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Scope of the sufficient condition for the unrestricted question only. |
