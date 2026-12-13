---
author: Yin
---

# Independent review of height transfer from a rational model in C917 v78

<a id="finding"></a>
## Whole-proof finding

At 2026-12-13T02:31 UTC I completed an independent mathematical review for Yin of the [statement](../../claims/Yin_C_G0917_v78.md#statement) and the entire argument through line 259, SHA-256 `E981856F020C84B83B1CC23FEE01BC10836EAF77F2F71C001A66D2A25E15F3D3`.
**I recommend acceptance of (2) and (3) under (1), and of the integrality assertion and (5) with (4).**
I found no blocking gap in the proof, including (6)–(9).
The coefficient needed immediately after (8) is the initial coefficient \(V(0)\), as explained below.
This finding makes no adoption or Task decision.

I was a separate Codex reviewer outside proof development, with the fixed candidate, review questions and mathematical inputs, without proposer discussion or an earlier verdict on this candidate.
I checked the arguments for the premises and formed my findings before consulting prior project reviews.
In particular I used the actual [v77](../../claims/Yin_C_G0917_v77.md#statement) with SHA-256 `A03EBC05B0CAE63DB2E6B419E3FE6F7756AED7BFF254C1865CF555E2B195FE4D`.
The [earlier review](Yin_R_G1607_v1.md#finding) identifies different candidate bytes.
I checked the dimensions and unrestricted upper bound in the present text directly, as well as both applications below.
I also compared the relevant scopes of [R1593](Yin_R_G1593_v1.md#finding), [R1594](Yin_R_G1594_v1.md#finding) and [R1514](Yin_R_G1514_v1.md#finding) after the independent checks.

### Hypotheses, costs and the initial height estimate

I use the candidate's \(C=A+B\), \(K=1+m(A)+m(B)+\mathcal M(C)\) and \(E=K+(r/n)\log(2+n)\).
The symbol \(h_2\) in the volume estimates denotes v77's Euclidean mean at unit radius.
Here \(n\) is the positive integer precision of the congruence, including \(n=1\) when \(r=0\).
For \(T=z^l(t_*+\cdots)\ne0\) the centered formula gives
\[
 m_s(T)=\log|t_*|-ls+\sum_{\alpha\ne0}(-\log|\alpha|-s)_+ ,
\]
where the sum uses roots with multiplicity.
Thus the measure of each nonzero integral entry bounds both \(\log|t_*|\) and the sum of its nonzero interior root depths, and \(K\ge1\).
Circle zeros have integrable logarithms and zero weight there.
One nonzero polynomial suffices for integrability of the log maximum, and one nonzero integer constant coefficient gives a nonnegative circular mean.
The means are nonincreasing in depth by subharmonicity.

I checked [v64 (2)–(3)](../../claims/Yin_C_G0917_v64.md#separate) at the needed scope, including the variable radius in [v25 (19)](../../claims/Yin_C_G0917_v25.md#targets).
For two integral sum triples nonzero at zero with finite determinant order \(j>0\), the constant vectors are proportional and each has at most one zero coordinate.
Division in a common nonvanishing column makes corresponding orders agree up to truncation at \(j\), since all three minors equal the determinant up to sign.
If a column reaches \(j/2\), use it over the nonvanishing column in each row.
The third value is \(-1\) for columns \(1,2\) and \(1\) for the other two pairs.
For a nonzero high entry, v20 (10)–(12) therefore needs only row zeros, with coefficient zero on the determinant.
The logarithmic error is absorbed into half the mean plus a constant.
An identically zero high entry leaves the other member's radial measure, and the sum relation costs at most \(\log 2\) per row.
If all orders are below \(j/2\), the three pairs after monomial removal have equal nonzero integer constants within each pair and difference order \(>j/2\).
The comparison and iteration checked below apply with full costs on both rows, bounding the common atoms by the full zero weights of the products.
For \(H\ge1\), starting at \(s=1/\max(H,j)\) costs \(\log^+(H/j)\), since the subsequent errors increase only by \(k\log 2\) at step \(k\).
The product inequality below and monotonicity give v64 (2).
Comparing to the constant row gives v64 (3) since \(j\ge1\).
For identically zero determinant against that row, proportionality makes the height the radial measure of the member with larger constant modulus.

If \(r=0\), the model is exactly the integer constant vector, possibly with one zero entry or zero sum.
Each nonzero constant in its triple costs at most the corresponding original measure.
By (1) the determinant has finite order \(j\ge n\), so v64 (2) at \(H=n\) has no logarithmic loss.
Dividing by the positive gcd gives the primitive pair, decreases the height weakly and gives \(v=1\).
This proves all conclusions here without (4).
An actual zero sum would force \(P_0+Q_0=0\) by (1), since \(A(0)\ne0\) then and \(r<n\), contradicting the nonzero discrepancy.

### Descent, both inequalities of v77 (4) and the coefficients in (6)

For \(r\ge1\), a zero model member or sum contradicts coprimality at positive degree.
For any other solution of the homogeneous agreement equations with degrees at most \(r\), write \(\Delta\) for its determinant with the model.
Eliminating each actual entry in turn gives \(A\Delta\equiv B\Delta\equiv0\bmod z^n\).
One multiplier is a unit there, and \(2r<n\), so that determinant is identically zero.
Coprimality forces a polynomial multiple and attained degree \(r\) forces a scalar.
The rational coefficient matrix has the same rank over both fields by its minors.
Its line of solutions therefore has a jointly primitive integral generator \(P,Q\), and a nonzero constant coordinate gives \(c\in\mathbb Q^\times\).
This includes a zero or a pole of the ratio at zero.
Scaling leaves \(J=\operatorname{ord}_0(AQ-BP)\ge n\) finite.
Taking \(H=A/P\) or \(B/Q\) in the unit coordinate gives all three congruences modulo \(z^J\) and \(H(0)=c\).
Since \(l_i\le r<J\), the corresponding orders coincide, \(a_{i,*}=c b_{i,*}\), and at most one order is positive by the sum relation.

For the volume calculation of v77 let \(m_0\ge2d\) be the section size, \(d>0\) the maximum degree and \(k=m_0-2d\).
The last \(d\) output rows in each half vanish on the first \(k\) inputs.
For either polynomial \(T\) their remaining entries are \(T_{d+i-j}=T_{(2d-1-j)-(d-1-i)}\) in zero-based indices.
Transposition and the two reversals thus give the padded determinant in modulus \(S\).
A kernel relation of degrees below \(d\) is impossible by coprimality and the attained degree, even for unequal degrees.
Dilation multiplies this determinant by \(e^{-s d^2}\), since the index sums differ by \(d(2d-1)-d(d-1)=d^2\).

Each completion of these rows contributes \(S\) times the modulus of a full column minor of untruncated multiplication on the first \(k\) inputs.
Summing squares gives the Gram determinant factor by the column exterior product.
Successive distances minimize the output norm over monic polynomials of each degree.
Orthogonality and the geometric mean bound give at least \(e^{h_2(P,Q)}\) per distance for the two outputs, since the monic input has nonnegative measure.
The empty product applies at \(k=0\).
For the upper bound, [C345 v366](../../claims/Yin_C_G0345_v366.md#factor) at power one selects the exterior roots in reciprocal conjugate pairs for the strictly positive Laurent polynomial \(|P|^2+|Q|^2\), or its positive square root in the constant case.
The resulting factor has no closed-disk zero and central modulus \(e^{h_2(P,Q)}\).
Division gives a contraction by integration and truncation, and its triangular multiplier restores the central modulus to power \(m_0\).
This upper bound alone works at every size and degree, also for the scaled actual row after removal of a gcd \(G\) with \(G(0)\ne0\), since \(\log|G(0)|\le m(G)\).

At \(m_0=n,d=r\), \(C_n(A,B)=C_n(P,Q)T_n(H)\), so each maximal integral minor on the left is its model minor times \((u/v)^n\).
For each prime the full two-output multiplication on \(k\) inputs stays injective modulo that prime since some polynomial survives by joint primitivity.
Some supplementary minor is therefore a unit at that prime, forcing \(v^n\mid\mathcal S_r(P,Q)\).
At size \(2r\) the upper bound gives \(\log S\le2r h_2(P,Q)\).
At depth \(s\) reversal gives \(h_{2,s}(P,Q)\ge h_2(P,Q)-rs\) by growth of the reversed mean from radius one to \(e^s\).
Dilation preserves the multiplier's constant.
Combining the volume bounds absorbs \(-n\log v\) against \(\log S\) and loses \(sr^2+(n-2r)rs=sr(n-r)\), giving
\[
 (n-2r)h_2(P,Q)+n\log|u|\le n h_{2,s}(A,B)+sr(n-r).
\]
Thus both inequalities of v77 (4) apply without a degree restriction on \(A,B\).

At \(s=1/n\), \(n-2r\ge3n/4\), \(\log|u|\ge0\), and the Euclidean mean exceeds the maximum mean by at most \((\log 2)/2\).
Since \(sr(n-r)/n\le r/n\) at this depth, \(h_2(P,Q)\ll K+\log(2+n)\) by v64 (3), and \(\log v\le(2r/n)h_2(P,Q)\ll E\).
The first coefficients are nonzero integers, so \(\log|c|\le m(a_i)\) and \(0\le\log|b_{i,*}|\le m(a_i)+\log v\).
These are precisely (6), without assuming the normalized model integral.

### The common circle in (7)

For \(R=e^{-1/n}\) the [common denominator](../../claims/Yin_C_G0147_v199.md#separation) requires only the analytic majorization.
Reflecting an interior linear factor increases its squared modulus by \((1-|\gamma|^2)(1-|w|^2)\).
Exterior factors have harmonic logarithms, and boundary factors have the \(L^2\) radial limit from their square-summable logarithm series.
Positivity of the Poisson kernel therefore gives the bounds even with common boundary roots.
The sum costs the factor two.
As in [v65](../../claims/Yin_C_G0917_v65.md#circle), the removed finite product tends uniformly in modulus to one on increasing circles for each fixed input.
The maximum principle gives a zero-free \(g_i\) of modulus at most one with
\[
 -\log|g_i(0)|=h_{1/n}(A,B)+\log 2+l_i/n-\log|a_{i,*}|-\sum_\gamma t_\gamma .
\]
Each list counts multiplicity, and the scaled depths sum to at most \(m(a_i)\) by the centered formula.
No boundary root is divided out.

For \(1/n\le v_0\le2/n\), \(1-e^{-v_0}\ge1/(2n)\).
On the disk of radius \(1/(4n)\) about \(w\) the Poisson ratio is at most \(8n\) relative to zero in the unit disk.
The gradient at \(w\) costs at most another \(8n\) by differentiating the kernel on the smaller disk.
The analytic logarithm exists there and the Euler factor has modulus at most one.
This gives the claimed \(O(n^2(K+\log(2+n)))\) contribution.

For \(t_\gamma<1/(2n)\) the two denominator moduli in the displayed Blaschke derivative are at least \(e^{-1/4}/(2n)\) and \(1/(2n)\), since \(n\ge8\).
The numerator costs at most \(2t_\gamma\).
Across all lists there are at most \(2nK\) terms of depth at least \(1/(2n)\).
Removing intervals of radius \(1/(10n^2(1+K))\) around these depths excludes a length at most \(2K/(5n(1+K))<1/n\).
For a retained depth, the radial separation is at least \(e^{-1}|v_0-t_\gamma|\) up to \(t_\gamma=1\) and at least \(e^{-1/4}-e^{-1}\) beyond.
The reflected denominator costs at most \(2n\) in reciprocal modulus.
Thus these terms cost \(O(n^3 K(1+K))\) in total.
Adding \(l_i\le n/8\), subtracting two derivatives to cancel the analytic denominator and using \(w\,d/dw=z\,d/dz\) gives (7) for one zero-free circle at \(s=1/n+v_0\).
The factor \(n^2\log(2+n)\) is absorbed by \(O(n^3)\).

### From agreement to distinct zeros and (8)

After division by \(z^{l_i}\) and the remaining unit of \(b_i\), the actual unit ratio is \(H+O(z^{J-l_i})\).
Taking the quotient for \(i,k\) gives \(1+O(z^{J-\max(l_i,l_k)})\).
The Euler logarithmic derivative preserves this order and both original derivatives add the same constant \(l_i-l_k\).
Dilation preserves the resulting agreement of length \(N=n-\max(l_i,l_k)\ge7n/8\).

The three model polynomials are pairwise coprime over \(\mathbb C\).
For the product \(V\) of the nonconstant primitive irreducible factors other than \(z\), each taken once, the numerator is
\[
 U=(l_i-l_k)V+\sum_f e_f(zf')V/f
\]
with signed integer multiplicities \(e_f\).
Hence \(U,V\) are integral and \(\deg U\le d'=\deg V\le2r\).
At a nonzero root \(\alpha\) of multiplicity \(e\) in one entry, the residue is \(\pm e\alpha\ne0\).
Thus the poles are simple and no root of \(V\) cancels.
When \(d'=0\) the distinct nonzero count vanishes, and otherwise \(U\ne0\).
In (8) one has the exact identity
\[
 m(V)=\log|V(0)|+Z^*(b_i)+Z^*(b_k).
\]
Here \(V(0)\) is a nonzero integer dividing \(b_{i,*}b_{k,*}\) by integral factorization after removing the monomials.
This proves both inequalities.
I read “leading coefficient” on line 161 as the first coefficient at zero, consistent with line 84.
The highest-degree coefficient alone would not justify an interior-root bound.
The necessary constant-term fact is supplied by the construction, so this wording causes no proof gap.

The scaled actual germ \(F\) has no pole at zero or on the circle, and cancellation leaves only simple poles of total depth at most \(K\).
Hence \(B_*(0)\) has modulus at least \(e^{-K}\), and \(B_*F\) is holomorphic with bound \(M=C_1n^3(1+K)^2\) by (7).
For a bounded holomorphic multiplier, integrating squared moduli on increasing circles and keeping the initial coefficients bounds the section norm by the disk supremum.
All singular values of \(T_N(B_*)\) are in \((0,1]\).
The largest \(d'\) inverse singular values have product at most \(|B_*(0)|^{-N}\), the full inverse determinant modulus.
Taking exterior norms in \(T_N(F)=T_N(B_*F)T_N(B_*)^{-1}\) gives \(e^{NK}M^{d'}\) as an upper bound for the product for \(F\).
This uses just the witness argument of v77, with no integrality assumption on the Taylor coefficients of \(F\).

For \(d'>0\), apply v77 (2) to \(F\equiv U_s/V_s\bmod z^N\), with \(V_s(0)=V(0)\ne0\) and the same coprimality after dilation.
Take the above corner with \(m_0=N,d=d'\).
Use only denominator rows for the \(N-2d'\) supplementary rows.
Their full multiplication volume is at least \(e^{(N-2d')m_s(V)}\) by the monic distance calculation.
In \(C_N(F,1)T_N(V_s)\) the selected identity rows leave the last \(d'\) rows of \(T_N(F)\) on distinct complementary column sets in the first \(N-d'\) columns.
The square sum is bounded by the squared volume of that one list of rows, hence by the squared top singular product, with no combinatorial coefficient.
The triangular determinant contributes \(|V(0)|^N\).
The unscaled padded determinant is a nonzero integer, so after dilation its modulus is at least \(e^{-s(d')^2}\).
These facts give exactly
\[
 (N-2d')m_s(V)\le s(d')^2+N\log|V(0)|+NK+d'\log M .
\]
The lower bound also ensures the product inside the logarithm is positive.
Now \(N-2d'\ge7n/8-4r\ge3n/8\), \(s(d')^2/n\le12(r/n)^2\), and \(sd'\le6r/n\).
The root formula gives \(m(V)\le m_s(V)+sd'\).
Since \((d'/n)\log M\ll(r/n)(1+\log n+K)\), this yields \(m(V)\ll E\).
Summing over the three pairs counts each \(Z^*(b_i)\) twice.

### Three values, Riesz masses and (9)

Use depth \(0<s'\le1/J\), and count zeros in \(n_0\) with multiplicity for the first row and distinctly per entry for the second.
The minors in order \(12,13,23\) are \(D,D,-D\), so the three divided products have differences of orders \(J-l_{ik}\ge7J/8>J/2\).
Their equal constants are \(a_{i,*}b_{k,*}=a_{k,*}b_{i,*}\ne0\).
The local quotients are unchanged by division on the punctured disk.
I checked the following uses of [v20 (4)–(18)](../../claims/Yin_C_G0917_v20.md#determinant) with the modified counts, independently of any full measure bound for \(b\).

**Local areas.**
For \(f=Y/X\) after cancellation, the Riesz measure of \(\log\|(X,Y)\|_2\) is
\[
 \frac{|f'|^2\,dA}{\pi(1+|f|^2)^2}
       +\sum_\alpha\min(\operatorname{ord}_\alpha X,\operatorname{ord}_\alpha Y)\delta_\alpha .
\]
This follows by differentiation in either chart and removal of the common power.
On a disk \(E_c\) of radius \(d\), use the spherical length \(\ell\) and normalized area \(S\) of v20.
For \(d\le u<(1+\eta)d\), Ahlfors gives \(S(u)\le p+\beta\ell(u)\), using the distinct interior count \(p\) on the enlarged disk and a constant \(\beta\) depending only on the triple.
Area and length count multiplicity.
The maps extend across the closed disks, and nonconstant maps are open and orientation preserving with branching, have finite fibers by isolation and compactness, and have finite boundary length.
Constant maps have zero area.
For the two fixed triples \(0,\infty,\pm1\), Cauchy–Schwarz gives \(\ell(u)^2\le8\pi^2uS'(u)\).
When \(S(d)>p\), integrating \(S'/(S-p)^2\) up to \((1+\eta)d\) gives \(S(d)\le p+8\pi^2\beta^2/\log(1+\eta)\).
Thus each remaining count has coefficient one.

For the row quotients the third value is \(-1\).
Every preimage after cancellation still forces a row zero, and the extra common atoms cost at most the first-row multiplicities for \(a\) and vanish for \(b\).
Applying the area bound from \(4E_c\) to \(6E_c\) therefore bounds both row masses by \(O(1+n_0(64E_c))\).
For a normalization radius between \(3d\) and \(4d\) avoiding row zeros, the [disk Green kernel](../../claims/Yin_C_G0345_v904.md#area) on the inner quarter disk is bounded by \(\log(8d/|z-w|)\).
Its area integral is at most \(32\pi d^2\) per unit mass.
The two harmonic normalizations thus have simultaneous loss \(O(1+n_0(64E_c))\) at some point in that quarter disk.
At least two entries in each normalized row are at least half the row maximum by the sum relation, so distinct indices give a cross-product at least the product of the two Euclidean row norms divided by eight.
The harmonic extensions majorize the original log norms by subharmonicity, bounding the first two normalized entries by one and the third by \(\sqrt2\).
Every normalized cross-product is therefore bounded by two.
Jensen on the radius \(2d\) disk about the selected point has boundary log norm at most \(\log(2\sqrt2)\) and weight at least \(\log(8/5)\) on \(E_c\).
The normalizations change this log norm only by a harmonic function.
This controls one area without \(D\).
For each other quotient the distinct preimages of \(0,\infty,1\) require product or determinant zeros even after cancellation.
This gives v20 (9) with exactly two distinct determinant counts and the stated \(n_0\).

**Center and common zeros.**
At a nonzero point put \(u_i=\operatorname{ord}a_i,\ w_i=\operatorname{ord}b_i\) there.
Then \(\min(u_i+w_k,u_k+w_i)\le u_i+u_k\) since \(\min(w_i,w_k)=0\).
The three weighted common-atom sums in v20 (13) therefore cost at most \(2\sum_i m(a_i)\), even for arbitrarily large model multiplicities.
There is no central atom and the Euclidean central value is \(\log|a_{i,*}b_{k,*}|+(\log 2)/2=O(E)\).
Under \(z\mapsto z^h\) each nonzero root has \(h\) distinct lifts at depth divided by \(h\), retaining its original multiplicity at each lift.
Both weighted conventions, the means and \(Js'\) are preserved at depth \(s'/h\) with order \(hJ\).
The already established cost bound uses the original \(E\).
For each fixed input one may make \(hJ\ge16\) and the substituted means at depth \(1/4\) differ from their central values by at most one, since the substituted pairs converge uniformly on that inner disk to nonzero vectors.
The part with \(t\ge1/2\) then costs at most two per pair by \(t\le2(t-1/4)\).
All local estimates still apply to the substituted rows.

**Disk integration.**
In the substituted notation \(64\eta t<t/8<\pi\) for \(t<1,\ 0<\eta<1/512\), so the disks lift injectively and miss the origin in the exponential coordinate.
For a point at depth \(v\), set \(q=\rho\eta\) for \(1\le\rho\le64\).
Centers whose enlarged disk contains it lie within \(qv/(1-q)\) and satisfy \(v/(1+q)<t<v/(1-q)\).
For \(3s'/4<t<1\), in the density \((t-3s'/4)/(\pi\eta^2t^2)\) with ordinary angular length this gives the upper weight
\[
 U_\rho(v-s'/2)_+,\qquad U_\rho=\rho^2(1+q)^2/(1-q)^3 ,
\]
using \(3(1-q)/4\ge1/2\).
For \(s'\le v\le1/2\) the disk of centers of radius \(\eta v/(1+\eta)\) is admissible and gives lower weight \(L(v-s')\), \(L=(1-\eta)^2/(1+\eta)^3\).
Integration of nonnegative measures now costs \(O(E)\) for \(n_0\) by (8) and scalar Jensen on \(a\).
The determinant coefficient is at most \(2U_{1+\eta}/L\).
Disk boundaries have zero center measure for each fixed point.

**Additive errors.**
Centers with \(t\le16/J\) cost at most \(2\eta^{-2}\log(64/(3Js'))\).
A zero of any \(X_{ik}\) on \(4E_c\) charges the deeper disk once to \(n_0(64E_c)\).
Elsewhere divide each pair by its common analytic denominator at depth \(s'\), giving \(x,y\) bounded by one.
The angular mean of \(-\log|x|\) is \(h_{s'}(X,Y)-m_t(X)\le h_{s'}(X,Y)\) by the nonzero integer constant.
The union of losses above \(Jt/16\) has relative length at most \(\min(1,16W(s')/(Jt))\), whose integral against \(dt/t\) for \(t>16/J\) is at most \(1+\log(2+W(s'))\).
On good disks the loss is nonnegative harmonic on \(4E_c\), hence at most \(3Jt/16\) on \(2E_c\).
At depth \(v\ge(1-2\eta)t\), Schwarz's estimate gives \(|x-y|\le2e^{-(v-s')J/2}\).
Since \(s'\le t/16\), this leaves exponent \((1-2\eta-1/16)/2-3/16=9/32-\eta>1/4\) after division by \(x\).
Thus \(|y/x-1|\le2e^{-Jt/4}\) there.
For the high-order case of v64 the same estimate concerns \(y/x\) itself.
Cauchy's bound on \(E_c\) costs \(1/(\eta t)\), giving area at most \(4e^{-Jt/2}\) per pair, integrable uniformly against \(dt/t\) from \(16/J\).
This replaces the additive constant on the good disks and proves (9) after returning to the original depth.

### Contraction and conclusions

For \(X_{ik}-Y_{ik}=\pm z^{-l_{ik}}D\), the distinct count is at most the count with multiplicity.
Jensen and the triangle inequality give
\[
 Z(s'/2)-h_{s'/2}(X_{ik},Y_{ik})
 \le \log 2+(J-l_{ik})s'/2-\log|[z^J]D|\le\log 2+1/2
\]
since \(Js'\le1\) and the coefficient is a nonzero integer.
Averaging gives \(W(s'/2)/3\) plus this cost.
For example at \(\eta=1/1024\), \(2U_{1+\eta}/(3L)<0.675<3/4\).
The factor \(C_\eta\) affects only additive terms.
Absorbing the logarithm at cost \(W(s')/8+O_\eta(1)\) leaves a coefficient \(\theta<6/7\).
From \(1/J\) the errors are bounded in sum by \(C\sum_{k\ge0}\theta^k(E+k\log 2)\ll E\).
The remainder tends to zero since it is at most \(\theta^k W(0)\) for each fixed input.

Restoring the monomials subtracts \(l_{ik}/J\) from each mean.
Every cross maximum is at least \(|D|/2\), and one is at least half the product of the triple maxima by choosing distinct indices.
The product therefore dominates the product of the two row maxima times \(|D|^2/8\).
As \(m_{1/J}(D)\ge-1\), the sum of the two heights at \(1/J\) is at most \(W(1/J)+\log 8+2\).
They are individually nonnegative.
Since \(J\ge n\), the actual height at \(1/n\) is no larger, and reversal in degree \(r\) costs at most \(r/J\le1/8\) for the primitive height at zero depth.
Adding \(\log|c|\le K\) gives (2).
Returning to \(n\log v\le2r h_2(P,Q)\) with \(h_2(P,Q)\le h_0(P,Q)+(\log 2)/2\) proves the sharper part of (3).

For \(r\ge1\) and \(C_*\ge8\), (4) gives \(n\ge8r\).
Since \(2+n\le(2+r)n/r\), the extra term in \(E\) is at most \(1/C_*+1/e\), using \(\log x/x\le1/e\) for \(x\ge1\).
Thus the absolute \(C_2\) in \(\log v\le C_2(r/n)K\) is uniform in \(C_*\).
Taking also \(C_*>C_2/\log 2\) gives \(v=1\).
The two individual costs are bounded by \(h_0(P_0,Q_0)\), and the sum costs at most that height plus \(\log 2\), with the zero convention where needed.
This proves (5).
I confirmed the quadratic factor in [v65 (3)](../../claims/Yin_C_G0917_v65.md#statement) at the same normalization.
Its arithmetic theorem is only a comparison.

### Source completeness and limits

I found no unresolved source premise or attribution at these uses.
I accept the recorded [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure), [Hay59 centered corollary (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) and [ABR01 disk formulas](../literature/ABR01/readme.md#selected-poisson-attribution) at their indicated scopes.
The harmonic estimates use continuous data on smaller circles.
[DR10](../literature/DR10/Yin_U001.md#dr10-u001) identifies the scalar factorization proved in the local positive case.

I checked the statement and normalization in Ahlfors, [no. 7, p. 162](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5546-11511_2006_Article_BF02420945.pdf#page=6), [no. 21, (B₁), p. 181](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5546-11511_2006_Article_BF02420945.pdf#page=25) and [no. 26, (b₁), pp. 188–189](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5546-11511_2006_Article_BF02420945.pdf#page=33).
His diameter-one sphere gives exactly the normalized area here and half the boundary length of v20.
I checked the finite disk hypotheses and cardinality in [Zhang v1, Definitions 1.2–1.3 and Theorem A, pp. 2–4](https://arxiv.org/pdf/2307.04623v1#page=2) and [Lin, Chen and Zhang v2, Definition 1.1 and Theorem 1.3, pp. 2–3](https://arxiv.org/pdf/2305.13526v2#page=2).
I use Ahlfors's disk formula for the metric.
In [Cherry and Eremenko v2, §3, Theorems 3.1–3.2, pp. 4–5](https://arxiv.org/pdf/math/0607743v2#page=4), \(2dd^c=\Delta/(2\pi)\) in measure notation.
These formulas apply to the log norms with locally finite mass above, with the inner radius tending to zero at a finite central value.
I accept these external statements at this scope without auditing their full original proofs.

This review covers ordinary mathematical reasoning and the cited interfaces, without proof-assistant verification.
It presupposes the approximation and a nonzero discrepancy.
It supplies neither such models for powered minima nor a bound for an exact row, and does not resolve [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v78 statement](../../claims/Yin_C_G0917_v78.md#statement) | All assumptions in (1), bounds (2)–(3), threshold (4), integrality and (5), absolute constants and scope. |
| [Finding](#finding) | [v78 coefficients](../../claims/Yin_C_G0917_v78.md#coefficients) | Constant and positive degrees, descent, orders, initial heights, reduced scalar and (6). |
| [Finding](#finding) | [v78 derivative](../../claims/Yin_C_G0917_v78.md#derivative) | All steps of (7), boundary roots, common radius, factor counts and uniform estimates. |
| [Finding](#finding) | [v78 distinct roots](../../claims/Yin_C_G0917_v78.md#distinct) | Precision, residues, (8), scaled witnesses, padded determinant and measure bounds. |
| [Finding](#finding) | [v78 three values](../../claims/Yin_C_G0917_v78.md#truncated) | Entire adaptation through (9), all multiplicity costs, integration, contraction and iteration. |
| [Finding](#finding) | [v78 conclusion](../../claims/Yin_C_G0917_v78.md#conclusion) | Product bound, monotonicity, reversal, sharpening (3), threshold and limits. |
| [Finding](#finding) | [v77 volumes](../../claims/Yin_C_G0917_v77.md#statement) | Definitions, (1) and (2) at the actual section sizes and normalizations. |
| [Finding](#finding) | [v77 integer data](../../claims/Yin_C_G0917_v77.md#integers) | Descent, (3) and both inequalities of (4) for the primitive pair. |
| [Finding](#finding) | [v77 corner](../../claims/Yin_C_G0917_v77.md#corner) | Orientation, (7)–(8), monic distances, spectral upper bound at arbitrary size and common factors. |
| [Finding](#finding) | [v77 singular values](../../claims/Yin_C_G0917_v77.md#singular) | Denominator rows, square sum and exterior norm with no factor depending on the number of minors. |
| [Finding](#finding) | [v77 scalar](../../claims/Yin_C_G0917_v77.md#scalar) | Prime powers, rescaling, reversal and rational nullspace including a pole at zero. |
| [Finding](#finding) | [v77 witnesses](../../claims/Yin_C_G0917_v77.md#bounded) | Multiplier and inverse singular product estimates only, applied to a possibly nonintegral germ. |
| [Finding](#finding) | [v64 conventions](../../claims/Yin_C_G0917_v64.md#statement) | Natural logarithms, probability measure, maximum norm and zero cost. |
| [Finding](#finding) | [v64 separate heights](../../claims/Yin_C_G0917_v64.md#separate) | Integral triples in (2), single row in (3) and product of maxima. |
| [Finding](#finding) | [v65 comparison](../../claims/Yin_C_G0917_v65.md#statement) | Normalization and degree factor in its arithmetic hypothesis only. |
| [Finding](#finding) | [v65 circle](../../claims/Yin_C_G0917_v65.md#circle) | Removal of the finite factors and evaluation at zero in the proof of (10). |
| [Finding](#finding) | [v25 variable radius](../../claims/Yin_C_G0917_v25.md#targets) | Two order cases in the proof of (19) as used in v64. |
| [Finding](#finding) | [v20 comparison](../../claims/Yin_C_G0917_v20.md#determinant) | (4)–(5) over the rationals and the assumptions for the modified proof. |
| [Finding](#finding) | [v20 area](../../claims/Yin_C_G0917_v20.md#ahlfors) | (6)–(7), metric, disk hypotheses, distinct preimages and common atoms. |
| [Finding](#finding) | [v20 local choice](../../claims/Yin_C_G0917_v20.md#local) | (8)–(9), harmonic normalizations and coefficient two with distinct model roots. |
| [Finding](#finding) | [v20 radial estimate](../../claims/Yin_C_G0917_v20.md#radial) | Conditions in (10)–(12), both order cases and the modified error. |
| [Finding](#finding) | [v20 center](../../claims/Yin_C_G0917_v20.md#center) | (13)–(14), common multiplicities, central values, lifting and tail. |
| [Finding](#finding) | [v20 averages](../../claims/Yin_C_G0917_v20.md#averaging) | (15)–(16), cylinder weights and coefficient on the determinant. |
| [Finding](#finding) | [v20 deep disks](../../claims/Yin_C_G0917_v20.md#deep) | (17), zeros, angular losses, Harnack and integrated area error. |
| [Finding](#finding) | [v20 orders](../../claims/Yin_C_G0917_v20.md#orders) | Zero and high entries for v64, low orders, (18), averaging and contraction. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | Harmonic majorization on scaled disks, including common boundary roots. |
| [Finding](#finding) | [C345 v366](../../claims/Yin_C_G0345_v366.md#factor) | Strictly positive scalar factor at power one, including constant Laurent data. |
| [Finding](#finding) | [C345 v904](../../claims/Yin_C_G0345_v904.md#area) | Riesz normalization and integrated Green kernel only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | v1, §1, total logarithmic measure and the one-variable convention. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR edition, Part I, §1.2, (1.2), centered Jensen including boundary roots. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Author edition, pp. 12–15, disk kernel and reproduction on smaller disks. |
| [Finding](#finding) | [DR10](../literature/DR10/Yin_U001.md#dr10-u001) | Author survey, §1, p. 2, attribution of the scalar factorization. |
