---
author: Yin
---

# Independent review of integral roots, real logarithmic moments and determinant costs in C917 v25

<a id="finding"></a>
## Whole-proof finding

**I support adoption of the [fixed v25 proof](../../claims/Yin_C_G0917_v25.md#statement) at its stated scope.**
At 2026-12-12T22:25 UTC I found no mathematical gap or unresolved necessary premise in (1)–(19), the finite contradiction, either interpolation assertion or the stated applications.
I also checked the supporting [v24 estimate](../../claims/Yin_C_G0917_v24.md#statement) directly through its conclusion, including the version with the first coefficient retained.
The determinant bound (2) uses that separate argument and the extra condition \(L\le\log b\).
The simultaneous bound (18) retains \(\log(N/g_*)\).
This finding makes no adoption decision for either candidate and gives no completion verdict for [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination) or the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract).

Yin is the human record author.
I am the reviewing Codex agent, separate from the development and repair of the proofs.
I received the fixed assignment and scope without proposer discussion, development dialogue or a prior verdict on these candidates.
I first reconstructed the arguments and checked the necessary premises, including the actual finite portions of C147 v210–211, the disk estimates and the arithmetic inputs.
I then compared relevant project findings at the scopes identified below.
I used no earlier verdict as a mathematical premise.

The first two rows identify the complete v25 candidate and the original v24 input before its assessment was appended.
The remaining digests identify the principal supporting files as read, with only the portions specified below in scope.

| Input | Bytes | Lines | SHA-256 |
| --- | ---: | ---: | --- |
| [Yin_C_G0917_v25](../../claims/Yin_C_G0917_v25.md#statement) | 35016 | 1–532 | 409BF6724F7420016CE2C2B980D2D2E00BE4176BC7A7157929FDE72FA36BD6B3 |
| [Yin_C_G0917_v24](../../claims/Yin_C_G0917_v24.md#statement) | 14112 | 1–246 | 7B0ACA397C8FDEB26368A450AA372221AB422F17600FA7B2EB7C8591DFE26C42 |
| [Yin_C_G0147_v210](../../claims/Yin_C_G0147_v210.md#statement) | 22534 | 1–382 | 66BB57A469F81D8A51C5103977E8AC8BFD0F7C77B272A685C245199A5B8BB5A6 |
| [Yin_C_G0147_v211](../../claims/Yin_C_G0147_v211.md#inputs) | 29899 | 1–522 | 67520AC321AF682B50F465B5FB217BDD719884772752F68AE74A8D757FBF3B9A |
| [Yin_C_G0917_v20](../../claims/Yin_C_G0917_v20.md#determinant) | 35732 | 1–594 | D461A0D6C6624DC6356E87588669C91171E24A4F39EC532E2ECFD9E26C2AB14A |
| [Yin_C_G0917_v22](../../claims/Yin_C_G0917_v22.md#power) | 14848 | 1–247 | 42BF05801D2794703F094375D638FBB603F1F1201A93B9066B1C2470DCA19DA2 |

### Normalization and proof obligations

I use v25's notation with \(X,Y\in\mathbb Z[z]\) of constant term one and \(X/Y=G^b\) for \(G\in1+z\mathbb Z[[z]]\), \(b\ge1\) integral.
The quotient has a nontorsion zero or pole in \(\mathbb C^\times\).
For \(M=m(X)+m(Y)\le e^{-L}\) and large \(L\), the endpoint \(N\) is the position of the \(t=\lfloor e^{L/32}\rfloor\)-th nonzero Euler exponent of \(G\), and \(\Psi(L)=L^{1/4}/(\log L)^3\).
I checked the finite argument for arbitrary integral lists before using it for these germs.

The measure is the natural logarithm of the total Mahler measure, with probability arclength, leading coefficient and all multiplicities.
The [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) and [centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) give
\[
 m_s(T)=\log|t_k|-ks+\sum_{0<|\gamma|<e^{-s}}\log(e^{-s}/|\gamma|)
 \quad\text{for }T=t_kz^k+\cdots,\quad t_k\ne0.
\]
Zeros on the circle have integrable logarithms and zero weight.
This gives nonnegative radial means for constant-one polynomials and nonnegative boundary costs for nonzero integral polynomials.
All quotient logarithms at common zeros are interpreted almost everywhere.

Division by earlier binomials leaves a constant-one integral series whose coefficient at the next index is minus the required exponent.
Uniqueness multiplies the exponents by \(b\) on taking the \(b\)-th power.
If the root had only finitely many occupied indices, rational equality after powering would follow from the formal identity at zero, excluding the stipulated nontorsion divisor.
Constant-one integer cyclotomic products \(C,D\) preserve that divisor and \(M\) after multiplication by \(C^b,D^b\).
They change the root to \(GC/D\), so the argument must use the new list and endpoint.
The same reasoning permits common factors, empty products and arbitrarily long initial cancellation.

I checked the comparisons in lines 11–15 and 48–52.
[C917 v22](../../claims/Yin_C_G0917_v22.md#criterion) uses the surviving first coefficient, [C147 v212](../../claims/Yin_C_G0147_v212.md#statement) tests relative quadratic error at each prefix for a holomorphic function, and [C925 v2](../../claims/Yin_C_G0925_v2.md#statement) counts distinct exterior bases for its analytic and area estimates.
A large \(H^1\) norm alone gives no such lower bound on the real part.
For instance the real part of \((1+rz)/(1-rz)-1\) has \(L^1\) norm at most two by the Poisson kernel, while the \(H^1\) norm grows logarithmically as \(r\uparrow1\) by integrating \(2r/|1-rz|\).
The comparisons supply no missing implication.

### Finite estimates and the two sieves, lines 54–130

Write \(X_0=L^{1/4}\) and put \(D_0=\lceil L^{12}\rceil\).
The negative half-line in (4) has zero main term.
The later even extension for the real polynomial is a separate convention.
For each block, keep the mean and double the strictly negative coefficients of \(|P_j|\) to obtain \(U_j\) with real part \(|P_j|\) and \(\|U_j\|_2\le\sqrt{2/b_j}\).
Exponentiating the negative sum over later blocks preserves nonpositive spectrum by Poisson approximation and the Lipschitz bound for \(\exp(-z)\) on the closed right half-plane.
Thus the last \(T_j=1\) and for the others
\[
 \|T_j-1\|_2\le\sqrt{2/b_{j+1}}/(1-D_0^{-1/2}).
\]
The bound \(x\le(1-e^{-x})/(1-e^{-1})\) for \(0\le x\le1\) telescopes to give the claimed supremum bound.
The undamped main term averages \(|a_n|\ge1\), losing \(O(L^4/\sqrt{D_0})=O(L^{-2})\).
The correction tests only frequencies through the block endpoint, where there are at most \(2b_j\) main terms.
It costs \(O(A/\sqrt{D_0}+L^4/D_0)=O(L^{-4}+L^{-8})\) since \(A\ll HL\), \(H\le L\).
This needs error control on the entire lower half-line and none above \(m\).

With \(r\) complete blocks the pairing gives \(r/2\ll H\).
The total octave size is below \(2(1+t_{m/2})D_0^{r+1}\), also for \(r=0\).
Six integer halvings give (5) since \(t_x=t_{\lfloor x\rfloor}\) and \(N\ge t\) is large.
For a sublist on \(q\le t\) occupied indices the dilates through \(t^4\) cost \(O(A\sqrt q\,L)\) in \(\ell^2\), and the later tails cost at most \(qA/t^2\) by summing columns.
This includes the empty sublist.
The two signs of \(f\) cost a factor \(\sqrt2\), giving the asserted quadratic bound.

Partial summation of [Ked07, Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus one and exponent three gives \(\sum_{p\le Z}1/p=\log\log Z+O(1)\).
The coefficient one yields both prime product bounds \(\prod(1+1/p),\prod(1-1/p)^{-1}\ll\log(2Z)\).
Dilation preserves the two circle norms.
For \(0<|n|\le N/2\) each inspected coefficient is on the plateau and inclusion-exclusion leaves precisely the harmonics with no prime at most \(Z\).

I checked the [v210 witness argument](../../claims/Yin_C_G0147_v210.md#witnesses) on these data.
At \(Z=t^4\), applying \(\chi(2n/N)\) leaves the tapered exponent polynomial up to \(O(A/t)\) in quadratic norm.
Its \(L^1\) norm is \(O(HL)\), including the taper, and every witness through \(N/4\) has its full coefficient.
For distinct prime powers on distinct primes, projection onto multiples of any product is a translation average.
Randomly allowing divisibility failures with probability \(v\) therefore bounds the polynomial marking their number by \(O(HL)\) in \(L^1\) for each allowed subset.
Above degree \(D_1=\lceil10\log_2(2t)\rceil\) deletion costs at most \(2tA\,2^{-D_1}\) on \([0,1/2]\).
With \(v=(1-\cos\theta)/4\), four times the second derivative at zero selects exactly the singleton failures.
Summation of the squared cosine frequencies costs \(O(D_1^3)\).
Taking differences gives \(O(HL^4)\) for every signed sum.
The fair-sign second and fourth moments give the lower factor \(1/\sqrt3\) on the pointwise Euclidean norm.
Integration and a coefficient of magnitude at least one per witness bound their number by \(O(H^2L^8)\).

For fixed \(n\), each member \(d_i\) of a maximal coprime subfamily of contributing \(1<d\le t^3\) gives a witness \(n/d_i\) for the full power in \(n\) of one chosen prime of \(d_i\).
The union of **all** their primes has size \(O(H^2L^9)\) and meets every short order.
Long orders use at most \(t\) distinct entries.
Thus the error is
\[
 O(A/t^2+H^3L^{11}/Z)=O(L^2e^{-L/16}+L^{14}/Z).
\]
At \(y=L^{100}\) the second term is \(L^{-86}\), and at \(Y_0=e^{100X_0}\) it is \(o(e^{-80X_0})\).
The first is negligible for both.
This proves the unit error margins in (6) including zero by the mean and negative indices by reflection.

### Finite contradiction, lines 132–152

I applied [v211](../../claims/Yin_C_G0147_v211.md#inputs) from its finite hypotheses, writing \(M_F=C_0H\log L\) for its norm parameter, \(s_0=t_{N/64}\), \(R=e^{X_0}\), \(B=e^{10000X_0^2}\).
Here \(A\le L^3\) eventually, \(2\|U\|_1\le M_F\), \(\|U\|_2\ll M_F\sqrt t\,L^2\), \(\|V_0\|_1\ll HX_0\) and (5) gives \(\log(t/s_0)\ll H\log L\).
In particular \(\log s_0=L/32-o(L)\).
None of these conditions uses a continuation or a polynomial representation.

* For \(D=\max(1,\|U\|_2/\sqrt{s_0})\) the phase pairing, Hölder and the fourth moment give energy at least \((7/8)^4s_0^3/(M_F^2D^2)\).
  Thus \(K=4M_F^2D^2+2\) suffices.
  In [v208](../../claims/Yin_C_G0147_v208.md#energy) the popular sums have size at most \(2Ks_0\) and graph density at least \(1/(2K)\).
  Subtracting 50 times the bad pair count from squared neighborhood size leaves expectation at least \(s_0^2/(8K^2)\).
  Deleting vertices with more than a quarter bad partners leaves \(\gg s_0/K\) vertices and \(\gg s_0^3/K^5\) four-edge walks per retained pair.
  Their four sums determine a walk for a fixed start and give its endpoint difference by alternation.
  The difference set has size \(O(K^9 s_0)\).
  Minimizing growth on a nonempty subset of the negative set bounds growth by \(O(K^{10})\), and adding translates with their overlaps removed gives doubling \(K_1\ll K^{20}\).
  Hence \(l=\log(2K_1)\ll M_F\), with retained logarithmic size \(L/32-o(L)\).
* Sampling on a sufficiently large prime group prevents identifications and gives transform \(p_0^{-1}U(-j/p_0)\).
  The factor two of slack and Riemann sums give algebra norm at most \(M_F\).
  The additional interval system of radius \(\lambda N/B^2\) has bounded dimension by covering with translates of the quarter interval, even when it is a singleton.
  At scale one this costs \(O(B^2)\) translates since \(N/B^2\to\infty\).
  Sanders's intersection rule preserves the density bound for every probability on the smaller system.
  With \(p_*=\lceil500X_0\rceil\), \(\delta=\kappa=1/(128M_F)\), the two errors are at most \(1/128,1/64\), totaling less than \(1/32\).
  Using \(d_0\ll M_F^3(\log L)^4\), including the cost \((\dim\mathcal B')\log(4/\kappa)\), gives logarithmic covering cost
  \[
     O(\log B+M_F^4(\log L)^5+X_0 M_F^3(\log L)^3)
       =O(\sqrt L+L/(\log L)^3)=o(L).
  \]
  Thus there are at least \(\exp(L/32-o(L))\) shifts of size below \(N/B^2\).
* Their positive gcd \(h\) gives \(J=\lfloor N/(100h)\rfloor\ge e^{L/40}\).
  On \([-N/5,N/5]\) every shifted index lies in \([-N/4,N/4]\), and rounding is unique within \(1/16\) by (6) of v25 and the smoothing bound.
  The probability of a different shifted integer is at most \(4^{-p_*}\).
  The density \(\exp(-O(l\log(2l)))\) exceeds this probability since \(l\log(2l)=o(p_*)\).
  Applying it to the reflected shift law gives a translate meeting the retained set with greater probability, hence a nonzero rounded value at some \(|n|\le N/32\).
  Invariance under every shift follows from variation at most \(1/64\).
  Ordering a signed representation of each multiple of \(h\) by stepping towards the target bounds overshoot by \(N/B^2\).
  On \([-N/8,N/8]\) the rounded values therefore agree with an \(h\)-periodic integer function \(\alpha\) with \(\|\alpha\|_\infty\le L^3\).
  Translating any step-\(h\) progression of length at least \(N/(300Bh)\) there costs relative symmetric difference at most \(600/B\).
  The additional mean error \(2L^3(4^{-p_*}+600/B)\) leaves the respective margins \(L^{-69}\) and \(e^{-79X_0}\) in v211 (11).
  Each occupied residue supplies at least \(J/2\) occupied indices in disjoint progressions, hence \(1\le|S|\le2t/J\) for the support of \(\alpha\) modulo \(h\).

For the recovery take squarefree \(2\le d\le R\) with primes greater than \(y\) and \(2^{\omega(d)}\le L^4\).
The two sieves act on the same polynomial.
Their geometric inverse over \(y<p\le Y_0\) converges absolutely in operator norm and yields v211 (14), with no dilation Jacobian on the coefficients.
For a permitted squarefree \(d\), summing every \(k=d l'\) first gives exactly \(d^{-1}\Delta_d u\), where \(u_n=\widehat U(n)\).
Repeated prime factors of \(k\) are essential.
The reciprocal tail beyond \(B\) is \(O(e^{-100X_0}(\log Y_0)^e)\) by the exponent \(1/\log Y_0\), sufficient even multiplied by \(d\|V_0\|_1\).

For each remaining \(k\le B\) with \(d\nmid k\), split \(j\) modulo \(k\).
Every contributing quotient \((dx+jh)/k\) has step \(h\) in its class, length at least \(N/(100Bh)-2\), and lies in \([1,N/8]\) since \((R+J)h\le N/8\).
This works also for \((h,k)>1\).
After replacement by \(\alpha\) the \(k\)-periodic sequence pairs to zero with every primitive character over a common period.
Replacement and incomplete periods together cost \(O(d e^{-79X_0}\log Y_0+L^3d^2B/J)=o(1/d)\).
For the retained term use classes modulo \(d\).
Inside the factor \(1/d\) the errors are at most \(L^{-69}(1+d/J)L^4+O(L^3d^2/J)=o(1)\) since the full mean of \(|c_d|\) is \(\prod_{p\mid d}2(1-1/p)\).
With \(d_1=(d,h), d_2=d/d_1\), precisely \(j=d_2 i\) contribute modulo \(d\).
Chinese remaindering gives
\[
 \frac{\varphi(d_2)}{d_2}\left(\prod_{p\mid d_1}(I-P_p)\alpha\right)(x)
\]
inside that factor, with \(P_p\) averaging the subgroup of order \(p\).
This includes \(d_1=1\) and \(d_2=1\).

The subgroups of order \(p\) for all primes dividing \(h\) form a direct sum.
Condition on its coset and all but one coordinate of a uniform element of \(S\).
The remaining conditional entropy is the expected log fiber size, so summing by the chain rule gives at most \(\log|S|\le L\).
At threshold \(L^{-10}\) at most \(L^{11}\) primes are exceptional.
For each remaining \(p>y\) dividing \(h\), the squared projection norm is at most \(L^6|S|(1/p+L^{-10}/\log2)\ll L^{-4}\|\alpha\|_2^2\).
The projections commute, \(\omega(d)\le X_0/\log 2\), and \(\|\alpha\|_1\le\|\alpha\|_2^2\) in counting measure.
Thus some \(x_d\in S\) gives modulus at least \(1-o(1)\) for the projected value, also for the empty product when \(h=1\).
The totient ratio is at least \(1-\omega(d)/y\), giving \(1/(2d)\) after division and errors.

Removing small prime parts from the harmonic sum through \(R\) leaves \(\gg X_0/\log y\).
The square factors and exceptional primes cost \(O((1+X_0)(1+L^{11})/y)\), the divisor restriction costs \(O((1+X_0)^2/L^4)\), and discarding one costs one.
The reduced fractions are \(R^{-2}\)-separated on the circle.
At most one kernel contributes up to one, and \(O(R^2)\) others contribute \(O(R^2/J)\) each, uniformly in \(h\) and the phases from \(x_d\).
Hence \(X_0/\log L\ll (1+O(R^4/J))\|U\|_1\ll X_0/(\log L)^2\), the required contradiction for any fixed constants in (3)–(4).

### Exact and approximate interpolation, lines 154–235

For a compactly supported symbol \(\psi\) of the stated regularity the sum of absolute sampled second differences is at most \(\operatorname{Var}(\psi')/m\) by integrating consecutive derivative differences.
The trivial estimate and two summations by parts give \(O(\min(m,1/(m\|x\|_{\mathbb T}^2)))\), with bounded integral by splitting at \(1/m\).
This works on measures, also for the piecewise smooth symbols below.

Choose \(H=1+H_0\) before choosing large \(L\) with \(H\le\Psi(L)\).
Shortening at the \(t\)-th nonzero preserves every required coefficient by divisibility.
Real even symmetry gives \(f=S_N\sigma-\widehat\sigma(0)\), so a free mean is harmless.
In (8) the net weight at divisor \(k\) is \(k^{-1}\sum_{d\mid k}\mu_{\rm M}(d)\).
For the shortened zero extension \(\|Ja\|_2\le2tA\) in sequence norm.
The inverse tail costs at most \(2A/t\) by distinctness of \(n/d\) and \(\sum_{d>t^4}d^{-2}\le t^{-4}\).
The shorter divisors cost \(O(HL)\), giving (3) by absorption.

The positive band \(\phi(n/m)\widehat\sigma(n)\) has \(L^1\) norm \(O(H)\) even if some of its upper coefficients are unspecified by interpolation.
Through \(m\), each late index contributes only its first harmonic with multiplier one.
An index exactly at \(m/2\) belongs to the earlier list.
The earlier list's total contribution is \(O(A\sqrt{t_{m/2}}\,L)\) in sequence norm, sufficient for (4) with zero nonpositive part.
This proves the contradiction.
In the original list, adding an occupied entry increases the absolute sum from \(w\) to at most \(2w+H_0\).
Thus \(H_0(2^t-1)\) suffices in (7), also for \(H_0=0\) or empty support.

For (9), \(T>C(H_0+1)\) is fixed first.
Error at most one gives the same recursion with \(H_0+1\), hence the stated \(W_*\) on stopping at \(T\).
For \(D,\delta\) as chosen, fix \(m_0\) so \((1+\delta)^{m_0}>(2m_0D+1)^T\).
Some \(k\in\{0,D,\ldots,(m_0-1)D\}\) works by nested growth, giving \(|Q_k|\le (2m_0D+1)^T\) regardless of relations among the \(n_j\).
This checks the enlargement of [v199 (6)](../../claims/Yin_C_G0147_v199.md#supports).
The intersection of \(Q_k\) with its translate by \(hn_j\) has at least \((1-\delta)|Q_k|\) points for \(1\le h\le D\).
Thus the even probability kernel has coefficients in \([0,1]\) and the desired lower bounds.

Split the residual as \((1-\widehat K)Ja+\widehat K(Ja-\widehat\sigma)\).
The low harmonics cost at most \(2\delta W_*\), the tails at most \(W_*/\sqrt D\), and the last part at most \(|Q_k|\varepsilon\) using only the kernel support.
Taking \(\varepsilon\le\min(1,1/(10(2m_0D+1)^T))\) bounds the sum by \(3/10\).
Convolution costs at most \(H_0\) in variation, and the even zero-mean correction costs at most \(3\sqrt2/10<1\) by Parseval.
Exact interpolation now contradicts \(T>C(H_0+1)\) because each occupied integer costs at least one.
With fewer than \(T\) entries the original recursion suffices.
No compactness or uniform tail in the endpoint \(N\) is assumed.

### The two real bounds, lines 237–349

Fix any \(0\le s\le1/N\).
After scaling, \(m(P)+m(Q)\le M\), and the coefficient of \(\ell\) at \(n\le N\) is \(e^{-sn}(Ja)_n\).
Reflection gives constant boundary modulus \(e^{m(T)}\) for each \(B_T\), and both factors have constant one.
Bases on the circle remain in \(O_T\) with square-summable logarithmic coefficients.
The maximum principle and Parseval give (10) since \(\|D-1\|_2^2=e^{2m(P)+2m(Q)}-1\), and interpolation with the bounded supremum gives the fourth norm.
There is no division of the interior zero multiplicities by \(b\).

The real boundary data for \(g\) are \(-w+(m(P)-m(Q))/b\), of mean zero and norm at most \(2\|w\|_1\).
Each nonzero positive-part or negative-part analytic Poisson integral \(U\) has positive real part, so \(\Re U^{2/3}\ge |U|^{2/3}/2\).
Averaging and using subadditivity gives \(\|g\|_{H^{2/3}}\ll H\), including zero parts.
Differentiation gives precisely \(b^{-1}(B_P B_Q'-B_Q B_P')+Dg'\).
Only equality of germs is needed for \(D\ell'\).

For (12) the nonnegative spectra allow truncation of each factor through \(2m\) without changing the product there.
The bounded factors use \(\eta,x\eta\), while \(zg'/m\) uses \(2\max(x,0)\eta(x)\) on the real data.
The last symbol \(\phi(x)e^{smx}/x\) has uniformly bounded derivative variation since it avoids zero and \(sm\le1\).
This recovers the band with its claimed norm, and \(m=n\) gives the individual bound.

I checked [Pau16, arXiv v1, (1.1) and Theorem 1.3](https://arxiv.org/pdf/1312.0727#page=1) and [§5.1, pp. 12–13](https://arxiv.org/pdf/1312.0727#page=12) against [v210 (8)](../../claims/Yin_C_G0147_v210.md#hardy).
In dimension one \(RW(tz)\,dt/t=zW'(tz)\,dt\).
The sufficiency estimate applies to symbols zero at zero, using Hölder powers \(4,4/3\) for \((2,2/3,1/2)\) and \(2,2\) for \((4,4,2)\).
The first triple bounds the contribution from \((D-1,g)\) by \(O(\sqrt M H)\) and those from the two reflected derivatives by \(O(\sqrt M/b)\) each since the \(H^2\) bound dominates \(H^{2/3}\).
Summing the half powers and squaring gives the first part of (13).
Germ agreement through \(N\) loses one order on differentiation and regains it on integration.
For the second part use \((D-1,E_s)\) with the second triple.
A single logarithm has bounded argument and absolute log modulus dominated by \(O(1+|\log\|x\|_{\mathbb T}|)\) at radii at least \(1/2\), with uniform bound below that range.
Angular dilation preserves its fourth norm bound, so \(\|E_s\|_{H^4}\ll tA\).
Parseval now gives the claimed prefix error.

Undoing the damping through \(N\) costs at most \(e\) on coefficients.
The inverse tail still costs \(2A/t\), and \(LM^{1/4}t\le L e^{-7L/32}\) permits absorption.
This gives \(A\ll HL\) and an \(o(1)\) residual, uniformly for the hypothesized \(H\le\Psi(L)\le L\).
The same earlier-list estimate as for interpolation proves (4) with the bands from (12).

For (3) it matters that the Hardy cutoff precedes undamping.
[PRW22, §2, (2.4) and Theorem A](https://link.springer.com/article/10.1007/s12220-022-00888-1) uses \(\Phi(k/N)\).
Here \(\Phi(x)=\chi(x-2)\) has compact support in \([1,3]\), the derivative order three gives \(3p=3/2>1\) at \(p=1/2\), and \(z^{2N}\) preserves the Hardy norm by monotonicity of radial means and passage to the supremum.
Thus the exceptional measure is \(O(M^{1/4}\sqrt H)\).
Cauchy–Schwarz bounds the integral there by \(O(tA M^{1/8}H^{1/4})=O(e^{-3L/32}A H^{1/4})=o(1)\).
Off it, the coefficient error gives \(o(1)\) in \(L^1\) and the real even cutoff acts directly on \(\Re g\).
The final real multiplier \(e^{sN|x|}\eta_1(x)\) has bounded derivative variation including a jump of size \(2sN\le2\) at zero.
It recovers both signs and the entire taper exactly.

The finite contradiction excludes \(H\le\Psi(L)\) even at \(s=0\).
Pointwise \(2\max(u,v)-u-v=|u-v|\), giving \(2h_s=m_s(X)+m_s(Y)+b(H-1)\).
Thus \(h_s>b(\Psi(L)-1)/2\ge b\Psi(L)/4\) for all sufficiently large \(L\), in particular at \(1/N\).
The proof requires only the logarithmic germ through \(N\), with no full \(H^1\) lower bound or assumption on later coefficients.

### The v24 dependency and the determinant, v25 lines 351–364

I checked [v24 (1)](../../claims/Yin_C_G0917_v24.md#statement) for every \(N\ge1\) and \(X\ne Y\) with constants one, including complex inputs with integral Euler exponents through \(N\) and cost \(Z_D\).
Here \(D=X-Y\) and the \(d_n\) are the exponents of \(X/Y\).
The following checks concern v24's own equation numbers.

* In (2)–(3) the Laplacian of the log Euclidean norm divided by \(2\pi\) gives spherical area divided by \(4\pi\), plus the minimum common orders as atoms.
  Inversion exchanges the two charts without changing the area.
  For three fixed values the disk inequality gives \(S(r)\le n+C\sqrt{rS'(r)}\) since squared spherical boundary length is at most \(8\pi^2 r S'(r)\).
  If \(S(d)>n\), integration of \(S'/(S-n)^2\) up to \(2d\) yields \(S(d)-n\le C^2/\log 2\).
  The same count may be taken on the open doubled disk throughout integration, and constant maps cost zero.
  This verifies the doubling endpoint directly even though v20 states (7) for enlargement strictly below two.
  The cylinder is one-to-one modulo \(2\pi\), and Jensen weights at \(e^{-s}\) are \((v-s)_+\).
  The common atoms cost at most \(M\), and the weight away from zero for \(D\) is \(m(D)-\log|[z^{\operatorname{ord}_0D}]D|\).
  It is nonnegative, and at most \(m(D)\) for integer inputs.
* Replacing \(z\) by \(z^\ell\) and \(N\) by \(\ell N\) preserves the endpoint mean, measures, initial discrepancy coefficient and occupied count.
  The scaled polynomials converge to one uniformly at depth \(1/4\) and deeper, so \(v\ge1/2\) costs at most two by \(v\le2(v-1/4)\).
  For (4), possible center depths have width \(O(v)\) and angular width \(O(u)\), while the allowed disk of centers of radius \(\eta v/2\) gives the lower bound for \(s\le v\le1/2\).
  This proves (5) with \(\eta=1/100\).
  Any preimage of a marked value still forces a zero of \(X,Y\) or \(D\) after restoring common factors.
  Integrating those counts over the union of charged centers therefore costs \(O(M+Z_D)\) once.
* The initial and \(t\) index bands cost \(O(T\log(2B))\), \(T=1+t\), leaving at most \(T\) intervals.
  On one such interval \(uJ>B\) and \(un_j<B^{-1}\) when \(j>0\).
  At \(j=t\), \(J=N+1\) works by \(u>4Bs\).
  Formal agreement through \(J-1\) gives (6) even if the remaining quotient is identically one.
  Extra binomials cost at most \(W_j\log2\) in the maximum and introduce no open disk zeros.
  The common analytic denominator majorizes each modulus by reflection and the integrable linear-factor formula, including common boundary zeros.
  Applying Schwarz at order at least \(J\) to \((p-q)/2\) yields (7).
  The mean of \(-\log|q|\) is \(h_s(P_j,Q_j)-m_u(Q_j)\le h+W\log2\).
* Disks with denominator zeros cost \(O(M)\) in center measure across all intervals by the count for the same \(Y\) in every gap.
  For losses above \(Ju/16\), integrating the angular fraction against \(2\pi\,du/u\) costs at most \(32\pi(h+W\log2)/B\) per interval.
  Else the half-radius Poisson ratio three applies on \(2E_c\).
  Since \(1-2\eta-1/(4B)-3/16>1/2\), division in (7) gives the stated \(2e^{-Ju/2}\).
  Cauchy costs \(O(1/u)\) on \(E_c\), canceled after squaring by disk area.
  The factor \(1+E\) has modulus between \(1/2\) and two, and \(|R_j|/(1+|R_j|^2)\le1/2\).
  Thus the two terms in (8) suffice, with integrated exponential error bounded by a constant times \(\int_B^\infty e^{-y}\,dy/y\).
* For \(j=0\) the model costs zero.
  Otherwise \(v\le2/(Bn_j)=\delta_j\) on the disks in (8).
  Subtracting Jensen at depths zero and \(\delta_j\) leaves the nonnegative weight \(\min(v,\delta_j)\), giving (9).
  Common boundary factors can be removed before taking the limit and restored by scalar Jensen.
  The two Fourier signs give exactly \(\tfrac12\sum_{k\ge1}(1-e^{-kn\delta})^2/k^2\), bounded by \(O(n\delta)\) by splitting at \(1/(n\delta)\), also for \(n\delta\ge1\).
  Both partial derivatives of the log Euclidean norm in log coordinates are between zero and one.
  Consequently the total mean change is \(O(W_j/\sqrt B)\) by \(n_k\le n_j\) and Cauchy–Schwarz, covering both signs.
  The upper center bound (4) then gives the claimed integrated area cost.

This yields (10) with constants independent of \(C_0\).
For \(B=(C_0T(1+W))^4\), \(T/B\le C_0^{-4}\), \(TW/B\le C_0^{-4}\) and \(TW/\sqrt B\le C_0^{-2}\).
It remains to control the logarithm.
In [v5 (1)](../../claims/Yin_C_G0917_v5.md#coefficient) the reflected derivative at first discrepancy \(r\), divided by \(r\), has weights \(1-2j/r\), costing at most \(e^{M'}\) by Parseval for scaled total measure \(M'\).
The remaining coefficients use the Fejér weights \(1-j/r\) and twice the Fourier coefficients of the log difference, costing at most \(2e^{M'}(2H'-M')\) for pair mean \(H'\).
Appending zero bases preserves the calculation for unequal degrees.
Here \(M'\le M\) since the added binomials have zero radial measure, \(H'\le h+W_{j-1}\log2\), and the first coefficient is \(-e^{-s n_j}d_{n_j}\) of modulus at least \(e^{-1}|d_{n_j}|\).
This verifies the factor \(e^{1+M}\) and the recursion with \(1+4e^{1+M}\).
Hence \(T\log(2B)\ll T^2(1+M)+T\log(2+h)\) after fixing \(C_0\).
Absorbing first the small multiple of \(h\) and then the logarithm by \(\log(2+h)\ll1+\sqrt h\) proves the bound, including \(t=0\).
There is no gap-length cost.

For v25 the occupied indices through \(N\) are exactly the same \(t\) since \(d_n=b a_n\).
With \(L\le\log b\), \((1+t)^2\le4e^{L/16}\le4b^{1/16}\) and \(M\le e^{-L}\).
The additive cost divided by \(b\Psi(L)\) tends uniformly to zero.
Thus the actual nonzero integral difference has (2), independently of the corrections.
The finite contradiction and (1) did not require v24.

### Powers, corrections and the gap criterion, lines 366–452

Symmetry and integrality give \(F_j\in\mathbb Z[z]\) with constant one, and summing \(\log^+|\beta^j|\) on the full list gives \(j\mu\) even if some powers coincide.
For \(m=p^v m_0\), \(p\nmid m_0\), use the integral companion matrix of the full monic polynomial at \(m_0\) in [MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) with exponent parameter \(v+1\), then reverse coefficients.
This gives (16).
The [local coefficient proof](../../claims/Yin_C_G0904_v244.md#digits) also works because each universal output coordinate is \(c_i^p+pH_i(c)\), fixing integral vectors modulo \(p\) and gaining one digit at each subsequent iteration.
No separability assumption modulo \(p\) enters.

For \(a=p^j\), \(m=ak\) supplies at least \(j+1\) digits.
Formal division and inversion preserve congruence to one.
For any \(p\mid b\), \(r_p=v_p(b)\), and \(l\ge1\), the binomial coefficient \(\binom{1/b}{l}\) scaled by \(p^{(r_p+1)l}\) has valuation
\[
 (r_p+1)l-lr_p-v_p(l!)=l-v_p(l!)\ge1
\]
since every \(1-i b\) is a unit there.
This includes \(p=2\).
Each coefficient involves finitely many terms and at the other primes the recursion divides by a unit.
Uniqueness over \(\mathbb Q\) identifies all the local roots.
This verifies the witness-one use of [C858 v4](../../claims/Yin_C_G0858_v4.md#root-test) and matches [PS24 v1, Theorem 1.1 and Proposition 1.2, pp. 1–2](https://arxiv.org/pdf/2406.12010v1#page=1).
For \(b=1\) extraction is automatic.

In (14) the corrected ratio is \(((A/B)G_a(-z)/G_a(z))^a\).
A base of modulus \(\rho^{2a}\), \(\rho>1\), cannot be canceled by a smaller power or a torsion factor.
An opposite pair at \(2a\) would collide at \(4a\), excluded by full degree.
The sum of measures is \(6a\mu\).
For the unrotated ratio it is \(3a\mu\), and the signed mean difference \(-a\mu\ne0\) precludes a torsion-only divisor with constant one even without degree preservation.
For \(a=p^j\) and \(k\ge1\) the corresponding totals are \((1+p)ak\mu\) and twice that amount.
An opposite pair at \(pak\) collides at \(2pak\).
Thus the same lower bound applies whenever the argument allowed by (2) is sufficiently large, uniformly in \(p,j,k\) and the two corrections.

For the mixed product, the uncanceled total is \(n\mu\sum_{d\mid r}1/d=M_n\).
For each \(p\mid n\), pairing \(d\mid r/p\) with \(pd\) gives opposite signs and \(v_p(n/(pd))=v_p(n)-1\).
This gives precision \(p^{v_p(n)}\) in either direction and hence \(1+v_p(b)\) digits for every prime of \(b=n/r\).
The product has an integral \(b\)-th root.
Only \(F_n\) reaches modulus \(\rho^n\), and the rotated quotient has no opposite cancellation under full degree at \(2n\).
The roots for the two corrected quotients are \((C/D)S_n(z)^{1/b}\) and \((C/D)S_n(z)^{1/b}/S_n(-z)^{1/b}\).
The total costs before cancellation are \(M_n\) and \(2M_n\), respectively.
For each such total \(M'\), choosing \(L=\min(\log b,\log(1/M'))\) meets both inequalities required by (2) when this minimum is sufficiently large.
The bounds hold for every pair of corrections with the same constants, so no minimizer is required in (14) or (17).
Divergence of the supplied normalized estimate requires both \(b\to\infty\) and \(M_n\to0\).
For squarefree \(n\), \(\log b=0\) excludes application of the large-argument estimate.

For \(a\to\infty\) and \(a\mu\to0\), both entries in \(L_a\) diverge.
For fixed small \(u>0\), the least dyadic \(a\) satisfying \(a\mu\ge u\) has \(u\le a\mu<2u\) eventually and \(a\to\infty\).
Thus \(L_a\ge\log(1/(12u))\) eventually.
Here \(d\log\Psi(L)/d\log L=1/4-3/\log L\) is positive for \(\log L>12\).
This proves (15) with an absolute constant and divergence of its right side only in the subsequent \(u\downarrow0\) limit.

Failure of the full gap would give positive logarithmic measures tending to zero.
Below \(\log2\), the root formula forces content one and, after removing zero roots, absolute value one for both endpoint coefficients of each irreducible factor.
A positive-measure irreducible unit factor remains.
For a degree drop at power \(j\), set \(K=\mathbb Q(\alpha)\), \(E=\mathbb Q(\alpha^j)\), \(e=[K:E]\), \(\gamma=N_{K/E}\alpha\), \(f=[E:\mathbb Q(\gamma)]\).
Then \(\gamma^j=(\alpha^j)^e\), the unit remains nontorsion, its degree drops by factor \(ef\), and \(m(\gamma)=m(\alpha)/f\) since all \(e\) extensions of each embedding of \(E\) give the same modulus.
Descent terminates.
[Smy71, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) gives reciprocity at the endpoint below the logarithm of the real root greater than one of \(x^3-x-1\).
Thus the stated subsequential \(O(a)\) upper bound for every such shrinking family would contradict (14).
The first dyadic \(a\ge\mu^{-1/2}\) has \(a\mu<2\sqrt\mu\), which checks the proposed scale alone.
No upper construction is supplied.

### All moving targets, lines 454–532

Let \(g_*=\operatorname{ord}_0(X-Y)>0\).
Under (1) the first occupied exponent of \(G\) gives exactly this order since the first coefficient is multiplied by \(b\) and \(Y(0)=1\).
Thus \(g_*\le N\).
For the upper bound alone take arbitrary \(X\ne Y\) from the stated integral rows.
Removing the common monomial from \(U,V\) also removes it from nonzero \(W_i\), preserving costs, and makes both row vectors nonzero at zero.
After this removal \(J=g_*+k\), \(k=\operatorname{ord}_0(UV)\), and the three minors in order \(12,13,23\) are \(D,D,-D\) with \(D=UV(X-Y)\ne0\).
The row cost is \(S_0=M+2m(U)+2m(V)+\sum_i\mathcal M(W_i)\le M+2S\).

I checked the variable-radius inequality [v20 (12)](../../claims/Yin_C_G0917_v20.md#radial), since (5) at its endpoint alone would not give (19).
The following details justify uniformity over the rows and all \(0<s\le1/J\).

* In [v20 (8)–(9)](../../claims/Yin_C_G0917_v20.md#local) the two row quotients at \(0,\infty,-1\) control the Riesz masses on \(4E\) by \(O(1+n_0(64E))\), including common atoms.
  On a concentric circle of radius between \(3d\) and \(4d\) avoiding row zeros, harmonic normalization gives row norms at most one for the first two entries.
  The [Green potential](../../claims/Yin_C_G0345_v904.md#area) has kernel bounded on the inner quarter disk by \(\log(8d/|z-w|)\), with planar integral \(O(d^2)\).
  At one point both logarithmic losses are therefore \(O(1+n_0(64E))\).
  Two entries per row reach at least half the largest modulus by the sum relation, allowing distinct indices across rows.
  The selected cross-product is bounded below by the product of the normalized two-entry norms divided by eight.
  Jensen on a disk of radius \(2d\) about that point has weight at least \(\log(8/5)\) on \(E\) and boundary mean at most \(\log(2\sqrt2)\).
  This removes one determinant count, leaving coefficient two from the other maps.
* The power substitution for [v20 (13)–(14)](../../claims/Yin_C_G0917_v20.md#center) preserves \(Js\) and the weighted distinct count when the depth is divided by the power.
  The center and common zeros cost \(O(1+S_0)\).
  The lower and upper center weights [v20 (15)–(16)](../../claims/Yin_C_G0917_v20.md#averaging) compare \((v-s)_+\) on the required range with \((v-s/2)_+\) on enlarged disks.
  The \(64\)-fold enlargement charges only row zeros.
  For fixed small \(\eta\) shallow centers through \(16/J\) cost \(O_\eta(1+\log(1/(Js)))\).
  Deep disks meeting a denominator zero charge row zeros, and the loss threshold \(Jt/16\) gives angular fraction at most \(\min(1,16W(s)/(Jt))\), costing \(O_\eta(1+\log(2+W(s)))\).
  On the rest the denominator loss on the doubled disk is at most \(3Jt/16\).
  With vanishing order at least \(J/2\), the decay exponent \((1-2\eta-1/16)/2-3/16=9/32-\eta>1/4\) gives integrated area \(O_\eta(1)\).
  The constants depending on \(\eta\) do not multiply the determinant count.

Dividing rows by a common nonvanishing column gives corresponding differences of order \(J\) or zero identically for that column.
The orders therefore agree after truncation at \(J\).
If one reaches \(J/2\), both corresponding entries do, including equality and infinite order.
In each row use a nonvanishing column and this high entry.
The third value is \(-1\) for pair \(12\) and \(1\) for \(13,23\), with the remaining entry nonzero at zero.
Thus \(\kappa=0\) and logarithmic absorption suffices.
For a zero form use the single radial mean, bounded by its boundary cost.
The two forms cannot both vanish identically since \(D\ne0\).
The product of row maxima controls both cross-products and using the chosen pairs adds at most \(2\log2\).

Otherwise at most one common order is positive, so \(r_l+r_m<J/2\).
Removing that monomial gives equal nonzero integer constants, nonnegative means, unchanged quotients, total pair cost \(2S_0\), and difference order \(J-r_l-r_m>J/2\).
For each pair the common distinct determinant count at \(s/2\) is bounded by the pair mean there plus \(\log2+(J-r_l-r_m)s/2-\log|[z^J]D|\).
Averaging gives \(W(s/2)/3+\log2+1/2\).
For example, at \(\eta=1/1024\), \(q=(1+\eta)\eta\), the coefficient from the two area comparisons is bounded by
\[
 \frac23\frac{(1+\eta)^5(1+q)^2}{(1-\eta)^2(1-q)^3}<\frac34 .
\]
Absorbing \(W(s)/8\) leaves a coefficient below \(6/7\).
Iteration from any allowed \(s\) has remainder at most \((6/7)^i W(0)\to0\) for the fixed tuple.
The geometric sum including \(i\log2\) is uniform.
Restoring the monomial subtracts \((r_l+r_m)s\) from that mean, proving (19) also in this case.

At \(s=\min(1/N,1/J)\), subharmonicity gives \(h_{1/N}(X,Y)\le h_s(X,Y)\).
Removing \(UV\) costs at most \(ks\le1\) by Jensen at its first nonzero integer coefficient.
The logarithmic term is \(\log^+(N/J)\le\log^+(N/g_*)\), covering \(N<J\) and even \(N<g_*\) in the upper estimate.
Only at the specified endpoint do we use (1) and drop the positive-part notation to obtain (18).

In the rational parity specialization I use the dyadic and full-degree hypotheses of (14) and [v22](../../claims/Yin_C_G0917_v22.md#statement).
If \(H_c^a=A_a B_{2a}/(B_a A_{2a})\), the row quotient is \((H_cG_a(z)/G_a(-z))^a\).
The maximal-modulus test is unchanged on inversion, \(b=a\) and \(M=6a\mu\).
For \(L_a\to\infty\), \(1+M+S=O(a)=o(a\Psi(L_a))\) when \(S=O(a)\).
The threshold may depend on the family, but half the absolute lower constant suffices in \(\log(N/g_*)\ge ca\Psi(L_a)\) eventually.
Exponentiating gives \(N/g_*\ge\exp(ca\Psi(L_a))\).
Neither removal of this term nor extension to arbitrary nonrational rotations follows.

### Source completeness, earlier findings and limits

I found the source identifications and applicability sufficient at the scopes used.
I accept the external estimates at statement and hypothesis depth, with the selected arguments checked above and below.
This is an independent mathematical proof review without proof-assistant verification, an effective numerical threshold, a priority determination or a new whole-paper audit of external proofs.

* I checked the damping construction in [JKS24 v2, pp. 11–13](../../literature/pdf/JKS24.pdf#page=11), Notation 2.7 and Lemmas 2.8–2.11.
  The phase in Lemma 2.11(1) differs by a factor two from Notation 2.7.
  The local reversed-spectrum proof uses \(e(nx)\) throughout.
  I used Pau's sufficiency estimate and the published PRW22 multiplier statement above without re-auditing the area, maximal function or multiplier theorems.
* I checked [San20 v5](../literature/San20/Yin_U001.md#local-regularity), pp. 5–7, 10–12, 15, 22 and 27, including Lemmas 2.4, 3.5, 3.7, 3.8, 4.2 and Propositions 7.1 and 8.1.
  The propositions impose no global near-integrality condition.
  I checked selected proof details on pp. 17–20 and 23–37 and compared the [R1516 source qualifications](Yin_R_G1516_v1.md#source-checks-and-limits).
  In (7.6) the relative mass increments sum to at most one, so their squares do too, and the extra dilation cost fits the estimate for \(\kappa=\delta\).
  In Proposition 8.9 using \(K^{2r_{i+1}}\) in the numerator logarithm defining \(m_i\) bounds the actual growth in (8.5) from above and ensures the required lower bound on \(m_i\).
  The logarithmic cost per step is \(O(s^2r_{i+1}^3\log^3(2K))\) in Sanders's notation, with geometric sum of the same order at the last scale.
  The recurrence \(\log(2L_{i+1})\le\log 2+\sqrt{\log(2L_i)}\) gives bounded last two logarithms for \(r\asymp\log(2\log(2K))\).
  Hence \(m\asymp sr\log(2K)\) and even the growth factor \(K^{6(m^2+1)r}\) on p. 34 has logarithm \(O(m^3/s)\).
  The spectral threshold there must use the measure of \(lX\) for the p. 35 complement bound.
  This agrees with Lemma 5.4 applied to \((l-1)X,X\) with ratio at most \(3/2\), and \(\sqrt{3\epsilon}/2<1/(512d)\) gives the needed inclusion directly.
  The averaging after (8.8) uses \(J+1\) scales.
  The translate \(S=x+X\) on pp. 29–30 need not lie in the smaller Bohr set of Lemma 8.4.
  Its use on p. 37 needs only positive mass and domination of the restricted difference law by \(\mu(S)^{-2}\mu*\widetilde\mu\), both valid.
  The resulting \(B_1\subseteq(2r+2)(A-A)\subseteq4r(A-A)\) gives the density bound with loss at most \(K^{8r+1}\).
  These qualifications preserve the two exponents used in v211.
* The locally proved steps agree with [Tao08 v3, Lemma 5.1 and the proof of Theorem 5.2](../../literature/pdf/Tao08--arxiv-v3.pdf#page=13) for counting measure and equal sets, [Petridis v3, Proposition 2.1](https://arxiv.org/pdf/1101.3507#page=5) for minimal growth, [Tóth v2, (1)–(2)](https://arxiv.org/pdf/1104.1906#page=1) for the primitive sums and [Madiman–Tetali, (2)](https://arxiv.org/pdf/0901.0044#page=1) on each conditional coset law.
  The bibliography now contains Pet12, Tot12b and MT10.
* For Ahlfors (1935), §21, (B₁), p. 181, I used the original-source inspection in [v20](../../claims/Yin_C_G0917_v20.md#ahlfors) and compared [R1514](Yin_R_G1514_v1.md#finding) and [R1543](Yin_R_G1543_v1.md#finding).
  I could not reopen the 1935 scan directly.
  I checked the disk formulation in [Zhang v1, Theorem A, (1.1)–(1.2)](https://arxiv.org/pdf/2307.04623#page=3) and [Lin, Chen and Zhang v2, Definition 1.1 and Theorem 1.3](https://arxiv.org/pdf/2305.13526#page=2).
  A nonconstant meromorphic map past the disk is open, orientation preserving with branching, finite-to-one on the compact disk and of finite spherical boundary length.
  The area and length count multiplicity, the interior preimages count once, and division by \(4\pi\) gives coefficient one for either fixed triple.
  [Cherry and Eremenko v2, §3, Theorems 3.1–3.2](https://arxiv.org/pdf/math/0607743#page=4) use \(2dd^c=\Delta/(2\pi)\) in measure notation.
  The scalar Jensen, modulus-one prime estimate and nonreciprocal gap use their identified source units.
  The matrix congruence and local root extraction also have direct proofs.

After the independent checks I compared the relevant parts of [R1526](Yin_R_G1526_v1.md#finding), [R1527](Yin_R_G1527_v1.md#finding), [R1516](Yin_R_G1516_v1.md#finding), [R1517](Yin_R_G1517_v1.md#finding), [R1472](Yin_R_G1472_v1.md#finding), [R1383](Yin_R_G1383_v1.md#finding), [R1387](Yin_R_G1387_v1.md#finding), [R1405](Yin_R_G1405_v1.md#finding) and the [entropy finding](Yin_R_G0545_v1.md#f-g289).
For the disk and power arguments I compared [R1514](Yin_R_G1514_v1.md#finding), [R1522](Yin_R_G1522_v1.md#finding), [R1162](Yin_R_G1162_v1.md#finding), [R1473](Yin_R_G1473_v1.md#finding), [R1503](Yin_R_G1503_v1.md#finding), [R1497](Yin_R_G1497_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding), the [matrix](Yin_R_G0562_v206.md#uniform-radical-bound) and [digit](Yin_R_G0562_v1967.md#finding) findings and the [norm descent self-review](Yin_R_G0515_v1.md#current-arithmetic-norm-finding).
I used the actual linked mathematical passages without assuming that all older review hashes match the current files.
I first read v24 as an unassessed candidate.
When its [decision](../../claims/Yin_C_G0917_v24.md#decision-radial-gaps) appeared, I verified that the entire 14,112-byte input above remained the identical prefix of the 16,276-byte file and that [R1543](Yin_R_G1543_v1.md#finding) examined that same proof.
The appended assessment changes no premise.
The binding below concerns v24's mathematics as input to v25.
There is no reverse dependence on the new lower bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v25 statement](../../claims/Yin_C_G0917_v25.md#statement) | All hypotheses and both inequalities in (1), (2), endpoint choice, absolute constants and uniform corrections. |
| [Finding](#finding) | [v25 finite argument](../../claims/Yin_C_G0917_v25.md#finite) | Full conditional contradiction (3)–(6), half-line errors, two sieves, all finite inputs, periods, fibers and summation. |
| [Finding](#finding) | [v25 exact interpolation](../../claims/Yin_C_G0917_v25.md#interpolation) | (7)–(8), kernel estimate, free mean, truncation, exponent bound and support recursion. |
| [Finding](#finding) | [v25 stability](../../claims/Yin_C_G0917_v25.md#approximation) | (9), order of choices, translated sets, residual norm, exact correction and original list. |
| [Finding](#finding) | [v25 normalized logarithm](../../claims/Yin_C_G0917_v25.md#radical) | (10)–(13) at every allowed depth, signs, multiplicities, both Hardy estimates, absorption and bands. |
| [Finding](#finding) | [v25 real cutoff](../../claims/Yin_C_G0917_v25.md#real) | Shifted multiplier, exceptional set, undamping, real norm and maximum in (1). |
| [Finding](#finding) | [v25 actual difference](../../claims/Yin_C_G0917_v25.md#determinant) | Use of the exact v24 endpoint and uniform absorption under the additional logarithmic constraint. |
| [Finding](#finding) | [v25 dyadic costs](../../claims/Yin_C_G0917_v25.md#dyadic) | (14)–(15), rotation, unrotated version, both scale regimes, subsequence criterion and full-gap reduction. |
| [Finding](#finding) | [v25 mixed costs](../../claims/Yin_C_G0917_v25.md#mixed) | (16)–(17), arbitrary prime powers and multiples, signed pairs, all local valuations, both totals and squarefree limit. |
| [Finding](#finding) | [v25 moving targets](../../claims/Yin_C_G0917_v25.md#targets) | (18)–(19), arbitrary upper endpoint, both order cases, zero forms, iteration, spacing and rational parity specialization. |
| [Finding](#finding) | [v24 radial input](../../claims/Yin_C_G0917_v24.md#statement) | Both forms of (1) at every endpoint and the integral specialization used for (2) of v25. |
| [Finding](#finding) | [v24 area](../../claims/Yin_C_G0917_v24.md#area) | (2)–(3), doubling, common atoms, discrepancy coefficient and substitution. |
| [Finding](#finding) | [v24 integrated counts](../../claims/Yin_C_G0917_v24.md#disks) | (4)–(5), cylinder geometry and charging the union of selected centers. |
| [Finding](#finding) | [v24 intervals](../../claims/Yin_C_G0917_v24.md#gaps) | (6)–(8), terminal index, common analytic denominator, exceptions, comparison and derivative. |
| [Finding](#finding) | [v24 signed models](../../claims/Yin_C_G0917_v24.md#models) | (9), boundary limit, residual area and coefficient weights for either sign. |
| [Finding](#finding) | [v24 absorption](../../claims/Yin_C_G0917_v24.md#conclusion) | (10), scaled discrepancy, both absorptions, empty support and single-map limitation. |
| [Finding](#finding) | [v210 prefix](../../claims/Yin_C_G0147_v210.md#statement) | Identification of the finite list, cutoff conventions and exact scope of the reused estimates. |
| [Finding](#finding) | [v210 reflection](../../claims/Yin_C_G0147_v210.md#analytic) | (4)–(7), reflected factors, Poisson data, positive parts, primitive and band localization. |
| [Finding](#finding) | [v210 primitive](../../claims/Yin_C_G0147_v210.md#hardy) | (8)–(10), Pau upper bound, zero constants, single logarithm and finite coefficient error. |
| [Finding](#finding) | [v210 smoothing](../../claims/Yin_C_G0147_v210.md#prefix) | Inversion, sublist (11), PRW22, exceptional set and real taper. |
| [Finding](#finding) | [v210 blocks](../../claims/Yin_C_G0147_v210.md#occupancy) | From (12), damping construction, one-sided pairing and six halvings. |
| [Finding](#finding) | [v210 divisibility](../../claims/Yin_C_G0147_v210.md#witnesses) | (13)–(15), smooth witness polynomial, projections, truncation and signed sums. |
| [Finding](#finding) | [v210 interior](../../claims/Yin_C_G0147_v210.md#sieve) | Full valuation witnesses, maximal coprime cover and both uniform error exponents. |
| [Finding](#finding) | [v211 finite hypotheses](../../claims/Yin_C_G0147_v211.md#inputs) | (2)–(3), support size and the common origin of both sieves. |
| [Finding](#finding) | [v211 energy](../../claims/Yin_C_G0147_v211.md#energy) | Extraction, doubling, sampling and finite algebra norm. |
| [Finding](#finding) | [v211 small shifts](../../claims/Yin_C_G0147_v211.md#smoothing) | Intersection, dimensions, density for all supported probabilities, regularity costs and (5)–(8). |
| [Finding](#finding) | [v211 period](../../claims/Yin_C_G0147_v211.md#period) | (9)–(12), nonzero rounding, integer lifts, progression errors, support and endpoints. |
| [Finding](#finding) | [v211 recovery](../../claims/Yin_C_G0147_v211.md#ramanujan) | (13)–(15), regrouping before truncation, shared-prime classes, both averages and complete means. |
| [Finding](#finding) | [v211 fibers](../../claims/Yin_C_G0147_v211.md#fibers) | (16)–(18), conditional entropy, exceptional set, projections and nonzero projected values. |
| [Finding](#finding) | [v211 summation](../../claims/Yin_C_G0147_v211.md#summation) | (19)–(20), reciprocal density, kernel separation and contradiction only. |
| [Finding](#finding) | [Energy input](../../claims/Yin_C_G0147_v208.md#energy) | Phase pairing, popular sums, graph walks and minimal growth through (3). |
| [Finding](#finding) | [Sampling input](../../claims/Yin_C_G0147_v208.md#transfer) | Transfer of a fixed polynomial only. |
| [Finding](#finding) | [Fourier coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Linear logarithm, radial limit and divisor inversion. |
| [Finding](#finding) | [Kernel input](../../claims/Yin_C_G0147_v134.md#scales) | Two summations by parts and scale normalization. |
| [Finding](#finding) | [Prime sum](../../claims/Yin_C_G0147_v134.md#divisibility) | Reciprocal sum with leading coefficient one. |
| [Finding](#finding) | [Primitive sums](../../claims/Yin_C_G0147_v151.md#prime-towers) | Ramanujan convention and Möbius formula only. |
| [Finding](#finding) | [Finite entropy](../../claims/Yin_C_G0288_v1.md#argument) | Chain rule and conditioning in (5) only. |
| [Finding](#finding) | [Formal products](../../claims/Yin_C_G0147_v198.md#gap) | Integer exponent recursion only. |
| [Finding](#finding) | [Localization](../../claims/Yin_C_G0147_v198.md#block) | Analytic truncation and derivative variation method only. |
| [Finding](#finding) | [Harmonic bounds](../../claims/Yin_C_G0147_v209.md#sizes) | Finite columns and tails only. |
| [Finding](#finding) | [Singleton method](../../claims/Yin_C_G0147_v209.md#witnesses) | Projection, differentiation and sign method as adapted in v210. |
| [Finding](#finding) | [Prime cover](../../claims/Yin_C_G0147_v209.md#sieve) | Maximal coprime selection method only. |
| [Finding](#finding) | [Shift sets](../../claims/Yin_C_G0147_v199.md#supports) | Finite growth argument in (6) and its use for symmetric boxes. |
| [Finding](#finding) | [Majorant](../../claims/Yin_C_G0147_v199.md#separation) | Common denominator for scaled complex polynomials including boundary zeros. |
| [Finding](#finding) | [Reflected coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | Factorization and first inequality of (1) only, applied to scaled pairs. |
| [Finding](#finding) | [Two triples](../../claims/Yin_C_G0917_v20.md#determinant) | Radial definitions, Jensen signs and cost hypotheses in (4)–(5). |
| [Finding](#finding) | [Three values](../../claims/Yin_C_G0917_v20.md#ahlfors) | (6)–(7), metric, disk assumptions, integration and distinct preimages. |
| [Finding](#finding) | [Local area](../../claims/Yin_C_G0917_v20.md#local) | (8)–(9), simultaneous normalization and two determinant counts. |
| [Finding](#finding) | [Variable radius](../../claims/Yin_C_G0917_v20.md#radial) | (10)–(12) with zero or two determinant counts and the full depth range. |
| [Finding](#finding) | [Jensen weights](../../claims/Yin_C_G0917_v20.md#center) | (13)–(14), common factors, power substitution and return. |
| [Finding](#finding) | [Disk weights](../../claims/Yin_C_G0917_v20.md#averaging) | (15)–(16), coefficient near one and large enlargement for row costs. |
| [Finding](#finding) | [Deep disks](../../claims/Yin_C_G0917_v20.md#deep) | (17), absolute constants, exceptions and integrated decay. |
| [Finding](#finding) | [Row orders](../../claims/Yin_C_G0917_v20.md#orders) | Minors, zero entries, high and low orders, (18) and contraction. |
| [Finding](#finding) | [Disk potential](../../claims/Yin_C_G0345_v904.md#area) | Green representation and local integral bound only. |
| [Finding](#finding) | [Moving target input](../../claims/Yin_C_G0917_v22.md#statement) | Dyadic and degree hypotheses, integral compatibility and parity conventions. |
| [Finding](#finding) | [Degree padding](../../claims/Yin_C_G0917_v22.md#comparison) | Zero bases for the first coefficient bound and cost convention. |
| [Finding](#finding) | [Compatible rotation](../../claims/Yin_C_G0917_v22.md#power) | Integral root, quotient orientation and absence of maximal cancellation. |
| [Finding](#finding) | [Euler powers](../../claims/Yin_C_G0917_v22.md#euler) | Recursion, first surviving index, uniqueness and multiplication of exponents. |
| [Finding](#finding) | [Earlier criterion](../../claims/Yin_C_G0917_v22.md#criterion) | Determinant convention and scope of the earlier linear bound only. |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0911_v1.md#digits) | Congruence (3), full multiplicities and unit reduction. |
| [Finding](#finding) | [Frobenius digits](../../claims/Yin_C_G0904_v244.md#digits) | Universal polynomial coefficient contraction only. |
| [Finding](#finding) | [Matrix specialization](../../claims/Yin_C_G0345_v206.md#congruence) | MP10 and exterior-power coefficient congruence. |
| [Finding](#finding) | [Integral extraction](../../claims/Yin_C_G0858_v4.md#root-test) | Sufficiency for witness one and composite denominator, including the prime two. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), termination, unit preservation and measure scaling. |
| [Finding](#finding) | [Total measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability normalization, logarithms and polynomial root formula. |
| [Finding](#finding) | [Scalar Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered identity, removal of monomials and circle roots. |
| [Finding](#finding) | [Prime estimate](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one and exponent three only. |
| [Finding](#finding) | [Finite Fourier convention](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Averaging on the group and summation on the dual. |
| [Finding](#finding) | [Sanders estimates](../literature/San20/Yin_U001.md#local-regularity) | V5, Propositions 7.1 and 8.1, Lemmas 3.8 and 4.2, and the additional covering results used by v211. |
| [Finding](#finding) | [Reciprocity](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Section 5.1, (15), total multiplicative threshold and inverse-conjugate convention. |
| [Finding](#finding) | [Primary threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Theorem on p. 169 for the nonzero nontorsion endpoint only. |
| [Finding](#finding) | [Analytic comparison](../../claims/Yin_C_G0147_v212.md#statement) | Prefix requirement and norm in (1)–(2) only, comparison without reliance. |
| [Finding](#finding) | [Fractional comparison](../../claims/Yin_C_G0925_v2.md#statement) | Distinct bases, analytic norm and area scope only, comparison without reliance. |
