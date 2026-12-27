---
author: Yin
---

# Independent review of factor widths and sparse rational relations at strict records

## Finding

I found no mathematical gap in [C944 v4](../../claims/Yin_C_G0944_v4.md#statement) at the stated scope.
The width estimate (1) holds simultaneously for all real directions in characteristic zero.
The coordinate, lattice and plane arguments give (6)–(10) with the stated subsequence and rank qualifications.
Both inequalities in (2) and the concluding consequences follow assuming the specified statements of C944 v1 and v2.
This finding gives no verdict on the unrestricted Lehmer problem.

I completed this review at 2026-12-27T18:42 UTC for Sheng Yin, the human record author under the key Yin.
I worked as a delegated agent in a fresh isolated context with no role in proof development.
I formed my initial findings from the candidate, mathematical inputs and cited theorem statements before consulting decisions and review findings.
I then compared the relevant source inspections and fixed evidence at their actual uses.
I checked the entire working candidate of 2026-12-27 with SHA-256 `C44D4FFF89B43519F8E2D8CD6E22A98845943C404A2D605DEC5E29DC1C414079`.
My review of v1 and v2 covers the statement substitutions only.
Their proofs remain separate review objects.

### The component and the quotient

For each real functional, the product of the two maximal forms survives in the Laurent domain.
This proves the Minkowski sum identity even in a direction with ties, and gives width additivity in both orientations.
After translating the chosen geometric factor \(f\), multiplication by it preserves each coset of its support difference lattice.
Every occupied coset of \(F\) therefore gives a zero sum at the point, forcing a single coset and hence full rank of \(Q=\mathcal N(f)\).
Subtracting a constant minimal relation to eliminate one label decomposes any relation by induction on its support.
The restriction to each connected component consequently vanishes in the quotient ring, where evaluation at the point is defined.
The subsum condition forces connectivity even when the displayed relation has additional independent relations on its support.

If \(f\) divided \(\theta_\kappa f\), the support containment in \(Q\) would force every coordinate minimum and maximum of the quotient to be zero.
Distinct \(\kappa\)-levels rule out a scalar multiplier in characteristic zero.
Positive \(\kappa\)-width also rules out a relation among the other coordinates, and the equation makes \(X_\kappa\) algebraic over them.
The tangent derivations have invertible diagonal values on this transcendence basis.
Separability gives the extension formula in the candidate, so a transcendental element can have derivative one and the common constants in \(E\) are exactly \(k\).
This reasoning works over the algebraic closure of any characteristic-zero field.

For a minimal relation of length \(p\), stabilization of the ordered derivative spans gives a stable space by the product rule.
Differentiated pivot rows have zero pivot coordinates and therefore vanish.
A stabilized rank below \(p-1\) would give at least two independent constant relations.
Thus order \(p-2\) suffices, including order zero for \(p=2\), without commuting the derivations.
Each normalized derivative adds at most one copy of \(Q\) to the support bound.
The determinant uses total word length at most \((p-1)(p-2)\le b=(t-1)(t-2)\), and \(0\in Q\) permits enlargement to \(bQ\).
The signed minors before normalization are \(N_i\prod_{\ell\ne i}M_\ell\), proportional to the nonzero coordinates \(c_i\) of the relation.
Taking their ratio gives \(M_i/M_j=(c_j/c_i)N_i/N_j\).
Nonvanishing of the denominator in the domain suffices, so singular points and zeros of minors at the point cause no loss.

### Lattice counts and real directions

The kernel in (4) consists exactly of multiples \(fH\) with \(\mathcal N(H)\subseteq(j-1)Q+C\) for nonzero \(H\), by subtracting support functions.
Injective multiplication gives the count with all lattice points of the indicated polytopes.
With the segment fixed during the first summation, nesting gives the lower bound for \(L D(LQ+[0,La])\).
The segment count is \(O_a(L)=o(L^r)\) precisely in the range needed here.

For \(m=y+\tau a\), subtracting \(j a\) with \(j=\lfloor\tau\rfloor\) leaves a residual segment that fits after the fixed integral translation \(p_0\).
The argument includes \(j=0\) and \(j=L\).
Since \(V\ne0\) in the domain, multiplication by \(X^{p_0}V^L\) embeds the whole monomial span into the one for \(MQ\), with \(M=(1+b)L+C_0\).
Indeed the cleared identity has the remaining polynomial factor \(U^j V^{L-j}\) supported in \(LbQ\).
The second sum bounds \(M D(MQ)\) from above by \(Z(2MQ)-Z(MQ)\).
Dividing by the respective powers of \(L\) and \(M\) leaves the multiplier \((2^r-1)(1+b)^{r-1}\) in (5), since \(M/L\to1+b\).
Only fixed polytopes enter the lattice count limits.

For \(av\ne0\), integrating the bound on the lengths of fibres parallel to \(a\) gives
\[
 |av|\operatorname{vol}_r(Q)
 \le w_Q(v)\big(\operatorname{vol}_r(Q+[0,a])-\operatorname{vol}_r(Q)\big).
\]
The case \(av=0\) is immediate.
Full dimension permits division by the volume, and the estimates precede the choice of \(v\).
A simple path between extreme labels has at most \(t-1\) edges.
Together with \(w_f\le w_G\le w_F\) this gives exactly the claimed \(C_{r,t}\), also for \(v=0\).
The two examples correctly show the loss of control in rank one and with a proper vanishing subsum.

### Coordinates and components on further covers

Completing a primitive short row by boundedly many two-coordinate Bézout operations keeps both changes of basis of size \(D^{o(1)}\).
Deleting a zero coordinate of the transformed column preserves the pairings and projects a spanning set onto a spanning set.
The pairing equal to \(W\) supplies the lower size bound for the surviving column.
A zero lower limit of \(\log\nu(w)/\log D\) in dimension at least two would permit another elimination on a subsequence.
Dimension one gives a nonzero shifted polynomial of degree \(D^{o(1)}\) for the corresponding power over the actual field \(K\).

For a nonsingular substitution with matrix \(V\), Smith coordinates identify invariant exponent rows with \(\mathbb Z^r V\).
Lexicographic normalization commutes with products, and the kernel permutes the normalized factors.
An orbit product and its complementary quotient both descend, so any second orbit or repeated factor above a geometric irreducible contradicts irreducibility downstairs.
The same orbit product descending in two pullbacks would divide both base equations, excluding overlap for distinct base components.
The normalized factors of a \(K\)-irreducible form a single reduced Galois orbit by the same product argument and perfection of \(K\).

For the power cover \(mI_r\), write \(a\) for the number of geometric base factors and \(c\) for the number above one of them.
Conjugacy and translation give equal shapes within each respective collection.
Hence multiplying any base vertex difference of \(J_{*}\) by \(m/c\) gives \(a\) times a component vertex difference.
This proves integrality and membership in the stabilizer annihilator \(\Lambda_H\) even if \(c\) does not divide \(m\).
The index of the scaled row lattice in \(\Lambda_H\) is
\[
 \frac{(m/c)^r e}{m^r/c}=\frac{e}{c^{r-1}}.
\]
Thus \(c\mid e\) for \(r\ge2\), and the abelian deck group modulo the common stabilizer has order \(c\).
Its \(e\)-th powers act trivially for every \(m\).
This determinant argument supplies a sufficient modulus directly, independently of the sharper Smith invariant in ND26.

The projected generator construction gives a column basis of \(\mathbb{Z}w+e\mathbb Z^r\) with entries bounded by \(e\).
For \(v=U^{-1}w\in M\mathbb Z^r\), the lattice \(UM\mathbb Z^r\) contains \(w\) and lies in \(U\mathbb Z^r\).
Adjoining \(e\mathbb Z^r\) therefore gives \(U\mathbb Z^r\).
On a common power cover the two kernels correspond to \(V\mathbb Z^r/m\mathbb Z^r\) for \(V=UM,U\), since \(mV^{-1}\) takes the point represented by \(z\) to the identity exactly when \(V^{-1}z\) is integral.
Their orbits coincide by the stabilizer calculation.
The component bijection is over the base components and Galois equivariant, so the inverse image of the orbit defining \(G\) stays a single reduced orbit.
This proves \(K\)-irreducibility on every required cover for a factor chosen through any given lift.

The evaluated terms of \(F_U\) agree label by label with those of \(F\).
Applying (1) before collecting powers gives the width bounds even when pairings coincide.
The determinant and adjugate bounds give \(e\le D^{o(1)}\), support differences of size \(D^{o(1)}\) and \(\nu(v)\ge\nu(w)/(r!e^{r-1})\) in (6).
The norm bounds in both directions give \(\|v\|_\infty=D^{1+o(1)}\), so the lower exponent \(\rho/2\) in (7) is valid.

### A single plane over the given field

I checked [ND26, Theorem 6.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=37) and its proof on printed p. 37 with the constants on p. 31.
Use \(s=r\), \(N=D\), direction \(v\) and input exponent \(\rho/2\).
Then \(\rho'=\min(\rho/4,1/(8r))\), and the chosen \(\gamma\) is half the permitted upper endpoint.
The simultaneous exclusion count has exponent \(r\rho'+2\delta<1-2\gamma-3\delta\).
For each \(q\), adjoining \(qc\) to a full-rank lattice containing \(l+\lambda_q c\) gives a lattice containing \(v\).
The degree in the cover variable is at most \(D^{\gamma+\delta+o(1)}\), and \(2\gamma(2A_r+4)<\rho'\) gives the margin for Lemma 5.2 after the monic change.
Thus the same \(l,c,B\) work throughout (8).
The theorem permits varying \(G,K\), and the descent uses only finitely generated coefficient fields for the geometric passage to \(\mathbb C\).
I accept this input using the checked statement and the [independent review of §§5–6](Yin_R_G2339_v1.md#finding).
The PDF and U004 digests match that review.
I relied on its stated geometric evidence without repeating the proof of Theorem 5.1 or its foundational inputs.

Taking \(q=1\) separates the supports of both \(F_U\) and \(G\) by their \(l\)-pairings, even for a divisor with many terms.
Coordinate minima add in the nonzero specialized product, giving polynomial divisibility after shifting.
Removing content in \(x\) preserves the \(y\)-degree \(n=w_G(c)>0\) and leaves neither coordinate as a factor.
If that content vanished at \(\alpha\), every group of \(F_U\) at a fixed \(c\)-pairing would vanish there after multiplication by the corresponding power of \(\alpha^B\).
Full rank and \(c\ne0\) give at least two groups, contradicting the original subsum hypothesis.
Thus \(J_0(\alpha,\alpha^B)=0\), while \(J(T,T^B)\ne0\) ensures \(J_0(T,T^B)\ne0\).
The distinct powers \(z^{qi}\) preserve the coefficient gcd up to Laurent units, so irreducibility over \(K(x)\) descends to the Laurent ring.

Subadditivity in both directions gives \(\lvert nB-w_G(v)\rvert\le w_G(l)\le L_x\).
Since \(D^{1-\gamma+o(1)}\le B\le D^{1+o(1)}\), the bound \(L_x\le BD^{-2\delta+o(1)}\) absorbs the lower cutoff one and gives \(L_x=o(W)\).
Consequently \(N_4=nB=D^{1+o(1)}\), \(L_x\le BN_4^{-\sigma}\) and \(N_4^{\sigma/1000}=D^{\delta/2000+o(1)}\) for \(\sigma=\delta/2\).
All the covers required in (12) occur with the original residues of \(B\).

### Arithmetic inputs and return to the record

Bounded degree and measure below \(\log 2\) give finitely many integer polynomials by the coefficient bounds, so shrinking records have \(d\to\infty\).
Strict decrease excludes a removable zero and any proper factor of lower degree with positive measure at most \(\mu\).
Additivity therefore gives irreducibility, and the root product bounds the nonzero absolute constant coefficient by \(e^\mu<2\).
Thus the root is a nontorsion unit.
For any nonzero integer \(m\), all embeddings above one embedding of \(L=\mathbb Q(\alpha^m)\) give the same modulus of \(\alpha\).
Taking the norm to \(L\) therefore preserves the sum of positive logarithms over each fibre.
Dividing by \([L:\mathbb Q(\operatorname{Norm}_{E/L}\alpha)]\) gives the positive total measure of the norm, at most \(\mu\).
Strict minimality rules out \(L\subsetneq E\), also for negative powers.

Failure of a uniform span bound for fixed \(s\) allows both the measure and the ratio of span times height to \(\log d\) to tend to zero.
Passing to a minimally dependent sublist and translating preserves this upper bound.
Two terms would give a rational power, impossible on the tail, so one can fix \(3\le t\le s\) along a subsequence.
The rational kernel has dimension one, and multiplying its nonzero coordinates by the distinct exponents cannot give another kernel vector.
This proves the simple-root condition, including after dividing exponents by their gcd.

The embedding matrix has rank \(t-1\) by the invertible power-basis Vandermonde matrix.
For the chosen rows, the signed maximal minors have one common proportionality scalar against the primitive integral relation.
Its contribution cancels in the weighted product formula, and the primitive vector has maximum norm one at each finite place.
The row maxima cost \((t-1)Wh\) in total and the infinite-place factorial costs \(\log((t-1)!)\), proving (13).
At a gap \(b<c\), the nonzero integral tail value has norm at least one.
For a unit \(\theta\) of degree \(d_\theta\), using the initial terms at expanding embeddings bounds the norm above by \(H^{d_\theta}\exp(-(c-b)d_\theta h(\theta))\).
This only needs the subsum condition and gives the asserted gap bound also for a nonprimitive integral sublist.

With \(\beta=\alpha^g\) the field stays \(E\), the height becomes \(gh\) and the monomial values are unchanged.
Write \(N_\infty=W/g\), so \(d\le N_\infty\le N\le\sqrt{t-1}\,N_\infty\).
Summing the gap inequalities gives \(Nh(\beta)\le(t-1)^{3/2}\log H\).
I checked and accept [Vou96, Corollary 2](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) at statement level for the original nontorsion root \(\alpha\) of degree \(d\ge2\).
The lower bound is \(\mu>2/\log^3(3d)\).
It yields \(W=d(Wh)/\mu=o(d\log^4(3d))\), hence \(N\le d\log^4(3N)\) eventually and both sizes are \(d^{1+o(1)}\).
No smallness of \(g\mu\) is needed.

In [C944 v1](../../claims/Yin_C_G0944_v1.md#statement) take the rational simplex of dimension \(t-1\), direction \((m_j)_{j>0}\), root \(\beta\) and coefficient sum \(H\).
The direction is primitive and the distinct powers satisfy the simple-root and subsum conditions.
The norm change costs \(O_t(1)\) in logarithms, \(H=N_\infty^{o(1)}\) and \(d\gg_t N_\infty/(\log N_\infty)^4\).
The extra fraction \(N_\infty/(d(\log N_\infty)^5)\) tends to zero.
This gives (11) even for bounded shortest relation, and equality of the fields gives (14).

For the plane, the original exponents \(n_j\) retain \(g\).
Every nonzero power has degree \(d\) over \(\mathbb Q\), so (6) excludes rank one at \(D=d\).
Separation preserves the primitive coefficients of \(J\), hence \(h_1(J)=\log H=o(\log N_4)\).
In [C944 v2](../../claims/Yin_C_G0944_v2.md#statement) use \(K=\mathbb Q\), \((G,G_0,L,N)=(J,J_0,L_x,N_4)\), and \(P\) as the squarefree divisor.
It is monic irreducible, has nonzero constant coefficient and divides \(J_0(T,T^B)\).
The finite Gauss norms are one, so \(D_{\mathbb Q}(P)=\log|\operatorname{disc}P|\).
The trace pairing on the integral power basis of the order has determinant \(\operatorname{disc}P\) by Vandermonde and differs from the field discriminant by the square of the index.
Thus (14) and \(\log N_4\sim\log d\) give the premise of (12).
There is no height restriction on \(J_0\) in this substitution.

Now \(d/N_4\to1\) and \(L_x=o(N_4)\) imply \(W\le(C_{r,t}+o(1))d\).
Equation (1) of [C345 v186](../../claims/Yin_C_G0345_v186.md#statement) applies to \(R\) of actual width \(W\) at the original unit.
Cauchy–Schwarz bounds the effective support by \(t\), giving \(Wh\ge c/t^2\), incompatible with \(Wh=O_{r,t}(\mu)\).
The fixed exponents in the plane construction can depend on the subsequence since the contradiction rules out every sequence witnessing failure for that \(s\).

For the coefficient inequality, retain the original primitive coefficients on a minimal vanishing subsum.
Its length is at most \(s\max_j|a_j|\).
The span inequality and the integral gap estimate give \(c_s\log d\le(s-1)(\log s+\log\max_j|a_j|)\).
Shrinking the measure threshold absorbs \((s-1)\log s\) into half the left side, giving precisely (2).
For \(s=2\) the absence of a two-term relation already suffices.

### Scope and source limits

Collecting a nonzero Laurent specialization with at most \(s\) terms can increase the maximum modulus by at most a factor of \(s\) before division by the content.
For the span formulation with no proper vanishing subsum, the gap bound and Vou96 give \(d\le W\ll_s d\log^3(3d)\log W\) under \(\log H=o(\log W)\).
The logarithmic error is \(O_s(\log\log W)\), giving \(\log d\sim\log W\).
Multiplication by \(T^M-1\) for \(M>W\) places the two copies on disjoint supports, explaining the subsum qualification.
Absorbing phases in \(K^\times\) preserves the geometric argument under the subsum hypothesis, with power degrees measured over the chosen field.
The arithmetic application uses only rational coefficients.

I found the source identifications adequate for these uses.
BM86 supplies the column normalization method, and the arguments from C345 v1000 and ND26 §7 are adapted and justified locally.
I checked the external bounds of ND26 on pp. 2, 11 and 21 as comparisons.
The fixed-equation threshold in Theorem A, the large shortest relation in Theorem 3.1 and the bounded parent height in Theorem 4.1 do not supply the two varying-height inputs.
The cited Witt verification relies on reported external checks, and the closed-disc step retains its local constant hypotheses.
I performed no kernel verification or independent proof audit of Vou96.
I used the [selected C345 v186 decision](../../claims/Yin_C_G0345_v186.md#decision-quadratic-sparse-divisor-reviewed) and its [fixed review](Yin_R_G0562_v186.md#quadratic-divisor) for the sparse lower bound.
This review makes no assumption that arbitrary shrinking records have sparse relations of the required size.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0944_v4.md#origin) | I checked the distinction between bounded coefficient length and fixed term count. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0944_v4.md#statement) | I checked the field, rank, subsum condition, simultaneous width constant and both conditional inequalities. |
| [Finding](#finding) | [Component](../../claims/Yin_C_G0944_v4.md#component) | I checked Newton addition, full rank by cosets and connectivity by minimal relations. |
| [Finding](#finding) | [Wronskians](../../claims/Yin_C_G0944_v4.md#wronskians) | I checked the constant field, ordered derivatives, minor signs, supports and quotient (3). |
| [Finding](#finding) | [Volume](../../claims/Yin_C_G0944_v4.md#volume) | I checked the kernel in (4), both sums, the common denominator, (5), projection and examples. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G0944_v4.md#coordinates) | I checked (6), the subsequence choice and the degree test over the coefficient field. |
| [Finding](#finding) | [Lattice](../../claims/Yin_C_G0944_v4.md#lattice) | I checked every lift, the determinant index, kernel orbits, field descent and bounds in (7). |
| [Finding](#finding) | [Plane](../../claims/Yin_C_G0944_v4.md#plane) | I checked simultaneous covers, content at the root, coefficient preservation and all estimates in (8)–(10). |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G0944_v4.md#inputs) | I matched the two conditional estimates with the precise rational specializations. |
| [Finding](#finding) | [Ramification](../../claims/Yin_C_G0944_v4.md#ramification) | I checked (11) for a single primitive direction including bounded shortest relation. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0944_v4.md#comparison) | I checked the full cover range, height and discriminant normalization in (12). |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0944_v4.md#powers) | I checked the strict record argument, minimal dependence, heights, gap estimates and (13)–(14). |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0944_v4.md#application) | I checked the original generator, discriminant index, contradiction and recovery of the original coefficients. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0944_v4.md#scope) | I checked collection, the span qualification, phases and the limits of the inference. |
| [Finding](#finding) | [C944 v1](../../claims/Yin_C_G0944_v1.md#statement) | I assumed the rational simplex estimate at the maximum norm and checked its use for (11). |
| [Finding](#finding) | [C944 v2](../../claims/Yin_C_G0944_v2.md#statement) | I assumed the squarefree divisor implication and checked every hypothesis for (12). |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked finiteness, strict decrease, units and equality of all power fields. |
| [Finding](#finding) | [C345 v1000 coordinates](../../claims/Yin_C_G0345_v1000.md#coordinates) | I checked the bounded unimodular elimination for one list. |
| [Finding](#finding) | [C345 v1000 derivations](../../claims/Yin_C_G0345_v1000.md#derivations) | I checked the adaptation to a geometric factor without a smoothness hypothesis. |
| [Finding](#finding) | [C345 v1000 minors](../../claims/Yin_C_G0345_v1000.md#minors) | I checked rank growth and the normalized quotient in the function field. |
| [Finding](#finding) | [C345 v1000 relations](../../claims/Yin_C_G0345_v1000.md#constants) | I checked the decomposition of a constant relation into minimal ones. |
| [Finding](#finding) | [C345 v1000 rows](../../claims/Yin_C_G0345_v1000.md#rows) | I checked the embedding matrix and the joint bound for signed maximal minors. |
| [Finding](#finding) | [C345 v189](../../claims/Yin_C_G0345_v189.md#upper) | I checked the integral norm estimate at each gap without shortest-length minimality. |
| [Finding](#finding) | [C345 v186](../../claims/Yin_C_G0345_v186.md#statement) | I used (1) at the actual width with unrestricted rational coefficients. |
| [Finding](#finding) | [Powered phases](../../claims/Yin_C_G0345_v186.md#primitive-phase) | I compared the phase estimate and its degree hypotheses with the adopted evidence. |
| [Finding](#finding) | [Radial bound](../../claims/Yin_C_G0345_v186.md#radial) | I checked the scope of the radial comparison for a scalar annihilator. |
| [Finding](#finding) | [Effective support](../../claims/Yin_C_G0345_v186.md#comparison) | I checked the scalar Fourier comparison and the bound by the term count. |
| [Finding](#finding) | [Adopted sparse bound](../../claims/Yin_C_G0345_v186.md#decision-quadratic-sparse-divisor-reviewed) | I verified the selection of the reviewed statement and argument. |
| [Finding](#finding) | [R562 v186](Yin_R_G0562_v186.md#quadratic-divisor) | I used the existing independent coverage of the scalar inequality for a nontorsion unit. |
| [Finding](#finding) | [C345 v1004](../../claims/Yin_C_G0345_v1004.md#statement) | I checked the bounded-length comparison as context only. |
| [Finding](#finding) | [C940 v1](../../claims/Yin_C_G0940_v1.md#application) | I checked the dependence of (3.11) on the local constants as context for (11). |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the fixed term count with the unrestricted polynomial question. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total logarithmic measure, local weights and absolute height. |
| [Finding](#finding) | [BM86](../literature/BM86/Yin_U001.md#minimal-relation) | I checked the attribution of the Wronskian normalization in §§2–3. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the hypotheses and strict bound of Corollary 2. |
| [Finding](#finding) | [Vou96 author manuscript](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | I checked the factor two and the cube of the full logarithm on PDF p. 4. |
| [Finding](#finding) | [ND26 edition](../literature/ND26/readme.md#edition) | I identified the retained Hexagon 2612.05226v1 and its page numbering. |
| [Finding](#finding) | [ND26 inspection limits](../literature/ND26/readme.md#independent) | I checked the coverage relevant to the geometric theorem and the separate arithmetic inputs. |
| [Finding](#finding) | [ND26 Theorem A](../../literature/pdf/ND26--hexagon-v1.pdf#page=2) | I checked the conventions and the fixed-equation threshold on p. 2. |
| [Finding](#finding) | [ND26 Theorem 3.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=11) | I checked the fixed polynomial and shortest relation hypotheses on p. 11. |
| [Finding](#finding) | [ND26 Theorem 4.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=21) | I checked the parent height and discriminant conventions on p. 21. |
| [Finding](#finding) | [ND26 Theorem 5.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=31) | I checked the recurrence for the exponents on p. 31. |
| [Finding](#finding) | [ND26 Theorem 6.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=37) | I checked the varying-field statement and simultaneous choice in the proof on p. 37. |
| [Finding](#finding) | [ND26 Lemma 7.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=38) | I compared the component argument on pp. 38–40 with the determinant modulus. |
| [Finding](#finding) | [ND26 §7.6](../../literature/pdf/ND26--hexagon-v1.pdf#page=44) | I checked the full-rank lattice application on p. 44. |
| [Finding](#finding) | [Bertini constants](../literature/ND26/Yin_U004.md#nd26-u004-bertini) | I checked the character convention, exponent recurrence and monic replacement. |
| [Finding](#finding) | [Field descent](../literature/ND26/Yin_U004.md#nd26-u004-descent) | I checked the characteristic-zero interface of Lemma 5.2. |
| [Finding](#finding) | [Simultaneous plane](../literature/ND26/Yin_U004.md#nd26-u004-plane) | I checked the fixed parameters, all residues and the single choice of the plane. |
| [Finding](#finding) | [Cover lattices](../literature/ND26/Yin_U004.md#nd26-u004-covers) | I checked the lattice containing the direction and the uniform degree margin. |
| [Finding](#finding) | [Geometric evidence](../literature/ND26/Yin_U004.md#nd26-u004-evidence) | I checked the stated support and limits for the geometric input. |
| [Finding](#finding) | [Additional source limits](../literature/ND26/Yin_U004.md#nd26-u004-other-inputs) | I checked the limits of the lattice citation and internal power test. |
| [Finding](#finding) | [R2339 v1](Yin_R_G2339_v1.md#finding) | I used its independent coverage of ND26 §§5–6 at the matching PDF and U004 digests. |
| [Finding](#finding) | [Isogenies](../literature/ND26/Yin_U005.md#nd26-u005-isogenies) | I compared the stabilizer and invariant character arguments with the local proof. |
| [Finding](#finding) | [Specialization](../literature/ND26/Yin_U005.md#nd26-u005-specialization) | I checked the orbit correspondence for the selected factor under further pullback. |
| [Finding](#finding) | [Plane content](../literature/ND26/Yin_U005.md#nd26-u005-plane) | I checked primitivity on the covers and the scope of the content argument. |
| [Finding](#finding) | [Theorem A](../literature/ND26/Yin_U005.md#nd26-u005-statement) | I checked the dependence of the threshold on the original equation. |
| [Finding](#finding) | [Ramification theorem](../literature/ND26/Yin_U002.md#nd26-u002-statement) | I checked the Euclidean size and the range of the fixed-equation comparison. |
| [Finding](#finding) | [Auxiliary fields](../literature/ND26/Yin_U002.md#nd26-u002-excess) | I checked where the auxiliary field degrees and discriminants enter (2.1). |
| [Finding](#finding) | [Finite places](../literature/ND26/Yin_U002.md#nd26-u002-finite) | I checked the role of the coefficient-dependent bounds at (3.11). |
| [Finding](#finding) | [Asymmetric estimate](../literature/ND26/Yin_U001.md#conclusion) | I traced the stated scope of (2.1) to the two-step input. |
| [Finding](#finding) | [Witt input](../literature/Ser26/Yin_U001.md#verification) | I checked the distinction between the transcription and the reported external kernel checks. |
| [Finding](#finding) | [Discriminant and height](../literature/ND26/Yin_U003.md#nd26-u003-statement) | I checked the rational normalization and the original bounded-height condition. |
| [Finding](#finding) | [Local comparison](../literature/ND26/Yin_U003.md#nd26-u003-local) | I checked the monic rational case of (4.4) by the trace pairing. |
| [Finding](#finding) | [Branch indexing](../literature/ND26/Yin_U003.md#nd26-u003-index) | I checked the role of the bounded height in the original coefficient and orbit bounds. |
| [Finding](#finding) | [Radial errors](../literature/ND26/Yin_U003.md#nd26-u003-energy) | I checked where the radial sum enters the original energy error. |
