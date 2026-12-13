---
author: Yin
---

# Independent review of the stable difference estimates in G0917 v135

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [G0917 v135](../../claims/Yin_C_G0917_v135.md#statement), including (1)–(5), at its stated scope.**
I found no mathematical gap or unresolved source premise.
For complex \(C,D\) with constant term one, nonvanishing holds throughout the larger combined degree budget \(ctK\).
The quantitative difference bound also needs \(tj\ge b_0\) and \(\mu J(j)\le\epsilon L\).
The arbitrary sign and monomial assertion (3) uses a separate integral two-row estimate.

I recorded this finding at 2026-12-13T11:10 UTC as a separate Codex reviewer for Sheng Yin, the record author.
I took no part in development or repair and received the fixed input and review assignment without proposer discussion, defense or a prior verdict.
I checked the statement, proof and necessary mathematical inputs, including the complete v134 argument, before comparing earlier project findings.
I reviewed lines 1–168 of the working v135, SHA-256 `F4F829C61F1AD44B6050E6197CBE5E44B462273B40F244BE54FC35099409225B`, separately from the supplied integrated base `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The [v134 proof](../../claims/Yin_C_G0917_v134.md#statement), lines 1–269, has SHA-256 `43752F53AEDA60AF45AD8FC199AED490C5C4360AB9018FFA638170F599CEFD7C`.
I confirmed that the [assessment appended to v134](../../claims/Yin_C_G0917_v134.md#decision-real-prime-rectangle) left those 14,468 bytes unchanged.
This review makes no adoption or Task decision.

### The interpolation premise in v134

I checked (1)–(11) for the finite conjugation-invariant list of v134, allowing arbitrary interior depths, repeated bases, either exterior sign and unbounded list length.
Only the prescribed \(f_{jn}\) must be integral and the input \(x\) must be real and obey (2) through \(M\).
Write \(G=jg\).
The whole range, including \(j=1\) and the upper integer endpoint, gives \(2\log L_0\le L\le L_0\) and \(L_0\le e^{L/2}\).

Pairing \(v,-v\) gives \(A'(t)>0\) for \(t>0\).
Since \(\sum U_i=j\mu\) over exterior labels, \(A(t)\le2\mu G^2e^{Gt}\), which at \(Gt=L/4\) is at most \(2M_0 e^{-7L/4}\).
At \(Gt=4L_0\) a single occurrence of maximum depth contributes on \([3G/4,G]\) at least
\[
 \frac{9G^3}{64j}e^{3L_0}=\frac9{64}e^{2L_0-2L}\ge\frac9{64}.
\]
This brackets \(e^{-21L/16}\) strictly for small \(g\) and proves uniqueness.
At the crossing the upper estimate forces \(T\ge11L/16-\log(2\mu)\).
Thus \(L/4\le T\le4L_0\) gives \(K=TL/g\ge L^2/(4g)\), with \(T\asymp_\alpha L_0\) if \(\mu\le g^\alpha\).
A [Salem minimum](../literature/Smy08/Yin_U003.md#smy08-salem-number) has one exterior root and \(\mu=g\).

For distinct primes \(r,s\) avoiding \(2j\), put \(n=2rs\).
Only exterior occurrences survive in \(f_{jn}-y_{jn}\).
Every squarefree divisor of \(jn\) has the unique form \(dq\) with \(d\mid 2j\) and \(q=1,r,s,rs\).
For \(q=1\) the exponent \((2j/d)rs\) has the parity of \(2j/d\), so the real sign in (4) is fixed even for negative bases.
The integral, including the factor \(1/j\), contributes \((e^{nU_i/d}-e^{-nU_i/d})/(jn)\) before the sign and Möbius factor.
For \(q>1\) the absolute contribution is at most \(2u_i e^{2T/q}/(dq)\) for \(n\le2t_0\), giving (5).
For derivative orders \(k=2,3,4\) the rescaling gives \(d^{-k-1}\) times the derivative for \(d=1\) evaluated at \(t/d\) before signs.
The paired integrands use \(2v^k\cosh(tv)\) for even \(k\) and \(2v^k\sinh(tv)\) for odd \(k\), positive and increasing for \(v,t>0\).
All leading signs are positive.
The remaining relative cost is at most \(1/8+\int_2^\infty x^{-3}\,dx=1/4\), giving both constants \(3/4,5/4\) for \(F''/A\) and strict positivity of \(F'''\) and \(F^{(4)}\).

### Moving intervals and the approximation of the phase

In the two regimes of [v134](../../claims/Yin_C_G0917_v134.md#rectangle), \(S/L_0\ge\sqrt L\) and \(R/L_0\) is at least \(\sqrt L/8\) or \(e^{3L/40}/(2\sqrt L)\), respectively.
The two relative errors multiplied by \(T\) satisfy
\[
\begin{array}{c|cc}
 (a,b) & TY_s/S\ \text{at most} & TY_r/R\\ \hline
 (1/2,0.45)&L^{-1/2}e^{-0.18L}&2\sqrt L e^{-0.05L}\\
 (5/8,0.36)&4L^{-1/2}e^{-0.005L}&2\sqrt L e^{-0.015L}.
\end{array}
\]
Here \(R=Te^{(1-a)L}/(2\sqrt L)\) and equality at \(T=e^{L/5}\) uses the first row.
These bounds remain small when \(L\) is only \(2\log L_0\).

I checked [Guth and Maynard, arXiv:2405.20552v2, Corollary 1.4, p. 3](../../literature/pdf/GM26--arxiv-v2.pdf#page=3) against [GM26 U001](../literature/GM26/Yin_U001.md#most-starts) and the [edition hash](../literature/GM26/readme.md#edition).
For one length \(X^{1/6}\le y\le X^{0.99}\) at \(\epsilon=1/30\), the exceptional integer starts in \([X,2X]\) number \(o(X)\).
The error relative to \(y/\log x\) tends uniformly to zero since \((\log x)e^{-(\log x)^{1/4}}\to0\), giving the stated \(y/(2\log X)\).
For \(X=S\) the log scale divided by \(L\) is \(a+o(1)\), and \(5/48<0.12<0.99/2\).
For \(X=R/2\) it lies up to \(o(1)\) in \([1/2,7/10]\) or \([23/40,7/8]\).
Thus \(7/48<0.36\le b\le0.45<0.99/2\).

At either scale the excluded primes give at most \((y+1)\log(2j)/\log X\) incidences.
Losing more than \(y/(4\log X)\) therefore affects \(O(\log(2j))=o(X)\) starts, even if those primes cluster.
For \(6S/5\le z\le9S/5\), \(RS/z\) runs inside \([5R/9,5R/6]\).
Pulling back the unit cells of the bad starts deletes \(o(S)+O(S/R)o(R)=o(S)\) length, so both floors can be used at once.
On the real rectangle the product error \(G|2rs-t_0|\) is \(O(T(Y_s/S+Y_r/R+Y_sY_r/(SR)))=o(1)\), including rounding.
Thus \(2rs\le M\) at integer points and \(|A'|\le GA\) preserves the curvature scale \(e^{-21L/16}\) throughout.
With \(D_*=\min(R,S)\), (5) costs \(O_{M_0}((1+\log(2j))e^{O(L_0/D_*)}/D_*)=o(1)\) on the distinct prime pairs.

### Cancellation and the restricted derivative data

After Cauchy–Schwarz in \(r\), the diagonal contributes at most \(1/|\mathcal J|\) to the normalized square.
For \(s>s'\), the linear twist drops out of
\[
 P''(r)=8\big(s^2F''(2rs)-(s')^2F''(2rs')\big).
\]
The lower bound uses \(s^2-(s')^2\gg S\) and increasing \(F''\).
The upper bound drops the subtracted term.
Also \(P'''=16(s^3F'''(2rs)-(s')^3F'''(2rs'))>0\).
With \(\nu=21/16\) there are \(O(L)\) consecutive dyadic pieces between orders \(S e^{-\nu L}\) and \(S^2 e^{-\nu L}=O(L e^{-L/16})\).

On a piece of length \(V\) with \(\lambda\le P''\le2\lambda\), successive increments differ by the integral of \(P''\) over two unit steps, hence by \(\lambda\) to \(2\lambda\).
They meet \(O(1+V\lambda)\) integer neighborhoods, each losing \(O(\lambda^{-1/2})\) terms at distance at most \(\sqrt\lambda\).
On each intervening piece the reciprocal of \(\mathrm e(\Delta P)-1\) has supremum and variation \(O(\lambda^{-1/2})\) by integrating the inverse squared distance.
Telescoping gives \(O(V\sqrt\lambda+\lambda^{-1/2})\), including endpoints and singleton pieces.
Thus the [v18 increment argument](../../claims/Yin_C_G0917_v18.md#curvature) extends to many crossings here.
After division by \(|\mathcal I|\), the two terms are bounded in order by
\[
 \sqrt L\,e^{-(\nu/2-a)L}
  +L^{3/4} e^{-(b-(\nu-a)/2)L}.
\]
The exponent margins are \((5/32,7/160)\) and \((1/32,13/800)\).
Conjugation covers \(s<s'\), and the diagonal is \(O(e^{-0.12L})\).
Taking the square root permits \(\epsilon_0=1/200\) in (9), uniformly in the separate complex weights and the real twist.

For \(B_l=l x_l\), \(2x_{n/d}/d=B_{n/d}/(rs)\).
Grouping \(d=b,br,bs,brs\) gives the bracket with signs \(+,-,-,+\) on \(B_{2rs/b},B_{2s/b},B_{2r/b},B_{2/b}\), multiplied by \(\mu_{\rm M}(b)/(rs)\).
When \(j\) is even only \(b=1\) enters and all four indices have valuation one at two.
For odd \(j\) both \(b=1,2\) enter with opposite signs.
All indices satisfy \(4\nmid l,\ (l,j)=(2,j)\) and \(1\le l\le M\).
Since \(n_{\mathcal Q}=(2,j)\mid2\), (2) gives \(Z-2y_{jn}\in\mathbb Z\).
Therefore \(Z+2(f_{jn}-y_{jn})\) is integral and **the plus sign** in (11) gives a uniform real \(o(1)\) error.

Away from these pairs use the Fourier expression only.
The mixed frequency is \(-2t/b\) at integration variable \(t\), and the remaining characters depend on one variable or neither.
Since \(r\ge R/2,\ s\ge S\), split \(1/(rs)\) as \(2(R/(2r))(S/s)/(RS)\).
At most eight terms give total absolute weight \(W\le16\|\sigma\|_{\rm TV}/(RS)=32\|\sigma\|_{\rm TV}/t_0\).
Multiplication preserves the class of tests by adding the twists.
The exponential series costs at most \(e^{2\pi W}\), justifying all exchanges by absolute convergence even off the real data.
In particular \(\|\sigma\|_{\rm TV}\le t_0 L/(25600\pi)\) would leave the normalized sum over the two prime sets \(O(e^{-L/400})\) by (9).
The prime indicators are separate weights.
Distinct pairs give real part \(1+o(1)\), and a shared prime still gives real prescribed entries at \(2r^2/b,2r/b,2/b\).
Its summand has modulus one without any squarefree splitting there.
The diagonal density is at most \(1/\max(|\mathcal I|,|\mathcal J|)=o(L^{-2})\), whereas the product density is \(\gg L^{-2}\).
This contradiction verifies v134 (3) with one measure and all unprescribed coefficients free.
The [v129 product argument](../../claims/Yin_C_G0917_v129.md#inversion) supplies the method only.

### Full powers and independent corrections in v135

The full \(F_s\) is \(\det(I-zH^s)\) for an integral companion matrix \(H\) of \(P\).
Triangularization counts all occurrences even for repeated roots, equal powers or nontrivial Jordan blocks.
Each \(F_s\) has constant one and leading coefficient of modulus one.
In the [v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) for \(F_1\) the exponent \(e_k\) is minus the next residual coefficient, integral since division by each earlier binomial preserves integral series.
Comparing \(-zF_1'/F_1\) gives \(\sum_i\beta_i^k=\sum_{l\mid k}l e_l\), hence \(e_k=f_k\).
This verifies all integrality needed by v134.

For \(n>0\) the Fourier convention against \(z^{-n}\) gives
\[
 -2n\widehat{\log|1-\gamma z|}(n)=(\gamma^\flat)^n.
\]
Inside the disk this follows from the real part of the logarithm series.
At modulus one the squared differences of radial coefficients have summable majorant \(O(n^{-2})\), and pointwise convergence off the zero identifies the \(L^2\) limit.
Outside, \(|1-\gamma z|=|\gamma||1-z/\bar\gamma|\) on the circle.
Reflection commutes with positive integral powers.
All logarithms used are integrable, including at common boundary zeros up to null sets.

Write \(s_k=\sum_i(\beta_i^\flat)^k\) and \((\mathcal D_j x)_n=\sum_{d\mid n,\,(d,j)=1}\mu_{\rm M}(d)x_{n/d}/d\).
For \(\mu_{\rm M}(\ell)=+1\) the factor \(F_{j/\ell}\) enters the numerator, and for \(-1\) it enters the denominator.
The uncorrected list gives
\[
 (\mathcal D_j x^{(0)})_n
 =\frac1{jn}\sum_{\ell\mid\operatorname{rad}j}
     \sum_{\substack{d\mid n\\(d,j)=1}}\mu_{\rm M}(\ell)\mu_{\rm M}(d)s_{jn/(\ell d)}
 =y_{jn}.
\]
Indeed each squarefree divisor of \(jn\) splits uniquely into its prime factors on and off \(j\).
Conjugation makes the list real before any complex modification.

Normalize the first cyclotomic factor as \(1-z\).
Möbius inversion of the factorization of \(1-z^h\) by exact orders gives \(A_b/B_b=\prod_h(1-z^h)^{c_{b,h}}\) with signed integral rows, including zero rows.
For \(n=bhd\), substitution and the power \(j/b\) contribute \(c_{b,h}/(bd)\) to \(x_n\), since the log harmonic is \(d\) and the external normalization is \(-2/j\).
Consequently
\[
 (\mathcal D_j x^{(b)})_n
   = \sum_{bhq=n}\frac{c_{b,h}}{bq}
          \sum_{\substack{a\mid q\\(a,j)=1}}\mu_{\rm M}(a).
\]
The inner factor is one exactly when every prime of \(q\) divides \(j\), zero otherwise.
Then \(bq\mid n_{\mathcal Q}\), even for overlapping prime powers.
This describes surviving terms before any further cancellation.
For example \(j=18,\ b=9,\ B_9=1-z,\ A_9=1\) contributes \(-1/81\) at \(n=81\) after inversion, while at \(n=405\) the prime \(5\) cancels that row.
All rows land in the same subgroup independently, proving v134 (2) with the actual signs.
Only [v122 (7)](../../claims/Yin_C_G0917_v122.md#products) and the reflected coefficient identity of [v120 (3)](../../claims/Yin_C_G0917_v120.md#consequences) are used here.
Their earlier growth and root-count assumptions are unnecessary for these identities.

### One derivative norm, the degree loss and radial transfer

A finite Fourier list always has a polynomial density representing it.
Adding, negating and scaling arbitrarily close approximants to the infimum gives the product inequality, invariance under inversion and \(\mathcal E_M(R^t)=t\mathcal E_M(R)\), using division by \(t\) for the reverse bound.
A measure for \(U/V\) divided by \(j\) represents \(n x_n\) through \(M\), in particular at all the indices just tested.
Thus v134 gives \(\mathcal E_M(U/V)\ge c_0 jt_0L=c_0K\).
The probability with density \((1-|w|^2)/|z-\bar w|^2\) for \(w=\gamma^\flat,\ |w|<1\) has moments \(w^n\) by geometric expansion.
At modulus one the atom is at \(\bar w\).
Each linear occurrence or inverse therefore costs at most one, and constants and monomials cost zero.
Applying the product inequality to \((U/V)^t=(X/Y)(D/C)\) gives the loss \(\deg C+\deg D\) in (4), with no symmetry required of \(C,D\).
This also measures the obstruction to approximating the powered quotient by \(D/C\) in these derivative data.
The data for \(U/V\) are exact, with no arbitrary coefficientwise error allowed in the congruence.
For \(c\le c_0/2\) the cost stays at least \(c_0tK/2>0\) under either budget, excluding a constant ratio even when \(tj<b_0\) or the measure condition fails.

Set \(s=1/M\) and let \(m_s\) denote the mean log modulus at radius \(e^{-s}\).
Both constant terms are one, so \(m_s(X),m_s(Y)\ge0\) and
\(\|f_s\|_1=2h_s-m_s(X)-m_s(Y)\le2h_s\).
For \(b\in[0,1]\) the symbols \(\phi_b(v)=v\chi(v)e^{b|v|}\) have common compact support, bounded supremum and uniformly bounded variation of the first derivative.
Integrating the first differences over one cell gives \(\sum_n|\Delta^2\phi_b(n/M)|\le{\rm Var}(\phi_b')/M\).
The kernel is \(O(\min(M,1/(M\|x\|^2)))\) by the coefficient sum and multiplication by \((1-\mathrm e(x))^2\), with \(\|x\|\) distance to the integers.
Its integral norm is bounded independently of \(M,b\).
The factor \(-2M\) with \(b=1\) on \(f_s\) supplies \(-2ne^{sn}\widehat f_s(n)\) at cost \(O(Mh_s)\).

For \(\gamma=e^{u+i\theta}\) the amplified scaled moment and the original have phase \(e^{in\theta}\) and respective moduli \(e^{n(s-|u-s|)},e^{-n|u|}\).
Their difference vanishes for \(u\le0\).
For \(0<u\le s\) the upper exponent per \(n\) is \(u\), and for \(u\ge s\) it is \(2s-u\).
Thus the scaled moment minus the original is exactly
\[
 n e^{in\theta}\int_{-u}^{-u+2\min(s,u)}e^{nv}\,dv,
\]
including \(u=s\).
To recover the original, subtract this integral for each numerator occurrence and add it for each denominator occurrence.
For \(v\le0\) convolve the probability of radius \(e^v\), including the atom at one, with the kernel of \(M\phi_0\).
For \(0<v\le s\) use the kernel of \(M\phi_{Mv}\), since \(Mv\le1\).
Translation by \(-\theta/(2\pi)\) supplies the phase.
These are finite sums with integrable coefficients, of norm \(O(M)\) over an interval of length at most \(2u\).
The total positive depth with both signs charged absolutely is \(M'=m(X)+m(Y)\).
This verifies the complex version of the [v26 calculation](../../claims/Yin_C_G0917_v26.md#reflection) at the weight in (5), using neither even measures nor the earlier v130 prime-power lower bound.

### The complex upper estimate and Taylor approximation

For [v27 (2)](../../claims/Yin_C_G0917_v27.md#statement) take \(N=M\), its measure parameter \(M'\), a single interval \([1,M+1)\), and \(F=z(X/Y)'/(X/Y)\).
The germ is regular with zero constant.
Its Taylor polynomial through \(M\) agrees modulo \(z^{M+1}\) and has degree at most \(M\), including degree zero when the discrepancy starts later.
No approximation on a disk reaching the poles is required.
The cost is at most \(\log(M+1)\), and the last term is \(\log(2+M'+\log3)=O(1+M')\).
For \(B=z^q(d+\cdots)\ne0,\ d\ne0\), Jensen after removing \(z^q\) gives \(Z_B=\sum_{0<|\alpha|<1}-\log|\alpha|\) over its roots with multiplicity.
This works for complex \(d\) of arbitrarily small modulus and gives \(Z_B=0\) for a monomial.

I checked the uniformity of the radial inequality in the following steps of v27.

* In \(w=v+ix,\ z=e^{-w}\), the Laplacian of the log Euclidean norm divided by \(2\pi\) gives \(dS=(R^\#)^2\,dv\,dx/\pi\) for \(R=X/Y\), plus atoms of the smaller common orders.
  The weights \((v-s)_+\), center \(\tfrac12\log2\) and common cost at most \(M'\) give (5) there.
  Substitution by \(z^l\) preserves the means at \(s/l\) and the first coefficient after removing the initial monomial.
  It bounds the contribution at \(v\ge1/2\) by two via convergence at depth \(1/4\).
  The model becomes \(lG_j(z^l)\) after an initial zero interval, with \(l(M+1)\ge lM+1\), unchanged degree ratios and no larger old log length.
* On a slab \([a,2a]\) the radius \(a/32\) disks cover their rectangles and the eightfold enlargements have bounded overlap at comparable depths.
  Applying the three-value bound below from four to six radii charges \(O(a(1+q_C))\) per rectangle, where \(\sum a q_C\ll M'+Z_{X-Y}\).
  When \(q_C=0\), harmonic normalization on \(3E_C\) gives a Green potential of bounded mass and integrated loss \(O(a^2)\) on \(E_C\).
  One zero-free entry is bounded below at some point and hence on the doubled disk by the Poisson ratios.
  Cauchy's estimate in that chart gives \(R^\#\ll1/a\).
* At \(a\ge8s\) the reflected disk factors for the scaled pair satisfy \(-\log|B_X(0)B_Y(0)|\le M'\).
  They remove the poles of \(F\), giving the derivative terms \(\zeta(B_X'B_Y-B_XB_Y')\) and \(B_X B_Y\zeta g'\) with \(g\) the outer log ratio.
  At \(r_0=e^{s-a/4}\) the mean bound \(4h_s/(1-r_0^2)\) for \(|g'|\) follows by differentiating the analytic Poisson integral.
  Thus Jensen and concavity give (8) of v27 with loss \(O(H)\), \(H=1+M'+\log(2+h_s)\).
  The boundary log majorant of the triple permits circle zeros by the same radial limit as above.
  For model \(P/Q\) of degree \(d\) and right endpoint \(J_*\), the normalized difference has bound \(2e^{-J_*(v-a/4)}\) by its order.
  Reversal to degree \(d\) costs at most \(2ad\) in mean.
  When \(ad<1,\ aJ_*\ge64H\), discarded model zeros and excessive loss cost \(O(ad+H/(aJ_*))\).
  On a retained rectangle the witness loss \(aJ_*/100\) grows by at most \((5/3)^2\), leaving at least \(aJ_*/2\) in the decay exponent of (12).
* For a nonzero model the logarithmic derivative in \(w\) splits by zero or pole and side of the circle into four signed sums of Cauchy kernels and a constant.
  Each positive-real-part sum of \(k\) kernels has square-root mean at most \(\sqrt{2k}\) by the principal square root, with equal radii handled by Fatou.
  The resulting \(O(\sqrt d)\) bound gives \(O(\sqrt{ad})\) for the large derivative discards by the sub-mean inequality and for the remaining variation by truncation at \(1/a\).
  The direction of \(\nabla\arctan|R|\) is given by \((-\Re F,\Im F)\) wherever nonzero.
  The error \(e^{-aJ_*/2}\le e^{-32}\) permits absorption in (14), including the zero model with zero vector field.
  Opposite fluxes cancel along split common sides of the same band.
  End circles, discarded perimeters and the geometrically summable errors give (15).
  The full slabs \(ad\ge1\) cost one per scale, and counting the qualifying scales costs at most a constant times the log length.
  The short ranges \(aJ_*<64H\) cost \(O(\log(64H))\) per interval.
  With at most two transformed intervals the dependence on \(h_s\) inside this logarithm absorbs into an arbitrarily small fixed multiple of \(h_s\) plus \(O(1+M')\).
  Thus the upper bound is uniform even under very long initial agreement.

### The signed monomial and the two radial orders

For \(j=p^r,\ r\ge1\), only \(\ell=1,p\) occur, with opposite signs.
With just \(b=1\) active the rows in (3) use \(X=A^jF_j,\ Y=B^jF_{j/p}\).
Here \(m(X)=j\mu>(j/p)\mu=m(Y)\).
Thus \(X-Y\) and \(X+\delta z^aY\) are nonzero for both signs \(\delta=\pm1\), since a signed monomial has measure zero.
The integral triples for [v25, lines 471–523](../../claims/Yin_C_G0917_v25.md#targets) are
\[
 (X,\delta z^aY,X+\delta z^aY),\qquad (1,\delta z^a,1+\delta z^a).
\]
Their minors in order \(12,13,23\) are \(\Delta,\Delta,-\Delta\), with \(\Delta=\delta z^a(X-Y)\).
Let \(f=\operatorname{ord}_0(X-Y)\ge1,\ J_*=a+f\).
The six-entry cost is \(S_0=M'+m(X+\delta z^aY)+\mathcal M(1+\delta z^a)\).
The last cost is zero for \(a>0\), \(\log2\) for \(a=0,\delta=1\), and zero by convention for the identically zero form at \(a=0,\delta=-1\).

I checked the variable-depth proof of v25 (19) from [v20 (6)–(18)](../../claims/Yin_C_G0917_v20.md#ahlfors).
For the two triples of values \(0,\infty,\pm1\) the normalized spherical area satisfies \(S(r)\le n+k\mathcal L(r)\), with \(n\) the distinct count in the enlarged disk.
Cauchy–Schwarz gives \(\mathcal L(r)^2\le8\pi^2 r S'(r)\).
Integrating \(S'/(S-n)^2\) where \(S\) already exceeds \(n\) leaves additive cost \(8\pi^2k^2/\log(1+\eta)\) at enlargement \(1+\eta\).
This preserves coefficient one on the count.
After cancellation the preimages are still zeros of the original entries, products or the corresponding sums or differences.
Constant maps have zero area.

For \(a\ge f\) the second column has order at least \(J_*/2\).
For \(a=0,\delta=-1\) the third column has orders \(f,\infty\).
In these high cases the first column and that high column have their third target supplied by the remaining entry, with value \(-1\) for \(12\) and \(1\) for \(13\).
This gives \(\kappa=0\) in v20 (12).
An identically zero entry only requires the other entry's radial mean.
Each row maximum costs at most an additional \(\log2\) compared with this pair.

Otherwise the shared column orders \((r_1,r_2,r_3)=(0,a,0)\) are all below \(J_*/2\).
Removing the sum of the two relevant monomial orders from each cross pair leaves equal nonzero integer constants and difference order \(J_*-r_i-r_k>J_*/2\).
The pair means are nonnegative.
For the local estimate (9), normalizing each row harmonically between three and four disk radii bounds its log norm loss on average over the quarter disk by \(O(1+n_0(64E))\).
Indeed the row maps at \(0,\infty,-1\) bound the Riesz masses including common zeros, and the Green kernel majorant \(\log(8d/|z-w|)\) integrates to \(O(d^2)\) for disk radius \(d\).
At a point of bounded combined loss two entries in each row reach half its maximum, so a cross-product in distinct columns is large enough for Jensen on twice the radius, with weight at least \(\log(8/5)\) on \(E\).
This bounds one area without the determinant, leaving \(\kappa=2\) distinct counts for the other two maps.

For \(0<\sigma\le1/J_*\) the power substitution of v20 preserves \(J_*\sigma\) and the weighted distinct count because each nonzero root has \(l\) distinct lifts at depth divided by \(l\) under \(z\mapsto z^l\).
In the center average (15)–(16), writing \(q=(1+\eta)\eta\), the loss factor on the determinant count is at most
\[
 \frac{(1+\eta)^5(1+q)^2}{(1-\eta)^2(1-q)^3}.
\]
This follows from the interior disk of centers of radius \(\eta v/(1+\eta)\) and the outer disk of radius \(qv/(1-q)\) at depth \(v\).
The 64-fold enlargement charges only the row zeros.
Shallow centers through \(16/J_*\) cost \(O_\eta(1+\log(1/(J_*\sigma)))\).
For deeper centers of depth \(u\), denominator zeros charge row zeros, and the majorant loss test \(J_*u/16\) rejects an angular fraction at most \(\min(1,16W(\sigma)/(J_*u))\), where \(W\) sums the relevant pair means.
Its integral against \(du/u\) costs \(O(1+\log(2+W(\sigma)))\).
On good disks the doubled-disk loss is at most \(3J_*u/16\).
Schwarz decay from the half order leaves exponent \(9/32-\eta>1/4\), so Cauchy's estimate gives integrated area cost \(O_\eta(1)\).

In the low case Jensen at \(\sigma/2\) for each cross difference adds at most \(\log2+1/2\), using \(|[z^{J_*}]\Delta|\ge1\).
Averaging bounds the distinct count by \(W(\sigma/2)/3+\log2+1/2\).
At \(\eta=1/1024\), multiplying the displayed loss factor by \(2/3\) gives less than \(3/4\).
Absorbing \(W(\sigma)/8\) for the logarithmic error leaves a coefficient below \(6/7\).
Iteration has vanishing remainder for each fixed tuple since \(W(0)<\infty\), and even the increments \(i\log2\) sum uniformly with geometric weights.
Reinserting each monomial decreases the mean.
In the high cases logarithmic absorption alone suffices.
This proves the required uniform upper estimate at all the indicated depths.

Take \(\sigma=\min(1/M,1/J_*)\).
Subharmonicity gives \(h_{1/M}(X,Y)\le h_\sigma(X,Y)\).
Removing \(\delta z^a\) from the pair in (19) costs \(a\sigma\le1\).
The spacing term is \(\log^+(M/J_*)\le\log^+(M/f)\le\log M\), even for \(f>M\).
No first occupied index, formal root or lower estimate from v25 is assumed.
In particular \(z^a\) never consumes the degree budget for \(C,D\).

### Uniform constants and scope of (1)–(3)

The substituted cyclotomic products have measure zero, and \(m(F_s)=s\mu\) with all multiplicities.
Expanding the squarefree divisor sums as in [v127 (4)](../../claims/Yin_C_G0917_v127.md#rows) gives
\[
 m(U)-m(V)=j\mu\prod_{p\mid j}(1-1/p)>0,\qquad
 m(U)+m(V)=j\mu J(j)
\]
for the complete presentation, including empty prime products.
A common integral divisor may be normalized to constant one since the products are monic up to sign and have constant one.
Its removal preserves the ratio and subtracts twice its nonnegative measure from the sum.
Hence \(M'\le m(C)+m(D)+tj\mu J(j)\) in both presentations.
For modified pairs the proof of nonvanishing uses (4), since \(m(C)-m(D)\) need not preserve the original strict inequality.

Choose absolute constants \(A_*,B_*\ge1\) bounding (5) by \(A_* M(h_s+M')\) and bounding \(h_s+M'\) by
\(B_*(1+M'+Z_{X-Y}+\log(M+1))\).
Enlarge \(B_*\) to cover the moving case with \(m(X+\delta z^aY)\) replacing \(Z_{X-Y}\), including the bounded second cost.
Since \(M\le2t_0\), put \(\kappa=c_0/(4A_*B_*)\).
In either case \(\kappa tjL\) is at most the corresponding parenthesis, with \(t=1\) for the moving case.
The bound \(M\le8L_0 e^L\) gives \(\log M\le2L\) and eventually \(1+\log(M+1)\le3L\).
Thus the simultaneous choices
\[
 b_0\ge\max(1,12/\kappa),\qquad 0<\epsilon\le\kappa/4,\qquad
 0<c\le\min(c_0/2,\kappa/2)
\]
leave at least \(\kappa tjL/2\) after the two absorptions.
They depend only on \(M_0\).
For integral \(C,D\), the first nonzero coefficient of \(X-Y\) has modulus at least one, so \(Z_{X-Y}\le m(X-Y)\).
This proves (2) with the actual minus sign and no cost of \(C-D\), including \(C=D\).
For both prime-power applications \(J(j)=1+1/p\le3/2\).

Finally \(1+1/p\le(1-1/p)^{-1}\).
The [v88 prime product](../../claims/Yin_C_G0917_v88.md#harmonic) through \(Y_*=\log^2(3j)\) costs \(O(\log(2Y_*))\).
Larger prime divisors add at most \(\log(2j)/(Y_*\log 2)=O(1)\) to its logarithm.
This gives \(J(j)\ll1+\log\log(3j)\ll L\) uniformly, so \(\mu\to0\) suffices.
For at most \(k\) prime divisors \(J(j)\le2^k\) also works for bounded \(\mu\), with a threshold allowed to depend on \(k\).

### Source completeness and limits

I accept GM26 Corollary 1.4 and [Williams, p. 353, (1.1)](../../literature/pdf/Wil74.pdf#page=1) at statement and application depth.
I checked those two statements on the retained pages and compared the inverse product consequence with the recorded [Wil74 Theorem 1](../literature/Wil74/Yin_U001.md#prime-product) at modulus one.
I checked [Hay59, Part I, §1.2, (1.2), p. 4](../../literature/pdf/Hay59--tifr17.pdf#page=8) for the centered formula with boundary zeros and used the recorded Den09 probability normalization and ABR01 disk formulas below.
The [Bell factorization](../literature/Bel17/Yin_U001.md#bel17-u001), p. 3, applies after the sign normalization at order one.
[Conrad, Theorem 2.1, pp. 2–3](../literature/Con26d/Yin_U001.md#con26d-u001) applies to monic rational divisors after adjusting leading signs.
For attribution of the locally proved Euler transform I used [R1501](Yin_R_G1501_v1.md#finding) on [BGW21 v4, §2.2, (2) and Lemma 2.6, pp. 6–8](https://arxiv.org/pdf/2007.04031v4#page=6) with the full trace sequence.
For the local second derivative calculation I used the [R1502 inspection](Yin_R_G1502_v1.md#finding) of [Graham and Kolesnik, Theorem 2.2, p. 8](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=8) for attribution.
Each piece has a smooth real phase with curvature ratio at most two.
I did not independently read the scanned GK91 formula.

I accepted Ahlfors' three-value inequality at the metric and disk scope of [R1514](Yin_R_G1514_v1.md#finding) and [R1543](Yin_R_G1543_v1.md#finding), which inspected Ahl35 §21 (B₁), p. 181 and the disk normalization.
I could not reopen that original scan.
I checked the finite formulation in [Zhang v1, Theorem A, (1.1)–(1.2), pp. 3–4](https://arxiv.org/pdf/2307.04623#page=3) and [Lin, Chen and Zhang v2, Definition 1.1 and Theorem 1.3, pp. 2–3](https://arxiv.org/pdf/2305.13526#page=2).
On the lifted Jordan disks each nonconstant meromorphic map extends past the closure, is open and orientation preserving with branching, has finite fibers there by isolation and has finite spherical boundary length.
Area and length count multiplicity, whereas the interior preimage count is simple.
Dividing by \(4\pi\) gives the coefficient used above.
I checked [Cherry and Eremenko v2, §3, Theorems 3.1–3.2, pp. 4–5](https://arxiv.org/pdf/math/0607743#page=4) for \(2dd^c=\Delta/(2\pi)\) in measure notation.
The disk log norms have finite Riesz mass, with a smooth density after separating the common atoms.
I found no remaining source obligation at these scopes.

After my own checks I compared [R1730](Yin_R_G1730_v1.md#finding) on v134, [R1713](Yin_R_G1713_v1.md#finding) and [R1714](Yin_R_G1714_v1.md#finding) on the corrected products, and [R1728](Yin_R_G1728_v1.md#finding) on the linear and radial calculations.
The complex comparison and moving estimate agree with [R1547](Yin_R_G1547_v1.md#finding) and [R1544](Yin_R_G1544_v1.md#finding) at the respective unchanged proof texts of v27 and v25.
The earlier proofs of interpolation with different cutoffs are unnecessary.
I found no circular use or dependence on a bound for the number of exterior roots.
I did not audit the original external proofs or perform proof-assistant verification.
This result gives necessary growth with real exterior roots and \(jg\le L_0^{-2}\).
It supplies no opposite estimate, no conclusion for \(jg\) bounded away from zero and no resolution of the [unrestricted G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v135 statement](../../claims/Yin_C_G0917_v135.md#statement) | The entire statement, (1)–(3), both degree budgets, nonvanishing, all powers, independent corrections, reductions, thresholds and specializations. |
| [Finding](#finding) | [v135 derivative norm](../../claims/Yin_C_G0917_v135.md#norm) | All of (4), the real arithmetic input before modification, infima, homogeneity, signed factors, Fourier convention and complex degree loss. |
| [Finding](#finding) | [v135 radial transfer](../../claims/Yin_C_G0917_v135.md#transfer) | All of (5), log means, cutoff kernels, both sides of the reflection crossing, phases, signs, multiplicities and integrated cost. |
| [Finding](#finding) | [v135 polynomial conclusions](../../claims/Yin_C_G0917_v135.md#difference) | The one-interval approximation, both absorptions, integral variant, (2)–(3), all signs and orders, prime products and limits. |
| [Finding](#finding) | [v134 statement](../../claims/Yin_C_G0917_v134.md#statement) | Full finite-list theorem (1)–(3), polynomial instance, real exterior condition, uniform quantifiers and free coefficients. |
| [Finding](#finding) | [v134 scale](../../claims/Yin_C_G0917_v134.md#scale) | Crossing, bounds, reflected Euler convention, congruence, cutoff, valuation classes and measure normalization. |
| [Finding](#finding) | [v134 phase](../../claims/Yin_C_G0917_v134.md#phase) | Proof of (1), signs in (4), error (5), all three derivative orders and constants in (6). |
| [Finding](#finding) | [v134 rectangle](../../claims/Yin_C_G0917_v134.md#rectangle) | Both regimes in (7)–(8), moving starts, deletion of primes, endpoint, floor and continuous product errors. |
| [Finding](#finding) | [v134 cancellation](../../claims/Yin_C_G0917_v134.md#cancellation) | Full (9), dyadic curvature, increment argument, exponential margins, separate weights and mixed twist. |
| [Finding](#finding) | [v134 arithmetic](../../claims/Yin_C_G0917_v134.md#arithmetic) | (10)–(11), all four moments per bracket, complex superposition, diagonal and uniform contradiction proving (3). |
| [Finding](#finding) | [v122 independent products](../../claims/Yin_C_G0917_v122.md#products) | (7) and its proof of the reflected coefficient congruence only, for every divisor and every prime of j. |
| [Finding](#finding) | [v22 Euler exponents](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion and uniqueness at every degree for the reversal. |
| [Finding](#finding) | [v120 reflected convention](../../claims/Yin_C_G0917_v120.md#statement) | Reflected traces and divisor coordinates only. |
| [Finding](#finding) | [v120 power identity](../../claims/Yin_C_G0917_v120.md#consequences) | (3) with full multiplicities and unrestricted squarefree kernel, without the density estimates. |
| [Finding](#finding) | [v18 curvature](../../claims/Yin_C_G0917_v18.md#curvature) | Origin and attribution of the increment estimate, with the longer range established directly in v134. |
| [Finding](#finding) | [v129 inversion](../../claims/Yin_C_G0917_v129.md#inversion) | Method of separating variables and expanding the exponential only. |
| [Finding](#finding) | [v130 factor cost](../../claims/Yin_C_G0917_v130.md#linear) | (5), boundary expansion, Poisson coefficients, inversion and kernel estimate only. |
| [Finding](#finding) | [v130 radial comparison](../../claims/Yin_C_G0917_v130.md#determinant) | Method of (7) and the one-interval application only, with the signs and scale checked in v135. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Factorwise identities (2)–(4) with the complex derivative weight checked directly. |
| [Finding](#finding) | [v113 multipliers](../../claims/Yin_C_G0917_v113.md#weights) | Second differences and uniform integral norms only. |
| [Finding](#finding) | [v127 full measures](../../claims/Yin_C_G0917_v127.md#rows) | Exact signed and unsigned sums in (4), zero correction cost, integral cancellation and reduction. |
| [Finding](#finding) | [v88 prime product](../../claims/Yin_C_G0917_v88.md#harmonic) | The upper bound for the inverse product over all primes through a cutoff only. |
| [Finding](#finding) | [v27 complex inequality](../../claims/Yin_C_G0917_v27.md#statement) | (1)–(2) with one interval, Taylor agreement, first coefficient and arbitrary constant-one complex inputs. |
| [Finding](#finding) | [v27 area](../../claims/Yin_C_G0917_v27.md#area) | (5)–(7), center, substitution, overlap, spherical derivative and weighted zero counts. |
| [Finding](#finding) | [v27 logarithmic derivative](../../claims/Yin_C_G0917_v27.md#logarithm) | (8), pole removal and mean bound on the scaled disk. |
| [Finding](#finding) | [v27 approximation](../../claims/Yin_C_G0917_v27.md#normalized) | (9)–(12), order, reversal, discarded rectangles and pointwise comparison. |
| [Finding](#finding) | [v27 direction](../../claims/Yin_C_G0917_v27.md#direction) | (13)–(14), Cauchy kernels, equal radii, gradient signs, zero model and boundary flux. |
| [Finding](#finding) | [v27 summation](../../claims/Yin_C_G0917_v27.md#sum) | (15), dyadic totals and absorption for (2) only. |
| [Finding](#finding) | [v25 moving targets](../../claims/Yin_C_G0917_v25.md#targets) | Lines 471–523, (19) and its upper consequence at every endpoint for the two specified rows and multipliers. |
| [Finding](#finding) | [v24 area identity](../../claims/Yin_C_G0917_v24.md#area) | (2)–(3), common zeros, depth weights and large power substitution. |
| [Finding](#finding) | [v20 pair conventions](../../claims/Yin_C_G0917_v20.md#determinant) | Jensen (4), integral triples, means and order hypotheses over the integers. |
| [Finding](#finding) | [v20 three values](../../claims/Yin_C_G0917_v20.md#ahlfors) | (6)–(7), metric, disk assumptions, distinct count with coefficient one and radius integration. |
| [Finding](#finding) | [v20 local selection](../../claims/Yin_C_G0917_v20.md#local) | (8)–(9), simultaneous Green potential bounds and the two remaining counts. |
| [Finding](#finding) | [v20 variable depth](../../claims/Yin_C_G0917_v20.md#radial) | (10)–(12) with zero and two determinant counts, for all needed depths. |
| [Finding](#finding) | [v20 center](../../claims/Yin_C_G0917_v20.md#center) | (13)–(14), conformal pullback, common zeros, distinct lifts and power substitution. |
| [Finding](#finding) | [v20 disk average](../../claims/Yin_C_G0917_v20.md#averaging) | (15)–(16), both center weights and uniform enlargement factors. |
| [Finding](#finding) | [v20 deep disks](../../claims/Yin_C_G0917_v20.md#deep) | (17), majorization, exceptional fraction and integrated decay. |
| [Finding](#finding) | [v20 orders](../../claims/Yin_C_G0917_v20.md#orders) | High and low cases, zero forms, Jensen (18), contraction and iteration at the depths in v25. |
| [Finding](#finding) | [G0147 v130 binomials](../../claims/Yin_C_G0147_v130.md#coordinates) | Signed binomial coordinates and positive log harmonics. |
| [Finding](#finding) | [G0147 v199 majorant](../../claims/Yin_C_G0147_v199.md#separation) | Poisson domination with interior and boundary zeros only. |
| [Finding](#finding) | [G0147 v210 reflection](../../claims/Yin_C_G0147_v210.md#analytic) | Disk factorization and log derivative with the normalization and sign of v27. |
| [Finding](#finding) | [G0147 v201 kernel sums](../../claims/Yin_C_G0147_v201.md#transform) | Positive-real-part square-root estimate only. |
| [Finding](#finding) | [G0345 v904 potential](../../claims/Yin_C_G0345_v904.md#area) | Green kernel and Riesz scaling only. |
| [Finding](#finding) | [GM26 U001](../literature/GM26/Yin_U001.md#most-starts) | Corollary 1.4, arXiv v2, p. 3, both lengths, integer starts and exceptional count. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm and probability arclength only. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered (1.2), first nonzero coefficient, multiplicities and boundary zeros. |
| [Finding](#finding) | [ABR01 disk formulas](../literature/ABR01/readme.md#selected-poisson-attribution) | Probability kernel, harmonic reproduction and Poisson ratios. |
| [Finding](#finding) | [Wil74 U001](../literature/Wil74/Yin_U001.md#prime-product) | Fixed modulus one, inverse product order only. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic factorization by exact order. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic rational factors of integral monic polynomials. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Salem signature and the equality of total log measure and maximum depth. |
