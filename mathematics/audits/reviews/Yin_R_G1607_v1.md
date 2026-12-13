---
author: Yin
---

# Independent review of the finite Taylor section and rational approximation bounds

<a id="finding"></a>
## Whole-proof finding

At 2026-12-13T02:18 UTC an independent reviewing agent for Yin checked the entire [C917 v77 candidate](../../claims/Yin_C_G0917_v77.md#statement), SHA-256 `65C7E5A64B5ABC134F3D9E25353801C407F60427FBC2DDF2548C598D9F889827`.
The reviewer had no part in development and received the fixed input and review questions without proposer discussion.
I formed my findings from the argument and its mathematical inputs before consulting the [earlier review of the boundary factor](Yin_R_G0562_v371.md#sylvester-row-integral-review).
I checked that construction directly and used the recorded source inspections at the scopes below.

**The proof supports adoption of (1)–(7) with the stated hypotheses**, including the auxiliary estimate (8), the normalization assertion and the joint analytic bound.
I find no mathematical gap.
The dimension convention for the minor identity is made explicit below.
This finding makes no assessment decision and supplies no completion review of [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

### Degrees, shifts and scaling

For \(n\ge\max(1,2r)\) use zero-based indices and set \(k=n-2r\) and \(d=n-r=k+r\).
For \(r>0\), a kernel vector of the defining matrix gives \(aP+bQ=0\) in the polynomial ring since the degree is below \(2r\).
Coprimality gives \((a,b)=c(Q,-P)\), and a nonzero \(c\) would force a degree at least \(r\).
For example, when \(\deg P=r\) and \(\deg Q=b_0<r\), the extra \(P\)-shifts \(b_0,\ldots,r-1\) give a triangular block on degrees \(r+b_0,\ldots,2r-1\) with diagonal the leading coefficient of \(P\).
Thus padding multiplies the usual resultant modulus by \(|P_r|^{r-b_0}\), with the symmetric rule when \(Q\) has larger degree.
This includes a constant shorter entry.
In (7) the row indices sum to \(r(2r-1)\) and the two lists of shifts sum to \(r(r-1)\), leaving exactly \(-sr^2\) in the exponent.

The first \(k\) inputs reach at most degree \(k-1+r=d-1\) when present.
For \(X=P,Q\), the corner in rows \(d+i\) and columns \(k+j\) has entry
\[
 X_{r+i-j}=X_{(2r-1-j)-(r-1-i)},\qquad 0\le i<r,\quad 0\le j<2r .
\]
After transposition the new coefficient index is \(2r-1-j\) and the new shift within the same polynomial group is \(r-1-i\).
There is no conjugation.
Reversing \(2r\) positions and twice reversing \(r\) positions contributes sign \((-1)^r\), so the corner has modulus \(S\).
Moving the supplementary rows first gives a block upper triangular matrix whose other diagonal block is a \(k\)-row submatrix of the full \(2d\)-by-\(k\) multiplication matrix \(D\).
All \(\binom{2d}{k}\) choices occur once.

The Cauchy–Binet sentence preceding (8) uses full **column** minors for matrices with at least as many rows as columns, as holds for \(C_n\) and \(D\).
For a wide matrix \(R\) the corresponding sum over full row minors is \(\det(RR^*)\).
These identities follow by expanding the column or row exterior product in orthonormal coordinates.
Keeping the indicated terms in the first sum gives (8), including the unique empty minor when \(k=0\).

### Both sides of (1)

For \(0\le j<k\), subtracting combinations of the preceding columns from \(Dz^j\) gives exactly the outputs \(Df\) for monic \(f\) of degree \(j\).
Orthogonality on the circle gives \(\|Df\|_2^2=\int |f|^2(|P|^2+|Q|^2)\,d\nu\).
Bounding this integral below by the geometric mean of the integrand gives \(\|Df\|_2\ge\exp(m(f)+h_2(P,Q))\).
The monic root formula gives \(m(f)\ge0\), including \(j=0\), zeros at zero and zeros on the circle.
The product of the \(k\) successive distances gives precisely the lower exponent in (1).
Keeping only the full \(Q\) output gives the same calculation with \(m(Q)\).

For the upper bound, the Laurent polynomial in [C345 v366](../../claims/Yin_C_G0345_v366.md#factor) at power one is strictly positive on the circle by coprimality.
For extreme exponents \(\pm q\), clearing the pole gives \(2q\) nonzero roots in reciprocal conjugate pairs with multiplicities.
Taking the \(q\) exterior roots leaves a positive constant quotient by the resulting modulus square, so the normalized \(W\) has no zero on the closed disk.
A constant Laurent polynomial uses its positive square root directly.
The mean of \(\log|W|\) is \(\log|W(0)|=h_2(P,Q)\).
The two normalized entries have squared moduli summing to one on the circle, so orthogonality and discarding coefficients give a contraction on every input.
Right multiplication by \(T_n(W)\) multiplies the volume by \(|W(0)|^n\).
This upper estimate works for every \(n\ge1\), independently of the degrees of the original data in (4).
A common factor \(D_0\) of the stated pair can be removed with \(D_0(0)\ne0\), adding \(m(D_0)\) to the height and costing \(|D_0(0)|^n\le e^{n m(D_0)}\) in volume.
With one zero member the reduced pair has a single nonzero constant.

Taking \(n=2r\) for \(r>0\) gives \(\log S\le2r h_2(P,Q)\).
For two nonzero constants \(S=1\), \(v_n=\exp(nh_2)\) and (2) reads \(|Q|^n=|Q|^n\) with empty product.
This case uses no positive degree hypothesis from the earlier resultant theorem.

### The selected minors in (2)

Choose \(I\subseteq\{0,\ldots,d-1\}\) of size \(k\) in the \(Q\) half.
The selected \(Q\) rows in \(C_n(F,1)\) are identity rows indexed by \(I\cup\{d,\ldots,n-1\}\), of total size \(k+r=d\).
Expansion leaves the fixed last \(r\) rows of \(T_n(F)\) on columns \(\{0,\ldots,d-1\}\setminus I\).
This is a bijection onto all \(\binom{d}{r}\) column sets of size \(r\) in the first \(d\) columns.
For \(R\) equal to that fixed \(r\)-by-\(d\) rectangle, summing squared moduli on both sides of the factorization gives
\[
 S^2\det(D_Q^*D_Q)=|Q(0)|^{2n}\det(RR^*),
\]
where \(D_Q\) is the full \(d\)-by-\(k\) multiplication by \(Q\).
Indeed right multiplication by \(T_n(Q)\) contributes its whole determinant to each selected minor.
Projection onto the first \(d\) coordinates cannot increase the row volume.
Before projection this volume is the norm of the image of one unit coordinate wedge under \(\bigwedge^r T_n(F)^*\).
In singular vector bases the largest product is \(\prod_{j=1}^r s_j(T_n(F))\).
Thus one norm bounds the entire square sum after taking its square root, with no binomial loss.
Together with the full \(Q\) estimate this proves (2) for any complex series agreeing through degree \(n-1\).
The product is positive since \(Q(0)\ne0\) and \(\operatorname{ord}_0 P\le r\) give rank at least \(n-r\ge r\).

### Primitivity, dilation and descent

For each maximal minor \(M\) of \(C_n(P,Q)\), the corresponding integral minor equals \((u/v)^n M\), so \(v^n\mid M\).
For each prime \(p\), joint primitivity leaves a nonzero polynomial in at least one half of \(D\bmod p\).
Multiplication by it is injective because every product has degree below \(d\) and the residue polynomial ring is a domain.
This remains true after any degree drop, even if the other half vanishes.
Choose a \(k\)-row minor prime to this \(p\), possibly a different one for each prime, or the empty minor for \(k=0\).
Its product with \(\pm\mathcal S_r\) is one of the \(M\), forcing \(\operatorname{ord}_p\mathcal S_r\ge n\operatorname{ord}_p v\) at every prime.
This proves (3) and, by the upper bound on \(S\), the second inequality of (4).

Dilation preserves the congruence, coprimality and the scalar at zero.
The actual constant vector is nonzero because \(H(0)\ne0\) and the model is coprime.
For the reversed pair \(U=z^rP(1/z), V=z^rQ(1/z)\), at least one entry is nonzero at zero and the entries have no common zero elsewhere.
The Laplacian of \(\log\|(U,V)\|_2\) is \(2|U'V-UV'|^2/(|U|^2+|V|^2)^2\ge0\).
Integrating over disks gives nondecreasing circular means, hence \(rs+h_{2,s}(P,Q)\ge h_2(P,Q)\) by reversal of the angle.
In the lower volume estimate at depth \(s\), (3) absorbs the term \(-n\log v\) and (7) costs \(sr^2\).
The total loss is \(sr^2+krs=sr(n-r)\), leaving \(n\log|u|\) on the left of (4).

For complex fitting, write \(E(P,Q)=AQ-BP\).
For any second solution \((P',Q')\) of degrees at most \(r\), the combinations \(PE(P',Q')-P'E(P,Q)\) and \(QE(P',Q')-Q'E(P,Q)\) equal \(A\) and \(B\) times \(PQ'-P'Q\), respectively.
One multiplier is a unit at zero, so the determinant vanishes modulo \(z^n\) and then identically since \(2r<n\).
Coprimality forces a polynomial multiple and the attained maximum degree forces a scalar.
The coefficient matrix is rational and has the same rank over \(\mathbb Q\) and \(\mathbb C\) by its minors.
Its kernel therefore has a rational generator, which gives a primitive integral pair unique up to sign.
Use \(H=B/Q\) when \(Q(0)\ne0\) and \(H=A/P\) otherwise, now with the primitive pair.
The congruence supplies the other component and the nonzero constant vectors give \(H(0)\ne0\), including the pole case.
Descent needs the strict threshold \(n>2r\), while (3) also holds at \(n=2r>0\) for an already integral model.
For instance \(A=z,B=1\) admits \(P=z,Q=1+\alpha z\) for every complex \(\alpha\) at \(n=2r=2\).

### Integral prefixes and analytic witnesses

For (5) take the integral prefix of \(F\) as a polynomial, with second entry one.
The multiplier \(1/Q\) has reduced denominator \(|Q(0)|\) at zero, giving \(S\ge |Q(0)|^n\).
Substituting \(v_n(P,Q)=e^{g_n(F)}|Q(0)|^n\) in (1) and cancelling \(|Q(0)|^n\) in both (1) and (2) gives (5).
This imposes no condition on later coefficients.

For a holomorphic multiplier \(L\) bounded by \(M\) and a polynomial input \(f\) of degree below \(n\), orthogonality at \(0<\rho<1\) gives
\[
 \sum_{j<n}|[z^j](Lf)|^2\rho^{2j}\le M^2\sum_{j<n}|[z^j]f|^2\rho^{2j}.
\]
The retained sums are finite as \(\rho\uparrow1\), and the joint hypothesis gives the corresponding two-output contraction.
All singular values of \(T_n(B_*)\) lie in \((0,1]\), so the product of the largest \(r\) inverse singular values is bounded by the full inverse determinant modulus \(|B_*(0)|^{-n}\).
The identity \(T_n(F)=T_n(A_*)T_n(B_*)^{-1}\) and submultiplicativity of the exterior norm give the additional factor \(H_*^r\), hence exactly (6) even for \(0<H_*<1\).
In the joint case the volume of \(C_n(A_*,B_*)\) is \(e^{g_n(F)}|B_*(0)|^n\le1\).
Only agreement of the quotient germ through order \(n-1\) is used.
Zeros of \(B_*\) elsewhere, common factors, changing supports and unbounded model heights pose no further restriction.

### Source completeness and limits

The [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) uses total natural logarithmic measure with probability arclength.
The norm comparison with [v64](../../claims/Yin_C_G0917_v64.md#statement) follows from the pointwise factor \(\sqrt2\), with integrable logarithms by comparison with one nonzero entry.
I accept [Hay59, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) at its recorded centered scope, removing powers of \(z\) first and allowing boundary zeros of zero weight.
The [DR10 scalar statement](../literature/DR10/Yin_U001.md#dr10-u001) identifies the factorization on p. 2 of the author survey, with strict positivity and the closed-disk conclusion checked in the local argument.
I found no unresolved source premise or attribution at these uses and did not re-audit the original source proofs.
The [v65 agreement](../../claims/Yin_C_G0917_v65.md#statement), [v71 initial scalar](../../claims/Yin_C_G0917_v71.md#initial) and the arithmetic consequences of C345 v366 supply no premises here.
The estimates assume ordinary Taylor agreement and give neither the existence of a suitable low-degree model nor the missing bounds after differentiation or for differences of powered minima.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Volume statements](../../claims/Yin_C_G0917_v77.md#statement) | Definitions, normalization, coprimality, degree and length endpoints, (1), the determinant consequence and (2). |
| [Finding](#finding) | [Integral and analytic statements](../../claims/Yin_C_G0917_v77.md#integers) | All hypotheses and conclusions of (3)–(6), complex normalization, poles, integral prefixes and joint bound. |
| [Finding](#finding) | [Corner and volume proof](../../claims/Yin_C_G0917_v77.md#corner) | Nonvanishing, (7), every index and block, (8), monic distances, spectral upper bound and common factors. |
| [Finding](#finding) | [Singular values](../../claims/Yin_C_G0917_v77.md#singular) | Full denominator output, complementary sets, fixed row volume and exterior norm with constant one. |
| [Finding](#finding) | [Scalar and normalization](../../claims/Yin_C_G0917_v77.md#scalar) | Prime powers, dilation, reversal, both constants in (4) and descent to a primitive generator. |
| [Finding](#finding) | [Witness proof](../../claims/Yin_C_G0917_v77.md#bounded) | Cancellation in (5), contractions on open disks, inverse product, (6), joint volume and limits. |
| [Finding](#finding) | [Boundary factor](../../claims/Yin_C_G0345_v366.md#factor) | Strictly positive scalar construction at power one, constant case and zero-free disk. |
| [Finding](#finding) | [Maximum convention](../../claims/Yin_C_G0917_v64.md#statement) | Definition of the radial log maximum only. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Den09 v1, §1, pp. 1–2, total measure and one-variable root convention. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, printed pp. 1–4, centered (1.2), interior multiplicities and boundary zeros. |
| [Finding](#finding) | [Scalar Fejér–Riesz](../literature/DR10/Yin_U001.md#dr10-u001) | Author survey, §1, p. 2, scalar statement and reciprocal conjugate pairing for attribution. |
