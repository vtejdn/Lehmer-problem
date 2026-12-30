---
author: Yin
---

# Independent review of the discriminant comparison for unequal fibers

## Finding

I find the proof of (1)–(3) in [C933 v240](../../claims/Yin_C_G0933_v240.md#statement) complete for every stated \(T\), prime \(p\ge7\), real \(R\ge1\) and chosen place.
I checked the entire working candidate with SHA-256 `C67F069E4748CC6D3EF96EDFA97724C296974D5F5DC7B38836DDFA3A2BBD1AC8`.
At 2026-12-30T16:34 UTC I reviewed it as an isolated agent for Sheng Yin, the record author, with no role in developing the proof.
The assignment identified the research context and the adoption of earlier inputs.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld, then checked the input decisions and the cited source evidence.
I used no proposer discussion, defense or earlier review verdict to establish the result.

### Separation and the choice of a center

After translating the first center to zero, write \(f(x)=kx+s\) with \(s=(1-k)b\ne0\).
Since \(f(B)=B\), both \(f\) and its inverse move \(A\) by at most \(2D\) in symmetric difference, where \(D=d(A,B)\).
Conjugation by \(g_h\) preserves this cost because \(g_h(A)=A\).
Now \(g_h f g_h^{-1}(x)=kx+hs\), so composition on the right with \(f^{-1}\) gives \(x+(h-1)s\) at cost at most \(4D\).

At each nonzero frequency the subgroup sum is constant on a coset of size \(|H|\), so its squared modulus is at most \(p|H|/|H|=p\) by orthogonality.
The shift by \(-s\) contributes a phase of modulus one and multiplication by \(s\) keeps the frequency nonzero.
Thus the mean intersection is at most \(l^2/p+(l-l^2/p)/2\), since the nonzero Fourier energy is \(pl-l^2\).
The mean symmetric difference is at least \(\phi(l)\), and reversing the roles gives (4) with the maximum even for unequal sizes.

The functions \(\phi\) and \(k\mapsto(k-R)_+\) are 1-Lipschitz on \([0,p]\), so their minimum has the same bound.
For each competitor \(B\), the estimate \(\psi(|B|)\le\psi(|A|)+d(A,B)\) bounds its contribution by \(\psi(|A|)/16\).
Taking the positive part and finite maxima preserves the 1-Lipschitz bound in \(A\).
For different positive centers with maximizers \(A_0,B_0\), put \(S=\psi(|A_0|)+\psi(|B_0|)\).
Their separation is at least \(S/8\), while the two distances to the maximizers sum to \(S/16-h_a(A)-h_b(B)\).
This proves uniqueness and \(d(A,B)\ge h_a(A)+h_b(B)\).
Affine maps transport the competitors bijectively and preserve distances, so uniqueness gives equivariance.
Dividing by \(32\) gives the upper factor \(1/512\) and vanishing through \(R\).
For an admissible set of size \(l\ge2R\), its own contribution gives the lower factor \(1/1024\) because \(l-R\ge l/2\ge\phi(l)/2\).

### Intersection bound

An empty set has zero weight, and for a size ratio at least two the square root in (5) covers the smaller size since \((511/512)\sqrt2>1\).
Otherwise put \(a=\min(l,m)>0\).
The Lipschitz bound gives \(32\tau\le D\) when the centers agree or either weight vanishes, and separation gives it for distinct positive centers.
Using \(|u-v|\le\tau\), the squared difference of the two square roots is bounded by
\[
 \frac{(D+\tau)^2}{4(511/512)a}
 \le \frac{3267}{4088}D
 \le \frac{31}{32}D,
\]
where \(D\le l+m\le3a\).
Adding \(\tau\) yields at most \(D\), including at \(D=0\).
Expansion cancels \(u+v\) and leaves exactly (5) by \(l+m-D=2|A\cap B|\).

### Fibers and inertia

The roots are units by monicity and the unit constant term.
Changing the origin among all \(p\)-th roots or changing the primitive root acts affinely on the indices.
Consequently the selected point is independent of coordinates and fixed by the stabilizer of \(y\), hence belongs to \(\mathbb Q(y)\).
For \(r_y<p\) the stabilizer also fixes the product of the fiber, whose \(p\)-th power is \(y^{r_y}\).
Bézout gives the required unit origin even if it is outside the fiber.
For \(r_y=p\) the two bounds involving \(\phi(p)\) give zero.

In the chosen Galois field \(K\), the intersection of inertia \(I\) with \(\operatorname{Gal}(K/\mathbb Q(y))\) is the relative inertia group at the same prime.
The ratio of the two inertia orders is \(e_y\) by the tower law, also for nonnormal \(\mathbb Q(y)\).
The quotients \((1-\zeta^i)/(1-\zeta)\) for \(1\le i<p\) reduce to nonzero classes, and the cyclotomic product gives \(v(1-\zeta)=1/(p-1)\).
The value group in \(\mathbb Q(\zeta)\) forces its ramification index to be at least \(p-1\), hence equal to its degree.
The inertia orbit of \(\zeta\) therefore gives all multipliers.
For the multiplier map \(\chi\) and the stabilizer \(I_y\) of \(y\) in \(I\), we have \([\chi(I):\chi(I_y)]\le[I:I_y]=e_y\).
Since \(I_y\) fixes the unit origin, \(\chi(I_y)\) acts by multiplication and has size at least \(2\sqrt p\) under the ramification bound in (1).
This gives the claimed lower bound at \(r_y\ge2R\) without requiring the chosen place to be Galois invariant.

Different retained points have distinct \(p\)-th powers.
Each represents more than \(R\) roots of the same modulus and torsion status.
Summing counts and positive logarithms over these disjoint fibers proves the bounds in (2).
Integrating each indicator gives its weight, also after the nontorsion restriction.

### Ordered products and real weights

For exponent difference \(t\), the second index is the first plus \(t\), so the intersection uses \(A_{y'}-t\).
Its center coincides with the first precisely at the designated difference of the two center indices when both weights are positive.
Thus (5) gives a nonnegative increment at every triple.
An automorphism with origin shifts \(i,j\) and multiplier \(k\) sends the two indices \(u,v\) to \(ku+i,kv+j\).
These coordinate changes compose, giving an action on triples with \(t\mapsto kt+j-i\).
It preserves the intersection count, center test and weights, including triples with zero original count.

The same action carries \((a_y/a_{y'})\zeta^{-t}-1\) to the corresponding entry because the exponent changes to \(i-j-kt\) in the ratio.
Each entry is integral since \(a_{y'}\) is a unit, and equality to zero would force \(y=y'\).
The product over an orbit of triples, retaining repetitions, is a nonzero rational integer.
Projection of that orbit to the conjugates of \(y'\) has equal fiber sizes by transitivity.
The sum of \(\log|a_{y'}|=p^{-1}\log|y'|\) on the orbit therefore vanishes by the unit norm.
The unweighted logarithmic sum of the differences on each orbit is nonnegative, so multiplying it by the common real increment is valid.

The product over all \(t\) gives \(|y-y'|\), and integrating the two membership indicators gives the minimum weight for the center difference.
Within fibers the product of the first-root factors is a Galois invariant unit.
Conjugacy distributes the ordered quotients equally over the \(p-1\) primitive roots, giving exactly \(\sum_y r_y(r_y-1)\log p/(p-1)\) in (6).
This calculation in C933 v238 works also for purely torsion sets and arbitrary measure.

### Final estimate and scope

For \(q_y=\sqrt{r_y-w_y}\) and \(W=\sum_y w_y\), the ordered sum in (6) is \(B(q)\) of C933 v236 with \(I(q)=n-W\).
The points of \(Y\) are distinct units, and both \(q\) and \(q^2\) are constant on each orbit, so their sums against \(\log|y|\) vanish.
The kernel identity (7) of C147 v272 is a sum of products and integrals of products of the same real functions in the two variables, giving positive semidefiniteness.
In the proof of (10), summing against \(b^k/k\) converges absolutely for \(b=e^{-2v}<1\).
The diagonal costs at most \(\log(2/v)\) per squared weight since \(1-b\ge v/2\) for \(0<v\le1\).
Off the diagonal \(|1-b\xi|^2\ge b|1-\xi|^2\) for \(|\xi|\le1\), so the logarithmic comparison costs \(v\) per weight product.
The two vanishing sums cancel the linear terms even after the diagonal is removed.
Thus the estimate applies at \(v=1/n\le1/|Y|\) without a separation condition on powers.

Since \(q_y\le r_y\), the total weight is at most \(n\) and \(\sum_y q_y|\log|y||\le p\sum_{x\in\Omega}|\log|x||=2p\mu\) by the unit product.
The triangle inequality in the radial term of (10) bounds it by the product of these two sums.
It follows that \(B(q)\le(n-W)\log(2n)+n+2np\mu\).
The layer contribution is at most \(W\log(n/R)-\int_0^\infty A(V_z)\,dz\), with zero contribution from empty sets even if \(R>n\).
The two degree terms sum to \(n\log n-W\log R+(n-W)\log2\).
Subtracting from \(n\log n\) and using \((n-W)\log2\le n\log2\) gives (3) with the stated signs and constants.

I found the local source evidence sufficient for the conventions and the cyclotomic and inertia inputs used here.
I checked the cited audit passages and their applicability without reauditing the original publications.
The monic convention removes the leading logarithm, and the ordered product agrees with the absolute discriminant, with empty products equal to one.
Full fibers have zero weight, and the bound \(\sum_y r_y(r_y-1)\le n(p-1)\) is attained when every fiber is full.
The lemma supplies no uniform proportion of favorable fibers and yields no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v240 statement](../../claims/Yin_C_G0933_v240.md#statement) | I checked the full domain, conventions and conclusions (1)–(3). |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0933_v240.md#translation) | I checked the commutator and the Fourier estimate in (4). |
| [Finding](#finding) | [Choice](../../claims/Yin_C_G0933_v240.md#choice) | I checked both Lipschitz estimates, uniqueness, equivariance and the weight constants. |
| [Finding](#finding) | [Intersection](../../claims/Yin_C_G0933_v240.md#overlap) | I checked (5) for every size ratio and center configuration. |
| [Finding](#finding) | [Fibers](../../claims/Yin_C_G0933_v240.md#fibers) | I checked the stabilizers, the lower bound and both counting identities. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0933_v240.md#products) | I checked the action on triples, real increments and all terms of (6). |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0933_v240.md#cost) | I checked the depth, radial cost, degree cancellation and limitations of (3). |
| [Finding](#finding) | [C933 v238 inertia](../../claims/Yin_C_G0933_v238.md#inertia) | I checked the unit origin, inertia index and valuation (10). |
| [Finding](#finding) | [C933 v238 completion](../../claims/Yin_C_G0933_v238.md#completion) | I checked the ordered product within fibers for all unit orbits. |
| [Finding](#finding) | [C933 v236 weights](../../claims/Yin_C_G0933_v236.md#split) | I checked the ordered sum and squared weight conventions. |
| [Finding](#finding) | [C933 v236 radii](../../claims/Yin_C_G0933_v236.md#radii) | I checked the proof and specialization of (10) alone. |
| [Finding](#finding) | [C147 v272 kernel](../../claims/Yin_C_G0147_v272.md#proof) | I checked the positive kernel in (7) used by C933 v236. |
| [Finding](#finding) | [C345 v728 inertia](../../claims/Yin_C_G0345_v728.md#weights) | I checked the relative inertia index used by C933 v238. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable total logarithm in Section 1 for monic polynomials. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the absolute discriminant convention in Section 9. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Theorem 5.10 for the degree and conjugacy at prime order. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the inertia and normalized value group conventions at a number field prime. |
| [Finding](#finding) | [C933 v240 context](../../claims/Yin_C_G0933_v240.md#origin) | I checked the scope of the comparison with the earlier coset argument. |
| [Finding](#finding) | [C933 v233 completion](../../claims/Yin_C_G0933_v233.md#completion) | The single-orbit product supplies comparison context only. |
| [Finding](#finding) | [S48 residue sums](../../strategies/Yin_S_G0048.md#residue-sums) | The sum over all poles motivates the comparison only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | The decision identifies the setting of the delegated review. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the distinction between this finite lemma and the unrestricted objective. |
