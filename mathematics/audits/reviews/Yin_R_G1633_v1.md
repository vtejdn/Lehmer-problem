---
author: Yin
---

# Independent review of small affinity for two distinct reciprocal orders

<a id="finding"></a>
## Whole-proof finding for G0926 v15

At 2026-12-13T04:14 UTC I reached this finding for Yin on the [fixed v15](../../claims/Yin_C_G0926_v15.md#statement), lines 1–270, SHA-256 `78A69A1C96F90414ECBB3A6F8113BA5D1C013E03D4C69F59F85DE19E3D9C4B7D`.
I was the independent reviewing agent and took no part in development.
I received the fixed candidate and review instructions without proposer discussion or defense.
I checked the statement, argument, source units and necessary mathematical inputs, including the relevant parts of v14, before comparing earlier project findings on the dependencies.

**I recommend a proved assessment of the whole fixed v15 at its stated scope.**
I found no missing mathematical premise, circular dependence, incorrect constant or failed implication.
The estimate holds for every pairing-compatible generator intertwiner for the specified metrics, including those for which no phase condition is imposed.
It concerns \(p=3,29\), \(q=2^k\) with \(k\ge10\), multiplier one on the first order and either one or, only for \(p=29\), the designated \(w\) on the second.
The model graph is semistable.
The proof transfers a lower bound on squared norms to the actual graph without requiring its semistability.

### Fields and integral orders

I accept the cyclotomic degree, irreducibility and full integer ring at the statement scope of [Bel17-U001](../literature/Bel17/Yin_U001.md#bel17-u001), pp. 6–7.
The full integer ring matters for both integrality arguments below.
Modulo 3 the order of 2 is two.
Modulo 29 the first fourteen powers starting with \(2^0\) represent all nonzero classes up to sign, and \(2^{14}\equiv-1\).
Thus the order is 28.
As \(p\) is odd, the nonidentity \(p\)-th roots in characteristic two are distinct and form one Frobenius orbit of length \(n\), giving the asserted field \(k_0\).

A square root in \(K\) of \(q^2-\zeta\) would be integral, and division by the unit \(\lambda\) would give a square root of \(-1\) modulo four.
In \(k_0\) its residue must be one, whose lifts all square to one modulo four, with \(2\ne0\bmod4O_K\).
Completing the square therefore gives the relative degree two.
Recovery of \(\zeta=M\theta-\theta^2\) gives degree \(2n\) over the rationals.
Even \(n\) gives leading coefficient one for \(P\), and its constant coefficient is one.
Thus \(P\) is the minimal polynomial of \(\theta\) and reversal gives the minimal polynomial \(R\) of \(\theta^{-1}\).
The two elements generate the same order since each is an integral unit with its inverse in its power basis.
The equation over \(O_K\) and independence over \(K\) give \(B=O_K\oplus\theta O_K\).

Substitution of \(\theta=\lambda(1+\pi)\) gives \(\pi^2+b\pi+b=0\) with \(b=2-M/\lambda\equiv2\bmod4O_K\).
Write an algebraic integer of \(K(\theta)\) as \((a+c\pi)/(2^e m)\) with \(a,c\in O_K\), \(m\) odd and \(e\ge0\) minimal.
If \(e>0\), integrality of its relative norm forces the numerator norm \(a^2-bac+bc^2\) into \(4O_K\).
If \(a\) is nonzero modulo two, its square survives there.
Otherwise \(c\) is nonzero modulo two and the norm is \(2c^2\) modulo four, again impossible.
This places all algebraic integers of \(K(\theta)\) in the localization of \(B\) at odd rational denominators.
Those denominators map to one under \(B\to B/(2,\pi)=k_0\), so reduction tests even a root initially sought in the field.

For \(t=\theta,\theta^{-1}\) the reduction has \(t^2=\zeta,\zeta^{-1}\), respectively.
Any root of the outer quadratic in \(K(\theta)\) would be integral by transitivity.
Dividing its reduction by \(t\) would solve \(y^2+y=t^{-2}\).
The sum over the \(n\) consecutive Frobenius powers telescopes to zero on the left and sums all nonidentity \(p\)-th roots to one on the right.
This excludes a root for each residual quadratic and each field quadratic.
The trace expression recovers the base generator, giving degree \(4n\).
The substitutions in (1) give reciprocal polynomials with both extreme coefficients one, so they are the required minima.
Integral inversion and trace recovery put \(B\) in each generated order, and the relative quadratic and degree give exactly \(B\oplus\gamma B\).
The argument needs no maximality assertion for either extension.

### Distinctness, powers and measure

For \(T=P,R\) the quadratic factors have internal squared differences \((H+t)^2-4\).
Evaluating the factor for \(t'\) at the two roots for \(t\) gives \((t-t')\gamma\) and \((t-t')\gamma^{-1}\), with product \((t-t')^2\).
Multiplying the squares of these products over unordered pairs gives \(|\operatorname{disc}T|^2\).
The internal factors multiply to \(T(2-H)T(-2-H)\).
This is the power-basis discriminant of the generated order, as in the direct product calculation [G0220 v1 (2)](../../claims/Yin_C_G0220_v1.md#discriminant-divergence) after translation.
Inversion preserves the base discriminant since the product of the roots is one.
At either \(s=H\pm2\), \(s^2>Ms+1\) and \(Ms>1\).
For \(a=s^2+Ms\), the difference \(\Phi_p(-a)-a^{n-1}(a-1)=(1+a^{n-1})/(a+1)>0\).
The subtracted term exceeds \(s^{2n}\), whereas \(0<b=s^{-2}+M/s<1\) gives \(0<R(-s)=s^{2n}(1+b^p)/(1+b)<s^{2n}\).
Thus \(|\operatorname{disc}O_Q|>|\operatorname{disc}O_S|\), excluding an isomorphism of orders.

The two base roots over any embedding of \(K\) multiply to a number of modulus one.
For a root of modulus at least one, solving for it as \(M-\sigma(\zeta)/\theta_i\) bounds its modulus by \(M+1\), which also bounds the inverses of all roots.
Thus \(|H+t|\ge H-M-1>2\), excluding unit-circle roots in each outer pair.
The exterior root satisfies \(|\gamma-H|<M+2\) by subtracting its interior inverse from \(H+t\).
There are \(2n\) such exterior roots for each polynomial, yielding the total log measure bound \(2n\log(H-M-2)\).
If a quotient of distinct conjugates were torsion, every embedding of its field extends to the splitting field and gives a quotient of equal-modulus roots.
For interior roots invert both and reverse their order.
Every conjugate of the quotient minus one then has modulus at most \(2(M+2)/(H-M-2)<1\), impossible for a nonzero algebraic integer by its norm.
A collision at any positive exponent would give just such a quotient, proving full degree for every exponent.

### The conductor-29 input

I checked [v14](../../claims/Yin_C_G0926_v14.md#statement), SHA-256 `C358E62D284B7AA87013F65F13D8DCE32518A1D73D24D1A11A4B6B481B120692`, for (1), the signs, unit property and roots at all dyadic precisions, and separately for the comparison (2) below.
The representatives are \(1,2,4,8,13,3,6,12,5,10,9,11,7,14\).
Pairing the integral basis \(\zeta,\ldots,\zeta^{28}\) under inversion gives the \(c_i\) basis of real integers.
Each \(c_i\) is the ratio of the successive differences \(\zeta^{2^j}-\zeta^{-2^j}\) at \(j=i+1,i\).
The \(c_i\) are circular units by the sine quotient description in [DDK19-U001](../literature/DDK19/Yin_U001.md#sine-signatures), pp. 286–288, and the product of the \(c_i\) telescopes to \(-1\).
Collecting the exponents in \(w\) gives \((-6,-1,0,-5,3,0,-4,0,1,-2,-1,1,0,0)\), apart from the leading minus sign.
Among the positions with odd exponent, four representatives exceed seven, and three do after shifting the indices by one.
Thus \(w\) is negative at the identity and positive under \(\zeta\mapsto\zeta^2\).

I independently multiplied the signed numerator and denominator using integer cyclic convolution of length 29 with \(c_i\) represented by \(X^{2^i}+X^{-2^i}\).
Subtracting the coefficient at zero from each representative coefficient eliminates the constant by \(\Phi_{29}(\zeta)=0\).
I recover both rows of v14 (3), with
\[
 [(N-D)/8]=(-82,21,64,84,-22,-29,94,-17,44,36,79,31,87,-42).
\]
Since \(D\) is a unit this proves \(w\equiv1\bmod8O_K\).
The same arithmetic gives the displayed \(r^2\) row and \(Dr^2\equiv N\bmod2048\) for the stated \(r\).
For arbitrary precision, \(r_3=1\) and \(e_j=(w-r_j^2)/2^j\) give the new error
\(2^j(1-r_j)e_j-2^{2j-2}e_j^2\) on adding \(2^{j-1}e_j\).
Both terms vanish modulo \(2^{j+1}\) for \(j\ge3\), and the root remains one modulo two.
This covers smaller precisions by reduction and gives units since their squares are units.
The finite products check the arithmetic, while the induction supplies uniformity.

### Pairings, residue rings and all phases

For any of the monic minima interpolation reads \(B_1\) as the top coefficient of the reduced product.
Reversing the columns of its integral power-basis matrix gives a triangular matrix with diagonal one.
A unit twist preserves unimodularity.
With \(a_i\) the embedding of the multiplier divided by the derivative, conjugation followed by multiplication by \(\overline{a_i}/|a_i|\) is an orthogonal involution carrying the order onto its metric dual, since its pairing with the first argument is \(B_v\).
This gives covolume one.
The adjoint acts by the conjugate eigenvalues, so the generator is normal, and the unit property gives an integral automorphism.

Reversal fixes \(\Phi_p(-x^2)\) in degree \(2n\) since \(n\) is even.
Thus both base polynomials have this reduction modulo \(M=2q\), and both outer polynomials agree there.
Monic presentations give the unital isomorphism \(I\) at both precisions, regardless of repeated residue roots.
It respects the inverse generator, taking \(\theta\) to \(\theta^{-1}\) by trace recovery and \(\zeta\) to \(-\theta^{-2}=\zeta^{-1}\) modulo \(2q\).
In particular its restriction on \(O_K\) is conjugation.

Additivity and intertwining determine \(A=uI\) by \(u=A(1)\), necessarily a unit for bijectivity.
Top coefficients match modulo \(2q\) under \(I\).
Testing the bilinear identity at one against every other argument gives exactly \(vu^2=1\bmod qO_S\) by unimodularity.
For the phases the diagonal difference is tested modulo \(2q\), and taking \(x=1\) with all common polynomials \(b\) tests every element in the second ring at this precision.
This gives precisely \(vu^2=1\bmod2qO_S\), also sufficient by evaluating on \(bx,x\).
Changing a lift of \(u\) or \(x\) changes the relevant square by a multiple of \(2q\) since \(q\) is even.
Inverting a root \(r\) of \(v\) modulo \(2q\) and reducing modulo \(q\) therefore realizes both conditions, with \(I\) itself for \(v=1\).

For every bilinearly compatible map, \(h=ru\) satisfies \(h^2\equiv1\bmod4O_S\).
In \(O_S/2O_S\) the ideal \((\pi)\) has square zero and quotient the field of size \(2^{2n}\) by the free bases and residual irreducibility.
Hence \(h=1+\pi a+2c\) on lifting.
Using \(\pi^2\equiv-2(1+\pi)\bmod4B\) and cancelling two in the free order gives
\[
 0\equiv\pi a-(1+\pi)a^2\pmod{2O_S}.
\]
Modulo \((2,\pi)\) this forces \(a=0\) there, so \(\pi a=0\bmod2O_S\).
Thus \(u\bmod2\) is the nonzero scalar \(r^{-1}\bmod2\) from \(k_0\).
Reduction to the residue field alone would have left an uncontrolled nilpotent term.

### Metric comparison and sublattice determinants

The two integral coordinates over \(B\) remain a basis after multiplication by the unit \(\gamma^{n-1}\).
Differentiating \(U\) at a root gives \(\gamma^{2n-1}(\gamma-\gamma^{-1})T'(t)\).
Counting both members of a complex pair as in v10, the remaining weights for the pair over one base embedding are \(\rho^{-1},\rho\) on \(|x+\gamma y|^2,|x+\gamma^{-1}y|^2\), respectively, with common factor \(|v_0/T'(t)|/|\gamma-\gamma^{-1}|\).
The cross term in the numerator is \(4\cos\phi\,\operatorname{Re}(\bar x y)\).
Its absolute value is at most \(2(|x|^2+|y|^2)\).
Putting \(C=\rho+\rho^{-1}\ge H-M-1\), the numerator is at least \((C-2)(|x|^2+|y|^2)\) and the denominator is at most \(C\).
This proves the first factor of \(\kappa\) for squared norms.

Reversal gives \(R'(\theta^{-1})=-\theta^{2-2n}P'(\theta)\).
Thus transport from \(R\) to \(P\) multiplies the vector by the unit \(\theta^{n-1}\) with multiplier \(v_0\) unchanged.
For \(a+\theta b\) the change \((a,b)\mapsto(l,h)=(a+qb,b)\) is integral unimodular.
The two evaluations \(\sigma(l)\pm\delta_\sigma\sigma(h)/2\) cancel the cross terms in the sum of squared moduli, and the two derivative moduli are \(|\delta_\sigma\Phi_p'(\sigma\zeta)|\).
After extracting the cyclotomic weights the coefficients are \(D_\sigma^{-1},D_\sigma\), where \(D_\sigma=|q^2-\sigma(\zeta)|^{1/2}\).
Their ratios to \(q^{-1},q\) are at least \((1+q^{-2})^{-1/2},(1-q^{-2})^{1/2}\), respectively.
The former dominates the latter, proving the claimed second factor without squaring either loss again.

Each \(L(v_0)\) has covolume one and multiplication by \(\zeta\) is a rationally irreducible isometry.
Thus v1 (2) gives slope range at most \(m(\Phi_p)=0\).
I also checked this case directly from the filtration.
Bounded basis wedges give finitely many possible primitive spans at bounded volume.
Projection and saturation give submodularity of log volume on rational subspaces.
Subtracting a supporting slope times rank preserves submodularity, and a slope strictly between adjacent slopes forces all minimizers to have the same vertex rank.
Closure under sums then makes that vertex unique, hence invariant under isometries.
Irreducibility excludes a proper vertex, proving semistability.

Modulo two the input with \(h_1=0\) has just its two \(O_K\) coefficients.
The common initial generator power is preserved, and the scalar reduction of \(u\) does not mix these coefficients.
After conjugation and scalar multiplication, the target transport contributes \(\theta^{n-1}=(-\zeta)^{(n-2)/2}\theta\bmod2B\).
Thus each output \(h_2\) component is an invertible scalar times conjugation on \(k_0\), including \(n=2\).
At line 239 it is the added term \(qb\) that vanishes, so the shear reduces to the identity.
The block from \(l_1\) to \(h_2\) has odd determinant and is therefore invertible modulo \(q\).
For arbitrary integral \(h_1,h_2\) the two congruences successively determine \(l_1,l_2\bmod q\).
This proves surjectivity onto the large coordinates, with kernel exactly \(q\) times both small groups.

In the model both kernel and image are orthogonal sums of \(\sqrt q\,L(v_0)\).
For a sublattice \(J\) and either coordinate projection, the kernel in \(J\) is primitive because the image is torsion-free.
The image is discrete in the target lattice and its volume is at most the quotient volume by orthogonal contraction.
Multiplying the kernel and image lower bounds, including volume one in rank zero, first on the sums and then on the graph, gives
\[
  \operatorname{vol}_{\rm model}(J)\ge q^{j/2},
  \qquad
  \det\operatorname{Gram}_{\rm actual}(J)
  \ge \kappa^j\det\operatorname{Gram}_{\rm model}(J)\ge(\kappa q)^j
  \quad(j=\operatorname{rank}J).
\]
The determinant comparison follows by expressing the actual form in a model orthonormal basis on the span.
Opposite scales cancel in each model order, and the surjective residue difference has kernel the graph of index \(q^d\).
Its rank \(2d\) therefore gives mean slope \(\tfrac12\log q\) and equality of all model slopes.

### Gaussian estimate and constants

I checked the semistable case of v8 (D) through its determinant proof.
For a lattice scaled to have all sublattice volumes at least one, the required bound is
\(\rho_W(L)\le\det(I+W)^{1/2}\).
Here are the analytic checks on that input.

* Unfolding the Gaussian in rank \(m\) gives coefficients \(s^m e^{-\pi s^2\|y\|^2}/\operatorname{vol}L\) on the dual by the one-dimensional transform at parameter \(s^{-2}\).
  Polynomial lattice counting and Gaussian decay justify summation and differentiation on compact positive scale intervals and positive definite variations on fixed support.
  The zero frequency gives the centered lower bound, and for \(t\ge1\) the dual sum gives \(\Theta_{\sqrt t}(L)\le t^{m/2}\Theta_1(L)\).
* For \(f(x)=\Theta_1(L+x)\), sum and difference identify pairs with pairs congruent modulo \(2L\).
  The parallelogram identity and Cauchy–Schwarz on these classes give \(f(x)^2f(y)^2\le f(0)^2f(x+y)f(x-y)\).
  The logarithmic Hessian in \(y\) at equality \(y=0\) compares the Hessians of \(\log f\) at \(x\) and zero.
  Each equals \(4\pi^2\) times the shifted covariance minus \(2\pi I\), so the centered covariance is minimal, also after a positive definite linear change on the support.
* The function \(\log\rho_W(L)-\tfrac12\log\det(I+W)-\varepsilon\operatorname{tr}W\) attains its maximum on \(W\succeq0\) for \(\varepsilon>0\).
  The supremum formula in v5 for the negative log weight gives upper semicontinuity of the weights even across rank changes.
  A Gaussian majorant works on bounded trace sets, and the preceding growth estimate makes the penalty coercive.
  Zero gives objective zero.
  At a nonzero maximizer, varying on \(E=\operatorname{im}W\) in both directions gives
  \[
    2\pi W_E^{-1}\Sigma W_E^{-1}=(I_E+W_E)^{-1}+2\varepsilon I_E=:D,
  \]
  where \(\Sigma\) is the centered covariance.
  Thus \(J=L\cap E\) spans \(E\).
  The density \(\rho_W(x)/(\operatorname{vol}J\,\rho_W(x+J))\) integrates to one by summing translates over a cell.
  Its negative log Hessian is \(4\pi^2W_E^{-1}\Sigma_xW_E^{-1}\succeq2\pi D\) by the shift comparison.
  Evenness and integration of the resulting Gaussian envelope give
  \(\operatorname{vol}J\,\rho_W(L)\le\det_E(D)^{-1/2}\le\det(I+W)^{1/2}\).
  Removing the penalty at each fixed test matrix proves the required bound.

Apply this to the model graph divided by \(\sqrt q\), with scalar matrix \(2s^2/(\kappa q)\) times the identity.
In rank \(2d\) the determinant square root has exponent \(d\).
For the upper half of v8 (H), on each matched pair of cosets the \(\ell^2\) norm of the weights at width \(\sqrt2s\) equals the square root of the product of masses at width \(s\).
Their \(\ell^1\) norm dominates it, and each actual order has mass at least \(s^d\).
Consequently
\[
 s^d\mathcal B_A(s)
 \le\Theta_{\sqrt2s}(\Gamma_{\rm actual})
 \le\Theta_{\sqrt{2/\kappa}\,s}(\Gamma_{\rm model})
 \le (1+2s^2/(\kappa q))^d .
\]
This proves v15 (2) for every \(s>0\).
Since \(H-M-1=18q-1\ge18431\) and \(1-1024^{-2}>(999/1000)^2\), both factors exceed \(999/1000\) and \(\kappa>499/500\).
At \(q=1024,\ s=16\) the bound on the \(d\)-th root is strictly below \(749/7984<47/500=0.094\).
The degrees are eight and 112, with the mixed signs persisting under extension of embeddings.

### Separate check of v14 (2)

The same mass and coset argument with \(\kappa=1\) applies to any semistable congruence graph of two rank-\(d\) covolume-one lattices at any integer \(q\ge2\).
It gives \((1+2s^2/q)/s\) on the \(d\)-th root, hence \(3/\sqrt q\) at \(s=\sqrt q/2\) and \(3/32<1/10\) at \(q=1024\).

For the cyclotomic pair of v14 and dyadic \(q\ge2\), the inverse residue root supplies existence with phases by the two pairing tests.
On every compatible intertwining graph simultaneous multiplication by the primitive root is an isometry.
For \(N=29^\ell\), \(\ell\ge1\), write \(F=\mathbb Q(\zeta_N)\).
The two signs extend to \(F\), and a square root in \(F\) would satisfy \(\bar b=\pm b\), forcing constant sign of its square since embeddings commute with conjugation.
Thus \(w\) remains nonsquare, while the residue roots extend by the inclusion of orders.
Every proper nonzero invariant rational subspace of \(F^2\) is a field line since \(\mathbb Q[\zeta_N]=F\).
The difference of the two trace forms divided by \(q\) is integral on the graph.
On the vertical line and \(y=bx\) its trace multipliers before the common derivative and \(q\) divisors are \(-w\) and \(1-wb^2\), respectively.
Both are nonzero, giving nondegenerate restrictions.
The intersection \(J\) of the graph with each such line has full rank \(h=[F:\mathbb Q]=28\cdot29^{\ell-1}\).
The absolute determinant on an integral basis is at least one and at most \(q^{-h}\operatorname{vol}(J)^2\), since the orthogonal compression of the representing operator has norm at most \(1/q\).
This excludes a destabilizing vertex by uniqueness and proves the comparison for all these intertwiners.
The proof in v15 uses the arithmetic of v14 (1) and proves its own metric and projection estimates.
The bound in v14 (2) is a separate comparison, with no role as a premise for v15 (2).

### Powered substitution and scope of acceptance

Modulo four both choices satisfy \(t^2=-\xi\) with the indicated \(\xi\).
Under squaring the trace expression becomes \(-\xi-2\), so the reduced base polynomial evaluates to \(\Phi_p(-\xi^2)=2/(1+\xi^2)\).
The denominator is a unit since \(\xi\) has odd order \(p>2\) in \(k_0^\times\).
The free extensions preserve the nonzero class of two modulo four, and the outer generator factor is a unit.
Thus in either order the defining relation fails after substitution, even modulo four.
In the genuine dyadic setting of v7 and v9 the coefficient map for squaring has entries \(c_i^2+2H_i(c)\) with integral \(H_i\) by symmetric polynomials.
It fixes integral inputs modulo two and gains a digit on differences already divisible by two.
The initial congruence and \(k-1\) gains would give congruent minima for powers \(2^{k-1},2^k\) by full degree, making substitution descend on the first order.
This distinguishes the examples even though they have full degree under every power.

The supported v15 scope consists of the statement and all six proof sections bound below, with the conductor-29 unit input restricted to the indicated arithmetic.
The separate check of v14 (2) covers the semistable comparison and its stated cyclotomic applications only.
I give no whole-v14 verdict, in particular none on the global unit claims modulo sixteen or the arguments in its sections on all real units and the obstruction modulo sixteen.
No global lift is needed.
At \(q=1024,\ s=16\) the bound \(0.094^d<10^{-d}\) excludes forcing the proposed affinity lower bound from these finite compatibilities and distinctness alone for the specified realizations.
It gives no bound optimized over normal realizations on shrinking inputs, no conclusion for arbitrary additive identifications and no resolution of either Lehmer alternative.
This finding makes no adoption or completion decision and covers no later proof or downstream application.

### Sources and review limits

I found no unresolved source issue affecting the checked scope.
I used [Bell's recorded statements](../literature/Bel17/Yin_U001.md#bel17-u001) for the applicable conductors, including the integer-ring assertion on p. 7 for \(K\), and the [DDK19 unit convention](../literature/DDK19/Yin_U001.md#sine-signatures) for the circular description.
The signature rank and global unit index play no role.
I did not re-audit the original proofs of the cyclotomic statements or the circular unit generator theorem.

After my mathematical checks I compared [R1491](Yin_R_G1491_v1.md#finding) with its [source correction](Yin_R_G1491_v1.md#source-recheck), [R1584](Yin_R_G1584_v1.md#finding), [R1587](Yin_R_G1587_v1.md#finding), [R1605](Yin_R_G1605_v1.md#finding), [R1606](Yin_R_G1606_v1.md#finding), [R1620](Yin_R_G1620_v1.md#finding) and [R1621](Yin_R_G1621_v1.md#finding) at the interfaces below.
I reuse their source checks of Grayson §1, Conrad Theorem 3.7, RS17 pp. 3–5 and LRR26 pp. 11–15 at the recorded scope.
The order calculation uses the power-basis dual without a maximality hypothesis, and the determinant estimate uses the local penalized optimization in v8.
The evidence is an independent mathematical review with exact finite arithmetic, without proof-assistant verification or a novelty assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v15 statement](../../claims/Yin_C_G0926_v15.md#statement) | Full hypotheses, (1)–(2), both degrees, specified metrics, existence, universal bound and numerical result. |
| [Finding](#finding) | [Quadratic degrees](../../claims/Yin_C_G0926_v15.md#orders) | Both irreducibility proofs, integral reduction, free bases and recovery of the orders. |
| [Finding](#finding) | [Discriminants and powers](../../claims/Yin_C_G0926_v15.md#distinct) | Strict comparison for both evaluations, all positive exponents and total measure bounds. |
| [Finding](#finding) | [Residue maps](../../claims/Yin_C_G0926_v15.md#residue) | Both moduli, conjugation, classification, two equivalences, existence and scalar reduction for all compatible maps. |
| [Finding](#finding) | [Metrics](../../claims/Yin_C_G0926_v15.md#metrics) | Normality, both transports, derivative weights, squared losses and model (3). |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0926_v15.md#projection) | Invertibility, kernel, image, all sublattice volumes, model semistability, mass comparison and constants. |
| [Finding](#finding) | [Powered substitution](../../claims/Yin_C_G0926_v15.md#scope) | Failure in each order modulo four and precise limits of the obstruction. |
| [Finding](#finding) | [v14 (1) and (2)](../../claims/Yin_C_G0926_v14.md#statement) | Unit, signs, dyadic squares, phase existence and affinity estimates only, excluding the two global assertions modulo sixteen. |
| [Finding](#finding) | [v14 basis](../../claims/Yin_C_G0926_v14.md#basis) | Order of two, representatives, circular units and sign computation. |
| [Finding](#finding) | [v14 products](../../claims/Yin_C_G0926_v14.md#products) | Integer products (3), congruence, induction at every precision and the displayed residue root. |
| [Finding](#finding) | [v14 comparison](../../claims/Yin_C_G0926_v14.md#affinity) | Semistable graphs and (2) for the indicated cyclotomic pairs, including the prime-power extension. |
| [Finding](#finding) | [v11 definitions](../../claims/Yin_C_G0926_v11.md#paired-metric) | Trace multipliers, conjugate coordinates, metric and orthogonal involution. |
| [Finding](#finding) | [v11 duality](../../claims/Yin_C_G0926_v11.md#isodual) | Interpolation, unimodularity, isoduality, covolume and normal action. |
| [Finding](#finding) | [v11 compatibility](../../claims/Yin_C_G0926_v11.md#compatibility) | Bilinear test, intertwining, graph and index. |
| [Finding](#finding) | [v11 phases](../../claims/Yin_C_G0926_v11.md#phases) | Even modulus, common polynomial multipliers and independence of lifts. |
| [Finding](#finding) | [v11 multipliers](../../claims/Yin_C_G0926_v11.md#multipliers) | Both tests in (4) and their use with the common monic presentation. |
| [Finding](#finding) | [v11 mixed signs](../../claims/Yin_C_G0926_v11.md#mixed) | Nonsquareness and compatible maps for the v14 application. |
| [Finding](#finding) | [v11 field lines](../../claims/Yin_C_G0926_v11.md#lines) | Invariant subspaces, restriction determinants and semistability for v14 (2) only. |
| [Finding](#finding) | [v10 coordinates](../../claims/Yin_C_G0926_v10.md#metrics) | Real structure and multiplicity of complex embeddings. |
| [Finding](#finding) | [v10 coefficient](../../claims/Yin_C_G0926_v10.md#trace) | Top coefficient in (6), dual in the generated order and normal coordinates. |
| [Finding](#finding) | [v9 substitution](../../claims/Yin_C_G0926_v9.md#substitution) | Descent criterion for squaring on the first powered order, for comparison. |
| [Finding](#finding) | [v8 (D)](../../claims/Yin_C_G0926_v8.md#slopes) | Common slope, scale and exponent for the semistable graph. |
| [Finding](#finding) | [v8 (B)](../../claims/Yin_C_G0926_v8.md#determinant) | Upper bound at the scalar shape after scaling. |
| [Finding](#finding) | [v8 optimization](../../claims/Yin_C_G0926_v8.md#optimization) | Upper direction via fixed support, covariance, density, integration and penalty removal. |
| [Finding](#finding) | [v8 graded bound](../../claims/Yin_C_G0926_v8.md#graded) | Single-slope case of the first inequality in (D). |
| [Finding](#finding) | [v8 (H)](../../claims/Yin_C_G0926_v8.md#affinity-comparison) | Upper bound for all additive identifications with the actual mass denominator. |
| [Finding](#finding) | [v8 coset proof](../../claims/Yin_C_G0926_v8.md#fibres) | Product fibres and norm inequality at the two widths. |
| [Finding](#finding) | [v8 test](../../claims/Yin_C_G0926_v8.md#threshold) | Fixed parameters and existential scope of the comparison only. |
| [Finding](#finding) | [v7 affinity](../../claims/Yin_C_G0926_v7.md#statement) | Residue probabilities, scale, graph and affinity normalization. |
| [Finding](#finding) | [v7 powers](../../claims/Yin_C_G0926_v7.md#powers) | Dyadic pair, full degree and common presentation for the scope comparison. |
| [Finding](#finding) | [v5 weights](../../claims/Yin_C_G0926_v5.md#gaussians) | Centered masses and scale. |
| [Finding](#finding) | [v5 matrix Gaussian](../../claims/Yin_C_G0926_v5.md#slope) | Least slope and support convention. |
| [Finding](#finding) | [v5 duality](../../claims/Yin_C_G0926_v5.md#duality) | Periodization, convergence, zero frequency, growth and covariance under shifts. |
| [Finding](#finding) | [v5 variation](../../claims/Yin_C_G0926_v5.md#optimization) | Semicontinuity and variation on a fixed image. |
| [Finding](#finding) | [v1 slopes](../../claims/Yin_C_G0926_v1.md#statement) | Slope sign, normality and (2) for irreducible isometries. |
| [Finding](#finding) | [v1 vertices](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, projection, submodularity, vertex uniqueness and semistability. |
| [Finding](#finding) | [Gaussian transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | One-dimensional integral and scaling only. |
| [Finding](#finding) | [Periodization](../../claims/Yin_C_G0914_v26.md#uniform) | Unfolding and Fourier normalization only. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) for the genuine dyadic pair only. |
| [Finding](#finding) | [Coefficient gain](../../claims/Yin_C_G0904_v244.md#digits) | One extra binary digit under squaring only. |
| [Finding](#finding) | [Reciprocal discriminant](../../claims/Yin_C_G0220_v1.md#discriminant-divergence) | Comparison with the local factorization in (2) only. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic irreducibility, degree and integral basis at recorded statement depth. |
| [Finding](#finding) | [Circular units](../literature/DDK19/Yin_U001.md#sine-signatures) | Sine quotients and signature convention at conductor 29. |
| [Finding](#finding) | [Grayson](../literature/Gra84/Yin_U001.md#gra84-u001) | Slope conventions and irreducible isometries. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and comparison of scope only. |
| [Finding](#finding) | [Individual objective](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted gap and limits of the result only. |
