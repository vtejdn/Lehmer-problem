---
author: Yin
---

# Independent review of the conditional width and Mahler measure bounds in C944 v3

## Finding

I found no gap in the deduction of (B) and (A) from the two stated inputs.
The statements of C944 v1 and v2 supply those inputs at the exact scales and fields required.
The conclusion includes every indicated factor and real direction in (B), and the factor count with multiplicity follows.
The constant in (A) depends on the bound for the sum of absolute integer coefficients.
This review makes no Task determination.

I completed this review for Sheng Yin (Yin) at 2026-12-27T18:45 UTC as an isolated delegated agent with no role in developing the proof.
I checked the entire working candidate Yin_C_G0944_v3.md at SHA-256 `C1B0598A1136DF13888314184958924199CFBD1955E8153AC84FD2C11FBE12E7`.
I treated the statements of v1 and v2 as hypotheses and left their proofs to the separate reviews.
The initial working copies of v1 and v2 had SHA-256 digests `69A19BC7E9DFEE6AEF1C82CD93B77C699BFE0C2B33A06B154455DE5622D13E65` and `7E01E00A00F0D899DDDD67ECC734B3DB8C3B12ADC19E65F1BCA96895713E9F1D`, respectively.
I verified that the assessment appended to v2 left the entire inspected body byte-identical.
I formed my initial findings from the candidate, the specified mathematical inputs and the relevant original passages before consulting assessment decisions, source inspections or earlier findings.
I then compared the relevant decisions, source records and fixed audit findings at the scopes below.
I used no development dialogue or author defense.

### The phase field and the fixed equation

Dividing a minimal block by the negative of its first term gives a nondegenerate equation in $s-1$ torsion coordinates over $\mathbb Q(\alpha)$.
The full tuple generates $K$ over $\mathbb Q$, so different embeddings of $K(\alpha)$ fixing $\alpha$ give distinct solutions.
The tuple group has rank zero even with unbounded orders.
ESS02 gives (2) with the stated larger constant, and one unknown gives uniqueness.
A generator of the finite ratio group generates the same field, giving $e=\varphi(w)$.

In the proposed countersequence the coefficient lists range over a finite set.
For each fixed character, passing to an eventually constant torsion value or to orders tending to infinity is exhaustive, and countability permits diagonal extraction together with the exponent tests.
The two lattices are saturated since vanishing of a nonzero multiple forces vanishing on the integer columns, and a fixed nonzero power taking a constant torsion value bounds the order of the character.
After separate unimodular changes, a short relation recurring on the remaining column or tuple would come from a fixed nonzero row in the chosen complement.
This proves divergence of both minima, including the empty tuple convention.
The constant coordinates generate a fixed cyclotomic field inside $K$.
Taking the product over its embeddings gives rational integral coefficients and retains the original zero.
Distinct original exponents prevent equality of two corresponding exponent rows, including the zero row.
A rational factor in the torsion variables alone cannot account for infinitely many zeros, since strict torsion tuples have full orbit measures converging to Haar measure and a nonzero Laurent polynomial cannot vanish on the entire unit torus.
For the empty tuple this factor would be a nonzero constant.
Choosing a recurring rational irreducible factor and taking the saturated span of its projected differences preserves irreducibility by the invertible character change and Laurent extension.
The retained row matrix has injective transpose, so the resulting nonzero column $u'$ still has divergent $\nu$.

For this fixed equation (B) at rank one gives $[K(\alpha):K]\ge c_H\psi(e)\lVert u'\rVert_\infty$.
Equation (3) cancels the line size in the identity
$$
\frac{m(P_\alpha)}{e\psi(e)}
=\frac{[K(\alpha):K]h(\alpha)}{[K(\alpha):\mathbb Q(\alpha)]\psi(e)}.
$$
This uses the primitive integer minimum including its leading coefficient.
The resulting positive lower bound on the chosen subsequence contradicts convergence to zero, even when the equation depends on that subsequence.
The positive minimum of $x\psi(x)$ on $x\ge1$ follows from continuity and divergence at infinity.
In a nonminimal sum the last uniform positive bound uses the ratios of the selected minimal sublist.

### Line estimates and compression

Each grouped coefficient survives eventually by the same strict torsion argument, and distinct projected terms survive by divergence of $\nu$ for matrices as well as columns.
A character equal to one at $(z^u,\tau)$ forces its exponent on $z$ to vanish.
Divergence of the two minima consequently gives strictness, since a proper subgroup satisfies a nontrivial character equation by the minimal support translation argument.
A common geometric divisor of $H$ and a rational $Q$ would give a rational divisor by multiplying normalized conjugates.
Thus for $H\nmid Q$ their intersection is empty in dimension one and otherwise has codimension at least two when nonempty.
I checked the algebraic closure in the rendered statement of BMZ07 Theorem 4.1 and the torsion multipliers on the following page.
The exponent vector $(u,0)$ and multiplier $(1,\ldots,1,\tau)$ meet its hypotheses on each fixed geometric component.
The finitely many possible bounded characters contradict strictness on any recurring component.

A nonzero multiple supported inside the joint support of $H$ has a multiplier of zero coordinate widths, and containment forces its monomial translation to be zero.
This excludes the vanishing of every proper nonempty grouped subsum on the tail.
The largest consecutive gap is at least $c_SN/(t-1)$.
The normalized upper block is nonzero and the opposite block supplies the saving $|z|_v^{-\Delta}$ wherever $|z|_v>1$.
Integrality at finite places and the uniform archimedean sum bound give the upper half of (3) by the product formula.
If $Nh(z)$ tended to zero, the projective height of the joint point would be at most $nNh(z)\to0$.
Bilu's theorem and the fixed closed set lemma would put Haar measure on $H=0$, contradicting Fourier uniqueness.
These arguments apply to arbitrary sequences of roots, so diagonal choices give uniform bounds.

Normalizing a basis of the conjugate rows on the joint support to have identity pivot columns gives rational entries by uniqueness and Galois invariance.
Every entry before normalization has bounded height by (3), and the fixed support bounds the order of the minors, so the local determinant estimate bounds their heights.
Ratios of minors therefore give only finitely many rational normalized matrices.
An additional kernel dimension recurring infinitely often would yield one fixed independent rational equation, excluded above.
At a multiple root the Euler derivative would supply such an independent vector at that index since the projected exponents differ between groups.
This proves the required eventual simplicity with moving coefficients.

For $D=[\mathbb Q^{\rm ab}(z):\mathbb Q^{\rm ab}]$ one can take a finite abelian subfield containing $\mathbb Q(\sqrt5)$ and all coefficients of the minimum over the abelian closure.
That polynomial stays irreducible over the smaller field, so the relative degree remains $D$ and the fixed quadratic base supplies a positive absolute prefactor.
Using $D\le d\le C_SN$, the eventual decrease of $\psi$ and compact interval bounds give $d\gg_H N\psi(N)$.
For fixed $a>0$ the ratio $\psi(x^a)/\psi(x)$ tends to $a^{-4}$.
Thus (5) forces $N\to\infty$ and rules out $e\ge N^a$ on any subsequence.

All $g$th roots of unity lie in the abelian closure, so the splitting group in (6) acts by a subgroup of order $l$ dividing $g$.
Its fixed power $z^l$ generates the same field there as $z^g$.
Over $K(z^l)$ the degree of $z$ is at most $l$ by the power equation and at least $l$ by base extension.
Dividing the column and the degree by $l$ preserves both (5) and the orthogonal relations.
The abelian degree of $z^l$ is at most $C_SN_{\ast}$ by the primitive equation for $z^g$.
Applying AD07 again and using $h(z^l)=lh(z)$ gives $g/l\ll_H1/\psi(N_{\ast})$.
For $n=1$ the new size is bounded, incompatible with (5) since the new degree is positive and $\psi$ is bounded.
For $n\ge2$ a zero coordinate or a two-coordinate relation gives $N_{\ast}\ge\nu(u)\to\infty$.
The compressed gcd is eventually at most $(\log N_{\ast})^4$, and applying (4) and (5) anew gives $e=N_{\ast}^{o(1)}$.

### Counting torsion and testing arbitrary directions

In (8) the distinct projected exponents give a Vandermonde matrix for the Euler derivatives, so each nonzero root has multiplicity at most $t-1$.
For any chosen minimal part of the partition, normalization at one term bounds the number of tuples of monomial ratios by $B(t)$, uniformly in the coefficients.
Each ordered difference in that part therefore has at most that many prescribed character values.
This counts values even when their orders are unbounded.

If the parts yield only one direction, each part vanishes identically on the indicated primitive binomial hypersurface.
The defining binomial restricts to a polynomial with a simple zero there because its primitive character pairs nontrivially with $a$.
Hence the exact binomial multiplicity $b$ is at most $t-1$.
The order $b$ Euler derivative in a coordinate with nonzero character entry restricts to the residual quotient times $b!((v_0)_j\zeta)^b$.
This is generically nonzero by exact multiplicity and vanishes at the point since the residual quotient contains $J^\circ$.
A partition of this derivative confined to the same direction would force identical vanishing there.
The original polynomial and the $r(t-1)$ possible derivatives therefore suffice, and their supports are contained in the original one.
Counting sublists, pairs and ratio tuples gives the stated $B_1$.
For two independent differences the joint solutions form at most one coset of $\mu_h$ with $h=\gcd(|m_1|,|m_2|)$.
The nonzero integral normal $(m_2v_1-m_1v_2)/h$ gives $h\nu(a)\le2rR^2\lVert a\rVert_\infty$.
Multiplication by $B_1^2(t-1)$ proves the claimed field-independent estimate, including multiplicity.

A nonzero integral minor controls every normalized direction by a fixed power of the matrix size.
Additivity of coordinate widths bounds all factor differences by the same enlarged $R=M^C$ without a bound on the number of terms in a factor.
The fractions discarded from the box are bounded by constants times $R^2/H_0^2$, $R^{r+2}/Z$ and $R^{r+2}/\sqrt{H_0}$, all tending to zero.
Thus the directional error costs at most $rZ/R$ in width and $\lVert Ua\rVert_\infty/Z\to1$.
Any bounded relation on $Ua$ would pull back to a nonzero relation of size $O(R)$ on $a$, excluded by (10).
The strip exclusions give width greater than $Z/\sqrt{H_0}$ for each nonunit factor on this line.
Applying (8) to the sparse polynomial $F_U$ bounds the total torsion multiplicity in $((F_U)^\circ)_a$ by $O(R^3Z/H_0)=o(Z/\sqrt{H_0})$.
A nontorsion root of the selected factor consequently survives, and its relative degree is bounded above by the projected width.
Equation (4) and the fixed power relation between $Z$ and $M$ give (9) since $1/R=o(\psi(M))$.
The power can be fixed in terms of the dimensions, $H$ and $C_0$ here.
This argument works for an arbitrary sequence of factors and real directions, including hypothetical zero widths, independently of the field growth.

### The two lattice changes and the intermediate rank

I checked the second Smith invariant in ND26 Lemma 7.1 using vertex differences.
The index of the lattice they generate is divisible by $b^{r-1}$ and divides a full vertex simplex determinant bounded by the normalized volume of the degree simplex.
On the coordinatewise $m$th power cover with $c$ components over one geometric factor, transitivity gives the component polytope by scaling that factor's polytope by $m/c$ up to translation.
Conjugacy makes the original polytope an integral multiple of the geometric one up to translation, so the original vertex differences scaled by $m/c$ annihilate the component stabilizer.
Modulo $m$ this annihilator has order $c$ and exponent $q$.
Quotienting by a cyclic subgroup of order $q$ shows that multiplication by $c/q$ puts the scaled differences in that subgroup.
Cancellation of $m/q$ gives a cyclic image of the vertex lattice modulo $q$, forcing $q\mid b$ by the Smith divisibilities.
Hence adding $b\mathbb Z^r$ leaves the deck orbits unchanged.
The ambient torus maps are defined over $\mathbb Q$, so the component bijection respects each Galois orbit over $K$.
Étaleness excludes multiplicity in these pullbacks, and both images and inverse images of torsion hypersurfaces are torsion divisors.
This verifies the whole-factor identity in (12), including the exact direction change and preservation of the ratio in (13).

The Euclidean ball in the lattice span contains the cube of half-side $1/\sqrt j$.
Minkowski's bound and the volume of independent minimizing vectors therefore put their length product between $A_0$ and $j^{j/2}A_0$.
The index of their span in the lattice is bounded by $j^{j/2}$, so the finitely many intermediate coordinate lattices give bases of size $O_j(A_0)$.
Primitive basis wedges and Hodge duality give equal covolumes for a saturated lattice and its integral orthogonal complement.
Thus $M\to\infty$ in deficient ambient rank, while $M=1$ in full rank.

For $r\ge2$ the factor below $A$ on the saturation has full rank by (9) and degree $O_H(M)$.
The first lattice change has index at most $b^r$ in the saturation and gives a polynomial size basis while preserving the failure.
For $r=n$ the resulting matrices and translated support shapes range over finite sets.
Full rank follows from (9) with an auxiliary growing parameter, so compactness gives a positive minimum and excludes (13).
For $2\le r<n$ equation (9) on the new basis forces $\psi(M)/\psi(e)\to0$ and hence $e=M^{o(1)}$.
This conclusion uses the covolume of the saturation and requires no rate for $\nu(U)\to\infty$.

The limiting exponents of the normal minima sum to one.
Keeping the $k$ normals of exponent zero gives a saturated kernel of rank $s=n-k>r$ and covolume at most their length product $M^{o(1)}$.
Saturation makes the maximal minors of its short basis $V$ relatively prime.
There are boundedly many minors, so iterated Bézout and adjugates give an integral left inverse $P_0$ of size $M^{o(1)}$.
A nonzero relation $x$ on $W=P_0U$ lifts to a normal $P_0^t x$ independent of those $k$ normals because $V^tP_0^tx=x$.
The next minimum therefore gives (14), also when $k=0$.

For $r=1$ the original primitive length is comparable to $M$ and (13) is already (5).
For $r\ge2$ choose the fixed box exponent large enough also for $W$.
Now $1/R=o(w_A(y))$ by (9), so (11) gives (5).
A relation shorter than $M^{\rho_0}$ on $Wa$ would pull back by $W^t$ to a nonzero relation shorter than $H_0$ on $a$, contradicting (10).
In both cases $V$ and $P_0$ preserve the common gcd in the two coordinate systems.
In the box case the primitive part of $w$ has size at least $\nu(w)$ since $s\ge2$, giving $N_{\ast}\ge M^{\rho_0-o(1)}$ by $P_0$, while the box gives a fixed polynomial upper bound.
After compression $\log N\asymp\log M$ in both cases.
Thus the positive power lower bound for $\nu(w)$ survives in terms of $N$, with $\lVert w\rVert_\infty=N^{1+o(1)}$ and the field and degree bounds of (16).
All positive exponents needed from this point can be fixed on the chosen subsequence.

### The selected component, the covers and the degree

A torsion binomial through $z^w$ would vanish on the line or force a nonzero power of $z$ to be torsion.
Since $F_u\ne0$, one can choose $P_1$ dividing $(F_V)^\circ$ and vanishing at $z^w$.
Equation (9) gives full rank, and the coordinate widths give degree $N^{o(1)}$.
For the second lattice change, $D\mathbb Z^s=\mathbb Z w+b\mathbb Z^s$ has index at most $b^s=N^{o(1)}$.
For every full-rank $\Lambda$ containing $v=D^{-1}w$, the equality $D\Lambda+b\mathbb Z^s=D\mathbb Z^s$ lets Lemma 7.1 act on the orbit of the chosen $G$ individually.
Thus $G$ remains irreducible on every required lattice.
The choice follows selection of the line, so the box needs no congruence restriction.
We have $\nu(VD)=\nu(V)\ge\nu(u)$, so (9) gives full rank for $G$ too.
Divisibility bounds its support differences by $N^{o(1)}$.
The adjugate bounds $D^{-1}$ and takes relations on $v$ by transpose to nonzero relations on $w$ at cost $N^{o(1)}$.
Together with $u=VDv$ this gives the size and positive exponent required for $v$.

ND26 Theorem 6.1 explicitly allows both $G$ and $K$ to vary.
The constants in (17) agree with pp. 31 and 37.
In the simultaneous choice of $B$ the exclusion count $O_s(N^{s\rho'+2\delta})$ is smaller than the interval length $N^{1-2\gamma-3\delta}$.
For $r_q=r_0+a_qc$ the lattice generated by any full-rank lattice containing $r_q$ and the column $qc$ contains $v$.
This is the irreducibility hypothesis used for each cover.
The monic size bound $\lceil N^{2\gamma}\rceil$ and $2\gamma(2C_s'+4)<\rho'$ suffice in Lemma 5.2 uniformly in $q$.
There is one plane throughout.

Distinctness along the line ensures distinct terms already on the plane for both polynomials.
Coordinate minima add, giving ordinary divisibility after shifting.
Removing the content in $x$ preserves $n_0=w_G(c)>0$ and the exclusion of either variable as a divisor.
Each cover multiplies the coefficients by units over $K[x^{\pm1}]$ at distinct powers of $Z$.
Primitivity and Gauss's lemma thus give the Laurent irreducibilities required by (C).
The coefficient bounds on the ambient $J$ give $0\le h_1(J)\le\log\ell(H)$ by the product formula.
Since $B\ge N^{1-\gamma+o(1)}$ and $\lVert V'\rVert_\infty=N^{o(1)}$, the remainder estimate gives $L_x\le BN^{-\delta}=o(d)$ using (16).
The removed content has degree at most $L_x$, so it cannot contain the relative minimum $P$ of $z$.
Thus $P$ is a squarefree divisor of $J_0(T,T^B)$ with nonzero constant term.
Projecting the extreme $y$ terms of $J$ and bounding the width of $J_1$ gives
$$
d\le w_G(v)\le N_4+L_x,\qquad d-L_x\le N_4\le C_SN+L_x .
$$
In particular $\log N_4\sim\log N$ before invoking (C).

For v1 take the fixed projected support $S$, the grouped integral coefficients $H_b(\tau)$ and the primitive pair $(u_{\ast},z^g)$ after compression.
The coefficient bound is at most $\max(2,\ell(H))$ and the projected exponents are distinct.
The tuple is unchanged, and the line arguments supply simplicity, the grouped subsums, (3) and (4) at size $N_{\ast}$.
With $e=N_{\ast}^{o(1)}$ these are precisely the torsion specialization hypotheses of v1 (5), including the empty tuple case.
The field generated by the tuple is cyclotomic and shrinking to it can only increase the relative degree.
The root discriminant logarithm is nondecreasing on extension by the tower formula.

For (1) I checked ND26 (4.4) also for a nonintegral root.
Local primitive scaling and the two expressions for each truncation give an integral lattice of trace discriminant equal to the scaled polynomial discriminant.
Its index in the maximal order contributes nonnegatively, giving the relative discriminant norm logarithm divided by $e$.
This equals $d(\delta_{K(z)}-\delta_K)$.
The cyclotomic power basis of a full sublattice and Hadamard give $\delta_K\le\log e$.
Consequently $\log e=o(\log N_{\ast})$ and $\log g=O(\log\log N_{\ast})$ suffice for the required lower bound with $\log N_4$.
This agrees with v1 (7) for exponent four.

For v2 substitute $(J,J_0,P,L_x,N_4)$ for its $(G,G_0,H,L,N)$ and keep $K,B$.
The weights, Gauss norms and discriminants coincide, and bounded $h_1(J)$ gives $h_1(J)=o(\log N_4)$.
With fixed $\sigma=\delta/2$, the size comparison gives $L_x\le B N_4^{-\sigma}$ and $N_4^{\sigma/1000}\le N^\delta$ eventually.
This covers every required residue, including $q=1$, and allows $n_0=1$.
Hence $d/N_4\to1$ and the displayed inequalities force $w_G(v)\sim d$.
The normalized direction $v/N$ on $V'$ now has width $o(\psi(e))$ in rank $s>r$, contradicting maximality.
Since there are only finitely many ranks, failure of uniform constants and a common threshold would have produced just such a sequence.
Summing widths with multiplicities in a nonzero direction proves the stated count since the removed widths are nonnegative.

### Source evidence and limits

I found adequate source evidence for the inputs to this conditional deduction.
I used the cited inspections of the height conventions, equidistribution, the unit equation, the relative height bound and Minkowski's theorem at statement and applicability depth.
I checked the twisted BMZ07 statement directly and reconstructed the uses of the three C345 arguments.
I checked the original ND26, Hexagon 2612.05226v1, SHA-256 `9712D0FCC9D569C512357E4F819A7BF4F7B240AD8BE50BBD30AB02FAB02D78C7`, at the passages bound below, including the proofs of (4.4), Theorem 6.1 at its Bertini input and Lemma 7.1.
I used R2339 for the underlying Bertini result at its stated geometric evidence limits.
The comparison with Theorem 3.1 for the empty tuple uses a fixed rational equation, a bounded norm change and discriminant monotonicity.
The fixed field in Theorem 4.1 controls the weight of an infinite place.
The moving-field implication here comes from the stipulated v2 statement.
The Witt, critical-point and closed-disc references describe the background to (R).
I did not re-audit the proofs of v1 or v2, the underlying external theorems, the formal exports or the full ND26 proof.
The finding establishes the conditional intermediate deduction within the stated length restriction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope and comparison](../../claims/Yin_C_G0944_v3.md#origin) | I distinguished the earlier phase estimate from the conditional question here. |
| [Finding](#finding) | [Phase estimate](../../claims/Yin_C_G0944_v3.md#statement) | I checked (A), the ratio field, the uniformity in length and the minimal sublist consequence. |
| [Finding](#finding) | [Factor widths](../../claims/Yin_C_G0944_v3.md#width) | I checked the quantifiers of (B), torsion removal and the rank-one specialization. |
| [Finding](#finding) | [Ramification](../../claims/Yin_C_G0944_v3.md#ramification) | I matched (R), the field reductions and the transfer in (1). |
| [Finding](#finding) | [Cyclic covers](../../claims/Yin_C_G0944_v3.md#covers) | I matched the varying-field implication (C) and its normalization. |
| [Finding](#finding) | [Twisted equation](../../claims/Yin_C_G0944_v3.md#reduction) | I checked (2), both saturated lattices, the norm product, the support projection and the degree tower. |
| [Finding](#finding) | [Line estimates](../../claims/Yin_C_G0944_v3.md#lines) | I checked nonvanishing, strictness, avoidance, grouped subsums, both sides of (3) and simplicity. |
| [Finding](#finding) | [Field size](../../claims/Yin_C_G0944_v3.md#degree) | I checked the abelian degree, (4) and the consequence of (5). |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0944_v3.md#powers) | I checked (6) and (7), the bounded primitive size case and the new field scale. |
| [Finding](#finding) | [Torsion count](../../claims/Yin_C_G0944_v3.md#torsion) | I checked (8) for varying coefficients, including the derivative and multiplicity arguments. |
| [Finding](#finding) | [Directional test](../../claims/Yin_C_G0944_v3.md#box) | I checked (9) through (11) for arbitrary real directions and individual factors. |
| [Finding](#finding) | [Component comparison](../../claims/Yin_C_G0944_v3.md#isogenies) | I checked (12) and the pullbacks on all lattices containing the selected vector. |
| [Finding](#finding) | [Maximal failing rank](../../claims/Yin_C_G0944_v3.md#rank) | I checked (13), the index bound, the full rank endpoint and the estimate at the saturation covolume. |
| [Finding](#finding) | [Larger lattice](../../claims/Yin_C_G0944_v3.md#larger) | I checked (14) through (16) for both rank cases and after compression. |
| [Finding](#finding) | [Selected factor](../../claims/Yin_C_G0944_v3.md#component) | I checked survival, irreducibility on the required lattices and the relation bound after the isogeny. |
| [Finding](#finding) | [Common plane](../../claims/Yin_C_G0944_v3.md#plane) | I checked (17), plane divisibility, content and Laurent primitivity for all covers. |
| [Finding](#finding) | [Degree comparison](../../claims/Yin_C_G0944_v3.md#size) | I checked (18), both input substitutions and the larger rank contradiction. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0944_v3.md#limits) | I checked the multiplicity count and the dependence on length and phase degree. |
| [Finding](#finding) | [C944 v1](../../claims/Yin_C_G0944_v1.md#statement) | I used (5) and compared (7) as stipulated hypotheses for the primitive pair and its dilation. |
| [Finding](#finding) | [C944 v2](../../claims/Yin_C_G0944_v2.md#statement) | I used the squarefree divisor implication with a bounded ambient height and a varying field. |
| [Finding](#finding) | [C345 v864](../../claims/Yin_C_G0345_v864.md#statement) | I compared the earlier dependence on primitive width. |
| [Finding](#finding) | [C345 v864 ratios](../../claims/Yin_C_G0345_v864.md#ratios) | I checked the single minimal block argument for the degree over the root field. |
| [Finding](#finding) | [C345 v997](../../claims/Yin_C_G0345_v997.md#kernel) | I checked the finite rational kernels on the full joint support. |
| [Finding](#finding) | [C345 v775](../../claims/Yin_C_G0345_v775.md#compression) | I checked the cyclic splitting argument after passing to the cyclotomic base. |
| [Finding](#finding) | [C345 v236](../../claims/Yin_C_G0345_v236.md#source) | I distinguished the untwisted comparison from the twisted theorem used here. |
| [Finding](#finding) | [C940 v1](../../claims/Yin_C_G0940_v1.md#application) | I identified the closed-disc step in the fixed rational comparison. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total measure and absolute height conversion for nonmonic minima. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I used Theorem 1.1 and Lemma 2.1(d) for the tuple and for the joint point. |
| [Finding](#finding) | [ESS02 U001](../literature/ESS02/Yin_U001.md#ess-exact-counting-bound) | I checked Theorem 1.1 at rank zero for the field degree and the two ratio counts. |
| [Finding](#finding) | [AD07 U001](../literature/AD07/Yin_U001.md#theorem-1-3) | I checked the absolute prefactor at the fixed quadratic base. |
| [Finding](#finding) | [AD07 rational base](../literature/AD07/Yin_U001.md#rational-base) | I checked the finite descent and both uses over the abelian closure. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#minima) | I checked the upper product bound on the Euclidean ball in the lattice span. |
| [Finding](#finding) | [BMZ07 edition](../literature/BMZ07/readme.md#yins-source-edition) | I matched the published pagination and the torsion translates. |
| [Finding](#finding) | [ND26 edition](../literature/ND26/readme.md#edition) | I identified the retained version and page numbering. |
| [Finding](#finding) | [ND26 evidence](../literature/ND26/readme.md#independent) | I checked the scopes of the fixed findings for the cited steps. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#nd26-u001) | I identified the asymmetric estimate in the background to (R). |
| [Finding](#finding) | [ND26 Witt input](../literature/ND26/Yin_U001.md#witt) | I checked which two-step input the comparison presupposes. |
| [Finding](#finding) | [ND26 U002](../literature/ND26/Yin_U002.md#nd26-u002-statement) | I checked the primitive rational case, its norm and its degree normalization. |
| [Finding](#finding) | [ND26 gap estimate](../literature/ND26/Yin_U002.md#nd26-u002-simple) | I checked the two blocks at all places for the grouped coefficients. |
| [Finding](#finding) | [ND26 critical points](../literature/ND26/Yin_U002.md#nd26-u002-excess) | I identified the role of the height sum in the fixed comparison. |
| [Finding](#finding) | [ND26 U003](../literature/ND26/Yin_U003.md#nd26-u003-statement) | I checked the weights, heights, discriminant and fixed-field hypotheses. |
| [Finding](#finding) | [ND26 truncations](../literature/ND26/Yin_U003.md#nd26-u003-local) | I checked the index and local scaling in (4.4). |
| [Finding](#finding) | [ND26 place selection](../literature/ND26/Yin_U003.md#nd26-u003-rows) | I checked the use of fixed positive infinite-place weights. |
| [Finding](#finding) | [ND26 U004](../literature/ND26/Yin_U004.md#nd26-u004-bertini) | I matched the recurrence for the exceptional exponents. |
| [Finding](#finding) | [ND26 field descent](../literature/ND26/Yin_U004.md#nd26-u004-descent) | I checked the size threshold and lattice in Lemma 5.2. |
| [Finding](#finding) | [ND26 plane selection](../literature/ND26/Yin_U004.md#nd26-u004-plane) | I checked the single interval of choices and simultaneous exclusions. |
| [Finding](#finding) | [ND26 cover lattices](../literature/ND26/Yin_U004.md#nd26-u004-covers) | I checked the image lattice and the monic size bound for each residue. |
| [Finding](#finding) | [ND26 U005](../literature/ND26/Yin_U005.md#nd26-u005-statement) | I checked the fixed scope of Theorem A. |
| [Finding](#finding) | [ND26 torus maps](../literature/ND26/Yin_U005.md#nd26-u005-tori) | I checked geometric orbits, reduced pullbacks and torsion images. |
| [Finding](#finding) | [ND26 modulus](../literature/ND26/Yin_U005.md#nd26-u005-isogenies) | I checked the vertex lattice and the equivariant component bijection. |
| [Finding](#finding) | [ND26 torsion estimates](../literature/ND26/Yin_U005.md#nd26-u005-torsion) | I compared the field dependence and the derivative step in Lemma 7.3. |
| [Finding](#finding) | [ND26 line choice](../literature/ND26/Yin_U005.md#nd26-u005-directions) | I compared the box exclusions and survival of a selected factor. |
| [Finding](#finding) | [ND26 normal lattice](../literature/ND26/Yin_U005.md#nd26-u005-induction) | I checked saturation, dual covolume and the limiting minima. |
| [Finding](#finding) | [ND26 specialization](../literature/ND26/Yin_U005.md#nd26-u005-specialization) | I checked the irreducibility assertion for each individual pullback. |
| [Finding](#finding) | [BMZ07 Theorem 4.1](../../literature/pdf/BMZ07.pdf#page=20) | I checked the base of definition and the twisted bounded character statement on pp. 20–21. |
| [Finding](#finding) | [ND26 Theorem 3.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=11) | I checked the fixed rational alternative for an empty tuple. |
| [Finding](#finding) | [ND26 Theorem 4.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=21) | I checked the original field quantifier and the cover parameters. |
| [Finding](#finding) | [ND26 (4.4)](../../literature/pdf/ND26--hexagon-v1.pdf#page=22) | I checked the pointwise relative discriminant inequality. |
| [Finding](#finding) | [ND26 Theorem 5.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=31) | I matched the constants used for the common plane. |
| [Finding](#finding) | [ND26 Lemma 5.2](../../literature/pdf/ND26--hexagon-v1.pdf#page=32) | I matched the characteristic-zero specialization criterion. |
| [Finding](#finding) | [ND26 Theorem 6.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=37) | I checked the proof at the Bertini input and the simultaneous conclusion for varying data. |
| [Finding](#finding) | [ND26 Lemma 7.1](../../literature/pdf/ND26--hexagon-v1.pdf#page=39) | I checked the modulus and component comparison on pp. 39–40. |
| [Finding](#finding) | [ND26 Lemma 7.3](../../literature/pdf/ND26--hexagon-v1.pdf#page=40) | I compared the multiplicity proof and the dependence on the field on pp. 40–41. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#finding) | I checked the stated external verification limits for the Witt input. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#finding) | I checked the scope of the asymmetric estimate used in the fixed comparison. |
| [Finding](#finding) | [R2340 v1](Yin_R_G2340_v1.md#finding) | I checked the primitive discriminant scope and the closed-disc qualification. |
| [Finding](#finding) | [R2338 v1](Yin_R_G2338_v1.md#finding) | I compared the local lattice calculation and the fixed-field boundary of §4. |
| [Finding](#finding) | [R2339 v1](Yin_R_G2339_v1.md#finding) | I used the reviewed Bertini input and checked the simultaneous cover application. |
| [Finding](#finding) | [R2341 v1](Yin_R_G2341_v1.md#finding) | I compared the proof of the component bijection over the field of definition. |
