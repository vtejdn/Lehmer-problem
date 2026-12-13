---
author: Yin
---

# Independent whole-proof review of adjacent periods and zero fibers in C0917 v156

## Finding

**I recommend acceptance of (1)–(6) and the assertions about irreducible minima at their stated scopes.**
I found no mathematical gap or unresolved necessary premise.
The examples at fixed positive measure are reducible.
Divergence on the specified irreducible families is conditional on failure of the unrestricted gap.
The source qualifications below concern attribution and the matrix used in a citation.

At 2026-12-13T12:12 UTC I reached this finding as an independent Codex reviewer for Yin, the human record author.
I took no part in development or repair and received the fixed input and review assignment without proposer discussion or defense.
I examined all 269 lines of [C0917 v156](../../claims/Yin_C_G0917_v156.md#statement), 17,721 bytes, SHA-256 `76A936ABCB2CE9A76EF11E833C951267574BB7982681E60A13B2FE044AD3CC15`.
This identifies the working candidate separately from the supplied integrated base `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
I formed my findings from the candidate and the actual mathematical premises before consulting the prior project review findings.
This is a mathematical review and makes no adoption or [G0001 completion decision](../../tasks/Yin_T_G0001_v1.md#contract).

### The kernel, the largest fiber and both periods (lines 7–63 and 113–119, 177–178)

Use the closed centered cubes of [v152](../../claims/Yin_C_G0917_v152.md#statement), with every tie included.
Then \(K=TQ_n+Q_n=TQ_n-Q_n\) is compact, convex and symmetric, contains \(Q_n\) and has exactly the carries as integer points.
In particular the zero fiber is nonempty.
For real \(T\), including singular \(T\), the sum of squared minors of all sizes is \(\det(I+T^\top T)\ge e^{2n\eta_n(T)}\) by the singular values.
The \(\binom{2n}{n}\le4^n\) minors correspond to choices of \(n\) rows from the stack of \(I,T\), expanding along the identity rows.
Some absolute minor is at least \(2^{-n}e^{n\eta_n(T)}\).
Its columns of \(T\), completed by coordinate vectors outside its rows, send the centered cube into \(K\) with this minor as absolute Jacobian.
The empty minor gives the identity.

For a half-open fundamental cell \(D\) of the full sublattice \(\Lambda\) of index \(J\), the integral of \(\sum_{\ell\in\Lambda}\mathbf1_{K/2}(\ell-t)\) over \(D\) equals \(\operatorname{vol}(K)/2^n\) since the sets \(\ell-D\) tile the space.
Division by \(J\) gives the claimed positive mean.
Choose a translate with at least the mean number of lattice points.
Fix one of these points \(x_0\).
The differences \(x-x_0\) over all these points are distinct and belong to \(\Lambda\cap(K/2-K/2)=\Lambda\cap K\).
The minor estimate and the halving each cost \(2^n\), giving the denominator \(4^n J\) in (2) even if the mean is below one.
For the other direction the unit cubes about the carries have disjoint interiors inside \(TQ_n+2Q_n\).
Applying \((TT^\top+4I)^{-1/2}\) contracts the block map \([T\ \ 2I]\) to norm one, and the input radius is at most \(\sqrt{n/2}\).
The Gaussian majorant \(e^{n/2-\|x\|^2}\) bounds the ball volume by \((\pi e)^{n/2}\).
Undoing the transformation costs \(\prod_i\sqrt{4+s_i^2}\le5^{n/2}e^{n\eta_n(T)}\).

Write \((n,r)=(N,N+1)\) or \((N+1,N)\), with target \(\mathcal G_{pr}\).
Reciprocity and the two extreme coefficients give \(F_1=P\).
In the full list, symmetry gives integral \(F_a\) with constant one, and each factor contributes \(a\log^+|\beta|\), hence \(m(F_a)=a\mu\) with multiplicities.
The orthonormal cyclic characters diagonalize \(S_n\), and \(\prod_{\zeta^n=1}F_a(\zeta)=\prod_\beta(1-\beta^{an})\) has modulus \(R_{an}\).
Since \(R_{pn}>0\) implies \(R_n>0\), both \(F_1(S_n)\) and \(F_p(S_n)\) are invertible over the rationals.
The singular values of \(T_{p,n}=F_1(S_n)^{-1}F_p(S_n)\) are \(|F_p/F_1|\) on this grid, with no coprimality condition on \(p,n\).
The index of multiplication by \(F_1\) on the free coefficient group at \(pr\) is \(R_{pr}\) by its determinant.
For every additive map on the whole integer lattice, including the displayed coefficient map, the kernel has full rank and
\[
 J=|\operatorname{im}\pi|\le R_{pr}\le 2^d e^{pr\mu}.
\]
The last bound uses \(|1-\beta^{pr}|\le2\max(1,|\beta|)^{pr}\).
No surjectivity, cyclicity of the quotient, or integrality of the transfer is needed.
Writing \(Z,M\) for the corresponding counts and \(C_0=\tfrac12\log(5\pi e)\), I obtain
\[
 \eta_n-\log4-\frac{\log J}{n}
 \le\frac{\log Z}{n}\le\frac{\log M}{n}
 \le\kappa_n\le\eta_n+C_0 .
\]
An image-size argument alone would give a lower bound for the largest fiber without selecting the zero fiber.

I checked the off-grid torsion extension in [v152 (3)](../../claims/Yin_C_G0917_v152.md#grid) directly from [C147 v52 (1)](../../claims/Yin_C_G0147_v52.md#interpolation).
For \(a=1,p\), reflect each exterior base \(\beta^a\) to \(1/\overline{\beta^a}\) and call the resulting bases \(b\).
For \(L_b=\log^-|1-b^n|\) the sampled product gives
\[
 \sum_b L_b\le d\log2+na\mu ,
\]
since \(R_{an}\) is a positive integer.
This uses no information about other periods.
For mesh \(h=1/n\), the affine interpolation and centered averaging errors of each logarithmic kernel are separately at most \(200h(1+L_b)\).
Indeed, at circular distance \(\delta\) from its singular direction the modulus lies between \((1-|b|+\delta)/2\) and \(2\pi(1-|b|+\delta)\).
At most four cells per partition meet \(\delta\le h\).
After subtracting \(\log(1-|b|+h)\), the positive part is at most \(\log(4\pi)\) and the negative part at most \(\log2+\log^+(h/\delta)\), giving an absolute integral below \(6h\) per cell.
The absolute centered value at each sample is at most \(3+L_b\), using \(|1-b\zeta|\ge h|1-b^n|\) for \(1-|b|<h\) and \(|1-b\zeta|\ge1-|b|\) otherwise.
For cells of minimum distance in \([jh,(j+1)h)\), \(j\ge1\), use the second derivative bound \(16\pi^2/(jh)^2\) and Taylor error factors \(h^2/8,h^2/24\), respectively.
At most four cells per \(j\) give total cost at most \(8\pi^2h\sum_{j\ge1}j^{-2}\) for either far error.
This includes the wrapped period \(n=1\) via the near estimate.

The test \((x,y)\mapsto(y-x)_+\) has both Lipschitz weights one.
Convexity on affine segments bounds the integral by the sampled mean plus error, and convexity on centered cells bounds the sampled mean by the integral plus error.
The integral is \(H_p(P)-\mu\), including in the presence of common circle zeros on a null set.
Thus a valid error in this comparison is
\[
 E_n=200\big((p+1)\mu+2(1+\log2)d/n\big).
\]
For \(D=Z\) or \(M\) this gives
\[
 \left|\frac{\log D}{pn}-\frac{H_p(P)}p\right|
 \le\frac{E_n+\mu+\max\{C_0,\log4+(\log J)/n\}}p .
\]
Here \(d/(pn)\le1/c\) and \(r/n\le2\), proving (1) uniformly in both directions with the actual domain dimension in the denominator.
The whole count obeys the same bound.
For the reverse test \(r/n=N/(N+1)<1\), and \(p(N+2)\) never enters.
A finite target of logarithmic order at most \(Bpn(1+\mu)\) works with the added dependence on \(B\).

### What the permutation and the remainders determine (lines 68–100)

The coefficient map in (1) takes a vector to its indicated polynomial class, so is additive without any assumption that substitution descends from a quotient of the domain.
At \(N=\lceil3d/(4p)\rceil\) the two binomials at \(pN,p(N+1)\) have gcd \(z^p-1\) and least common multiple of degree \(2pN>d\).
Thus the two remainders determine a polynomial of degree at most \(d\).
For integral remainders of a rational polynomial the argument in [v155](../../claims/Yin_C_G0917_v155.md#adjacent) also gives integral coefficients.
After subtracting the first remainder and dividing by \(z^{pN}-1\), the quotient is zero or has degree below \(pN\).
Its cyclic differences at the second period are integral, with one of the final \(p\) zeros in every shift cycle modulo \(p\).
This recovery uses the prescribed scale, whereas (1) holds for every fixed \(c>0\).

For (3) the assumption \((p,n)=1\) makes \(\sigma_p\) an automorphism on the integral ring and permutes the frequencies.
For each base the product over \(\omega^p=1\) gives \(1-\beta^pz^p\).
In \(C_p=\prod_{\omega^p=1,\ \omega\ne1}F_1(\omega z)\) the factors have algebraic integer coefficients and the cyclotomic Galois group permutes them, giving integral coefficients.
In the rational algebra both \(A\) and \(\sigma_p(A)\) are invertible, so \(\sigma_p(T)=C_p A/\sigma_p(A)\).
Permutation preserves the signed determinant of \(A\), hence the ratio has determinant one and the absolute determinant of \(C_p\) is \(R_{pn}/R_n\).
Integrality of the ratio would imply \(A\mathcal R_n\subseteq\sigma_p(A)\mathcal R_n\).
The equal finite indices force equality, which conversely gives integral multipliers in both directions and they are inverse by rational cancellation.
The zero mean of the log difference follows from the same permutation.

In [v153](../../claims/Yin_C_G0917_v153.md#construction) the trace grid consists of \(2\) and seventeen distinct nonidentity inverse-pair traces.
The trace polynomial \(b(z+z^{-1})=z^{-6}\Phi_{42}(z)\) is nonzero there since no 35th root has order 42.
The negative remainder of \(b^k\) modulo the monic grid polynomial \(V\) has value \(-1\) at \(2\).
The endpoint sign and the simple interior roots give eighteen interior trace roots for large lift parameter, with the remaining root tending to \(+\infty\) by the trace sum.
At each bounded root \(y\) of the lift with remainder \(R\) and parameter \(L\), \(0<|V(y)|=|R(y)|/(L-y)<1\) for large \(L\).
Any nonconstant monic integral factor supported there would have a nonzero integral resultant of modulus below one with \(V\).
Thus the trace polynomial of degree 19 is irreducible, and an interior embedding makes the quadratic discriminant negative.
This validates the degree-38 family.
On the 35-grid the monomial and sign have modulus one and \(\Phi_{42}=u(z^7)/u(z)\) is nonzero for \(u=\Phi_6\).
On the fifth roots the two nontrivial inverse pairs have \(|u|=\varphi^{\pm2}\) since \(t=z+z^{-1}\) solves \(t^2+t-1=0\) and \(|u|=|t-1|\).
Seventh powering exchanges the pairs.
Thus four points contribute \(8k\log\varphi\) each to the absolute difference and one contributes zero, giving \(32k\log\varphi/5\).
These examples have unbounded measure as \(k\) grows, already by \(\varphi^{4k}\le2^{38}e^\mu\).

For the quadratic \(P_0\), the two real roots have moduli different from one.
The trace recursion gives \(2,3,7,18,47,123\), so \(R_5=121\) and \(R_{10}=123^2-4=121\cdot125\).
Modulo 11, \(5^2=3,\ 5^5=1\), while \(P_0(5)=11,\ P_0(3)=1,\ F_2(5)=-9\) over the integers.
Evaluation therefore separates the ideals and rules out any integral \(T\) with \(P_0 T=F_2\).
As a check, exact rational elimination gave the multiplier with ascending coefficients \((31,8,4,4,8)/11\).
Multiplication by \(P_0\) modulo \(z^5-1\) gives \((1,-7,1,0,0)\).

### Both squarefree constructions (lines 102–167 and 198–216)

The initial case uses \(\mathcal J=\{1\}\).
In the extended case each \(t>1\) is a prime outside \(\mathcal P\).
Choose distinct odd primes \(a,b\) above both sets and then use [Sut21, Theorem 18.1, p. 1](../literature/Sut21/Yin_U001.md#sut21-u001) at the fixed reduced class \(1\bmod M\), where \(M=4ab\prod_{p\in\mathcal P}p^2\).
This supplies as many distinct larger primes as needed for every finite choice of the parameters.
For \(m=abq\ell\) the orders from \(\Phi_m(z^t)\) are \(m\) and, when \(t>1\), \(tm\), by the order formula for powering.
All zeros are simple, the prime \(\ell\) distinguishes the orders of this factor from those of every other factor, and no root meets \(P_0\).
The factors are monic integral reciprocal with constant one and measure zero, leaving exactly \(\mu_0=\log\lambda\).

Each added degree \(t(a-1)(b-1)(q-1)(\ell-1)\) is divisible by \(M\).
For every \(p\in\mathcal P\), \(3(d-2)/(4p)\) is an integer multiple of \(abp\), and \(0<3/(2p)<1\).
Thus \(N_p\equiv1\bmod abp\) at the final degree, and \(N_p+1\equiv2\bmod abp\).
All four periods are prime to \(ab\).
The second period is even for \(p=2\), which is allowed for the estimates.

For any grid of order prime to \(ab\), \(u=\Phi_{ab}\) has value one at one and product one on the rest by the permutations by \(a,b,ab\) in its binomial formula.
Every substitution \(z^i\) gives a divisor grid with equal fiber sizes, so \(u(z^i)\) has determinant one and an integral inverse.
Twice separating primitive preimages gives
\[
 \Phi_{abq\ell}(z^t)=
 \frac{u(z^{tq\ell})u(z^t)}{u(z^{tq})u(z^{t\ell})}.
\]
This proves the unit claim even when \(q,\ell,t\) divide a tested period.
The ideal equality identifies the natural projections from the same coefficient ring at each dimension.
It does not identify the remainders themselves or compare quotient orders at different dimensions.

For the \(p\)-th power list, all orders indexed by \(q\ne p\) are coprime to \(p\).
For \(q=p\) put \(v=\Phi_{ab\ell}(z^t)\).
Its roots have orders prime to \(p\), and each has one preimage in the same list and \(p-1\) of order multiplied by \(p\).
Hence the added factor is \(v(z^p)/v(z)\) and its full power polynomial is \(v^{p-1}\).
This gives (5) with every occurrence, including the substituted factors.
For \(p=2\) each new powered order remains distinguished by its own \(\ell\), and the two powered seed roots remain distinct off the circle.
For odd \(p\) dropping multiplicities would lose the exponent \(p-1\).
Both \(v\) and \(v(z^p)\) are units on the chosen grids by the same \(u\) formula.
Consequently \(T=T_0 U\) with \(U\) unimodular, and \(T\mathbb Z^n=T_0\mathbb Z^n\) in the rational space even if \(T_0\) is nonintegral.
The added orders themselves give vanishing resultants elsewhere.
[C147 v125 (6)](../../claims/Yin_C_G0147_v125.md#tests) provides historical comparison only.
The argument here treats the quadratic seed and moving periods directly.

### Harmonics, growth and linked corrections (lines 167–248)

With \(\widehat f(i)=\int z^{-i}f\,d\nu\), a linear factor contributes \(-b^i/(2i)\) after reflection of its base to \(b\), by the power series and its square-summable boundary limit.
The primitive \(ab\ell\) sum is \((-1)^3=-1\) by inclusion and exclusion.
Thus each \(t=1\) contributes \(1/2\) for \(\log|v|\) at frequency one.
The substitutions with \(t>1\) and every \(v(z^p)\) give zero there by rotation invariance.
The two reflected seed bases at power \(a\) are \(\lambda^{-a}\).
The coefficient for \(\log|F_p/F_1|\) is therefore \(pk/2+\lambda^{-1}-\lambda^{-p}\).
It is at least \(pk/2\), so \(|x_1|\ge k\) in the uncorrected list.
The identity \(2H_p=(p+1)\mu_0+\|\log|F_p/F_1|\|_1\) now gives \(H_p/p\ge k/4\).
The error above at \(c=3/4\) is absolute since \(\mu_0\) is fixed, proving (4) simultaneously, also with \(n=N+1,\ r=N\).
For \(P_0\) alone, \(|P_0|\ge1\) on the circle and \(|F_{0,p}|\le4\lambda^p\), so \(\eta_n(T_0)\le p\mu_0+\log4\).
The upper count bound for \(T_0\) contradicts (4) for large \(k\) if the two cube images agree.

Write \(G\) for the full added product and \(B\) for the product of the \(v\)'s belonging to the chosen \(p\).
With \(A=1\), the linked entries \(B(z^p)F_p\) and \(B(z)^p F_1\) are \(B^pG\) times \(F_{0,p}\) and \(P_0\), respectively.
The difference after removing that cyclotomic factor is \((3-\lambda^p-\lambda^{-p})z\).
Its measure is \(\log(\lambda^p+\lambda^{-p}-3)\le p\mu_0\), with nonzero coefficient for every prime.
The correction may depend on \(p\).
This calculation makes no claim that every corrected pair has the original quotient map.

For arbitrary allowed \(A,B\), cancellation and the constant-one convention give the signed finite binomial list \(c\) of \(A/B\), including order one.
For a list \(e\), \(-2\) times the positive log-modulus coefficients of its binomial product are \(Je\), since the coefficient of \(\log|1-z|\) at \(i>0\) is \(-1/(2i)\).
Substitution by \(p\) acts by \(D_p\).
The correction in \(X/Z\) is \(\frac{(A/B)(z)^p}{(A/B)(z^p)}\).
At indices through \(H\), the list of each \(v\) has just \(-1\) at \(t\), from the divisor \(1\) of \(ab\ell\), since each other divisor exceeds \(H\).
Thus the uncorrected product and the arbitrary correction give exactly
\[
 x_i^{(0)}=\frac{2\lambda^{-pi}-2\lambda^{-i}}{pi},\quad
 x-x^{(0)}=(I-D_p/p)Je,\quad e=c-k\mathbf1_{\mathcal J}
\]
on the truncated interval.
Higher indices cannot enter it.
One has \(\|x^{(0)}\|_\infty\le1\) and the two inverse norms are at most \(\sum_{j\ge0}p^{-j}\le2\) and \(\sum_{l\le H}1/l\le1+\log H\), by nilpotence and the Möbius coefficients \(\mu_{\rm M}(l)/l\).
This works also for \(p\le H\).
Fewer than \(s\) occupied indices leave an \(e_t=-k\).
In [v105 (1)](../../claims/Yin_C_G0917_v105.md#measure) choose the scale \(m=i\) to remove the weight at that frequency.
Hence
\[
 W_H(x)\ge\|x\|_\infty\ge k/(2(1+\log H))-1 .
\]
This covers \(s=H=1\), while the direct uncorrected estimate gives the stronger \(W_1\ge k\).

For the difference bounds set \(D=X-Z\) and \(L=m(X)+m(Z)=(p+1)\mu_0\).
The entries \(X,Z\) are integral with constant one and unequal measures \(p\mu_0,\mu_0\), so \(D\ne0\) and \(m(D)\ge0\), even if the entries share factors.
Use \(X=F_p,Z=F_1\) for the uncorrected case.
The ordinary Euler exponents of \(X/Z\) are integral by successive coefficient removal.
There are at most \(H\) occupied through \(H\), regardless of the support of \(c\).
With \(D_0\ge1\) an absolute constant in [v24 (1)](../../claims/Yin_C_G0917_v24.md#statement), this gives
\[
 h_{1/H}(X,Z)\le D_0\big(m(D)+(1+L)(1+H)^2\big).
\]
I checked that the radial proof permits arbitrary degrees and shared factors.
The common-zero atoms cost at most \(L\) by Jensen, and the difference after removing its initial monomial costs at most \(m(D)\) because the initial coefficient is a nonzero integer.
The three-value count applies after cancellation, and the dilation in that proof preserves the count of occupied indices and the endpoint mean.
In v24 (10) the choice \(B=(C_0' T(1+W))^4\) with \(T=1+t_H\) absorbs \(Th/B\) and bounds the other nonlogarithmic losses in \(W\).
The successive scaled discrepancies cost at most \(e^{1+L}(1+4h+4W_{j-1}\log2)\), leaving \(O(T^2(1+L)+T\log(2+h))\) for the logarithmic term.
Absorbing the last term preserves linear dependence on \(m(D)\).

For [v26 (2)–(4)](../../claims/Yin_C_G0917_v26.md#reflection) take \(b=p,\ N=H\), so its reflected \(c_i\) denotes the present \(x_i\) and is distinct in meaning from the correction exponent.
The radial log ratio scaled by \(-2/p\) has norm at most \(4h_{1/H}/p\) because both radial means are nonnegative.
Undoing damping through \(H\) costs at most \(\mathrm e\).
The intervals in v26 (4) have total length at most \(2L\) and upper endpoints at most \(1/H\).
Thus already coefficientwise
\[
 \|x\|_\infty\le (4\mathrm e\,h_{1/H}+2\mathrm e L)/p
 \le a_*m(D)/p+b_*(1+H)^2,
\quad
 a_*=4\mathrm e D_0,\quad
 b_*=a_*(1+3\mu_0)/2+3\mathrm e\mu_0 .
\]
No integrality of the Euler exponents of a \(p\)-th root is needed.
Valid choices are \(c_1=1/a_*,\ C_1=4b_*/a_*\) at \(H=1\), and \(c_2=1/(2a_*),\ C_2=(1+b_*)/a_*\) in (6).
They are independent of degrees, prime sets, correction multiplicities and support locations.
Choosing \(k\) after \(H\) with the stated ratio tending to infinity makes the positive term dominate the quadratic loss.

### What follows for genuine minima (lines 250–269)

A reciprocal nontorsion irreducible unit minimum has \(\mu>0\) by [Kronecker's characterization](../literature/Smy08/Yin_U001.md#smy08-height-normalization).
Inversion pairs the roots without fixed points, giving even degree and constant one.
The full \(F_p\) is monic of the same degree and has no zero at zero or at a root of unity.
Repetition under powering is harmless.
A common root would force \(P\mid F_p\) by irreducibility, hence equality, contrary to \(p\mu\ne\mu\).
All periods are admissible.

With bounded \(\mu\), (1) converts either bounded normalized count into bounded \(H_p/p\).
For one prime per input from a fixed finite set this bounds \(H_p\) itself.
Consequently [C147 v200 (1)–(2)](../../claims/Yin_C_G0147_v200.md#removal) applies with nontorsion parts \(F_p,P\) and both cyclotomic products one.
It bounds the two separate log norms.
I checked the following features of this implication.

* In [C147 v199](../../claims/Yin_C_G0147_v199.md#height) the common outer denominator gives coefficient energy at most two and integer separation \(e^{-H_p}\).
  The shift-size bound is chosen before the smaller cutoff in each band.
  A band of small energy gives strict entropy loss for the rounded list, and restoring the discarded coefficients costs less than half the separation in addition to the quarter used for rounding.
  This yields an exact integral presentation of bounded length without a degree bound.
* In [C147 v154](../../claims/Yin_C_G0147_v154.md#descent) the multivariate residuals are coprime before specialization.
  A common nontorsion root after specialization gives a point on an algebraic component of codimension at least two.
  [BMZ07, Theorem 4.1](../../claims/Yin_C_G0345_v236.md#source) with trivial twists gives a bounded nonzero character relation, hence an exact integral relation on the exponents by nontorsion.
  Restricting both original forms by its primitive reduction lowers the lattice rank with finitely many choices per node.
  The terminal bounded-length residuals have no common nontorsion root.
  The multiplicity differences then recover the two parts individually, and division by nonzero integral leading coefficients cannot increase length.
* For [C147 v126](../../claims/Yin_C_G0147_v126.md#torsion) the nonzero bordered determinants and [minimal rational blocks](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) give boundedly many translated root groups at fixed support.
  Intersecting the Euler derivative conditions and summing the multiplicity layers controls the entire torsion divisor by boundedly many signed rotated binomials.
  Their log norms are constant by Haar invariance.
  Subtracting these logs from the completed polynomials, whose log norms are bounded by twice the logarithm of their coefficient lengths, gives the required bound.

Conversely \(F_p(z^p)=\prod_{\omega^p=1}P(\omega z)\) gives \(\|\log|F_p|\|_1\le p\|\log|P|\|_1\) by Haar invariance.
Thus \(H_p/p\le(1+1/p)\|\log|P|\|_1\), which suffices for both counts even for unbounded \(p\).
Only the forward implication above multiplies a bounded quantity by a bounded prime.

For the conditional sequence I checked [C147 v200](../../claims/Yin_C_G0147_v200.md#window) back to the unrestricted input.
Below \(\log2\), removing zero roots and taking a positive-measure irreducible factor gives a unit since the content and the two nonzero extreme coefficients have modulus one.
[Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) to a proper power subfield lowers degree and divides the positive logarithmic measure by the index of the field generated by the norm in that subfield, since the extending embeddings have the same modulus.
It preserves units.
At termination all powers preserve degree and [Smy71, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) gives reciprocity eventually.
For the resulting shrinking minima \(F_i\), the least dyadic \(a_i\) with \(a_i m(F_i)\ge u\) gives \(u\le a_i m(F_i)<2u\) on a tail.
The full \(P_i=(F_i)_{[a_i]}\) are again degree-preserving minima.

The [dyadic limit](../../claims/Yin_C_G0147_v58.md#limit) uses increasing conductor at each fixed \(P_i\).
The positive circle sum of squares after removing the shared phase gives an input-dependent error tending to zero there, and [v56 (4)](../../claims/Yin_C_G0147_v56.md#digits) gives the floor \(v_2(a_i)\log2\) after division and passage to that limit.
One can check the divergence directly from the [full coefficient congruence](../../claims/Yin_C_G0911_v1.md#digits).
With \(G_i=(P_i)_{[2]}\) the nonzero \(G_i-P_i\) is divisible by \(2^{1+v_2(a_i)}\) coefficientwise, so
\[
 (1+v_2(a_i))\log2\le m(G_i-P_i)
 \le\log2+H_2(P_i)\le\log2+3\|\log|P_i|\|_1 ,
\]
where \(H_2\) here is the candidate's height at \(p=2\).
Since \(a_i\to\infty\) through powers of two, this forces \(\|\log|P_i|\|_1\to\infty\).

For each fixed finite nonempty prime set, a bounded subsequence of normalized zero fibers with any choices of \(p,N,\pi\) at fixed \(c\) would contradict that divergence.
This proves uniform divergence over these choices and hence for the maxima too.
For successive finite sets and finite thresholds one can take increasing indices after the threshold for each individual set.
No common rate over growing sets follows.
The examples with torsion do not meet the irreducibility or all-period requirements.
The fixed positive window also supplies no sequence with \(p\to\infty\) and \((p+1)\mu\le M_0<(\log2)/8\) as in [v111 at \(j=p\)](../../claims/Yin_C_G0917_v111.md#statement).
The required uniform estimate on genuine minima remains unresolved.

### Evidence and source limits

I compared [R1751](Yin_R_G1751_v1.md#finding) and [R1304](Yin_R_G1304_v1.md#finding) for the matrix and grid arguments, [R1752](Yin_R_G1752_v1.md#finding) for the degree-38 example, [R1543](Yin_R_G1543_v1.md#finding) and [R1545](Yin_R_G1545_v1.md#finding) for the radial and reflection estimates, and [R1474](Yin_R_G1474_v1.md#finding) for the removal and window arguments.
The proof texts before assessment in v24, v26, C147 v52 and C147 v200 match the respective reviewed digests.
I checked the actual v152 and v153 passages including the added source references, separately from the earlier byte images.
I used [v155](../../claims/Yin_C_G0917_v155.md#units) only for the indicated definitions, elementary grid argument and adjacent comparison, checked directly.
No assertion about its rational or Salem constructions is needed.
The [v111 operators](../../claims/Yin_C_G0917_v111.md#identity) are used algebraically, without applying its shrinking-measure theorem to a padded polynomial.
I found no circular use.

I used [Den09, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) and [Hay59, Part I, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) for probability arclength, total logarithmic measure and the root formula with boundary zeros.
I checked [Sut21, Lecture 18](https://math.mit.edu/classes/18.785/2021fa/LectureNotes18.pdf#page=1) for the fixed progression statement.
For the underlying Ahlfors disk estimate I used the statement and normalization check in R1543, including the radius integration up to twice the disk radius.
For the torus character theorem and the attribution of the rational block bound via Evertse I used the source checks in R1474.
I accept the external inputs at their stated application scopes without a new audit of the original proofs.

Two source details merit attention.

* For v156 lines 51–53 I recommend citing [Fuk19, §1.3, proofs of Theorems 1.3.1–1.3.2, pp. 10–11](../literature/Fuk19/readme.md#edition) for Blichfeldt's fundamental-cell argument and the use of half the body in Minkowski's theorem.
  I checked [the two proofs](https://www1.cmc.edu/pages/faculty/lenny/classes/spring_2019/m195/GNT_lecture-notes.pdf#page=14).
  They treat the unit lattice and existence of a pair or a nonzero point.
  The candidate integrates the multiplicity and retains every difference from one fixed point, proving the quantitative bound itself.
* The reviewed wording at [v152 line 41](../../claims/Yin_C_G0917_v152.md#volume) combines the stacked matrix with [Kni14, arXiv:1306.0062v3, Corollary 8, p. 16](https://arxiv.org/pdf/1306.0062#page=16).
  I checked Theorem 7 and Corollary 8 there.
  Corollary 8 gives the required sum directly with \(F=G=T\).
  Substituting \(F=G=[I\,\,T^\top]^\top\) literally into that corollary would give \(\det(2I+T^\top T)\).
  For the stack use Theorem 7 at minor size \(n\), as in the actual full-size expansion.
  The identity and the bound used in v156 are correct.

These points do not require a change in the mathematical argument.
This finding covers the fixed proof and its needed interfaces, without proof-assistant verification or a new whole-proof verdict on other versions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v156 statement](../../claims/Yin_C_G0917_v156.md#statement) | Entire fixed candidate, definitions, both assertions of (1), every additive map, uniformity, (2)–(6) and the concluding equivalence and conditional assertions. |
| [Finding](#finding) | [v156 lattice proof](../../claims/Yin_C_G0917_v156.md#fiber) | Closed carries, all real matrices, every full sublattice, the minor and translation factors, finite targets, index and both estimates. |
| [Finding](#finding) | [v156 permutation](../../claims/Yin_C_G0917_v156.md#permutation) | All of (3), integrality criterion, determinant, absolute logarithm, the degree-38 family and the quadratic calculation. |
| [Finding](#finding) | [v156 fixed measure](../../claims/Yin_C_G0917_v156.md#padding) | Construction and claims at the actual degree, all four grids, unit and quotient assertions, both directions of (4) and the prime two. |
| [Finding](#finding) | [v156 harmonic](../../claims/Yin_C_G0917_v156.md#large) | (5), full multiplicities, lattice and cube images, (4), first coefficient, both costs, cancellation and torsion limits. |
| [Finding](#finding) | [v156 support restriction](../../claims/Yin_C_G0917_v156.md#restricted) | Substitutions, squarefreeness, common periods, truncated operators, both bounds in (6) with absolute constants, growing parameters and unrestricted corrections. |
| [Finding](#finding) | [v156 minima](../../claims/Yin_C_G0917_v156.md#minima) | Full equivalence, required group and polynomial assumptions, conditional fixed windows, moving finite sets and limits. |
| [Finding](#finding) | [v152 carries](../../claims/Yin_C_G0917_v152.md#statement) | All ties, singular values, normalization and (1) for the full count. |
| [Finding](#finding) | [v152 volume](../../claims/Yin_C_G0917_v152.md#volume) | All-size minor expansion and upper ellipsoid bound, with the source qualification above. |
| [Finding](#finding) | [v152 transfer](../../claims/Yin_C_G0917_v152.md#transfer) | Full lists, cyclic characters, group indices, transfer direction and positive logarithm. |
| [Finding](#finding) | [v152 grid](../../claims/Yin_C_G0917_v152.md#grid) | Two-sided (3) including torsion off the selected grid, at either period and for the seed. |
| [Finding](#finding) | [C147 v52 kernels](../../claims/Yin_C_G0147_v52.md#interpolation) | Both absolute errors at the complete unrotated grid including one point. |
| [Finding](#finding) | [C147 v52 tests](../../claims/Yin_C_G0147_v52.md#convex) | The two convexity arguments and their arithmetic hypotheses at conductor one. |
| [Finding](#finding) | [v153 lift](../../claims/Yin_C_G0917_v153.md#lift) | Large-parameter lift at the right endpoint and the degree of the reciprocal polynomial. |
| [Finding](#finding) | [v153 grid](../../claims/Yin_C_G0917_v153.md#construction) | (3)–(4) on the 35-grid and its fifth roots. |
| [Finding](#finding) | [v153 fifth roots](../../claims/Yin_C_G0917_v153.md#explicit) | Trace values and the exchange of inverse pairs only. |
| [Finding](#finding) | [v155 conventions](../../claims/Yin_C_G0917_v155.md#statement) | Linked pair, signed correction list and normalized Fourier coefficients in (1). |
| [Finding](#finding) | [v155 units](../../claims/Yin_C_G0917_v155.md#units) | Product of the two-prime cyclotomic factor after arbitrary positive substitutions on grids prime to its order. |
| [Finding](#finding) | [v155 adjacent periods](../../claims/Yin_C_G0917_v155.md#adjacent) | Remainder recovery, additive map, target size and comparison with the largest fiber. |
| [Finding](#finding) | [C147 v125](../../claims/Yin_C_G0147_v125.md#tests) | Fixed-test comparison only. |
| [Finding](#finding) | [v111 powers](../../claims/Yin_C_G0917_v111.md#statement) | Full powers, linked correction at prime exponent and the joint restriction in (1). |
| [Finding](#finding) | [v111 operators](../../claims/Yin_C_G0917_v111.md#identity) | Divisor sums, dilation and the substituted correction. |
| [Finding](#finding) | [v105 norm](../../claims/Yin_C_G0917_v105.md#measure) | Separate scales and the coordinate lower bound. |
| [Finding](#finding) | [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Binomial representation, Fourier coefficients and Möbius inversion. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | (2)–(4), signs, exterior scale error and coefficient bound at endpoints one and H. |
| [Finding](#finding) | [v24 radial estimate](../../claims/Yin_C_G0917_v24.md#statement) | (1) for distinct integral constant-one pairs including shared factors, with ordinary Euler support. |
| [Finding](#finding) | [v24 constants](../../claims/Yin_C_G0917_v24.md#conclusion) | Dependence on the measure sum and support size after absorption. |
| [Finding](#finding) | [C147 v200 removal](../../claims/Yin_C_G0147_v200.md#removal) | Bounds for the coprime nontorsion parts with trivial corrections and full powered multiplicities. |
| [Finding](#finding) | [C147 v200 window](../../claims/Yin_C_G0147_v200.md#window) | Degree-preserving dyadic sequence and divergence of the uncorrected norm under gap failure. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#height) | Height identity and uniform short integer presentation through the collision argument. |
| [Finding](#finding) | [C147 v154](../../claims/Yin_C_G0147_v154.md#descent) | Descent through residuals without common nontorsion zeros. |
| [Finding](#finding) | [C147 v126](../../claims/Yin_C_G0147_v126.md#torsion) | Complete torsion divisor of a bounded-length integral polynomial. |
| [Finding](#finding) | [C147 v58](../../claims/Yin_C_G0147_v58.md#limit) | Doubling integral and full-degree lower bound at fixed input. |
| [Finding](#finding) | [C147 v56](../../claims/Yin_C_G0147_v56.md#digits) | Dyadic valuation floor and dependence on the conductor. |
| [Finding](#finding) | [C911 reduction](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient contraction and reduction to shrinking reciprocal units. |
| [Finding](#finding) | [C231 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Unit, degree and total measure in the existence descent. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Circle probability, total logarithm, integrability and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Jensen with boundary zeros and monomial removal. |
| [Finding](#finding) | [Sut21](../literature/Sut21/Yin_U001.md#sut21-u001) | Infinitely many primes in one reduced residue class at each fixed modulus. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Kronecker at a nonzero irreducible minimum. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity below the stated strict threshold. |
