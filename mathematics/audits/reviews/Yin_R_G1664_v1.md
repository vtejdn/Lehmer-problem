---
author: Yin
---

# Independent whole-proof review of the one-prime construction in G0910 v15

<a id="finding"></a>
## Finding on the rational orbit and its simultaneous products

**The proof supports the full statement of [G0910 v15](../../claims/Yin_C_G0910_v15.md#statement), including (1)–(3), its consequences and the separate finite evaluation criterion.**
I found no unresolved mathematical premise or failed estimate at this scope.
For fixed \(\ell,s,B,h,H_0,J_0\) as stated, one polynomial in every sufficiently large even degree satisfies both product bounds for all positive integers \(a,b,n\), with \(m=\max(a,b)\).
The primitive rotations are summed, with no division by \(\varphi(n)\).
The energy assertion concerns the two specified lists through \(J_0\), already on the stated prefix.
The trace prefix and protected evaluations are finite, and the denominator is genuine.
This finding supports a separate adoption decision for those conclusions.
I make no Claim or Task decision.

I completed this review for Sheng Yin at 2026-12-13T09:45 UTC as an independent Codex reviewer outside proof development, with no proposer discussion or defense.
I received the fixed candidate and review instructions, read the proofs and checked the necessary premises before consulting prior project findings.
I inspected the following working files by SHA-256, including their complete mathematical arguments.

| Input | SHA-256 |
| --- | --- |
| [G0910 v15](../../claims/Yin_C_G0910_v15.md#statement) | `410E25710FA06C1561D2DFB8F7CF33930D07AB5827E02102AC4D32C86771D648` |
| [G0910 v14](../../claims/Yin_C_G0910_v14.md#statement) | `E91AC1878CDA9B20CA223EF5489722494FDEB8F88CC880E229B274DC4ADB3918` |
| [G0910 v13](../../claims/Yin_C_G0910_v13.md#statement) | `90A368D21B5C744AA36A9D3990A52EA3B88B6E64CABE3B0EF4C1631BD5316CE9` |

The construction runs from v13 to v14 to v15.
Neither v13 nor v14 uses an arithmetic conclusion from v15.
I compared my checks of v13 with [R1662](Yin_R_G1662_v1.md#finding), whose independent bindings cover exactly that input through (14).
I also compared [R1663](Yin_R_G1663_v1.md#finding) after checking v14 directly.
Its independent bindings cover the same real sampling proof and both separation estimates.

### The continuous input in v13

The radial identity \(|1-\rho e(t)|^2=(1-\rho)^2+\rho |1-e(t)|^2\) bounds the logarithm below by \(f(t)+\tfrac12\log\rho\) and above by \(\log 2\).
For \(1/2\le\rho<1\) this gives integrable domination after each nonzero integer dilation, also with the other integration variable fixed.
For \(a=b,n=1\) the singular set has measure zero in the double integral.
The two Fourier coefficients at \(\pm k\) combine to \(-1/k\).
Evenness makes the moments real, and the density has finite Fourier support.
The normalization leaves exactly \(1/D\) in the quadratic sum in (5).
Summing all \(v\)-th roots first gives \(v\mathbf1_{v\mid j}\), so inversion gives the stated Ramanujan sum, including \(n=1\).
At prime powers the last two divisors give the three cases in v13, hence both \(|c_n(j)|\le(n,j)\) and the loss \(1/(p-1)\) for a missing prime.
The primewise bounds \(p/(p-1)\le e+1\) for \(e\ge1\) and \(e+1\le p^{\eta e}\) for \(p^\eta\ge2\), with finite suprema at the remaining primes, justify every use of \(\varphi(n)\ge n/\tau(n)\) and \(\tau(n)\ll_\eta n^\eta\).

In (7) the divisor weight on \(T_{au,bu}/u\) is \(\sum_{v\mid u}\mu_{\rm ar}(v)\).
The ratio of the absolute row remainder in \(S\) to its positive diagonal contribution is at most
\[
 C_0H^3 K^{-1/4}\prod_{p\mid W}\frac{p+1}{p-1}
 \ll C_0H^3 K^{-1/4}\log^2(2+K).
\]
There are at most \(H^2\) reduced ratios per row and \(J\le H\).
Thus the symmetric matrix is positive definite for large \(K\), and \(a,2a\mid W\) through \(J_0\) give the lower bounds \(A_0-C_0H\) and \(2A_0-4C_0H\).
When \(an,bn\mid W\), put \(g=\gcd(a,b)\).
In the divisor difference of \(J(gv)\), the condition \(r\mid gv\) is equivalent to \(r/\gcd(r,g)\mid v\), leaving exactly the count with \(r/\gcd(r,g)=n\).
The constant diagonal cancels except at \(a=b,n=1\).
For \(mn\le H\) the ratio test holds and \(r=ng\) contributes.
Failure of either divisibility implies \(mn>K\), where the absolute relative cost is \(O((K^{1/4}+C_0H)(mn)^{-9/10})\).
This permits \(s/32\) after \(H,C_0\) are fixed using \(m\varphi(n)\gg(mn)^{19/20}\).

The same divisor cancellation gives \(v\sum_l u_{vl}=F_0(v)\).
In (9) the product is at least a positive constant times \(n^{-1/20}\), by bounding each sufficiently large prime factor below by \(p^{-1/20}\).
The prefix costs at most \(C_q=\sum_{i\le h}|q_i|\) even in the primitive sums because \(|c_n(i)|\le i\).
Thus \(7/10>2/3\) permits \(C_1\) before \(K\), including this cost and all protected orders.
In (10) the largest exponent on the left is at most \(4/5<19/20\).
The congruences use pairwise coprime moduli and allow \(J_1\) to be a large multiple of \(\varphi(L_0)\), including the trivial class for \(L_0=1\).
Unit reduction has equal fibres onto each protected order, so the resulting individual value before the prefix is \(\Delta_nF_0/\varphi(n)\).
All dilated frequencies exceed \(h\).
If the conductor has a common factor greater than one with none, one or several of the representatives, the changes of the normalized primitive sum are bounded respectively by \(0\), \(2\sum|u_j|/J_1\) and \(2\sum|u_j|/(P_*-1)\).
In the last case every frequency misses a prime above \(P_*\).
These alternatives cost at most one further \(s/64\), leaving the stated \(s/32\) intermediate bound.

The interval count \(\gg R/\log R\) exceeds twice the fixed number of vectors times \(\lfloor\sqrt D\rfloor\) plus the \(L_0\) possible losses in pairing.
The two weights \(p/(p+p')\) and \(p'/(p+p')\) add to one in (12), whereas the linear coefficients divided by their labels cancel, also at protected angles.
The largest frequency is at most \(WQR=O(D/\log D)\) for large \(D\), and (11) gives a maximum coefficient \(O(\sqrt{DR/T_*})=O(D^{3/4})\).
For \(a,b<R\), if \(ak=ip\) carries a prime label \(p\), that prime divides \(k\), excluding the fixed support at \(bk\) and forcing the same label for two nonzero high terms.
Putting \(k=pl\) gives (13) with fixed remainder \(O(D^{-1})\) and the linear cancellation for \(a<R\).
For \(a\ge R\), the condition \(a\mid ip\) forces \(p\mid a\) since \(i\le W<R\).
There is at most one such label and at most \(|\mathcal I|\) hits.
Thus the high linear and quadratic relative errors are \(O(D^{3/4}R^{-9/10})\) and \(O(D^{1/2}R^{-9/10})\), respectively, both vanishing.
This also covers \(m<R\le mn\) by splitting the divisors according to \(mv<R\).
Below the thresholds the linear error is zero and the quadratic relative error is \(O(1/D)\).
The \(C_0\) margin through \(H\) and the difference between \(-s/32\) and \(-3s/32\) above \(H\) suffice in (3).
On the exceptional diagonal \(D^{1/2}=o(R^{2/3})\) handles moving large powers.
Convergence in (4) only needs fixed pairs.

For the two sign sums the squared coefficient bounds \(CDR,CD/R\) follow by summing first within each pair over the fixed divisors.
The exponential moment of a sign with coefficient \(x\) is at most \(\exp(u^2x^2/2)\).
The tail exponents at the two thresholds are at least \(\log D/(512 C\kappa)\) and \((C')^2\kappa\log D/(2C)\).
Both can exceed \(7\log D\) in the indicated order of choice.
The \(D^5\) mesh and \(O(D^3)\) derivative bounds leave \(O(D^{-2})\) interpolation error.
Adding the fixed part and using the factor \(2/D\) gives the density bounds and the prescribed moments simultaneously.
The potential has supremum \(O(\log D)\), and summing the absolute Fourier bound through \(O(D/\log D)\) gives (14) uniformly even at \(\rho=1\).

### Simultaneous sampling and exact equations in v14

Use \(4B\) for the parameter of v14 and hence of v13, with \(D=d-2-2l\), \(l=h+r+2\).
The \(h+r\) rows of the derivative of \(\Psi\) give polynomials of degrees \(0,\ldots,h-1\) and simple poles at the distinct \(\gamma_j\).
After multiplication by \(V\), vanishing at any \(h+r\) baseline coordinates forces a polynomial of degree at most \(h+r-1\) to vanish identically.
Evaluation at each pole and then comparison of degrees gives independence.
All the charts with two free coordinates are therefore invertible on a common small neighborhood.
On the compact inverse image of the target ball times the rectangle, each transition fixing the target has two-dimensional determinant equal to the ratio of the full determinants.
Injectivity and a uniform positive lower bound on its absolute value give bounded joint densities for every two reserved coordinates.
Marginalization and the bounded derivative of \(2\cos(2\pi t)\) give the asserted angle densities.
This step requires no independence between reserved angles.

Evenness gives the mean counting density \(Dw\) for the sample and its reflection.
Each cell of length between \(2/(3D)\) and \(2/D\) costs at most its oscillation in (6), and independence gives variance \(O_k(D^{-1})\) for a fixed moment.
For the centered singular sums at \(k\ge D/20\), the image density is \(O(1+D/k)\) and the number of cells is \(O(k)\).
For smaller \(k\), subtracting \(\log(k/D)\) on the \(O(k)\) near cells leaves bounded moments by scaling distance by \(D\).
Each successive distance interval of length \(1/D\) has \(O(k)\) cells with oscillation \(O(1/j')\) at distance \(j'/D\).
Summation from moment two through sixteen gives \(O_j(k)\), including the two signs together.
Every surviving term in the sixteenth moment uses at most eight indices, yielding \(O(k^8)\).
Markov's inequality at \(C_2 k^{5/8}\) costs \(O(C_2^{-16}k^{-2})\).
The protected shifts use finitely many more tests with \(k=1\).

For every retained phase in the finite range, a nonzero integer slope has density \(O(D)\) after fixing any other sample involved.
Zero slope leaves a nonidentity rotation of distance \(\gg 1/n\).
The \(O(d^{402})\) distances therefore avoid clipping at \(d^{-1000}\) with failure probability \(O(d^{403-1000})\).
In a moving row the count \(O(Dv+b)\) follows from the lengths of the preimage intervals and their \(O(b)\) endpoints.
When \(m<D/40\), the near \(O(m)\) terms cost \(O(m\log d)\), and doubling shells from \(8m/D\) each cost \(O(m)\).
For larger \(m\), \(O(D\log d)\) suffices.
Both columns and reflected rows obey the same bound, including the bounded number of jointly moving entries.
The \(D/2\) conditional ranges thus have squared widths summing to \(O(Dm^2\log^2 d)\).
At \(d^{3/4}m\log d\) the two tails cost at most \(2\exp(-c\sqrt d)\) per test, summable over \(O(d^{400})\) tests at each degree with total \(o(1)\).
Clipping increases the expectation, the direction needed in (9).

The independent comparison has primitive expectation \(D G_w\) before division by \(d\).
For a nonzero same-cell slope the first phase averaged over cells has density at most three, while the independent copy costs \(O(\log d)\) conditionally.
For \(m\le d^{1/4}\) the mean error is \(O(\eta\log d+m/(D\eta))=o(1)\) with \(\eta=\sqrt{m/D}\).
For larger \(m\) the crude \(O(\log d)\) is \(o(m)\).
At zero slope and \(n>1\), \(O(nm/D)\) per rotation suffices when \(n,m\le d^{1/4}\).
Otherwise the actual primitive sum is nonnegative, and the independent sum has absolute expectation \(O(\tau(n)\log d)=o(m\varphi(n))\) by divisor expansion.
For \(n=1,a=b\) exactly \(D\) terms disappear.
Their independent distances are at most \(\min(2,4\pi a/D)\).
This gives the gain \(D\log(D/(4\pi a))\) for \(a\le d^{1/4}\) and at most \(D\log 2\) loss otherwise, proving (10) with the stated normalization.

At the protected evaluations the fixed baseline and positive factors are nonzero.
The lower bound \(U-C_3\) for the sample makes the fixed absolute rounding error in the Vandermonde lattice arbitrarily small in relative terms.
One rounds in the residue class of \(1\) modulo \(r_0\) and preserves each sign.
The prescribed \(q_k\) leave exactly the baseline target for the first \(h\) sums in expectation.
The small changes of all \(h+r\) coordinates fit the same chart, giving exact power sums and actual signed values of the integral remainder \(U_0\).
Conditionally on the sample, every new phase of nonzero slope has bounded density by integration in a coordinate with nonzero coefficient.
The additional finite separations cost \(o(1)\), and \(\sum k^{-2}<\infty\) permits the common \(c_4\) for all reserved angles.
The three failure budgets below \(1/10\) each and the vanishing errors leave positive probability.
The constants \(C_2,C_3,c_4\) use the chart and absolute density bounds independently of \(U\).
The reserved and positive root errors are \(O_s(\tau(n)\log(2n))\) for fixed baseline data.
Since \(5/8+1/48<2/3\), one can fix \(U\) before the density to absorb these and the primitive sampling error for all \(n\).
The joint positive-root contribution is \(s\varphi(n)+2\sum_{v\mid n}\mu_{\rm ar}(n/v)\log(1-e^{-vs})\), including the interior root.
Combining with v13 leaves \(R_n(P_0)\ge8B+(15s/16)\varphi(n)\) after errors.

For comparisons with the reserved points, clipping at depth \(1000\log d\) gives variation \(O(b\log d)\) after dilation, with integrated tail \(O(d^{-1000})\).
Together with (14) of v13 this gives (11) uniformly in the chosen shift.
For the positive pair the residual variation is \(O_s(b)\) and the extracted radii give \(D(a+b)s\varphi(n)\) in both directions together.
The reserved pairs among themselves cost \(O(\log d)\) per rotation by separation.
The remaining comparisons involving positive roots lose at most \(O_s(m\varphi(n))\) before division, allowing the nonnegative primitive angular part at equal positive radii.
Thus (12) off the exceptional diagonal retains coefficients \(2\) and at least \(7s/8\) inside the parentheses, sufficient for \(3/2\) and \(s/2\) after \(D/d\to1\) and the uniform errors.
On that diagonal \(2as\) beats \(O(1+a^{2/3})\) and the target for all sufficiently large \(a\), and the omitted-term gain diverges for the finitely many smaller \(a\).

The same variation estimate at fixed depth \(E\log d\), \(E\ge1000\), bounds the clipped potential by \(O_E(\log d)\) on both sides.
At points separated as in (4) it equals the sample logarithm, and the reserved and positive roots respect both required bounds.
For the moments, the cumulative discrepancy is bounded with total mass zero.
Integration by parts and orthogonality give the squared error sum with weights \(1/k^2\) bounded by \(4\pi^2\) times the squared norm of this cumulative function.
The extra reflected roots contribute \(O(1)\) to the same bound.
Writing \(T_d=\lfloor d/\sqrt{\log d}\rfloor\), restriction to multiples \(ak\) with weights \(1/(dk)\) costs \(O(a^2 T_d/d)=o(1)\) for fixed \(a\).
The density support lies below \(T_d\) eventually, so Cauchy–Schwarz and \(D/d\to1\) give the same array \(T\) on a single choice of samples.

### Prefix, reduction, roots and finite products in v15

Through relative order \(h\), the expansion of \(\log(P_0/z^d)\) at infinity is \(-2\sum_{j=1}^h z^{-j}/j\).
Exponentiating gives the corresponding coefficients of \((1-z^{-1})^2\).
The lift on descending coefficients, division by monic \(V\), and conversion to \(1,C_1,C_2,\ldots\) are integral unitriangular operations on the relevant leading blocks.
The constant basis vector is \(1\), even in characteristic two.
The distinct protected values form a Galois-stable set of algebraic integers, so \(V\) is monic integral.
As \(g-r>h\), fixing the leading block of \(S_0\) leaves its constant free and preserves the exact power sums in both directions.

I checked [Gorodetsky–Sawin v2, §2.1, pp. 7–9](../../literature/pdf/GS20--arxiv-v2.pdf#page=7) and the [counting deduction](../literature/GS20/Yin_U001.md#prescribed-irreducibles).
For \(q=r_0,\ M=\bar V\), the group of invertible classes has size \(K=q^h\Phi(M)\) in the source notation, even with repeated factors.
Orthogonality and the principal Euler product give \(q^g/K+O(\deg M/K)\) for the principal contribution.
The nonprincipal error is bounded by \((h+r-1)q^{g/2}\).
Omitted Euler factors in an induced character have reciprocal roots of modulus one, so the estimate uses no claim that all such roots equal one.
Proper powers contribute at most \(\sum_{j\le g/2}q^j\le2q^{g/2}\).
The main term therefore dominates for every sufficiently large \(g\), uniformly in the changing leading block and with invertible residue \(1\).
The quotient \((\bar F-1)/\bar V\) agrees with the fixed block by the same divisions.
All roots of a monic polynomial integral at \(r_0\) are integral there, so a rational monic factorization would reduce with both degrees intact.

Choose \(E=2001\) and then \(A>C_{2001}+2\).
The free mesh has spacing \(r_0\ell^{-b_0}\) since \(\ell\) is a unit modulo \(r_0\).
The final constant adjustment is zero modulo \(r_0\).
The uniform change on the trace interval is \(O(d\ell^{-b_0}+\ell^{-J})=O(d^{-A-3})\) by the bounded basis and fixed \(V\).
There is no required approximation at the exterior trace.
In radians the intervals of radius \(d^{-2000}\) about the upper neutral angles are disjoint and avoid both endpoints by v14, including separation from \(1,-1\).
Their endpoints are at chord distance at least \(d^{-2001}\) from every neutral root by the chord formula.
The lower bound of v14 preserves opposite real signs at each pair of endpoints.
Each of the \(g-1\) resulting trace roots moves by at most \(2d^{-2000}\).
The unchanged sum of trace roots forces the last one to be \(2\cosh s+O(d^{-1999})>2\).
This exhausts the degree with simple roots and gives \(\sigma=s+O_s(d^{-1999})\) since \(2\sinh s>0\).

For every trace root there is a real embedding sending it inside \((-2,2)\).
The quadratic discriminant is negative there, so adjoining a lift doubles the degree to \(2g\).
Extend the embedding sending any root \(x\) of \(P\) to \(\lambda\) to a field containing \(y,\xi\).
If \(x^a=\xi y^b\), the image of \(y\) has modulus greater than one and hence equals the unique exterior root.
Injectivity and moduli force \(x=y,a=b,\xi=1\).
No root is torsion since it has an exterior conjugate.
All \(d\) images of every positive power are distinct, giving degree \(d\) and disjoint root lists at distinct powers.
For equal exponents and the identity rotation, the remaining ordered pairs count each unordered pair twice, giving the log absolute discriminant divided by \(d\).

On the box \(a,b,n\le d^{100}\) the neutral chord changes by at most \(2d^{-1900}\) from a value at least \(d^{-1000}\), giving \(O(d^{-900})\) per logarithm, also sufficient for single factors.
For unequal radii the factored ratio is at most \(e^{-s/2}\) throughout the perturbation because the exponents of the radius differ by a nonzero integer.
The extracted logarithm and the residual logarithm change by \(O_s(md^{-1999})\) each.
At equal positive radii the angular factor is fixed or omitted.
Even \(d^{102}\) terms cost \(o(1)\).
The margins from v14 are \(8B+(3s/4)\varphi(n)\) and \(6B+\tfrac32\log(2mn)+(s/2)m\varphi(n)\), sufficient for (1).

### Exact arithmetic and height

The \(Y^r\) coefficient of \(r_0\ell^{-J}V\) has valuation \(-J<-b_0\), strictly below every coefficient valuation of the rest.
The triangular lift and its integral inverse preserve the exact common denominator.
Thus \(\ell^JP\) is primitive with positive leading coefficient \(\ell^J\), since no other prime divides this coefficient and some coefficient is an \(\ell\)-unit.
The circle supremum controls every coefficient by Fourier integration, and \(\ell^J\le\ell^3 d^{2A+8}\).
Both the rational coefficient bound and the cleared integer height are polynomial for fixed data.

At a protected order the value is exactly \(\zeta^gU_0(\zeta+\zeta^{-1})\), integral and nonzero.
For every larger order both factors in \((\zeta-\eta)(\zeta-\eta^{-1})/\zeta\) are nonzero, even when the two factors coincide.
A quotient of distinct roots of unity reducing to one has pure \(\ell\)-power order, since its prime-to-\(\ell\) part would otherwise contradict the geometric sum modulo \(\ell\).
At order \(\ell^j>1\) the same sum for unit exponents gives equal valuations, totaling one by \(\Phi_{\ell^j}(1)=\ell\).
Consequently \(0\le v_\ell(V(y))\le2r/(\ell-1)\) in every extension, including at \(\ell=2\).
Since \(J-b_0=b_0+1\to\infty\), the added term at \(y\) has valuation strictly below \(-b_0\).
The exact valuation of each unprotected value is \(-J+v_\ell(V(y))<0\).
Summation over the full primitive class proves (3), independently of the sign convention for the resultant.

The primitive minimum has total logarithmic measure \(J\log\ell+\sigma\), while the monic rational normalization has measure \(\sigma\).
I checked [Smyth, pp. 322–323, (1)–(5)](../../literature/pdf/Smy08.pdf#page=1) and the [height convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization).
Every conjugate has absolute logarithmic height \((J\log\ell+\sigma)/d=O((\log d)/d)\).
This is the input for the unbounded range.

### Unbounded exponents and conductors

I checked [Wüstholz, §5, pp. 5–6](https://assets.cambridge.org/97805218/07999/excerpt/9780521807999_excerpt.pdf#page=5) against the [modified heights](../literature/Wus02/Yin_U001.md#logarithmic-form).
For \(j\le3\) the factor \(18(j+1)!\,j^{j+1}(32D')^{j+2}\log(2jD')\) is \(O(d^{10}\log(2d))\) since the field generated by \(x,y,-1\) has degree at most \(d^2\).
The modified argument heights are \(O(1)\), with principal logarithms of magnitude at most \(\pi\).
Choosing the nearest multiple of \(2\pi\) gives \(|2k|\le(a+b)v+1\le3mv\).
Combining repetitions leaves the coefficient height \(O(\log(2mv))\), since dividing by the coefficient gcd can only decrease the maximum.
The exponential of the form cannot equal one outside \(x=y,a=b\) by the embedding argument with exponents \(av,bv\).
The allowed arguments include \(-1\), and no multiplicative independence is needed.
The chord is at least \(2/\pi\) times the absolute reduced angle and at most two.
This proves the two-sided logarithmic estimate (6) with ample room in \(d^{18}\), including the single argument \(x\) with \(m=1\).

For neutral pairs with \(x\ne y\) or \(a\ne b\), \(|y^b|=1\) leaves the primitive product \(|\Phi_n(x^a/y^b)|\).
Every divisor factor is nonzero, so (6) bounds the loss by \(O(d^{18}\tau(n)\log(2mn))\) per pair.
At \(x=y,a=b\) the angular sum is \(\log\Phi_n(1)\ge0\) for \(n>1\) and absent for \(n=1\).
For unequal radii the residual product, allowing inversion of the rotations, has logarithm bounded in absolute value by \(O_s(\tau(n))\) after Möbius expansion at modulus at most \(e^{-s/2}\).
The extracted radii of the mixed pairs total \((d-2)(a+b)\sigma\varphi(n)\).
All real pairs together lose at most \(4m\sigma\varphi(n)\) in those radii, also with the omission.
The single sum extracts \(\sigma\varphi(n)\).
The ordered pair count divided by \(d\) and the single count are each at most \(d\), giving precisely the error allowance in (7).

Put \(X=mn\).
Then \(\tau(n)/(m\varphi(n))\le\tau(n)^2/X\ll X^{-9/10}\).
For \(X>d^{100}\) the relative error is \(O_s(d^{-71}\log d)\) by eventual monotonicity of \(X^{-9/10}\log(2X)\).
Also \((B+\log(2X))/(m\varphi(n))\ll (B+\log(2X))X^{-19/20}\).
The extracted main coefficient relative to \(m\varphi(n)\) is at least \((1-6/d)\sigma\), leaving the required \(s/8\).
Every triple outside the finite box has \(X>d^{100}\).
For the single sum take \(m=1\) and split at \(n\le d^{100}\) versus \(n>d^{100}\).
The pair ranges overlap, and the single ranges cover the boundary without a gap.

### Energy, consequences and limits

Both positive roots reflect to \(e^{-\sigma}\) and conjugate pairs make every reflected sum real.
The matched error at \(ak\) is \(O_s(akd^{-1999})\), including all neutral roots, so its squared norm with weights \(1/(dk)\) through \(T_d\) is \(O_s(a^2d^{-3998}T_d^2/d)=o(1)\).
Reflection commutes with powers, and \(1-e^{-2k/N}\le2T_d/N=o(1)\) on that prefix.
The bounded diagonal norms and Cauchy–Schwarz transfer v14 (5) for each fixed pair.
The limits are \(T_{aa}\ge4B\) for \(N=d\) and \((T_{aa}+T_{2a,2a}+2T_{a,2a})/2\ge2B\) for \(N=2d\).
The latter includes both cross terms.
Finitely many \(a\le J_0\) can be taken together, and the full series converges by \(|b_k|\le N\) with nonnegative terms.
No uniform moment limit in moving powers is used.

For \(b=pa\), \(p^{1+v_p(a)}\le pa\) verifies the numerical floor even at \(p=\ell\).
For \(p\) odd the sets \(\{a,2a\}\) and \(\{pa,2pa\}\) are disjoint, giving four comparisons between distinct exponents and half their sum after normalization by \(2d\).
The two comparisons at ratio \(p\) already give the floor, and distinct odd primes also give disjoint exponent sets.
In (8) the off-diagonal quotient over ordered pairs is the absolute discriminant ratio.
The nonidentity rotations give diagonal product \(q^d\prod_x|x|^{a(q-1)}=q^d\), giving the subtraction of \(\log q\).
The \(n=q\) term alone exceeds \(\log q\), with all other terms positive.
For the union the two diagonal blocks suffice after the factor \(1/2\).
A root of \(\Phi_n(z^a)\) has exact order \(j\) with \(j/(j,a)=n\), hence \(j\mid an\), and is simple by differentiation.
The single logarithm on a powered list therefore adds the corresponding \(R_j\).
At \(p\ne\ell\) the elementary symmetric coefficients are locally integral and Frobenius fixes their reductions.
For the [coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits), the integral coordinate polynomials of the powering map are the respective \(p\)-th powers modulo \(p\).
An input change divisible by \(p^u\) for \(u\ge1\) changes both the \(p\)-th powers and the remaining multiples of \(p\) by multiples of \(p^{u+1}\).
Starting at exponent \(a/p^{v_p(a)}\) gives the congruence modulo \(p^{1+v_p(a)}\) by iteration.
The real floors alone imply no global integer divisibility.

For the sequence, \(3s_{i+1}/2\le3s_i/8<s_i/2\).
On each compact measure interval choose the power cutoff first, then enlarge \(B_i\) if necessary using the finitely many compact intervals scaled by \(a,3a\), then take the degree large.
This works for each prescribed locally bounded function and gives no common height exponent as the fixed data change.
The power sums of the base list are two through \(h\), so a powered trace follows directly when its index times its exponent is at most \(h\).
One can enlarge the initial prefix before choosing the degree for any prescribed finite such tests.
Likewise the guaranteed integral evaluations concern \(P\) through \(H_0\).
The [finite band](../../claims/Yin_C_G0926_v23.md#statement) is a comparison at its own small-measure, full-degree unit hypotheses.
There is no assertion here about its deletions or a bound on each twist.
The cleared minimum costs at least \(\log\ell\) in addition to \(\sigma\), so neither alternative of the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) follows.

For the finite detection argument one may take \(C_*=32\).
For \(T=32\sqrt d\), the interval \((T/2,T]\) contains at least \(T/4-2\ge T/8\) integers prime to any fixed \(p\).
The divisor expansion in [G0147 v7](../../claims/Yin_C_G0147_v7.md#sampling) gives
\[
 \sum_{n\le T}n/\varphi(n)
 \le T\prod_p(1+1/(p(p-1)))\le eT
\]
since \(\sum_{j\ge2}1/(j(j-1))=1\).
Cauchy–Schwarz on those integers gives a totient sum at least \(T^2/(128e)>d\).
The roots of these orders remain mutually distinct upon reduction at any common prime over \(p\), by the same geometric sum argument.
If \(p\mid D_0\), minimality of the denominator makes the reduction of \(D_0Q\) nonzero even if its degree drops.
Integral evaluations force all these roots to be zeros, a contradiction.
This tests individual values.
The [prefix](../../claims/Yin_C_G0910_v7.md#cutoff) and [late block](../../claims/Yin_C_G0910_v8.md#block) concern different, degree-dependent trace tests.

### Source completeness and prior evidence

I accept the primitive character bound in GS20 and the Baker–Wüstholz theorem in Wus02 at statement scope.
I checked the imprimitive estimate, counting argument, height conversion and distance application above.
I did not re-audit the underlying Riemann hypothesis proof or the 1993 logarithmic forms proof.

For the prime product I checked [Kedlaya, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) at modulus one, \(A=3,\epsilon=1\).
Partial summation gives \(\sum_{p\le K}1/p=\log\log K+O(1)\) since the integrated error converges.
Summing \(2/p+O(p^{-2})\) proves the product bound for \(p\mid W\).
In G0219 v9 each prime contributes at most \(2N\) to \(\binom{2N}{N}\) by the valuation floor differences.
The lower bound \(4^N/(2N+1)\) gives the lower prime count and divisibility by the product of primes in \((N,2N]\) gives the upper count by dyadic summation and splitting at \(\sqrt x\).
A sufficiently large fixed interval ratio thus suffices.
These checks agree with [R1387](Yin_R_G1387_v1.md#finding) and [R1457](Yin_R_G1457_v1.md#finding).
I checked the integer congruences against [Hungerford, III.2.26, p. 132](../../literature/pdf/Hun74.pdf#page=158).
For the primitive sums I compared [R1257](Yin_R_G1257_v1.md#finding) and used R1662's recorded attribution to Tóth v2, p. 1, (1)–(2).

I checked [Taylor, Theorem 1, p. 1](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/invfn.pdf#page=1) for the square maps off the poles and [Hunter, §1.11, Theorem 1.38, p. 16](https://www.math.ucdavis.edu/~hunter/m218a_09/ch1.pdf#page=16) for indicator functions under the inverse chart transition on an open neighborhood.
I checked [Zhao, MIT 18.226, Theorem 9.1.1, p. 129](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec18-23.pdf#page=1) after scaling to unit coordinate change, and [Hoeffding, Theorem 2](../../literature/pdf/Hoe63.pdf#page=5) and [(4.12)–(4.16)](../../literature/pdf/Hoe63.pdf#page=11).
Endpoint interpolation has logarithmic second derivative at most \(1/4\) in the scaled parameter, giving the factor \(1/8\) for each conditional squared width.
Iteration uses conditional expectation, without assuming independent increments.
I accept the cited external results at their stated applications without a general proof audit.
The mathematical source support suffices.
I found no entries for Michael Taylor's inverse function notes, Yufei Zhao's concentration lectures or John Hunter's PDE notes in the [bibliography](../../literature/references.bib).
Bibliographic registration remains outside this one-file review.

I compared the earlier circle and lift checks in [R1143](Yin_R_G1143_v1.md#finding), [R1237](Yin_R_G1237_v1.md#finding) and [R1247](Yin_R_G1247_v1.md#finding).
The [finite comparisons](../../claims/Yin_C_G0910_v6.md#range) and [prescribed window](../../claims/Yin_C_G0910_v10.md#window) supply no unbounded estimate here.
The comparisons in [R1125](Yin_R_G1125_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding), [R1642](Yin_R_G1642_v1.md#finding) and [R1657](Yin_R_G1657_v1.md#finding) preserve the distinction between the numerical products and arithmetic conclusions for units.
From the energy and rotation results I use only the general list definition and elementary product calculation.
This review covers the mathematical proof, without formalization or review of subsequent versions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rational comparison](../../claims/Yin_C_G0910_v15.md#statement) | Whole statement, all fixed data and sufficiently large even degrees, signature, prefix, (1)–(3), both lists and height. |
| [Finding](#finding) | [Comparison scope](../../claims/Yin_C_G0910_v15.md#provenance) | Finite tests in earlier versions and the new mathematical inputs, without inferring novelty or an inherited assessment. |
| [Finding](#finding) | [Trace approximation](../../claims/Yin_C_G0910_v15.md#mesh) | Integral leading blocks, prescribed irreducible reduction, compatible residues, (4) and (5). |
| [Finding](#finding) | [Roots and finite comparisons](../../claims/Yin_C_G0910_v15.md#roots) | Every sign interval, last trace, irreducibility, all positive powers, exclusions, both finite margins and perturbation costs. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0910_v15.md#valuation) | Exact denominator, content, coefficient bounds and individual values at every order, including the resultant valuation. |
| [Finding](#finding) | [Unbounded range](../../claims/Yin_C_G0910_v15.md#large) | Absolute and modified heights, nonzero forms, (6)–(7), exceptional pairs, all extracted radii and uniform coverage. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0910_v15.md#energy) | Fixed multiples, reflection, damped prefix, cross terms, both cardinalities and full sums in (2). |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0910_v15.md#consequences) | Mixed and prime comparisons, (8), powered single products, local congruence, shrinking measures and arithmetic limitations. |
| [Finding](#finding) | [Finite detection](../../claims/Yin_C_G0910_v15.md#detection) | All rational polynomials of positive degree, individual evaluations, uniform prime exclusion and degree dependence. |
| [Finding](#finding) | [Product conventions](../../claims/Yin_C_G0910_v14.md#products) | Full rotation sum, ordered diagonal omission, absolute resultant and discriminant, protected trace polynomial. |
| [Finding](#finding) | [Sampling theorem](../../claims/Yin_C_G0910_v14.md#statement) | All hypotheses at four times the requested margin, (2)–(5), both separations and a common sequence. |
| [Finding](#finding) | [Reserved coordinates](../../claims/Yin_C_G0910_v14.md#coordinates) | Trace polynomials, complementary minors, simultaneous charts and projected densities. |
| [Finding](#finding) | [Signed sample](../../claims/Yin_C_G0910_v14.md#sample) | Even density, prescribed prefix, cell sizes, oscillation and variance. |
| [Finding](#finding) | [All single tests](../../claims/Yin_C_G0910_v14.md#single) | Centered moments, countable bounds, shifts, primitive error and uniform constants. |
| [Finding](#finding) | [All finite pair tests](../../claims/Yin_C_G0910_v14.md#pairs) | Clipping, no coincidences, coordinate changes, tail exponents and the lower direction in (9). |
| [Finding](#finding) | [Copy correction](../../claims/Yin_C_G0910_v14.md#same-cell) | Each slope, both size splits, all omissions, gain and normalization in (10). |
| [Finding](#finding) | [Exact interpolation](../../claims/Yin_C_G0910_v14.md#interpolation) | Choice of the margin, lattice, signed evaluations, simultaneous equations and conditional tests. |
| [Finding](#finding) | [Restored factors](../../claims/Yin_C_G0910_v14.md#margins) | Every conductor for single products, both power regimes, (11)–(12) and the finite pair margins. |
| [Finding](#finding) | [Size and moments](../../claims/Yin_C_G0910_v14.md#potential) | Upper and separated lower bounds including depth 2001, (13) and both fixed-power limits. |
| [Finding](#finding) | [Continuous definitions](../../claims/Yin_C_G0910_v13.md#notation) | Angular measure, logarithms, primitive classes and normalization. |
| [Finding](#finding) | [Continuous theorem](../../claims/Yin_C_G0910_v13.md#statement) | All fixed data, arbitrary real prefix, joint (1)–(4) and the exceptional diagonal. |
| [Finding](#finding) | [Primitive transforms](../../claims/Yin_C_G0910_v13.md#identities) | Radial limit, Fourier factors, Ramanujan sums and divisor estimates including the tail in v15. |
| [Finding](#finding) | [Matrix](../../claims/Yin_C_G0910_v13.md#matrix) | Inversion, positive definiteness, both divisibility cases, margins and the two energy tests. |
| [Finding](#finding) | [Fixed correction](../../claims/Yin_C_G0910_v13.md#linear) | Prescribed prefix, inversion, parameter order, protected values and all intersections with the dilations. |
| [Finding](#finding) | [Prime pairs](../../claims/Yin_C_G0910_v13.md#realization) | Supply, weights, cancellations, small and moving indices, transform errors and fixed limits. |
| [Finding](#finding) | [Simultaneous signs](../../claims/Yin_C_G0910_v13.md#signs) | Squared coefficients, concentration, mesh, positivity and potential bound. |
| [Finding](#finding) | [Dilated logarithms](../../claims/Yin_C_G0910_v13.md#uniform) | Normalized integral (14) for every radius, frequency and shift. |
| [Finding](#finding) | [Character bound](../literature/GS20/Yin_U001.md#hayes-characters) | Class size, orthogonality, primitive estimate and omitted Euler factors. |
| [Finding](#finding) | [Irreducible class](../literature/GS20/Yin_U001.md#prescribed-irreducibles) | Degree count with proper powers removed, fixed possibly nonsquarefree modulus and varying prefix. |
| [Finding](#finding) | [Logarithmic forms](../literature/Wus02/Yin_U001.md#logarithmic-form) | Field degree, allowable arguments, constant, logarithms and both modified heights. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive leading coefficient and absolute logarithmic normalization. |
| [Finding](#finding) | [Elementary estimates](../../claims/Yin_C_G0147_v7.md#sampling) | Character sum, divisor bound and mean reciprocal totient ratio only. |
| [Finding](#finding) | [Prime product](../../claims/Yin_C_G0147_v134.md#divisibility) | Equation (3) for the primes dividing the least common multiple. |
| [Finding](#finding) | [Prime counting](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one and exponent three only. |
| [Finding](#finding) | [Prime interval](../../claims/Yin_C_G0219_v9.md#selection) | Initial binomial argument for the fixed-ratio interval only. |
| [Finding](#finding) | [Exponential moments](../literature/Hoe63/Yin_U001.md#independent-sum) | Sign-sum attribution and endpoint bound applied conditionally. |
| [Finding](#finding) | [Circle primitives](../../claims/Yin_C_G0917_v2.md#angular) | Counting derivative and Fourier normalization only. |
| [Finding](#finding) | [Circle kernel](../../claims/Yin_C_G0910_v5.md#energy) | Coefficient signs and two real moments. |
| [Finding](#finding) | [Quadratic lift](../../claims/Yin_C_G0910_v5.md#arithmetic) | Negative discriminant at a real embedding only. |
| [Finding](#finding) | [Coefficient transfer](../../claims/Yin_C_G0910_v10.md#interpolation) | Integral triangular lift only. |
| [Finding](#finding) | [Reflected moments](../../claims/Yin_C_G0926_v18.md#energy) | Definition on arbitrary lists, smoothing and union normalization only. |
| [Finding](#finding) | [Prime floor](../../claims/Yin_C_G0911_v1.md#digits) | Numerical comparison and scope of the integral argument. |
| [Finding](#finding) | [Local powering](../../claims/Yin_C_G0904_v244.md#digits) | Coefficient reduction and contraction away from the denominator prime. |
| [Finding](#finding) | [Rotation product](../../claims/Yin_C_G0909_v2.md#rotation) | Ordered product identity before the arithmetic order index. |
| [Finding](#finding) | [Finite band](../../claims/Yin_C_G0926_v23.md#statement) | Scope of comparison for full-degree units only. |
| [Finding](#finding) | [Prior density review](Yin_R_G1662_v1.md#finding) | Exact v13 comparison after independent checks and recorded Ramanujan sum attribution. |
| [Finding](#finding) | [Prior sampling review](Yin_R_G1663_v1.md#finding) | Exact v14 comparison after independent checks and identification of the change-of-variables reference. |
