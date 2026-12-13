---
author: Yin
---

# Rational models at occupied Euler indices in C917 v66

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-13T01:26 UTC I found [v66 (1)](../../claims/Yin_C_G0917_v66.md#statement), its fixed-rank consequence, the stated growing-rank implication and the compatible dyadic application valid.
**I recommend adoption of the fixed proof at this scope.**
The coefficient of \(S\) and the threshold for the finite inequality are absolute.
The prior condition on the height input of v65 is satisfied.
I found no remaining mathematical dependency or source issue affecting these conclusions.
The domain of the logarithm in line 175 and the methodological scope of line 237 are specified below.

Yin is the human record author.
I reviewed as a separate Codex agent outside proof development and repair, with the fixed assignment, applicable rules and mathematical materials, without proposer discussion, development dialogue or a prior verdict on v66.
I checked the statement, argument and necessary premises before consulting the earlier dependency findings and comparing their bindings with the actual inputs.
Line references are to the full 12,814-byte, 240-line working candidate with SHA-256 `0E92487EE1C0FB79E4E308D7FFFB169CE67E8874DD254898E8A795A963B1883D`.
This is an independent mathematical review without proof-assistant verification.
It makes no adoption or Task decision.

### Orders, costs and the first endpoint (lines 14–73)

The means use natural logarithms and probability arclength.
For a nonzero polynomial \(F=z^u(c+\cdots)\), [centered Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
 m_s(F)=\log|c|-us+\sum_{\alpha\ne0,\ F(\alpha)=0}(-\log|\alpha|-s)_+,
\]
with multiplicities.
In particular \(m_s(F)\le m(F)\), and \(m_s(F)\ge-us\) for integral \(F\).
This gives nonnegative costs, additivity for nonzero products, and nonnegative heights for integral pairs nonzero at the center.
Circle zeros, even common ones, have integrable logarithms.
The zero-sum convention omits only a cost.
Dividing out the initial common monomial preserves the boundary costs and the row quotients.
All heights and center orders below use the resulting rows.

Both \(X,Y\) are units in \(\mathbb Z[[z]]\), and cancellation as rational functions gives \(R=f_1/f_2\) even if one multiplier vanishes at zero.
Successive removal of earlier binomials fixes the next exponent as minus the residual coefficient.
Each step uses finitely many factors and preserves integral series, including for negative exponents.
Thus if \(a_n\) are the Euler exponents of \(G\), then \(e_n=ba_n\), and \(b>0\) preserves the support.
A finite support would give equality with a finite binomial quotient as rational functions by equality of germs.
Its divisor in \(\mathbb C^\times\) would be supported on roots of unity.
Hence all endpoints exist, and \([z^g](X-Y)=-e_g\ne0\) since \(Y(0)=1\) and \(g=n_1\).

At \(L=32\log r\), the rank in [v25 (1)](../../claims/Yin_C_G0917_v25.md#statement) is exactly \(r\), and \(M\le r^{-32}\).
Take \(r\) large enough for that result and \(\Psi(L)\ge2\).
At its specified endpoint the real moment inequality and the nonnegative individual means give
\[
 h=h_{1/n_r}(X,Y)>\tfrac b2(\Psi(L)-1)\ge b\Psi(L)/4 .
\]
This uses only (1) of v25.
The extra \(L\le\log b\) in its difference estimate (2) is unnecessary.

For [v25 (18)–(19)](../../claims/Yin_C_G0917_v25.md#targets), the determinant is \(UV(X-Y)\) of order \(J=k+g\) with \(k=\operatorname{ord}_0(UV)\), and the six costs sum to at most \(M+2S\).
At \(s_0=1/\max(n_r,J)\), \(m_{s_0}(UV)\ge-ks_0\ge-1\).
Removing \(UV\) from the product maximum and using monotonicity gives the second part of (2) because \(\log^+(n_r/J)\le\log(n_r/g)\).
This also covers \(J>n_r\), a zero \(W_i\), and \(g=1\).
Let \(D\ge1\) bound both left sides of (2) by \(D(1+M+S+\log(n_r/g))\).
Since \(0\le\log(n_r/g)\le H=\log n_r\), either \(S\ge H\) or \(H\le C_0(1+r)16^r\) suffices for (1) with constant \(D\max(2,C_0)\).

In the complementary range \(h\le 2D(1+H)\).
Write \(w_j=\sum_{i\le j}|e_{n_i}|\), with \(w_0=0\).
After removal of the first \(j-1\) binomials of **\(R\)**, the scaled difference at the first discrepancy has coefficient \(-e^{-n_j/n_r}e_{n_j}\).
Its modulus is at least \(e^{-1}|e_{n_j}|\) for \(j\le r\).
The scaled binomials have zero log mean and modulus at most two, giving combined measure in \([0,M]\) and height at most \(h+w_{j-1}\log2\).
The first bound in [v5 (1)](../../claims/Yin_C_G0917_v5.md#coefficient) works for unequal degrees since padding by zero bases changes none of the reflected factors or the coefficient calculation.
Dropping the nonpositive measure term gives exactly [the v24 recursion](../../claims/Yin_C_G0917_v24.md#conclusion)
\[
 |e_{n_j}|\le e^{1+M}(1+4h+4w_{j-1}\log2).
\]
Since \(\log2<1\), iteration gives line 67 with \(W=w_r\).
In particular \(\log(2+W)\le r\log(1+4e^2)+\log(2+h)\).
Only this coefficient argument is used, with no bound assumed on \(m(X-Y)\).

### The empty interval and every model degree (lines 76–115)

Fix an absolute \(A\ge1\) such that \(\log(2+W)\le A(r+\log(2+H))\).
The \(r\) intervals are disjoint, since \(Z_l^4=Z_{l+1}\) and \(Z_r=n_r\).
At most \(r-1\) orders lie in their union, so there is an empty one.
For any such choice, \(Z^4\le n_r\) gives \(B_*=\lceil Z^4\rceil\le n_r<N=n_{2r}\).
Every integer \(n<B_*\) is strictly below \(Z^4\), even at an integral upper endpoint.
Thus removing exactly the orders \(n<Z\) leaves a quotient equal to one modulo \(z^{B_*}\), allowing a discrepancy at \(B_*\).

The derivative of \((r+\log(2+H))/H\) has numerator \(H/(2+H)-r-\log(2+H)<0\) over \(H^2\).
At \(H=C_0(1+r)16^r\), for \(C_0\ge1\) and \(r\ge1\),
\[
 \frac{4^r(r+\log(2+H))}{H}
 \le \frac{2+\log16+\log(2C_0)}{4C_0}.
\]
Here \(\log(1+r)\le r\).
Choose \(C_0\) so the right side is at most \(1/(4A)\).
Since \(\log Z\ge H/4^r>C_0(1+r)4^r\), we have both \(W\le Z^{1/4}\) and \(1+H\le Z^{1/4}\).
Increasing \(C_0\) further can enforce \(Z\ge16\) and \(Z^{3/4}\ge16c_2\) for the absolute constant in v65 (3).
These choices are independent of the empty interval, all model coefficients and the input degrees.

The numerator and denominator of \(R_0\) before cancellation each have degree at most \(\sum_{n<Z}n|e_n|\le ZW\le Z^{5/4}\).
An empty product has degree zero.
Exchanging rows swaps \(X,Y\), preserves \(g,h,M,S,k,W\), and replaces \(R,G,R_0\) by their inverses, with \(G^{-1}\) still integral.
In the chosen orientation let \(d_i=\deg p_i\).
Then \(d_1\le Z_0\le Z\), and forming \(p_2=p_1/R_0\) bounds both polynomial degrees by \(Z+Z^{5/4}\) before reduction of this product.
Thus both \(d_i\le Z^{3/2}\) since \(Z^{-1/2}+Z^{-1/4}\le1\).
All models are nonzero.
The identity \(f_2/p_2=(f_1/p_1)/(R/R_0)\) proves exactly the shorter congruence in (4).

### Normalization, arithmetic transfer and equality (lines 117–148)

Write \(u=\operatorname{ord}_0U,\ v=\operatorname{ord}_0V\).
The actual orders are \((u,v)\), with minimum zero.
The reduced pair \((P_i,Q_i)\) also has minimum order zero by coprimality, and the difference of the orders is \(u-v\) by relative agreement.
Hence its orders are exactly \((u,v)\).
When \(u=v=0\), the constants have the same quotient as the actual constants.
Otherwise the same component of the two constant vectors vanishes.
In either case a unique common scalar matches both constants, without requiring them to be primitive.
In particular \(k=u+v=|u-v|\le d_1\le Z\), and \(\operatorname{ord}_0(P_iQ_i)=\operatorname{ord}_0(B_iP_i)=k\).
This proves the claim for both a center zero and a center pole.

For a nonidentical row the nonzero determinant \(A_iQ_i-B_iP_i=B_iP_i(f_i/p_i-1)\) has order at least \(B_*+k\), and at least \(N+1+k\) for the supplied row.
Use the integer \(j=B_*\) in [v65 (1), (3)–(4)](../../claims/Yin_C_G0917_v65.md#statement).
Put \(T=1+M+S\).
Each \(m(L_i)+m(R_i)\le M\) by additivity and nonnegativity, so \(K_i\le T\le2+H\).
Also \(\log(2+d_i)\le\log3+3H/2\), whence
\[
 c_2(1+d_i)^2(K_i+\log(2+d_i))
 \le16c_2 Z^3(1+H)\le16c_2 Z^{13/4}\le Z^4\le j .
\]
This checks the stronger arithmetic hypothesis for each invocation.
The normalized pair is integral and the sum in (5) is at most \(C_{65}T\) for one absolute \(C_{65}\).
Each height is nonnegative, so this controls them separately.
The original-height conclusion of v65 (2) alone would be insufficient.
Degree zero, including a zero model sum, uses the constant-vector case of v65.

For an exact row the determinant is zero, so v65 does not apply.
The proof needs neither integrality of that model nor a bound on either height.
The relative log modulus vanishes almost everywhere.
In particular \(W_i=0\) implies \(f_i=-1\), and any constant row must be exact here since the discrepancy against a constant after clearing the model denominator has degree at most \(d_i<B_*\).
Both equalities would force \(R=R_0\), impossible by the nontorsion divisor.
In fact if \(q\) orders were deleted, \(q\le r-1\) and \(R/R_0-1\) has order \(n_{q+1}\le n_r\).
An exact second row would make this \(f_1/p_1-1\), vanishing through \(N\).
Thus the constructed row is always nonidentical, leaving the two cases of exact and nonidentical agreement for the first.

### Continuation and the relative logarithm (lines 150–190)

For \(p_1=P_1/Q_1\) the model in [v64 (4)](../../claims/Yin_C_G0917_v64.md#continuation) is
\[
 G_1=\partial\log p_1
    =\frac{z(P_1'Q_1-P_1Q_1')}{P_1Q_1}.
\]
Both degrees before cancellation are at most \(\deg P_1+\deg Q_1\le2d_1\), interpreting an identically zero derivative as the zero model of degree zero.
Factoring out the initial powers gives \(G_1(0)=u-v\), so the apparent singularity at zero is removable.
For a unit \(1+O(z^{N+1})\), its logarithmic derivative with \(\partial=z\,d/dz\) is \(O(z^{N+1})\).
The first congruence thus holds with \(G_1\) and empty index set, even for exact agreement.
For the other row, \(\partial\log f_2=\partial\log f_1-\partial\log R\) and each binomial contributes \(-ne_nz^n/(1-z^n)\) to \(\partial\log R\).
This gives the plus sign in line 161 and exactly \(2r\) occupied indices through \(N\).
No precision beyond (4) is attributed to \(p_2\).

Apply v64 (5) only to the nonidentical rows.
The input cost there is \(K_i-1\), both original entries are nonzero, the vector at zero is nonzero, and \(1\le B_*\le N\), \(\kappa=k\le B_*\), \(d=2d_1\le2Z\le B_*\).
Thus \(\log^+(d/B_*)=0\), including \(d=0\).
The degree restriction used to eliminate the logarithmic loss concerns \(G_1\) alone.
There is no need to bound the degree of the sum of the \(2r\) Euler terms by \(B_*\).
In the [v64 summation](../../claims/Yin_C_G0917_v64.md#sum), the model on an interval has degree at most \(d+\sum_{n\in I,\ n\le n_j}n\) by a product denominator.
Each dyadic depth \(a\) occurs at most once.
Each included \(n\) contributes at most \(\sum_{a\le1/n}\sqrt{an}\le 2+\sqrt2\), and the base degree is charged once over \(a\le2/B_*\).
Absorbing the logarithm of the height there uses \(p\log(1+(K+h)/p)\le\epsilon(K+h)+O_\epsilon(p)\) with \(p=1+|I|\) and fixed \(\epsilon\).
This explains the uniform coefficient of the original cost even for a nonzero constant derivative model or unbounded \(e_n\).

Write \(D_r=(1+r)\log(2+r)\) and let \(C_{64}\) be the constant in v64 (5).
Then \((1+2r)\log(2+2r)\le4D_r\), so at \(s=1/N\),
\[
 h_s(A_i,B_i)\le C_{64}\big((1+C_{65})T+4D_r\big).
\]
For \(P_i,Q_i\) use the same reversal degree \(d_i\) on both, even if the degrees differ.
At depth \(t\) the height equals \(-td_i\) plus the reversed log maximum mean at radius \(e^t\) by reflection of the angle.
That mean is nondecreasing by subharmonicity.
The increase from \(1/B_*\) to \(s\) is at most \(d_i(1/B_*-s)\le Z^{-5/2}\le1\), giving \(h_s(P_i,Q_i)\le C_{65}T+1\).

Line 175 requires **both** entries \(D,E\) to be nonzero polynomials for the quotient and the two scalar means.
This holds in every use, including a zero row sum.
Almost everywhere \(2\max(x,y)-x-y=|x-y|\) for the two log moduli.
Jensen therefore bounds the absolute mean of the log quotient by \(2h_s(D,E)+s\operatorname{ord}_0(DE)\).
Each of the two pairs in a nonidentical row has product order \(k\) with \(ks\le1\).
Let \(B=C_{64}(1+C_{65})+C_{65}\).
The triangle inequality for the actual and model log moduli and then for the two relative log moduli gives
\[
 \big\|\log |(R/R_0)(e^{-s}\,\cdot)|\big\|_1
 \le 4\big(BT+4C_{64}D_r+2\big).
\]
Here \(R/R_0=(f_1/p_1)/(f_2/p_2)\).
If \(f_1=p_1\), its entire relative term is zero and only row two contributes.
This verifies (6) in both cases.

### Correction, uniformity and quantifiers (lines 192–219)

Use \(C_+\) and \(C_-\) with multiplicities \(\max(a_n,0)\) and \(\max(-a_n,0)\) respectively at \(n<Z\).
They are integral constant-one products of binomials.
Then \(X'=XC_-^b,\ Y'=YC_+^b\) have quotient \(R/R_0\) with formal root \(GC_-/C_+\).
No cancellation removes a nontorsion point, and the total measure is still \(M\), including any common factors.
Only the first \(q\) occupied exponents disappear.
There are \(2r-q\ge r+1\) left through \(N\), so \(N'=n_{r+q}\le n_{2r-1}<N\), also for \(q=0\).

Apply v25 (1) again with unchanged \(L,b\) and the recomputed endpoint \(N'\).
Since \(e^{-1/N'}\le e^{-1/N}\), monotonicity and the maximum identity give
\[
 b\Psi(L)/4\le h_{1/N'}(X',Y')\le h_s(X',Y')
 \le \tfrac12\big(M+4(BT+4C_{64}D_r+2)\big).
\]
The last step uses \(m_s(X')+m_s(Y')\le M\).
No monotonicity of the absolute log quotient is required.
Using \(M\le1\), \(T\le2+S\) and \(D_r\le(1+r)16^r\), one admissible constant in (1) is
\[
 C_*=\max\{D\max(2,C_0),\,18+16B+32C_{64}\}.
\]
All lower thresholds so far are absolute.
This specifies dependence on the input estimates without claiming a numerical threshold for v25.

For \(C\ge0\), divergence of \(\Psi(L)\) gives \(r_0(C)\) such that every integer \(r\ge r_0(C)\) satisfies the absolute threshold and \(\Psi(32\log r)>C_*(C+1)\).
For each such fixed \(r\), eventually \(M\le r^{-32}\) and \((1+(1+r)16^r)/b<1\).
A model for either row would contradict (1) after division by \(b\).
The onset may depend on the sequence and on \(r\), and \(C<0\) is vacuous.
For growing \(r\) with the stated smallness and \((1+r)16^r=O(b)\), (1) gives \(S/b\ge\Psi(32\log r)/C_*-O(1)\to\infty\) along the modeled sequence.
There is no unrestricted interchange of these quantifiers.

### Dyadic specialization and scope (lines 221–240)

For \(a=2^t\) use [v22 (5)](../../claims/Yin_C_G0917_v22.md#power) with rotation \(-1\) over \(\mathbb Q\) and second power \(2a\).
The root exponent of v66 is \(b=a\).
The full symmetric root lists give integral constant-one polynomials and \(m(F_j(\pm z))=j\mu\).
The [full-power congruence](../../claims/Yin_C_G0911_v1.md#digits) with prime two gives \(F_a/F_{2a}\in1+2az\mathbb Z[[z]]\).
For \(a>1\), the \(m\)-th scaled binomial coefficient of its \(a\)-th root has valuation \(m-v_2(m!)\ge1\) at two for \(m\ge1\).
At odd primes the coefficient recursion divides by a unit.
Thus \(F_a/F_{2a}=G_a^a\) with \(G_a\) integral of constant one, also immediate for \(a=1\).
With \(H_c^a=C_aD_{2a}/(D_aC_{2a})\), the required root is \(H_c G_a(z)/G_a(-z)\) and \(M=2(a+2a)\mu=6a\mu\).
The largest conjugate modulus \(\rho\) exceeds one.
A denominator base of modulus \(\rho^{2a}\) is too large for the smaller powers and the torsion factors.
An opposite at \(2a\) would identify distinct conjugates at \(4a\), contrary to degree preservation.
This leaves a pole off the unit circle.

The shrinking family allows \(P\) to vary, as fixed positive \(\mu\) precludes \(a\mu\to0\) with \(a\to\infty\).
The hypotheses involve the full four costs in \(S=O(a)\) and the indices after the given cyclotomic corrections.
The quotient cancels the common multiplier ratio and alone supplies no individual model.
Line 237 describes the role of the correction in this proof.
For an exact row the determinant vanishes, and taking its relative quotient eliminates the need to bound its log modulus.
Returning from (6) to \(R\) directly would introduce the uncontrolled log modulus of \(R_0\).
No counterexample to every possible uncorrected estimate is asserted or proved.
The argument supplies neither inexpensive multipliers nor models for arbitrary rows.
On a fixed positive measure interval one cannot assume \(M\le r^{-32}\) for every sufficiently large fixed \(r\).
The [common contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination) remains unresolved here.

### Dependency decisions, sources and limits of reuse

I checked the following interfaces directly, then compared the named findings at their recorded scopes.

* The [v64 decision](../../claims/Yin_C_G0917_v64.md#decision-individual-row-heights) selects [R1593](Yin_R_G1593_v1.md#finding).
  Its reviewed 15,839 bytes differ from the present 16,005-byte proof through line 277, whose SHA-256 is `C002D5FE964ACD1D22CDC02DBCA9A9E4DB23FC3812EAC5311B411EF135F4264B`.
  Reversing just the clarification in current lines 76–77 in memory reproduces the SHA-256 in R1593 and [R1594](Yin_R_G1594_v1.md#finding).
  The statement already required **integral triples**.
  The clarification makes explicit that the individual initial coefficients after monomial removal are nonzero integers.
  Integrality of the leading determinant coefficient alone would not justify the nonnegative means.
  The argument applies at precisely the integral scope needed here.
* For [v64 (2)–(3)](../../claims/Yin_C_G0917_v64.md#separate) the three signed minors are \(D,D,-D\) in its notation.
  With determinant order \(j\), a column of order at least \(j/2\) in either row has that property in both after normalization by a common nonvanishing column.
  Apply v20 (12) with \(\kappa=0\) to the high entry paired with the nonvanishing one, or use the surviving entry alone at infinite order.
  Otherwise at most one column has positive order and each pair after monomial removal has equal nonzero integer constants with discrepancy order \(>j/2\).
  The [v20 local estimate](../../claims/Yin_C_G0917_v20.md#local) counts the determinant twice, and averaging the three Jensen bounds divides the coefficient by three.
  Thus [the radial comparison](../../claims/Yin_C_G0917_v20.md#radial) gives coefficient below \(3/4\) for small fixed enlargement, below \(6/7\) after absorbing one eighth.
  The summation of the growing additive losses is uniform.
  The product of the three maxima is at least \(H_aH_b|D|^2/8\) in v64 notation, and \(m_s(D)\ge-1\) at \(s=1/\max(H,j)\).
  This yields both individual heights, and comparison to the constant row gives (3).
  For continuation I checked the separate starting radius, the center order after dilation by 64, and the [v27 direction bound](../../claims/Yin_C_G0917_v27.md#direction).
  The derivative constant costs at most \(a\kappa\le2\) on the relevant slabs.
  A constant model has zero variation, and the common field cancels internal boundary terms on each interval.
  These uses agree with [R1514](Yin_R_G1514_v1.md#finding) and [R1547](Yin_R_G1547_v1.md#finding) at the corresponding disk and direction estimates.
* [R1594](Yin_R_G1594_v1.md#finding) left the decision on v64 (2)–(3) pending.
  The v64 selection above now covers both, and the [v65 decision](../../claims/Yin_C_G0917_v65.md#decision-long-rational-agreement) explicitly uses them.
  The 13,704-byte proof of v65 matches the R1594 digest.
  In particular for \(d\ge1\) v64 (3) at \(4d\) bounds the initial height, and the integral minor \(\Delta\ne0\) gives \(\log|\Delta|\ll dE\) with \(E=K+\log(2+d)\).
  The order bound in v65 (3) leaves \(j-2d+1-(v_p(\Delta)+1)d>0\) at every denominator prime, forcing integrality before comparing the two triples.
  On the common circle the loss \(O(dE)\) is dominated by \((j-2d+1)/d\) with sufficiently large absolute \(c_2\), and the passage to the boundary costs at most \(9/4\) per entry.
  Only then does v64 (2) at \(H=j\) remove the spacing term.
  The constant case needs no minor.
  There is no outstanding condition from R1594 and no dependence back on v66.
* The 35,016-byte v25 and 14,112-byte v24 proof prefixes match [R1544](Yin_R_G1544_v1.md#finding) and [R1543](Yin_R_G1543_v1.md#finding), respectively.
  The full v22 input matches R1544, and I compared [R1522](Yin_R_G1522_v1.md#finding) at the Euler and dyadic arguments.
  For the v25 lower bound I checked that [the normalized primitive](../../claims/Yin_C_G0917_v25.md#radical) retains both full zero lists, uses the logarithm only as a germ and undamps through the endpoint at cost at most \(e\) on coefficients.
  The absorption uses \(LM^{1/4}r\le Le^{-7L/32}\).
  The [real cutoff](../../claims/Yin_C_G0917_v25.md#real) precedes undamping for the Hardy error.
  The [finite argument](../../claims/Yin_C_G0917_v25.md#finite) has integral exponents of the root, one-sided errors through each cutoff and both sieves on the same polynomial.
  The one-sided errors suffice for the block test of [C147 v210](../../claims/Yin_C_G0147_v210.md#occupancy).
  The common polynomial gives the exact dilation identity in the [finite part of v211](../../claims/Yin_C_G0147_v211.md#inputs), where regrouping all multiples of the squarefree order precedes truncation.
  The resulting \(L^{1/4}/\log L\ll H_{\rm real}\log L\) contradicts \(H_{\rm real}\le\Psi(L)\) for large \(L\), with \(H_{\rm real}=1+b^{-1}\|\log|X/Y|\|_1\) on the specified circle.
  The identical checks apply to \(X',Y'\) at their own endpoint.

**Source completeness.**
I accept the [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) and Hay59, Part I, §1.2, (1.2), printed pp. 1–4, at the unit scopes above, including the boundary qualification for the centered formula.
The disk inputs use Ahlfors (1935), §21 (B₁), p. 181, with normalized area and distinct interior preimages, the Green formula of Cherry and Eremenko v2, §3, Theorems 3.1–3.2, and the [ABR01 disk Poisson formula](../literature/ABR01/readme.md#selected-poisson-attribution) at the scopes checked in R1514, R1547, R1593 and R1594.
For v25 I used R1544's recorded inspections and qualifications, including the [Pau16 upper estimate](../../claims/Yin_C_G0147_v210.md#hardy), [PRW22 multiplier](../../claims/Yin_C_G0147_v210.md#prefix), local damping calculation with consistent phases and [San20 finite-group estimates](../literature/San20/Yin_U001.md#local-regularity).
The [MP10 congruence](../../claims/Yin_C_G0345_v206.md#congruence) and [PS24 root test](../../claims/Yin_C_G0858_v4.md#root-test) also have the local proofs needed here.
I used these external results at recorded statement and application depth, without a new inspection of the original publications or recursive review of their proofs.
I found no missing substantive attribution in v66.
This finding covers the specified proof and its actual interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v66 statement](../../claims/Yin_C_G0917_v66.md#statement) | Lines 10–45, all hypotheses, (1), either model, absolute constants, ranks and quantifiers. |
| [Finding](#finding) | [v66 gap](../../claims/Yin_C_G0917_v66.md#gap) | Lines 50–97, (2)–(3), both easy ranges, coefficient recursion, uniform choice of interval, ceiling and degree of the signed product. |
| [Finding](#finding) | [v66 models](../../claims/Yin_C_G0917_v66.md#models) | Lines 102–148, (4)–(5), inversion, both degrees and orders, coprime scaling, both v65 tests and exact rows. |
| [Finding](#finding) | [v66 continuation](../../claims/Yin_C_G0917_v66.md#continuation) | Lines 153–190, both derivative models, signs, v64 hypotheses, reversal, Jensen, (6) and uniform dependence on the cost. |
| [Finding](#finding) | [v66 correction](../../claims/Yin_C_G0917_v66.md#correction) | Lines 195–219, signed correction, surviving rank, second lower bound, absolute constant and both asymptotic deductions. |
| [Finding](#finding) | [v66 powers](../../claims/Yin_C_G0917_v66.md#powers) | Lines 224–240, compatible parity rows, full measures, surviving pole, actual indices and limitations. |
| [Finding](#finding) | [v64 conventions](../../claims/Yin_C_G0917_v64.md#statement) | Reduced integral rows, costs, radial means, derivative and degree. |
| [Finding](#finding) | [v64 separate heights](../../claims/Yin_C_G0917_v64.md#separate) | Integral scope of (2)–(3) used by v65, including the clarified premise, zero entries and variable radius. |
| [Finding](#finding) | [v64 continuation](../../claims/Yin_C_G0917_v64.md#continuation) | Single-row (4)–(6) for the actual rows, center orders, dilation and both scales. |
| [Finding](#finding) | [v64 slabs](../../claims/Yin_C_G0917_v64.md#slabs) | Derivative constant, degree of interval models, direction and cost estimates used for (5). |
| [Finding](#finding) | [v64 sum](../../claims/Yin_C_G0917_v64.md#sum) | Uniform summation and absorption for (5), empty set and occupied terms. |
| [Finding](#finding) | [v65 transfer hypothesis](../../claims/Yin_C_G0917_v65.md#statement) | (1), (3)–(4), degree zero, normalization, nonzero discrepancy, integrality and both heights at the chosen order. |
| [Finding](#finding) | [v65 normalization](../../claims/Yin_C_G0917_v65.md#normalization) | Choice of nonvanishing coordinate for either center order and v64 (3) at \(4d\). |
| [Finding](#finding) | [v65 minors](../../claims/Yin_C_G0917_v65.md#minors) | Nonzero integral minor, coefficient bounds and identity (7) for the finite reduction. |
| [Finding](#finding) | [v65 integrality](../../claims/Yin_C_G0917_v65.md#integrality) | Surviving prefix and the normalized integral conclusion before comparison. |
| [Finding](#finding) | [v65 circle](../../claims/Yin_C_G0917_v65.md#circle) | Simultaneous lower bound (10) with uniform dependence on \(dE\). |
| [Finding](#finding) | [v65 cost transfer](../../claims/Yin_C_G0917_v65.md#transfer) | Uniform transfer under (3), actual determinant order, v64 (2) and exact equality limitation. |
| [Finding](#finding) | [v25 lower bound](../../claims/Yin_C_G0917_v25.md#statement) | (1) at both rank endpoints, same absolute threshold and admissible corrections without the extra premise of (2). |
| [Finding](#finding) | [v25 finite argument](../../claims/Yin_C_G0917_v25.md#finite) | Integral list, half-line error, sieves on a common polynomial and contradiction used in (1). |
| [Finding](#finding) | [v25 primitive](../../claims/Yin_C_G0917_v25.md#radical) | Moving radius, full zero lists, division by the exponent and prefix estimates. |
| [Finding](#finding) | [v25 real cutoff](../../claims/Yin_C_G0917_v25.md#real) | Order of the cutoff and undamping, real first moment and passage to the height. |
| [Finding](#finding) | [v25 moving targets](../../claims/Yin_C_G0917_v25.md#targets) | (18)–(19), upper bound after (19), both order cases, zero sums, parity application. |
| [Finding](#finding) | [v24 coefficient recursion](../../claims/Yin_C_G0917_v24.md#conclusion) | Lines 224–233 before absorption, for the quotient exponents at the first endpoint. |
| [Finding](#finding) | [v24 products](../../claims/Yin_C_G0917_v24.md#gaps) | (6) for the partial products and their scaled height only. |
| [Finding](#finding) | [v5 coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | First bound of (1) for the scaled pairs with zero padding. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion, support, powers, inversion and exact deletion. |
| [Finding](#finding) | [v22 power](../../claims/Yin_C_G0917_v22.md#power) | Dyadic congruence and extraction, orientation of (5) at minus one and exclusion of opposite maximal bases. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure, full root list and probability normalization. |
| [Finding](#finding) | [Centered Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Nonzero scalar entries, initial monomials, circle zeros, multiplicities and signs. |
