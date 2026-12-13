---
author: Yin
---

# Independent whole-proof review of the one-prime family in C917 v174

## Finding

**I recommend acceptance of the mathematics of [C917 v174](../../claims/Yin_C_G0917_v174.md#statement) at its stated scope.**
I found no gap in (1)–(7) or unresolved premise in the argument used for them.
One rational polynomial satisfies all the numerical bounds and the stated local tests away from one prime.
All five costs in (2) are large even at the common dyadic choice with small signed energy.
The integral comparison (7) concerns a different input.
This finding makes no Claim assessment or Task decision.

At 2026-12-13T13:43 UTC I reached this finding as an independent Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received the fixed candidate and assignment without proposer discussion, defense or a prior verdict.
I checked the statement, whole proof and mathematical inputs before consulting the project review findings on the dependencies.
The reviewed working file comprises 297 lines, SHA-256 `53A13329AB09C0377EF3786A6BEE66DF85E0B60DC303FFE2E75694F6AEBFD330`.
The supplied integration base was `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the actual candidate independently of that base.

### The real input and its quantifiers

I checked [v173](../../claims/Yin_C_G0917_v173.md#statement) through line 280, SHA-256 `CAC7E946AB242FC2A99B49B9DEE4FB689F5ADEFD99F803C8C95980E67ACCBEA0`, directly as a premise.
Its conclusions must hold on one list for every sufficiently large even degree at each fixed \(X,h,H_0,r_0=2\).
A separate choice for each pair, a subsequence of degrees or a lower bound with no guarantee of reaching the required size would be insufficient.

In [v172](../../claims/Yin_C_G0917_v172.md#statement) the normalized harmonic weights give mass \(1/r\) to multiples of each fixed \(r\) in the limit.
The small-prime row bound and the two real Gram constructions give positive semidefiniteness with each diagonal entry bounded by \(O(B_X)\) before division by \(J_L\).
The medium-prime sign mean has magnitude \(\asymp X^{-1/3}\) because the prime count is \(O(X^{2/3})\).
One absolute choice of the diagonal coefficient thus suffices both for the phase densities and for the large-prime error \(\log^2 H/B\le sY/64\) in that notation.
The unscaled diagonal adds \(J_{\lfloor X^8/a\rfloor}\), giving \(C_X-\log a+O(X^{-3})\) on the approximation square after \(L\) is chosen.
The off-diagonal entries there are \(O(\log X)\), giving separation \(\gg B_X\) through \(X\).

I checked the primitive differences including the loss of the mixed table value and the additional negative increment at medium-prime level four.
The latter costs at most \(3\log p\) with \(mn\ge p^4>X^{4/3}\).
A missing positive table value above \(H\) costs at most \(2X\log H/H<1/64\) relative to \(sm\varphi(n)\) eventually.
Two differing medium primes give zero, and at least three force \(m>X^{2/3}\), absorbing \(B X^{-1}\tau_{\rm div}(n)\).
The large-prime cross terms cancel for \(n>1\).
The finite accuracy loss and the tail \(XB_X(mn)^{-9/10}\) beyond \(K\) fit the remaining allowance in \(1/4\).
The excluded untwisted diagonal is handled in the sampling step.

The [finite linear correction](../../claims/Yin_C_G0910_v13.md#linear) uses the fixed prefix and protected evaluations before the degree grows.
It permits the independent cutoff used in v173.
The distinct prime labels exceed all cofactors and the support of the correction.
Each opposite pair cancels linearly at protected angles and contributes its assigned outer product divided by \(T_*\) in (4) of v173.
For \(a,b<R\) a label in either frequency must divide the common multiplier, giving (5).
For a power at least \(R\) dividing \(ip\) with \(i\le L<R\), the label must divide that power, and two labels would have product exceeding \(ip\) for large \(R\).
This gives the \(O(D^{1/2})\) quadratic error before the divisor sum and \(O(D^{3/4})\) linear error.
Both become negligible after the stated divisions at \(mn\ge R\) and \(n\ge R\), respectively.

The sign estimates use squared coefficient sums \(O(DR)\) and \(O(D/R)\).
With \(R=\kappa D/\log D\), small fixed \(\kappa\) and then large fixed \(C'\) suffice on the \(D^5\) mesh.
The derivative error is \(O(D^{-2})\).
The \(L^2\) lower bound for each \(Z_{ab}\) uses \(k\le LQ_*R\) and the separated quadratic array.
The fourth moment bound follows by pairing independent signs, with the two primes of each pair sharing one sign.
A union bound over the fixed pairs and Hölder give \(\|Z_{ab}\|_1\gg_{X,h,H_0,r_0}\sqrt{\log D}\) for all these pairs at once.

I checked the use of [C910 v14](../../claims/Yin_C_G0910_v14.md#sample) with this changed density.
Its cell lengths, moment errors and independent choices use only the uniform density bounds.
The sixteenth moment gives a summable \(O(k^{-2})\) failure bound after the \(k^{5/8}\) threshold, and \(5/8+1/48<2/3\) permits the fixed single-sum allowance.
At most \(O(d^{402})\) distances with phase densities \(O(D)\) allow clipping at \(-1000\log d\) to be removed simultaneously.
For zero slopes the retained distances come from nonidentity rotations.
The \(O(m\log d)\) change per cell gives exponentially small failure in \(\sqrt d\) at the stated deviation.
For nonzero slopes the same-cell split at \(\sqrt{m/D}\) gives \(o(1)\) per averaged term through \(m\le d^{1/4}\), and \(O(\log d)=o(m)\) above it.
For zero slopes at \(n>1\) the small range uses \(O(nm/D)\) per rotation and the other range uses \(O(\tau_{\rm div}(n)\log d)=o(m\varphi(n))\) for the independent sum.
Only \(a=b,n=1\) omits the \(D\) diagonal terms, giving the required gain \(\log(D/(4\pi a))\) inside the factor \(D/d\) at small powers.

Clearing the \(r\) distinct poles in the coordinate differential gives degree at most \(h+r-1\) against \(h+r\) distinct zeros.
Every complementary minor is therefore nonzero, and each map from the free coordinates to a pair of reserved coordinates has Jacobian bounded away from zero on the compact chart.
The lattice error in evaluations is bounded independently of the sample, so the protected lower margin permits the logarithms to be adjusted with signs preserved.
The conditional separation estimates and exact prefix can therefore hold together.
The normalized integral error \(O(D^{-1/4}\log D)\) controls interactions with the additional roots.
The extracted \((a+b)s\varphi(n)\) leaves the margin \(sm\varphi(n)/2\) off the untwisted diagonal.
On that diagonal \(2as\) absorbs \(O(1+a^{2/3})\) at large powers, and the gain handles the finitely many smaller powers.
For \(a\le X\) the sharper upper bound for the deficit divided by \(d\) is \(T_{aa}+\log(4\pi a)-2as+o(1)\), with an absolute \(O(B_X)\) bound after the degree threshold.
Clipped variation gives the circle size bounds for fixed \(E=2001\).
The bounded cumulative cell discrepancy gives the square sum (10) of v173, so the absolute logarithm survives sampling with bounded \(L^2\) error at these fixed powers.
Its positive integral uses the mean \((b-a)s\).
This verifies the simultaneous margins used below.

### The prime, irreducibility and finite separations

The prescribed power sums agree with those of \(z^{d-2}(z-1)^2\) through \(h\), fixing the first \(h\) coefficients after the leading one by the logarithmic expansion at infinity.
The lift from the trace variable, division by monic \(V\) and passage to \(1,C_1,\ldots\) are triangular with integral inverse on the corresponding leading coefficients.
The condition \(g-r>h\) leaves the correction below that prefix.
For \(H_0=1\) there is still one protected trace, and repeated factors of \(\bar V\) in characteristic two also cause no restriction on residue one.

I checked [GS20 v2, §2.1, pp. 7–9](../../literature/pdf/GS20--arxiv-v2.pdf#page=7) and the [class count](../literature/GS20/Yin_U001.md#prescribed-irreducibles).
For \(q=2\) the main term for \(g\) times the irreducible count is \(2^g/(2^h\Phi(\bar V))\).
The principal missing terms cost at most \(r\), proper powers at most \(2\cdot 2^{g/2}\) and the nonprincipal character error at most \((h+r-1)2^{g/2}\).
Omitted Euler factors in an induced character have reciprocal roots of modulus one, sufficient for (2.9) even if they differ from one.
The fixed data give positivity uniformly over the varying prefix in every sufficiently large degree.

The binomial bounds in [C219 v9](../../claims/Yin_C_G0219_v9.md#selection) give upper and lower prime counts of order \(Y/\log Y\), hence a fixed interval factor \(Q_*\) with at least a constant multiple of \(Y/\log Y\) primes in \((Y,Q_*Y]\) for large \(Y\).
Taking \(A>C_{2001}+2\) positive and then \(B>\max(B_*,A+5,1)\) fixes the exponents before choosing \(d\).
The interval at \(d^B\) gives \(\ell>\max(2,X)\) eventually and the ceiling in C910 v15 equals one.
The mesh \(2/\ell\) realizes every required reduction with error at most \(1/\ell\) per free coefficient.
Thus the error on \([-2,2]\) is at most \(\|V\|_\infty(2(g+1)/\ell+2/\ell^3)\le d^{-A}\) eventually.
Reduction at two preserves the degree of every monic factor because its roots are integral there.
It proves irreducibility of \(F\).
The \(Y^r\) term of \(2V/\ell^3\) has valuation \(-3\) against all others at least \(-1\).
The inverse integral triangular change preserves the exact denominator, and \(\ell^3P\) has content one.

For the \(g-1\) upper angles, the separations from each other, their conjugates and \(\pm1\) dominate the radii \(d^{-2000}\).
The endpoint chord to the central root is at least \(2d^{-2000}/\pi\), and all other distances exceed \(d^{-2001}\) as well.
Hence the sign changes persist by v173 (3).
The first trace coefficient fixes the leftover real trace at \(2\cosh s+O(d^{-1999})>2\), giving \(\mu=s+O_s(d^{-1999})\) and the strict \(1/d\) tolerance.
There is an embedding of the trace field at an interior root because \(F\) is irreducible and \(g\ge2\).
A square cannot be negative there, so the quadratic lift doubles the degree.
In a common normal extension the image of \(x\) can be the unique exterior root.
Then \(x^a=\xi y^b\) forces the same image for \(y\), hence \(x=y\), \(a=b\) and \(\xi=1\).
This also excludes torsion and proves injectivity for every power.
Reciprocity and the unit product in even degree justify both expressions for \(F_a\).

For \(a,b,n\le d^{100}\) the powered circle chords change by at most \(2d^{-1900}\) from at least \(d^{-1000}\), including retained same-index comparisons.
The analogous single distances have the same log error bound \(O(d^{-900})\).
Unequal radii retain ratio at most \(e^{-s/2}\) in the smaller-to-larger order, since any nonzero exponent difference in the radii has magnitude at least one.
Factoring out the larger radius gives error \(O_s(md^{-1999})\) in the logarithm.
At equal real radii the angular term is unchanged or omitted.
Even before normalization the error is \(O(d^{-798})+O_s(d^{-1797})\) by the \(d^{102}\) count.
This preserves the margins from \(2+3s\varphi(n)/4\) and \(b_{a,b}(n)+sm\varphi(n)/2\) down to (1), and preserves the bound for \(D_{F_a}^+\) by the ordered diagonal product.

### Uniform continuation and the full boundary series

The upper endpoint \(\ell\le Q_*d^B\) gives height \((3\log\ell+\mu)/d=O_B(\log d/d)\) for every conjugate.
Here the primitive leading coefficient is essential.
For \(z=x^a/y^b\) on the circle outside the equal-index equal-exponent case, the embedding test applied at \(av,bv\) gives \(z^v\ne1\) for every \(v\ge1\).
The reduced angle uses \(|2j|\le(a+b)v+1\le3mv\).
In [Wus02, §5, pp. 5–6](../literature/Wus02/Yin_U001.md#logarithmic-form) the at most three arguments, including \(-1\) when needed, have bounded modified heights and joint degree \(D'\le d^2\).
Combining repetitions and deleting zero coefficients leaves a nonzero form of modified coefficient height \(O(\log(2mv))\).
The degree factor is \(O(d^{10}\log(2d))\).
The chord is at least \(2/\pi\) times the absolute reduced angle and at most two, giving the stated \(d^{18}\) allowance, also for the single-root form at \(m=1\).

Möbius expansion costs one such bound per divisor after the primitive product is taken.
Equal-index equal-exponent terms give \(\log\Phi_n(1)\ge0\) at \(n>1\) and are omitted at \(n=1\).
Unequal radii cost \(O_s(\tau_{\rm div}(n))\) after extraction, including when the rotations are inverted.
Mixed real and circle pairs extract \((d-2)(a+b)\mu\varphi(n)\) and the four real pairs lose at most \(4m\mu\varphi(n)\).
After division by \(d\), the radial coefficient of \(\varphi(n)\) is at least \((1-6/d)m\mu\), and the error is at most \(d\) times the uniform bound per pair.
The single sum has no division and extracts \(\mu\varphi(n)\).
For \(z_0=mn>d^{100}\), \(\tau_{\rm div}(n)/\varphi(n)\ll n^{-9/10}\) gives normalized error \(O(d^{19}z_0^{-9/10}\log(2z_0))=O(d^{-71}\log d)\) with fixed data.
Every table entry is at most \(\log z_0\), also negligible after division by \(m\varphi(n)\).
This includes \(n=1\) and unbounded \(m\).
For \(R_n\) use \(m=1\) and \(n>d^{100}\), where \(1/\varphi(n)=o(1)\).
Since \(s\) is fixed and positive in this step, the \(s/4\) constants follow uniformly.
The complementary product range lies within the finite box.

Reflection commutes with powering and both real roots reflect to \(e^{-\mu}\).
With displacement bounded by \(\delta_d=O_s(d^{-1999})\), the split at \(1/(a\delta_d)\) costs \(O(a\delta_d)\) on each side in the squared series before the \(d^2\) factor.
Thus the whole squared error is \(O_s(Xd^{-1997})\), uniformly for the fixed power list.
The boundary Fourier expansions hold in \(L^2\) even at circle zeros by square summability and almost everywhere radial convergence.
The means change by \(a(\mu-s)\).
Taking a difference and then a positive part costs at most the two \(L^2\) errors in the integral.
The growing lower bound of v173 can exceed \(2X^2\) simultaneously before this \(o(1)\) loss.
No estimate on a finite prefix alone would justify this passage.

### Discriminants, signed energy and all five costs

For each \(a\ge1,v\ge2\), the product over nonidentity \(v\)-th rotations gives the ratio of powered differences on distinct indices and contributes \(v^d\) in absolute value on the diagonal.
There is no square-root factor because the pairs are ordered.
Summing the diagonal table over nontrivial divisors gives \(\log v\), while the totients sum to \(v-1\).
This gives (5) with \(sa(v-1)/4\).
For \(j=p^u\le X\) and \(k=j/p\), set \(P_1=F_k,\ Q_1=F_j\) here, with \(q=j\).
They are simple, real, coprime, monic reciprocal of the same degree with constant one.
At \(n=1\) the mixed floor is \((1+v_p(k))\log p=\log j\), also for \(u=1\).
Consequently \(\tau/d\ge sj/4\), \(D_{Q_1}\le D_{P_1}\) by (5) at \(a=k,v=p\), and \(M=(k+j)\mu\le3\) eventually.
These are real inequalities, independent of any global order index.

For a simple list the diagonal of the reflected energy at \(1/d\) costs at most \(-d\log(1-e^{-1/d})\).
The off-diagonal distance comparison gives the other terms \(2(d-1)m(F_a)+(d-1)/2-\log|\operatorname{disc}F_a|\).
This proves the individual \(O(dB_X)\) bound without needing a nonzero integer discriminant.
In particular \(E_-(2j/d)\le E_-(1/d)\le2E_{P_1}(1/d)+2E_{Q_1}(1/d)\).
The earlier depth \(1/d\) is available when applying v170 at \(r=1/(2d)\).

I checked the analytic and matrix steps behind [v170 (2)–(4)](../../claims/Yin_C_G0917_v170.md#statement).
For the damped reflected quotient, [v87 (5)](../../claims/Yin_C_G0917_v87.md#smooth) applies at \(p=\log|g|,q=0,N=d\).
The compressions of the positive contraction give a nonincreasing determinant and the commutator trace gives twice the real Fourier pairing in its log limit.
Completing the square in the pairing bounds the finite graph error below by \(-\mathcal D(p)/4=-E_-(2r)/8\).
Exterior norms allow removal of damping by the maximum principle.
The centered log changes of the \(2d\) factors cost at most \(dr\) in the positive integral, and reflection costs at most \(M\) there and \(dM\) on the triangular matrix.
The [two contractive multipliers](../../claims/Yin_C_G0917_v86.md#outer) give the other direction with boundary poles allowed.
These estimates retain coefficient one on \(dt_R\).

The two triangular blocks give \(H_-=-A^{-1}H_+A^{-t}\), \(A^{-1}=KH_+^{-1}\) and \(A=-K^tH_-^{-1}\).
The absolute determinants of the three forms are \(e^\tau\) by evaluation and the reversal identity.
The first \(d\) columns at length \(2d\) for \(1/R\), multiplied on the right by \(A\), have blocks \(I,-qKJ\) with reversal \(J\).
The [single interval estimate](../../claims/Yin_C_G0917_v147.md#columns) bounds \(\Lambda(K)\) by \(2dM+rd^2+E_-(2r)/2\).
Indeed the damping loss is \(rd^2\), and the extended Gram determinant uses a zero-free analytic factor of constant one with positive-index Fourier coefficients of the log weight equal to those of the analytic logarithm.
The logarithm of volume is half that of the determinant.
Since \(\Lambda(K^{-1})=\Lambda(K)-\tau\le\Lambda(K)\) and \(\Lambda(A^{-1})=\Lambda(A)\), both inverse expansions differ from \(dt_R\) by \(O(dB_X)\).

For the normalized evaluation matrix \(U\) of \(F_k\), \(2\Lambda(U)\le c=2(d-1)k\mu+d\log2\) by the augmented row bound.
With \(D=\operatorname{diag}(dw_x/j)\), the two products \(H_+=U^tDU\) and \(D^{-1}=UH_+^{-1}U^t\) give
\[
 W^--c\le\Lambda(H_+^{-1})\le W^-+D_{F_k}+c,\qquad
 W^+-\tau=W^-+D_{F_k}.
\]
The product of derivative moduli is the absolute discriminant.
Its deficit can be negative, but \(D_{F_k}\ge-2(d-1)k\mu\) by the Vandermonde row bound.
Thus both residue costs are \(dt_R+O(dB_X)\).
For \(S\) inversion permutes the evaluation rows and the extra \(1/x\) in each weight costs at most \(2k\mu\) in either sum of parts.
Also \(0\le\Pi-\Lambda(S^{-1})\le(d/2)\log2\) by the skew eigenvalue pairs.
This verifies [v171 (2)](../../claims/Yin_C_G0917_v171.md#cost) here and gives the same estimate for \(\Pi\).

All errors in these five comparisons are absolute multiples of \(dB_X\) after the threshold.
Since \(t_R\ge X^2\) and \(B_X=o(X^2)\), their common lower bound is \(dX^2/2\).
Real skew principal determinants are nonnegative and odd ones vanish.
Among \(2^d\) terms one has logarithm at least \(\tau+dX^2/2-d\log2>\max(0,\tau)\), excluding both endpoints.
This quantifies the failure of control relative to the full determinant.

Along the stated choices \(d\ge X^2\) gives \(\mu X=1+O(X/d)\to1\).
Dividing by \(dj\) gives at least \(X/2\) for each cost and at most \(O(B_X/j)\) for the energy.
The latter tends to zero under the specified growth condition, with no such conclusion for fixed \(j\).
The largest dyadic at most \(2M_0/(3\mu)\) exceeds half that endpoint and eventually lies in \([2,X]\), since \(2M_0/3<1\).
This tests both [v148 upper estimates](../../claims/Yin_C_G0917_v148.md#criterion) on the same inputs.

### Local arithmetic and the missing prime

At every \(t\ne\ell\), monicity and constant one make the roots units locally.
The first \(d\) powers starting at zero of each powered generator form a basis over \(\mathbb Q_t\) after scalar extension, even if the algebra splits.
The monic relations give the corresponding \(\mathbb Z_t\)-bases.
For \(a\mid b\) the inclusion determinant has valuation half the difference of the discriminant valuations by evaluation at all embeddings.
Composition adds these valuations with the intermediate generator as base.
This is the local change-of-basis calculation of [C231 v1](../../claims/Yin_C_G0231_v1.md#powered-order-index).

Over \(\mathbb Z_p\) the universal coefficient map has coordinates \(c_i^p+pG_i(c)\) with integral \(G_i\).
It fixes residues and improves each positive congruence precision by one, including at two.
Starting with \(F_1\) thus gives \(F_j\equiv F_k\bmod p^u\) at \(p\ne\ell\).
At the other allowed primes \(j\) is a unit.
Both quotients have their Taylor coefficients of positive degree in \(j\mathbb Z_t\).
The triangular changes and the second basis \(z^{-l-1}\), obtained by reversal and multiplication by the unit \(z^{-d}\), give integral \(H_\pm,K,S\) with common local Smith invariants.
Starting at the part of \(a\) coprime to \(p\) and telescoping the same congruences gives the mixed divisor \(p^{d(1+v_p(a))}\) for \(b/a=p^u,n=1\) locally away from \(\ell\).
For \(n=p^v\), each evaluation at a primitive twist contributes a factor \(1-\xi\) in the mixed case, giving \(p^d\) on multiplication.
The equal-power diagonal contributes \(\Phi_n(1)^d\) up to a unit.
At places away from the specified divisor prime only integrality is needed.

At protected orders \(P(\zeta)=\zeta^g U_0(\zeta+\zeta^{-1})\) is an algebraic integer.
Above \(H_0\) neither torsion difference in each trace factor vanishes, also for the repeated difference at a trace endpoint.
A nonzero valuation requires a nontrivial \(\ell\)-power quotient, and the valuation is \(1/\varphi(\ell^i)\) for order \(\ell^i\) by the geometric sum and the product at one.
Thus the correction has valuation \(-3+v_\ell(V(y))\le-3+2r/(\ell-1)<-1\), strictly below those of the other summands, giving (6) even for \(\ell\mid n\).
The actual denominator forces \(u_*>0\) and reciprocity gives \(1\le r_*\le d/2\).
In [v149 (1)](../../claims/Yin_C_G0917_v149.md#unique) the coefficient at \(r_*\) has a unique minimal product, and any positive denominator-series index costs at least \((j-k)u_*\) extra.
All indices above \(r_*\) have strict inequality against the linear valuation bound.
Only the reversing permutation uses index \(r_*\) throughout at mean index \(r_*\).
This gives \(-jr_*^2u_*\) for the raw determinant and the same for the divided one since \(v_\ell(j)=0\).
The local tests can therefore hold through any prescribed fixed polynomial cutoff in \(d\) while global integrality fails.
Clearing denominators gives measure \(3\log\ell+\mu\).

### Scope of the discriminant comparison

I checked [Mat96, pp. 416–417](../../literature/pdf/Mat96.pdf#page=2) and [Smy08, p. 336](../../literature/pdf/Smy08.pdf#page=15).
Use the absolute polynomial discriminant and the actual parameter \(\delta=d/|\operatorname{disc}P_*|^{1/d}\), so \(\log\delta=D_{P_*}/d\).
The inverse scale of (34) is the large-\(\log\delta\) scale, since for \(y\asymp X^{1/3}\log X\) one has \((\log y/y)^3\asymp X^{-1}\).
The direct proof avoids any inference about a bounded parameter from the existential cutoff alone.

For the integral minimum in (7), positive measure excludes zero and torsion, and the degree condition gives distinct conjugates within each selected block.
A coincidence across distinct powers would force torsion by iterating a Galois automorphism of finite order.
The [finite formula](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) permits any distinct selected primes here.
Each powered discriminant contributes the base discriminant times an integer square, each mixed base resultant is divisible by \(p^d\), and the other resultants are nonzero integers.
The divided derivatives give discriminant exponent \(k^2+S\) and prime exponent \(2dk\) in the squared determinant.
Comparing with the row bound in (5) of Mat96 and dividing by \(d\) yields precisely the displayed rearrangement in v174, with \(-\log(k+S)\) outside the fraction.

The interval at \(T\) supplies \(\lfloor c X^{2/3}\rfloor\) primes for small fixed \(c>0\).
The floor bounds give \(2kf(S)\ge(c/3)X\log X\).
For large \(X\) the two upper bounds \(2cX^{2/3}\) and \(2Q_*c X^{4/3}\log X\) absorb \(k\) in the respective factors.
The subtraction therefore costs at most \(8Q_*c^2 X\log X\), strictly below \((c/6)X\log X\) for \(c<1/(48Q_*)\).
After division the surviving term is at least \(cB_X/(6(1+c))\) before the \(O(\log X)\) loss.
This proves (7).
The comparison is between the scale of the upper bound for \(D_{F_1}^+/d\) in (1) and a necessary lower bound for \(D_{P_*}/d\) on integral inputs.
It gives no optimality claim, shrinking integral family or resolution of [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

### Evidence and limits

I found adequate source support at the scopes used.
I accept the primitive character bound and the Baker–Wüstholz estimate at theorem-statement scope.
For the latter I used the recorded source inspection in Wus02 U001 and the matching check in [R1664](Yin_R_G1664_v1.md#finding).
I checked the height normalization, reductions, imprimitive qualification and application to the variable prime above.
I used [R1663](Yin_R_G1663_v1.md#finding) for its source checks of Taylor, Hunter and Zhao at the chart and concentration steps, and [Hoe63](../literature/Hoe63/Yin_U001.md#independent-sum) for the exponential bound.
The smooth logarithm and finite Gram steps agree with the source scopes in [R1768](Yin_R_G1768_v1.md#finding).
I did not re-audit the original external proofs or undertake proof-assistant verification.

After my direct checks I compared the statements, scopes and bindings in [R1770](Yin_R_G1770_v1.md#finding), [R1771](Yin_R_G1771_v1.md#finding), [R1662](Yin_R_G1662_v1.md#finding), R1663 and R1664.
The v173 assessment was added during this inspection.
Its mathematical text still matches the digest above, and the mathematical texts of v172, C910 v13–v15 and v170 match the corresponding review digests before their appended assessments.
C910 v15 with fixed \(\ell\) supplies arguments whose changes were checked here.
Its existence assertion alone does not choose a growing prime.

I compared R1768 and [R1769](Yin_R_G1769_v1.md#finding) for the real comparisons.
Removing the two later source-warning lines in v171 (93–94) from the mathematical text for byte comparison recovers the R1769 digest.
The warning concerns the separate inverse formula, unused here.
The signed-modulus qualification of [R1747](Yin_R_G1747_v1.md#finding) concerns a different example, outside v149 (1).
I also compared [R1744](Yin_R_G1744_v1.md#finding), [R1642](Yin_R_G1642_v1.md#finding), [R1457](Yin_R_G1457_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding) and the [C231 self-review](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) at the cited interfaces.
I rely on the current calculations for the local changes of ring and the real extensions, including the passages in v146 and C926 v18 whose texts do not reproduce the earlier candidate digests.
The [cyclotomic inputs in v147](../../claims/Yin_C_G0917_v147.md#obstruction) lose degree at a multiple of their order, and the [large energies in C910 v15](../../claims/Yin_C_G0910_v15.md#statement) concern a single list or a union.
Neither example supplies the signed estimate here.
The obstruction concerns the specified numerical and local hypotheses only.
No global order-index conclusion or failure of the upper estimates for actual units follows.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v174 statement](../../claims/Yin_C_G0917_v174.md#statement) | Entire fixed candidate through line 297, all data and quantifiers, (1)–(7), constants, comparisons and limitations. |
| [Finding](#finding) | [C917 v174 obstruction](../../claims/Yin_C_G0917_v174.md#obstruction) | All prime powers on the same polynomial, five costs, signed energy, growing parameters, dyadic endpoint and finite-place scope. |
| [Finding](#finding) | [C917 v174 mesh](../../claims/Yin_C_G0917_v174.md#mesh) | Complete argument from the real input through the final comparison, including the variable prime, prescription, exact prefix and denominator in (3). |
| [Finding](#finding) | [C917 v174 roots](../../claims/Yin_C_G0917_v174.md#roots) | Signature, irreducibility, degree and noncoincidence for all powers, finite error sums and discriminants. |
| [Finding](#finding) | [C917 v174 large range](../../claims/Yin_C_G0917_v174.md#large) | Height, logarithmic forms, primitive products, radii, all exceptions and uniform extension via (4). |
| [Finding](#finding) | [C917 v174 circle](../../claims/Yin_C_G0917_v174.md#circle) | Full series, mean, boundary convergence, positive parts and uniformity through \(X\). |
| [Finding](#finding) | [C917 v174 comparisons](../../claims/Yin_C_G0917_v174.md#orders) | (5), both signs required of the real data, both depths, residue comparisons, inverse expansions and proper even minor. |
| [Finding](#finding) | [C917 v174 finite places](../../claims/Yin_C_G0917_v174.md#exception) | Orders, composition, congruences, Smith invariants, divisibilities, protected values, (6) and exact divided determinant witness. |
| [Finding](#finding) | [C917 v174 scale](../../claims/Yin_C_G0917_v174.md#scale) | Integral comparison (7), finite determinant hypotheses, constants, inversion scale and limits. |
| [Finding](#finding) | [C917 v173 real input](../../claims/Yin_C_G0917_v173.md#statement) | (1)–(3) with prime two, common lists at every sufficiently large even degree, both separations and parameter dependence. |
| [Finding](#finding) | [C917 v173 real density](../../claims/Yin_C_G0917_v173.md#density) | Prescribed moments, linear correction and order of choices. |
| [Finding](#finding) | [C917 v173 realization](../../claims/Yin_C_G0917_v173.md#frequencies) | Paired primes, quadratic normalization, low indices and divisor tails. |
| [Finding](#finding) | [C917 v173 simultaneous signs](../../claims/Yin_C_G0917_v173.md#signs) | Common signs, second and fourth moments and growing first moments. |
| [Finding](#finding) | [C917 v173 sampling](../../claims/Yin_C_G0917_v173.md#sample) | Density hypotheses, concentration, exact equations and conditional separations. |
| [Finding](#finding) | [C917 v173 finite margins](../../claims/Yin_C_G0917_v173.md#products) | Paired product margins, diagonal gain, absolute deficit bound and size at \(E=2001\). |
| [Finding](#finding) | [C917 v173 boundary expansion](../../claims/Yin_C_G0917_v173.md#circle) | All reflected coefficients, means and growth on a fixed list of powers. |
| [Finding](#finding) | [C917 v172 numerical floors](../../claims/Yin_C_G0917_v172.md#floors) | All rows, equal-index factors, local prime-power divisibilities and mixed floor at consecutive powers. |
| [Finding](#finding) | [C917 v172 positive array](../../claims/Yin_C_G0917_v172.md#statement) | Use of (2) in the real input, including absolute constants, diagonal and separation. |
| [Finding](#finding) | [C917 v172 primitive differences](../../claims/Yin_C_G0917_v172.md#primitive) | All prime ranges, valuation cutoffs, multiple-prime errors and tail in the real input. |
| [Finding](#finding) | [C910 v13 Fourier identities](../../claims/Yin_C_G0910_v13.md#identities) | Möbius normalization and divisor and totient estimates at every conductor. |
| [Finding](#finding) | [C910 v13 fixed correction](../../claims/Yin_C_G0910_v13.md#linear) | Protected values, prescribed prefix and uniform single-sum allowance. |
| [Finding](#finding) | [C910 v13 dilated logarithms](../../claims/Yin_C_G0910_v13.md#uniform) | Normalized first-moment bound for the changed finite density. |
| [Finding](#finding) | [C910 v14 product conventions](../../claims/Yin_C_G0910_v14.md#products) | Full lists, ordered pairs, normalization and only diagonal omission. |
| [Finding](#finding) | [C910 v14 trace coordinates](../../claims/Yin_C_G0910_v14.md#coordinates) | Monic integral recurrence and differential with two free coordinates. |
| [Finding](#finding) | [C910 v14 independent cells](../../claims/Yin_C_G0910_v14.md#sample) | Sampling through (12) with the modified input, including all single and paired error estimates. |
| [Finding](#finding) | [C910 v14 exact interpolation](../../claims/Yin_C_G0910_v14.md#interpolation) | Conditional densities, lattice precision and separation after imposing the equations. |
| [Finding](#finding) | [C910 v14 size and discrepancy](../../claims/Yin_C_G0910_v14.md#potential) | Clipped potential and full squared discrepancy (13) only. |
| [Finding](#finding) | [C910 v15 rational mesh](../../claims/Yin_C_G0910_v15.md#mesh) | Triangular argument and exponent formulas with the new prime interval. |
| [Finding](#finding) | [C910 v15 root transfer](../../claims/Yin_C_G0910_v15.md#roots) | Segment and separation argument applied to the changed margins. |
| [Finding](#finding) | [C910 v15 valuation](../../claims/Yin_C_G0910_v15.md#valuation) | Primitive differences, including conductors divisible by the exceptional prime. |
| [Finding](#finding) | [C910 v15 unbounded indices](../../claims/Yin_C_G0910_v15.md#large) | Logarithmic forms and primitive summation with the new height bound. |
| [Finding](#finding) | [C910 v15 rotation identity](../../claims/Yin_C_G0910_v15.md#consequences) | (8) before any global arithmetic interpretation. |
| [Finding](#finding) | [C219 v9 prime interval](../../claims/Yin_C_G0219_v9.md#selection) | Opening binomial argument for both counts and the absolute interval factor. |
| [Finding](#finding) | [C926 v18 reflected moments](../../claims/Yin_C_G0926_v18.md#energy) | Finite lists, normalization and compatibility with powers. |
| [Finding](#finding) | [C926 v18 distance estimate](../../claims/Yin_C_G0926_v18.md#distances) | Pairwise proof of (4) for a simple monic list without the final integer bound. |
| [Finding](#finding) | [C917 v170 real pair](../../claims/Yin_C_G0917_v170.md#data) | All root, matrix, signed energy, residue and discriminant conventions. |
| [Finding](#finding) | [C917 v170 real comparisons](../../claims/Yin_C_G0917_v170.md#statement) | (1)–(4) at the indicated real hypotheses and absolute constants. |
| [Finding](#finding) | [C917 v170 graph estimate](../../claims/Yin_C_G0917_v170.md#smooth) | Finite lower bound, pairing and energy coefficient. |
| [Finding](#finding) | [C917 v170 boundary restoration](../../claims/Yin_C_G0917_v170.md#boundary) | Mean-zero comparison, reflection costs and two directions. |
| [Finding](#finding) | [C917 v170 two inverses](../../claims/Yin_C_G0917_v170.md#inverse) | Taylor blocks, signs, mixed expansion and determinant with nonnegative logarithm. |
| [Finding](#finding) | [C917 v170 residue bounds](../../claims/Yin_C_G0917_v170.md#residues) | Both directions, signed deficit, individual and difference energies at reciprocal degree. |
| [Finding](#finding) | [C917 v171 principal minors](../../claims/Yin_C_G0917_v171.md#statement) | Real hypotheses and inequalities (1)–(2) only. |
| [Finding](#finding) | [C917 v171 skew convention](../../claims/Yin_C_G0917_v171.md#skew) | Definition, truncation, determinant and nonnegative principal sum. |
| [Finding](#finding) | [C917 v171 second basis](../../claims/Yin_C_G0917_v171.md#basis) | Basis change, local Smith invariants and determinant signs. |
| [Finding](#finding) | [C917 v171 skew cost](../../claims/Yin_C_G0917_v171.md#cost) | Both bounds in (2), shift in weights and proper witness calculation. |
| [Finding](#finding) | [C917 v146 Hankel conventions](../../claims/Yin_C_G0917_v146.md#forms) | Quotients and index shift with divisor \(j\). |
| [Finding](#finding) | [C917 v146 local trace](../../claims/Yin_C_G0917_v146.md#trace) | Integral Taylor coefficients after division, partial fractions and determinant. |
| [Finding](#finding) | [C917 v146 mixed block](../../claims/Yin_C_G0917_v146.md#mixed) | Reversal identities and unimodular equivalence. |
| [Finding](#finding) | [C917 v149 local witness](../../claims/Yin_C_G0917_v149.md#statement) | (1) with multiplier one, maximum local modulus and scaling. |
| [Finding](#finding) | [C917 v149 valuation proof](../../claims/Yin_C_G0917_v149.md#unique) | Strict convolution loss and unique reversing term. |
| [Finding](#finding) | [C231 v1 orders](../../claims/Yin_C_G0231_v1.md#powered-order-index) | (2)–(4) on full local lattices with intermediate base changed. |
| [Finding](#finding) | [C911 v1 power congruence](../../claims/Yin_C_G0911_v1.md#digits) | (3) at every valuation and its local use. |
| [Finding](#finding) | [C904 v244 coefficient maps](../../claims/Yin_C_G0904_v244.md#digits) | Universal integral formulas and gain of one digit over the prime-adic integers. |
| [Finding](#finding) | [C917 v147 damped columns](../../claims/Yin_C_G0917_v147.md#columns) | One interval at length twice the degree and reflection in both directions. |
| [Finding](#finding) | [C917 v87 graph limit](../../claims/Yin_C_G0917_v87.md#smooth) | Finite monotonicity and (5) for the damped normalized quotient. |
| [Finding](#finding) | [C917 v87 trace normalization](../../claims/Yin_C_G0917_v87.md#commutator) | Sign and factor in the determinant limit for the smooth input. |
| [Finding](#finding) | [C917 v86 outer factors](../../claims/Yin_C_G0917_v86.md#outer) | Upper bound (9) including logarithmic boundary poles. |
| [Finding](#finding) | [C926 v12 Gram bound](../../claims/Yin_C_G0926_v12.md#analytic-factor) | Analytic finite estimate in (8) and its normalization. |
| [Finding](#finding) | [C917 v148 original criterion](../../claims/Yin_C_G0917_v148.md#criterion) | Only the two proposed simultaneous estimates, same-input requirement and dyadic choice. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure with circle probability, including circle zeros. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height from the primitive polynomial, with the leading coefficient. |
| [Finding](#finding) | [GS20 U001](../literature/GS20/Yin_U001.md#hayes-characters) | Primitive estimate, orthogonality and imprimitive absolute bound. |
| [Finding](#finding) | [GS20 U001](../literature/GS20/Yin_U001.md#prescribed-irreducibles) | Every large degree over the fixed field, variable prefix and unit residue for a possibly nonsquarefree modulus. |
| [Finding](#finding) | [Wus02 U001](../literature/Wus02/Yin_U001.md#logarithmic-form) | Nonzero form, allowed arguments, both modified heights and degree factor. |
| [Finding](#finding) | [Hoe63 U001](../literature/Hoe63/Yin_U001.md#independent-sum) | Sign sums and exponential bound in the real input. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Vandermonde estimate (33) and qualified comparison with (34). |
| [Finding](#finding) | [Mat96 U001](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | Finite (5)–(7) with arbitrary distinct selected primes and actual polynomial discriminant. |
| [Finding](#finding) | [Mat96 U001](../literature/Mat96/Yin_U001.md#mat96-torsion-guards) | Nonzero nontorsion input and degree preservation in the finite formula. |
