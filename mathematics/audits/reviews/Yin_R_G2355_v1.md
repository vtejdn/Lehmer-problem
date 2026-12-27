---
author: Yin
---

# Independent review of ramification for one orbit over a varying cyclotomic field

## Finding

I found no mathematical gap in (1), (2), (5) or the transfer including (7) of Yin_C_G0944_v1 under the stated hypotheses and with the external inputs specified below.
The estimate in (1) controls the relative difference \(\delta_L-\delta_K\).
This gives the transfer without subtracting \(\log e\), with the primitive size \(N_*\) for unrestricted \(g\).

I completed this intermediate proof review for Sheng Yin at `2026-12-27T18:42` UTC as a delegated Codex reviewer in a fresh isolated context.
I had no role in developing the proof.
I checked the entire working candidate at SHA-256 `69A19BC7E9DFEE6AEF1C82CD93B77C699BFE0C2B33A06B154455DE5622D13E65`.
I first formed my findings from its mathematical text, the proof in C940 v1 and the relevant original mathematics of ND26, withholding assessment histories and earlier findings.
I then compared the selected C940 decision, source inspections and relevant fixed reviews with the inputs used here.
I used no development discussion or defense.
This review makes no adoption or Task decision.

### Hypotheses, orbit and lattices

The directional width has a positive minimum on the sup norm unit sphere by the spanning hypothesis.
Distinct exponents give a nonzero constant term after clearing, degree at most \(2bN\) and a gap \(\Delta\ge\omega N/(t-1)\).
The scaled upper block is nonzero by the proper subsum assumption.
When the root has modulus above one, the negative of the lower block gains \(\Delta\) powers of decay.
Integrality bounds the coefficient contribution by one at finite places and the maximum of the conjugate coefficient sums bounds it by \(\mathcal H\) at infinity.
The product formula thus gives \(\Delta h(z)\le\log\mathcal H\).
Simplicity gives \(R(z^u)=z^{m+1}Q'(z)\ne0\) and multiplicity one for the selected relative factor, even if other roots repeat.
Each of the \(ed\) embeddings has its own pair \((\sigma,\alpha)\), with all coefficients evaluated through \(\sigma\).
For a finite prime of index \(a\) and residue degree \(f\), its \(af\) embeddings convert one step \(\log\ell/a\) into \(\log\mathrm N\mathfrak p\).
Complex conjugates both count.

The product of the diagonal LLL bounds on lengths contributes \(2^{k(k-1)/4}\) in rank \(k\).
The orthogonal covolume identity follows from primitive complementary wedges, and \(N\le\|u\|_2\le\sqrt n N\).
The normalized rows have singular value product at least \(1/\kappa\) and each singular value at most \(\sqrt n\), giving the asserted dual bound \(V\).
After completing the rows, adding integral multiples of \(u\) to the inverse columns preserves the first \(n-1\) row pairings and gives the stated \(h_i\).
The set \(\mathcal I\) is nonempty once \((\log N)^{(n-1)B_0}<N\).
The complementary short rows are part of an integral basis, so their kernel has both the indicated integral basis and a reduced basis of polylogarithmic lengths.
Thus a nonzero \(D_u F\) forces a nonzero short derivative, even when some relations stay bounded.
Deleting just row \(i\) gives the two torus characters by unimodularity.
The remaining normalized volume is at least the full one, giving \(BC\asymp_n N/\ell_i\), including the empty set of rows for \(n=2\).

### Labels, elimination and field discriminants

On each fibre the distinct \(T\)-powers have nonzero coefficients.
The binomial evaluation determinant is the Vandermonde divided by \(\prod_{k=0}^{t-1} k!\), also for negative exponents.
Hence \(2\le j_\eta<t\).
The nonzero transverse derivative makes the completed local equation a graph, with \(S-S_r\) of order \(j_\eta\).
Differentiation in characteristic zero gives order \(j_\eta-1\) for the restricted \(R\), excluding a common component through this point.
The two projection polynomials below give algebraicity even for a contact first found in a completion.
The stabilizer of \((\sigma,r)\) fixes \(\sigma K\) pointwise and fixes \(r\), so its orbit has exactly \(D_\eta\) labels.
This includes the case of identical polynomials for every \(\sigma\).

Clearing monomials leaves both widths of \(f\) positive and \(p\ne0\).
The generic syzygy after dividing by \(D\) gives rank \(h_0\) even at \(m_2=0\).
The quotients remain coprime geometrically by descent of a normalized common factor and its distinct conjugates.
At an isolated point \(D\) is nonzero.
Above \(x_0\) at least one specialized quotient survives, so the \(k\) second coordinates are distinct roots of a polynomial of degree at most \(h_0\).
After extracting the specialized gcd factor, evaluation at those \(k\) coordinates imposes \(k\) independent conditions on polynomials of degree below \(h_0\).
This forces rank at most \(h_0-k\) even with leading coefficient loss, giving order at least \(k\) in any chosen nonzero maximal minor.

A single integral minor over \(K\) of degree \(O_{\mathcal B}(BC)\) has conjugate lengths bounded by \(h_0!((1+bN)H_\sigma)^{h_0}\).
The product over all embeddings belongs to \(\mathbb Z[x]\), with log length \(O_{\mathcal B}(eC\log N)\) and degree \(O_{\mathcal B}(eBC)\).
Orders add over coincident projections and embeddings.
The label count above a coordinate is constant on its absolute orbit, so Gauss divisibility and the primitive height formula give the sum of the \(x\)-heights with exactly these multiplicities.
The other projection exchanges \(B,C\).
Multiplying the two height bounds by \(B,C\), respectively, controls the \(r_k\).
The derivative and binomial coefficients have conjugate lengths at most \(\mathcal H\) times a fixed power of \(N\) up to a support constant.
They are integral, so absolute log moduli of the coordinates suffice for the Laurent powers at finite places.

For the basis argument, the coprime quotients have finite common locus by the two resultants, with no common point if both omit one variable.
The choices of \(x_0,y_0\) avoid the projections and the finitely many leading coefficient and evaluation obstructions over the infinite field \(\sigma K\).
After reciprocal changes, the leading \(X\)-coefficients have exact degrees \(s_l'\), are nonzero at zero and have no common nonzero root.
The symmetric assertions hold for \(Y\).
For \(m'\ge s_1'+s_2'\), the syzygy dimension \(m'-s_1'-s_2'+1\) gives image dimension \(m'+1\) in the coefficient reduction.
Thus the first reduction preserves the chosen \(Y\)-bound and the second preserves the achieved \(X\)-bound, including zero individual degrees.
Polynomial values generate the field since the coordinates are algebraic.
The common clearing multiplier is nonzero and takes the reduced values into the span of the original monomials in the same rectangle.

Multiplication of a selected field basis by the \(e\) powers of \(\sigma\zeta\) gives a rational basis with unchanged local maxima.
For the generated fractional ideal the squared modulus of the embedding determinant equals the squared ideal norm times the absolute discriminant and the squared integral index.
The finite log maxima sum with local degrees to minus the log ideal norm.
Hadamard therefore gives (3), including \(\delta_K\le\log e\), and the rectangle gives the bound \(8b(Bh(x)+Ch(y))\) beyond \(\log D_\eta\).
Since \(D_\eta\ll_{\mathcal B}eM_i\ll_{\mathcal B}N^2\), these sums prove (6) with one factor of \(e\).

### Uniform height input and exceptional primes

I used Khai-Hoan Nguyen-Dang, *Schinzel's factorization conjecture*, Hexagon 2612.05226v1, printed and PDF pp. 5–22.
The PDF, ND26 U001 and Ser26 U001 match the digests in R2337, and ND26 U002 matches the digest in R2340.
R2340 covers the fixed source argument and its stated applications.
I checked the varying inputs separately.

For ND26 (2.1) the prime sums count ideals once and \(\delta_M\) occurs inside the factor \(U^{C_*}\).
I checked the deduction in §2 with the recorded covering and two-step inputs.
In particular, one finite valuation step has normalized weight \(\log\mathrm N\mathfrak p/D_M\).
At finite places rounding at nonunits costs at most \(B(K+1)\) steps in the notation of Lemma 2.2, and at units twice the rounded order covers the excess.
The four charts give the mean lower bound \(U\mathcal E/2-2h-10BK(1+\rho)\) with \(B=U^2,\ K=2B\) here.
The scaled trace dual has minimum at least \(\sqrt{D_M}\exp(-M_0')\), where \(M_0'\) is the sum of the normalized log discriminant, normalized log ideal norm and mean archimedean scaling exponent on p. 7.
The cube bound in U001 gives a Euclidean covering radius at most \(4D_M\exp(M_0')\sqrt{\log(8D_M)/\pi}\).
The comparison uses \(1-2\alpha>\beta\) at the recorded parameters.
The prime count at modulus one gives a prime \(p_0\ll1+\log\mathrm N I\) coprime to \(\mathrm N I\).
Taking the least power of \(p_0\) reaching eight times the radius bound preserves the finite orders and places each scaled infinite modulus between \(13/24\) and \(19/24\).
The resulting height is \(O(h+1+\log D_M+\delta_M)\) with absolute constant.

I accepted the two-step input at the recorded Ser26 specialization of commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`, as checked in R2334 and used in R2337.
The range uses \((2,2,32,U,32^{18},0)\), width \(27\le32\), zero chart weights, the unit modulus and arbitrary number fields.
The integer charts use one inverse, even when the polynomial in C944 has varying algebraic coefficients.
Those coefficients enter the value \(S_r\) and its field through the critical point construction.
The two tests of §2 use one point and the same seminorm sets fixed before all test polynomial choices.
For \(Y=U^{32}\) the bound is weight \(Y^2\ell\) and the multiplier ghost is \(\lambda_0^\ell\).
The strip has \(B(\ell+1)+1\) monomials against at most \((U+1)(U+2)\ell/2\) conditions.
For \(\ell>(K+1)B\) the translated derivatives clear the three nontrivial charts by the lower bounds in Lemma 2.4.
For a common irreducible factor \(J\) of positive \(Z\)-degree occurring to order \(a\le B<\ell\) in the initial polynomial, the derivative of order \(a\) modulo \(J\) forces \(J\mid\partial J\).
The ideal would then be stable under \(\partial^\ell=\partial_Z\), impossible since \(0<\deg_Z J<\ell\).
Over \(\overline{\mathbb F}_\ell\) a coprime combination and the adjugate give multipliers of weight below \(2B^2\ell\) in the elimination, with the univariate case immediate.
The strict weight margin turns simultaneous decay into modulus below one for the resulting nonzero univariate polynomial if \(\lvert\xi_0\rvert>1\).
Leading term dominance excludes this case, and the empty lists then force \(\pi(1)=0\).
With auxiliary height threshold \(Uh\) in the large range, the mean inequalities give \(\mathcal E\le6h/U+40U^3(1+\rho)\).
The field error absorbs the constant part of this last term, and \(\mathcal E\le h+\log 2\) covers bounded \(U\) or small height.

For \(S_r\ne1\) the use in C944 costs \(\ell_i\) in height and no such factor in the radical.
With \(U=\lceil(\log N)^6\rceil\) the first term sums to \(O_{\mathcal B}(eN/(\log N)^5)\).
The other powers on \(eM_i\) are \(19,7C_*,6C_*+1\), all below \(B_0-5\).
Ramified primes weigh at most \(\delta_{E_\eta}\) after normalization by \(D_\eta\).
Each nonzero embedded coefficient contributes at most \(2\log\mathcal H\) to the normalized exclusion, and (6) covers the other nonunits.
This includes ramification inherited from the ground field.
The case \(S_r=1\) is excluded from (2.1) throughout.

### Derivatives and finite places

The adjugate gives \(q\mid\det W\) by primitivity, so \(v(t!q)\) has bounded total per embedding.
Proper subsums and the nonzero short derivatives are conjugates of fixed evaluations for each instance.
Their heights cost \(O_{\mathcal B}(\log\mathcal H+\log\log N)\) by the gap bound and the polylogarithmic lengths.
Thus (8) holds with \(ed\) and the extra \(\log\mathcal H\) at infinity.
The divided exponents include zero and have gcd one, so even over a prime dividing \(q\) there are two or more classes.
The class products are comaximal over \(\mathbb Z_\ell\), and clearing \(q^{t-1}\) in the interpolant costs at most \((t-1)E\).
The constant derivative term vanishes and iteration of \((1+Z)\partial_Z\) has integral coefficients, proving (9).
At infinity every mixed divided difference divides by a distance at least \(\omega/(t-1)\).
The Newton length bound times \((t-1)!\) is at most \(J_0\), giving (10) without any separation inside a block.

When \(v(R)>E\), the integral short basis expansions force some \(v(A_i)\le E\).
The largest monomial normalization works with integral nonunit coefficients and with negative exponents.
It gives \(|v(\lambda)|\le bE\) and \(0\le v(a)\le(b+1)E\).
After scaling, recursion has unit linear coefficient and gives an integral solution, with \(f_Y/a\) a unit on the graph.
Divisibility by \(\phi\) and the derivative loss at most \(v(t!)\) give a coefficient of \(\phi'\) of order at most \(t-2\) and valuation at most \(C_f E\), with \(\phi'(0)=-a\lambda R(\beta)\ne0\).

I rechecked C940 v1 through its application and compared the selected decision with R2336.
Omitting the assessment sections and keeping one trailing newline reproduces the C940 working hash in R2336.
On a closed disc the largest maximizing index makes the normalized tail strictly smaller than one.
Bounded monic division extends by density and the quotient iteration contracts by the tail norm.
The resulting unit preserves orders under translation, and splitting the monic polynomial by approximation works since successive nearest roots have distances tending to zero in the ultrametric.
Evaluation at zero gives the logarithmic identity, including boundary zeros and the constant case.
At radius \(\exp(-b')\) with \(b'>\Lambda E\) the Gauss minimum is at most \(C_f E+(t-2)b'\), strictly below every higher weight.
Exhaustion through value group radii gives (11) with at most \(t-2\) zeros even for \(E=0\).
The argument uses no disputed assertion about successive critical radii in Che09b.

Each zero gives the indicated labelled critical point by implicit differentiation.
The affine change of \(T\) preserves the graph order, hence multiplicity \(j_\eta-1\).
For \(S_r\ne1\) the increment has valuation at least \(v(w)>v(a)\), and \(\lambda A_\eta\) has valuation \(v(a)\).
All normalized higher coefficients are integral since the coordinate changes are units, giving (12) by strict dominance.
For \(S_r=1\) the central root has order \(j_\eta\) and cannot be the chosen simple root.

At a good contact of order one, \(T_r,\alpha\) are units and the reduction has exact order \(j=j_\eta\) by the unit \(L_\eta\).
The leading coefficient is a unit.
Coprime monic Hensel lifting over the complete unramified field \(U\) gives a degree \(j\) Eisenstein factor, also when the complement is constant.
Hence \(v(\alpha/T_r-1)=\log\ell/j\) and \(U(\alpha)\) has absolute ramification index \(j\).
The completion \(W=\mathbb Q_\ell(\sigma K,\alpha)\) is a subfield.
The common residue has order prime to \(\ell\), so its unique root of unity lift \(\theta\) of that order lies in both \(U,W\).
Unramifiedness gives \(v(T_r-\theta)\ge\log\ell\), forcing \(v(\alpha-\theta)=\log\ell/j\) and index \(j\) in \(W\).
Since \(\ell>j\), the leading derivative term alone has valuation \((j-1)\log\ell/j\).
The complementary factor and the chain rule factors are units.

Removing the pair once, regardless of other contacts, costs at most \((j-1)\log\mathrm N\mathfrak P\) over its \(jf\) possible embeddings.
The induced ground completion lies in \(U\), so its different exponent vanishes.
Trace transitivity and localization of the inverse different give (13), placing this entire tame cost in the relative different.
Its other exponents are nonnegative by trace integrality.
No unramifiedness assumption on other primes over \(\ell\) enters.

For each remaining \((i,\sigma,r,\ell)\), different embeddings give distinct roots and \(T_r\) determines the zero for each assigned pair.
Translation preserves the Gauss norm and removing the central power leaves the same norm.
Multiplicativity bounds the sum of positive root valuations by the constant valuation minus the minimum coefficient valuation, once per group with multiplicity factor at most \(t\).
The monomial cost is at most \(3bN|v(T_r)|\le3b\sum_k|v(r_k)|\), since \(v(S_r)=0\) and the coefficients are integral.
The center uses (12) or \(L_\eta\).
Every remaining positive order satisfies \(k\le2(k-1)_++\mathbf1_{\rm bad}\).
Even a subset of the embeddings at one prime costs at most \(k\log\mathrm N\mathfrak p\).
The \(D_\eta\) copies of the normalized estimates in its label orbit supply exactly the unnormalized prime and height sums.
Together with (8) this proves (14) with coefficient one on \(ed(\delta_L-\delta_K)\).

### The two complex radii

The transverse coefficients of \(p_l\) pair it with the unit rows, and its coefficient along \(u/N\) is bounded by \(\|p_l\|_2\) since \(N\le\|u\|_2\).
The term \(1+\log(1+\max_l\|p_l\|_2)\) in \(E\) makes \(n\max_l\|p_l\|_2\exp(-C_0 E)<\exp(-E)\).
This forces the stated transverse lower bound whenever the longitudinal derivative is small.
The bounds \(b,bV\) on the frequencies and \(\mathcal H\le\exp(E)\) give the stated \(M\) through two derivatives.
The contraction has ratio at most \(1/4\) and moves zero by at most \(r_0/8\).
Since \(r_0^2\ge\exp(-2(M_0+C_0)E)/64>\rho\), the graph and its derivative bounds hold on the closed Cauchy disc.

In the product for \(f(s,0)\), (10) and the coefficient bound \(M\rho^{-t}\) on the integral give a coefficient of \(\phi'\) through order \(t-2\) of modulus at least \(\exp(-C_2 E)\).
After division by \(D'\) the geometric tail on \(|Z|\le2\) is at most \(2^t\exp((tC_1+C_2)E-l)<\epsilon_t/2\).
The excluded intervals of radii have total length at most \((t-2)/(2t)\).
On a remaining circle the product over roots gives the lower bound \(\epsilon_t\), also for a constant truncation.
Rouché gives at most \(t-2\) zeros with multiplicity.
Jensen uses \(|\phi'(0)|=|R(\beta)/N|/m_0\) and loses at most \((t-2)\log 2\) in shrinking the sum, so \(C_4\) suffices in (15).
At a zero \(f_s=0\) and \(f_w=\ell_i A_\eta\ne0\), giving exactly (16).

At \(l_0\), both parameters are bounded by \((\log N)^{-10}\).
For one label the period of \(w\) gives \(O(1+\ell_i(\log N)^{-10})\) choices.
For fixed \(w\) the distinct frequencies give a nonzero initial derivative vector, even if the embedded coefficients have very different moduli.
After normalization the companion matrix has row sums at most \((1+b)^t\).
The exponential bound on radius four and Cauchy's lower bound \(1/(t-1)!\) somewhere in radius one give the stated Jensen count with gain \(\log(3/2)\) per zero.
No inverse Vandermonde bound is needed.
Primitivity recovers \(\alpha\) from \(\beta\), and this root together with \(\sigma\) in the label determines the embedding.
This proves (17), so the second use of (15) spends the extra \(\log N\) on at most \(O_{\mathcal B}(eN/(\log N)^{10})\) embeddings.

For \(l=C_5(E+\log N)\), the bound \(10(1+V)N\exp(C_1 E)|s|\) controls the two reciprocal displacements, \(|\xi|\) and \(|S_r-1|\).
It is at most \(\exp(-l/2)\).
When \(S_r\ne1\), dividing the quadratic remainder by the linear term costs at most a support constant times \(N^3\exp((1+b(2+V)+C_0)E-l/2)\).
The displayed \(C_5/2\) exceeds both the coefficient of \(E\) and \(3\), so this is uniformly below \(1/4\) eventually, even for unbounded \(E\).
Thus the center estimate holds, and simplicity excludes zero displacement for \(S_r=1\).
The inequality \(\exp(l)\ge10(1+V)N^3\exp(C_1 E)\) gives the Jensen comparison at radius \(N^{-2}\).

Each \((i,\sigma,r)\) group uses distinct displacements up to the local multiplicity bound.
After removal of the central power the Laurent expression is holomorphic near the closed disc, since its possible pole at \(-1\) lies outside.
The perturbations cost bounded factors by \(N|\xi|=o(1)\) and \(N|Z|=1/N\).
The remaining boundary cost uses \(\log\mathcal H\le\log N\), the coordinate log moduli and at most \(2t\log N\) for the removed power.
The center uses \(L_\eta\) or the lower bound \(|A_\eta||S_r-1|/2\).
The sums over full label orbits bound these costs by (6) and the infinite part of (4), proving (18).

### Product formula and applications

The product formula uses the unscaled nonzero \(R(z^u)\), so (18) leaves \(ed\log N\) as main term to compare with (14).
Division by \(ed\) leaves \(N/(d(\log N)^5)\) in (1).
All large size thresholds in this estimate use only the support and absolute inputs under \(e,\mathcal H\le N\).
The hypotheses \(e=N^{o(1)}\) and \(\mathcal H=N^{o(1)}\) ensure these size bounds eventually.
The fixed term count makes the maximum and sum versions of the coefficient bound equivalent at this scale.

In the simplex, \(d\le2N\) and the assumed lower bound makes the last error at most \(1/(c\log N)\).
Consequently \(\log d/\log N\to1\), while (3) on the power basis adds at most \(2(d-1)h(z)=O_n(\log H_0)=o(\log N)\) above \(\log d\).
This gives both conclusions of (2) with the stated subsum and degree assumptions retained for units.
In the torsion application every grouped coefficient is integral with conjugate length bounded in aggregate by the fixed coefficient sum.
Growing \(\nu\) forces \(N\to\infty\) and excludes each fixed projected collision eventually.
The assumed \(d\gg_H N\psi(N)\) absorbs the residual error, giving the relative bound before (5).
The support, simplicity, subsum and degree requirements remain hypotheses.
Strictness, joint irreducibility and the lower height bound are compatible additional restrictions.

For the transfer, \(gz^{g-1}\ne0\) preserves simplicity, and subsums agree under \(z_*=z^g\).
The relation lattice is unchanged, \(h(z_*)=g h(z)\) and the equation \(z^g=z_*\) gives \(d_*\le d\le g d_*\).
In either polylogarithmic range \(\log N_*=\log N-O_A(\log\log N)\) and \(\psi(N_*)/\psi(N)\to1\).
Thus the subpower field condition transfers, and \(d_*\ge d/g\) transfers the degree lower bound from size \(N\) to \(N_*\).

The relative polynomial is separable with nonzero constant term.
Local primitive scaling preserves the quotient defining \(D_K(P)\).
The two truncation expressions prove integrality component by component even for nonintegral roots.
Their triangular determinant \(p_d^{d-1}\) turns the squared Vandermonde into the polynomial discriminant, with the empty case valid for \(d=1\).
The index square gives divisibility by the maximal order discriminant.
Its local order is the length of the trace dual modulo the order, obtained by weighting each different exponent by its relative residue degree.
The local weight of a ground uniformizer is \(\log\mathrm N\mathfrak p_v/e\).
Hence \(D_K(P)\ge d(\delta_L-\delta_K)\ge d(\delta_{L_*}-\delta_K)\) by integrality in the tower.
Applying the relative estimate at \(N_*\) proves the unrestricted transfer at that scale.
Only the polylogarithmic cases use absorption of \(\log g\) to reach (7) at \(N\).

### Source evidence and limits

The cited inputs suffice at the inspected scope.
I used LLL82 for reduction, Con26g for the trace dual and primewise different bounds, and the recorded Hensel statements for complete local rings.
I used the covering and prime count at the scope of ND26 U001, Ban95 and Ked07.
The sharper covering attribution and the original Serre locator in ND26 remain unchecked here.
The recorded alternative passages suffice for the bounds used.
I relied on the Ser26 transcription, the reported external build and kernel checks, and the correspondence of selected exported declarations with the pinned release.
The Witt declarations are intermediate results, and the J218 reference traversal supplies no type check.
I did not rebuild the formal project, run a kernel, repeat the export checks or independently prove Witt vanishing.
This finding covers one specified orbit and gives no general common-zero exclusion, simultaneous cover irreducibility, extension of ND26 Theorem 4.1 or resolution of the unrestricted Mahler measure problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C944 sources](../../claims/Yin_C_G0944_v1.md#origin) | I distinguished the mathematical inputs from the fixed source comparison and provenance. |
| [Finding](#finding) | [C944 statement](../../claims/Yin_C_G0944_v1.md#statement) | I checked all hypotheses and quantifiers in (1), (2), (5) and the transfer including (7). |
| [Finding](#finding) | [Line and orbit](../../claims/Yin_C_G0944_v1.md#line) | I checked the gap, degree, simplicity and all embedding weights. |
| [Finding](#finding) | [Subtori](../../claims/Yin_C_G0944_v1.md#lattice) | I checked reduction, saturation and both bases with Euclidean lattice lengths and the sup norm for the size of the direction. |
| [Finding](#finding) | [Critical labels](../../claims/Yin_C_G0944_v1.md#critical) | I checked graph order, isolation and the full stabilizer of each label. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G0944_v1.md#minor) | I checked common components, rank loss, norm multiplicities and both projection bounds. |
| [Finding](#finding) | [Critical fields](../../claims/Yin_C_G0944_v1.md#fields) | I checked the reciprocal changes, bounded monomials, cyclotomic basis and (3). |
| [Finding](#finding) | [Excess and bad primes](../../claims/Yin_C_G0944_v1.md#excess) | I checked the uniform substitution, ramification and every nonunit exclusion. |
| [Finding](#finding) | [Local coefficients](../../claims/Yin_C_G0944_v1.md#local) | I checked (8) through (10) with changing coefficients and short relations. |
| [Finding](#finding) | [Finite assignments](../../claims/Yin_C_G0944_v1.md#finite) | I checked the graph, C940 parameters, multiplicities and the two cases of the central value. |
| [Finding](#finding) | [Good contacts](../../claims/Yin_C_G0944_v1.md#tame) | I checked Hensel lifting, both indices, derivative valuation and the relative different in (13). |
| [Finding](#finding) | [Other contacts](../../claims/Yin_C_G0944_v1.md#groups) | I checked the Gauss norm and the orbit accounting in (14). |
| [Finding](#finding) | [Complex graph](../../claims/Yin_C_G0944_v1.md#complex) | I checked the constants, tail, boundary, zero count and critical coordinates in (15) and (16). |
| [Finding](#finding) | [First radius](../../claims/Yin_C_G0944_v1.md#radii) | I checked the period count, differential equation and embedding count in (17). |
| [Finding](#finding) | [Second radius](../../claims/Yin_C_G0944_v1.md#jensen) | I checked the uniform displacement and remainder bounds and grouped Jensen sums in (18). |
| [Finding](#finding) | [Product formula](../../claims/Yin_C_G0944_v1.md#product) | I checked the coefficient one, simplex limit and relative torsion estimate. |
| [Finding](#finding) | [Tower](../../claims/Yin_C_G0944_v1.md#tower) | I checked both degree scales, local discriminant divisibility and the transfer without field loss. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0944_v1.md#limits) | I checked the primitive scale for unrestricted powers and the limits of the consequences. |
| [Finding](#finding) | [C940 v1 statement](../../claims/Yin_C_G0940_v1.md#statement) | I matched the disc hypotheses and (2) and (3) to the series in C944. |
| [Finding](#finding) | [C940 scaling](../../claims/Yin_C_G0940_v1.md#gauss) | I checked completeness, translation, normalization and index zero. |
| [Finding](#finding) | [C940 division](../../claims/Yin_C_G0940_v1.md#division) | I checked both operator bounds and extension by density. |
| [Finding](#finding) | [C940 contraction](../../claims/Yin_C_G0940_v1.md#contraction) | I checked the strict tail, unit and monic factor. |
| [Finding](#finding) | [C940 roots](../../claims/Yin_C_G0940_v1.md#roots) | I checked splitting, orders and evaluation at the origin. |
| [Finding](#finding) | [C940 application](../../claims/Yin_C_G0940_v1.md#application) | I checked the weighted minimum and exhaustion even at zero error. |
| [Finding](#finding) | [C940 limits](../../claims/Yin_C_G0940_v1.md#scope) | I checked the separate series construction required of the consumer. |
| [Finding](#finding) | [C940 decision](../../claims/Yin_C_G0940_v1.md#decision-closed-disc-formula) | I compared the selected proved scope with the mathematical body after initial review. |
| [Finding](#finding) | [R2336 v1](Yin_R_G2336_v1.md#finding) | I matched the earlier C940 working hash and checked the recorded scope of (3). |
| [Finding](#finding) | [R2336 targets](Yin_R_G2336_v1.md#review-bindings) | I compared the C940 statement and argument targets in the prior finding. |
| [Finding](#finding) | [Che09b U001](../literature/Che09b/Yin_U001.md#replacement) | I checked the distinction between the division method and the successive radius issues. |
| [Finding](#finding) | [LLL82 U001 reduction](../literature/LLL82/Yin_U001.md#reduction) | I used Proposition (1.6), inequality (1.7), on the diagonal. |
| [Finding](#finding) | [LLL82 U001 basis](../literature/LLL82/Yin_U001.md#complexity) | I used Algorithm (1.15) and the integral Gram matrix scope of Remark (1.38). |
| [Finding](#finding) | [Con26g U001](../literature/Con26g/Yin_U001.md#con26g-u001) | I matched Definition 4.1, Theorem 4.8 and (4.12) to the trace and tame normalizations. |
| [Finding](#finding) | [ND26 edition](../literature/ND26/readme.md#edition) | I matched Hexagon 2612.05226v1 and its printed and PDF page numbering. |
| [Finding](#finding) | [ND26 §2](../../literature/pdf/ND26--hexagon-v1.pdf#page=5) | I checked the height conventions, (2.1) and the four local rows on pp. 5–7. |
| [Finding](#finding) | [ND26 Witt tests](../../literature/pdf/ND26--hexagon-v1.pdf#page=8) | I checked the two-step interface and the deduction of Lemma 2.3 on pp. 8–9. |
| [Finding](#finding) | [ND26 exponent](../../literature/pdf/ND26--hexagon-v1.pdf#page=10) | I checked the strip argument, elimination and final range on pp. 9–10. |
| [Finding](#finding) | [ND26 §3](../../literature/pdf/ND26--hexagon-v1.pdf#page=11) | I compared the fixed equation on pp. 11–20 with the varying argument section by section. |
| [Finding](#finding) | [ND26 residue basis](../../literature/pdf/ND26--hexagon-v1.pdf#page=14) | I compared the rectangle and the discriminant estimate with the direct algebraic proof in C944. |
| [Finding](#finding) | [ND26 §4](../../literature/pdf/ND26--hexagon-v1.pdf#page=21) | I checked the finite Gauss norm definition and the separate assumptions of Theorem 4.1. |
| [Finding](#finding) | [ND26 (4.4)](../../literature/pdf/ND26--hexagon-v1.pdf#page=22) | I checked local truncations and the relative comparison at the start of §4.1. |
| [Finding](#finding) | [ND26 U001 statement](../literature/ND26/Yin_U001.md#nd26-u001) | I checked all fields, the normalized excess, the radical and the placement of the field error. |
| [Finding](#finding) | [ND26 U001 charts](../literature/ND26/Yin_U001.md#charts) | I checked the rounding and multiplier lower bound in Lemma 2.2. |
| [Finding](#finding) | [ND26 U001 approximation](../literature/ND26/Yin_U001.md#approximation) | I checked the dual minimum, alternative covering radius and common auxiliary number. |
| [Finding](#finding) | [ND26 U001 Witt input](../literature/ND26/Yin_U001.md#witt) | I checked the two families, order of tests and strict weight margin. |
| [Finding](#finding) | [ND26 U001 elimination](../literature/ND26/Yin_U001.md#auxiliary) | I checked the strip dimension, derivatives, chart exponents and resultant. |
| [Finding](#finding) | [ND26 U001 conclusion](../literature/ND26/Yin_U001.md#conclusion) | I checked the large and small height cases and the absolute constants. |
| [Finding](#finding) | [Ban95 U001 norms](../literature/Ban95/Yin_U001.md#lattice-conventions) | I checked the dual and norm conventions used for the covering radius. |
| [Finding](#finding) | [Ban95 U001 bound](../literature/Ban95/Yin_U001.md#cube-covering) | I used the recorded cube specialization of Lemmas 1.5, 2.6 and 2.10. |
| [Finding](#finding) | [Ban95 U001 comparison](../literature/Ban95/Yin_U001.md#comparison-sign) | I checked the strict comparison at the indicated parameters. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I used Theorem 4 at modulus one to obtain the auxiliary prime. |
| [Finding](#finding) | [Ser26 U001 scope](../literature/Ser26/Yin_U001.md#ser26-u001) | I matched the named source release with the two-step input. |
| [Finding](#finding) | [Ser26 U001 range](../literature/Ser26/Yin_U001.md#parameters) | I checked the range and normalization for arbitrary field degree. |
| [Finding](#finding) | [Ser26 U001 charts](../literature/Ser26/Yin_U001.md#charts) | I checked chart size, inverse, zero weights and the place average. |
| [Finding](#finding) | [Ser26 U001 tests](../literature/Ser26/Yin_U001.md#chain) | I checked the common chain, ghost multiplier and weighted decay. |
| [Finding](#finding) | [Ser26 U001 evidence](../literature/Ser26/Yin_U001.md#verification) | I used the reported external checks at the stated trust boundary. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#finding) | I matched the fixed two-step review to Ser26 U001 and the ND26 release. |
| [Finding](#finding) | [R2334 range](Yin_R_G2334_v1.md#range-and-input-point) | I checked the stated parameter substitutions and the number field instance. |
| [Finding](#finding) | [R2334 charts](Yin_R_G2334_v1.md#size-charts-and-local-choices) | I compared the size and local conditions with the two families. |
| [Finding](#finding) | [R2334 tests](Yin_R_G2334_v1.md#the-two-tests) | I checked the interpretation of the common point, seminorms and tests. |
| [Finding](#finding) | [R2334 evidence](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the reported export correspondence and the limits of the intermediate theorem evidence. |
| [Finding](#finding) | [R2334 targets](Yin_R_G2334_v1.md#review-bindings) | I compared the targets for the Ser26 transcription with the inspected unit. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#finding) | I matched the fixed review of (2.1) and its input digests. |
| [Finding](#finding) | [R2337 approximation](Yin_R_G2337_v1.md#simultaneous-approximation-and-the-covering-constant) | I compared the covering substitution and the prime and denominator estimates. |
| [Finding](#finding) | [R2337 Witt interface](Yin_R_G2337_v1.md#the-two-step-input-and-the-polynomial-criterion) | I checked the recorded use of both tests in Lemma 2.3. |
| [Finding](#finding) | [R2337 limits](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked the uniform threshold and the extent of external reliance. |
| [Finding](#finding) | [R2337 targets](Yin_R_G2337_v1.md#review-bindings) | I compared the binding scope for ND26, Ser26 and their supporting evidence. |
| [Finding](#finding) | [ND26 U002 scope](../literature/ND26/Yin_U002.md#nd26-u002) | I distinguished the fixed equation and the separate closed-disc argument. |
| [Finding](#finding) | [ND26 U002 conventions](../literature/ND26/Yin_U002.md#nd26-u002-statement) | I compared the original length, height and excess conventions. |
| [Finding](#finding) | [ND26 U002 gap](../literature/ND26/Yin_U002.md#nd26-u002-simple) | I checked the block height argument with nonvanishing supplied as a hypothesis. |
| [Finding](#finding) | [ND26 U002 subtori](../literature/ND26/Yin_U002.md#nd26-u002-curves) | I checked the lattice and graph construction in §3.2. |
| [Finding](#finding) | [ND26 U002 projections](../literature/ND26/Yin_U002.md#nd26-u002-heights) | I compared the two projection orders and the required residue basis in §3.3. |
| [Finding](#finding) | [ND26 U002 excess](../literature/ND26/Yin_U002.md#nd26-u002-excess) | I compared the substitution in (3.5) with the explicit error in C944. |
| [Finding](#finding) | [ND26 U002 coefficients](../literature/ND26/Yin_U002.md#nd26-u002-local) | I checked both interpolation arguments in §3.4. |
| [Finding](#finding) | [ND26 U002 graph](../literature/ND26/Yin_U002.md#nd26-u002-finite) | I compared the assumptions for (3.11) and the finite critical assignments. |
| [Finding](#finding) | [ND26 U002 different](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the primewise trace test and the tame equality from Con26g. |
| [Finding](#finding) | [ND26 U002 lifting](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I used the recorded Hensel statements in Tags 04GM and 04GG for the coprime factors. |
| [Finding](#finding) | [ND26 U002 contacts](../literature/ND26/Yin_U002.md#nd26-u002-tame) | I compared the single charge and the grouped Gauss norm estimate in §3.5. |
| [Finding](#finding) | [ND26 U002 complex estimate](../literature/ND26/Yin_U002.md#nd26-u002-infinity) | I compared the graph, tail and Jensen terms in §3.6. |
| [Finding](#finding) | [ND26 U002 radii](../literature/ND26/Yin_U002.md#nd26-u002-discs) | I checked the counting and summation scales against the labelled argument. |
| [Finding](#finding) | [R2340 v1](Yin_R_G2340_v1.md#finding) | I checked the scope and input identification of the fixed source review. |
| [Finding](#finding) | [R2340 limits](Yin_R_G2340_v1.md#evidence-limits) | I checked the boundary of the source and analytic evidence. |
| [Finding](#finding) | [R2340 targets](Yin_R_G2340_v1.md#review-bindings) | I compared the fixed §3 and C940 targets to distinguish the new varying argument. |
| [Finding](#finding) | [ND26 U003 normalization](../literature/ND26/Yin_U003.md#nd26-u003-statement) | I checked the definition of the discriminant sum and the separate fixed-field theorem. |
| [Finding](#finding) | [ND26 U003 comparison](../literature/ND26/Yin_U003.md#nd26-u003-local) | I checked (4.4) for a single irreducible polynomial up to scalar. |
| [Finding](#finding) | [ND26 U004 context](../literature/ND26/Yin_U004.md#nd26-u004-plane) | I identified the simultaneous cover conclusion excluded from this review. |
| [Finding](#finding) | [ND26 U005 context](../literature/ND26/Yin_U005.md#nd26-u005-arithmetic) | I compared the primitive scale in fixed-field §7.1 with the tower used here. |
