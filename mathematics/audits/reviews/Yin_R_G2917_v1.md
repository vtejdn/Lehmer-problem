---
author: Yin
---

# Independent review of the interval comparison in C933 v243

## Finding

I found no mathematical gap in (1)–(6) of [C933 v243](../../claims/Yin_C_G0933_v243.md#statement) under its stated hypotheses.
At 2026-12-30T16:50 UTC I reviewed the entire working candidate with SHA-256 `874B187577B20945309132F7A1A8A8396FE0558C10DEBBD13BAE7333E7210522` for Sheng Yin, the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
The assignment supplied the research setting, earlier adoption information and the points to test.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld.
I then checked the input decisions, the corresponding review findings and the cited local source evidence.
This finding concerns the intermediate comparison alone.

### The weights and the chosen place

The roots of the monic integral polynomial are units by the constant term condition.
Powering commutes with conjugation, so multiplicities and all layers are invariant even when different roots have the same image.
For the separation estimate in v240, conjugating the affine symmetry \(f\) with multiplier \(k\ne1\) by multiplication by \(h\) and composing on the right with \(f^{-1}\) gives translation by \((h-1)(1-k)c\) when the two centers are \(0,c\).
Its distance cost is at most \(4D\) by two applications of the \(2D\) bound.
The multiplier sum at a nonzero frequency is constant on a coset of size \(|H|\), and orthogonality gives total squared mass \(p|H|\).
Thus its normalized modulus is at most \(\sqrt p/|H|\le1/2\).
Averaging intersections gives at most \(l^2/p+(l-l^2/p)/2\) for size \(l\), hence mean distance at least \(l(1-l/p)\).
Exchanging the sets gives the maximum in v240 (4).

Each of the three functions defining \(\psi\) is 1-Lipschitz on \([0,p]\), as is their minimum.
For every competitor, \(\psi(|B|)\le\psi(|A|)+D\), so the maximum defining \(32w(A)\) is at most \(\psi(|A|)/16\), attained at \(B=A\) for an admissible center.
For distinct positive maximizing centers the maximizing sets have distance at least the sum of their cutoff values divided by eight.
Subtracting the two approximation distances leaves at least \(32(u+v)\), which also excludes two positive centers on a single set.
With equal centers or a zero weight, \(\tau=|u-v|\le D/32\) by the Lipschitz bound on the maximum.
This proves (4), and affine bijections transport the competitors and their unique positive center.

For \(1\le r_y<p\) the stabilizer of \(y\) fixes the fiber product, whose \(p\)-th power is \(y^{r_y}\).
Bézout with \(p\) gives a unit origin in \(\mathbb Q(y)\), possibly outside the fiber.
The inertia stabilizer has index \(e_y\) since it is relative inertia at the same place and ramification indices multiply in the tower, including for nonnormal \(\mathbb Q(y)\).
The quotients \((1-\zeta^i)/(1-\zeta)\) for \(1\le i<p\) reduce to nonzero classes, so the product formula for these cyclotomic differences gives \(v(1-\zeta)=1/(p-1)\) with \(v(p)=1\).
Thus the ramification index in the degree \(p-1\) cyclotomic field is \(p-1\), and inertia induces all multipliers.
The stabilizer image has size at least \((p-1)/e_y\), enough for admissibility in (1) at the stated threshold.
The cutoff already vanishes outside the open interval, in particular for \(r_y=p\) and at both endpoints.
The selected roots are equivariant distinct units because the coordinate changes are affine and their powers distinguish them.
Their powers belong to \(F_{a+1}\setminus F_b\), so positive logarithms scale by \(1/p\) in (2), and integrating the membership indicators gives the mass identity.

### Subtraction and enlargement

Completing the larger fiber, choosing the second at equality, gives the exponent \(\min(r_y,r_{y'})\) by factoring the power polynomial.
On any invariant collection the extra factors are permuted by conjugation and are nonzero algebraic integers, so the product is a nonzero rational integer.
This proves the asserted nonnegativity for the restricted sum.
Only pairs with both sizes in \((a,b)\) are charged.
For each shift \(t\) of such a pair the old coefficient is \(\min(l,m)-(\min(r_y,r_{y'})-M)=M-a\).

When \(M\le a\), the right side of (6) is nonnegative.
Otherwise \(D=l+m-2(M-a)<l+m\), and \(M-a\le\min(l,m)\).
Here \(u\le l/512\) and \(v\le m/512\) by (1), so both radicands are nonnegative.
For a size ratio at least two the square root suffices since \((511/512)\sqrt2>1\).
In the other case \(D\le3\min(l,m)\), and rationalizing the difference of square roots gives
\[
 (\sqrt{l-u}-\sqrt{m-v})^2
 \le \frac{(D+\tau)^2}{4(511/512)\min(l,m)}
 \le \frac{3267}{4088}D\le\frac{31}{32}D .
\]
Here \(|l-m|\le D\) and \(|u-v|\le\tau\).
Adding \(\tau\) yields at most \(D\), equivalent to (6) after expansion, including \(D=0\).

For every other pair the old coefficient is \(\min(l_y,l_{y'})\).
It is zero if either size is at most \(a\) and equals \(m_0\) if both are at least \(b\).
For an interior size with \(l=r_y-a\) opposite a size at least \(b\), the inequality
\[
 l(m_0-l)/m_0\ge\tfrac12\min(l,m_0-l)\ge w_y
\]
gives \(m_0(l-w_y)\ge l^2\).
This handles equality at the upper endpoint without subtracting any extra product.

If conjugation shifts the two origins by exponents \(i,j\) and sends \(\zeta\) to \(\zeta^k\), then \(t\) goes to \(kt+j-i\).
This preserves \(M\), the test for coinciding translated centers, both interval tests and the coefficient increment.
The elements \(a_y\zeta^{-t}/a_{y'}-1\) are nonzero algebraic integers permuted on each orbit of triples, including shifts with \(M=0\).
Their orbit product is a nonzero rational integer, and the omitted factors have zero total log modulus because projection to the conjugates of \(y'\) has equal multiplicities and \(y'\) is a unit.
Thus the common nonnegative increment multiplies a nonnegative orbit sum even for negative initial coefficients or individual negative logarithms.
The product over all shifts gives \(|y-y'|\), and the unique center shift for two positive weights gives \(|b_y-b_{y'}|\) with integrated multiplicity \(\min(u,v)\).
This proves (5) with ordered pairs throughout.

### The logarithmic cost and uniformity

If \(N=0\), all the layers in the sum and all center sets are empty and the extra sum vanishes.
For \(N\ge1\) set \(s_y=\log|y|\) and \(Q=\sum_y q_y^2\).
Both \(\sum_y q_y s_y\) and \(\sum_y q_y^2s_y\) vanish by constant weights on unit orbits.
These cancellations remove the linear terms in the ordered sum of maxima, including the diagonal correction.
The kernel identity in C147 v272 (7) is a sum and integral of products of the same real functions of the two arguments, so each frequency gives a positive semidefinite matrix.
At \(v=1/N\) the series with coefficients \(e^{-2kv}/k\) is absolutely convergent.
For \(b'=e^{-2v}\) the diagonal costs at most \(\log(2N)\) since \(1-b'\ge v/2\), and \(|1-b'\xi|^2\ge b'|1-\xi|^2\) for \(|\xi|\le1\) costs \(v\) off the diagonal.
Thus v236 (10) applies to these distinct units for arbitrary invariant nonnegative weights, including \(N=1\).

We have \(\sum q_y\le\sqrt{m_0}N\) and \(\sum q_y|s_y|\le2\sqrt{m_0}m(Y)\le2\sqrt{m_0}p\mu\) by the unit product and counting each powered image once.
The half sum with \(|s_y-s_{y'}|\) is at most the product of those bounds, and the depth term is at most \(m_0N\).
Since \(|V_z|\le N\) and \(Q+\int |V_z|\,dz=\sum_j N_j\), rearrangement of (5) gives
\[
 \int A(V_z)\,dz
 \le \sum_j A(F_j)+\mathcal B_{a,b}
      +m_0N(1+2p\mu)+Q\log2+\sum_{j:N_j>0}N_j\log(N/N_j),
\]
where the layers run from \(a+1\) through \(b\) and the integrals are over \(z>0\).
The final sum is at most \(m_0N/\exp(1)\), with zero contribution from empty layers.
Using \(Q\le m_0N\) gives (3) since \(1+\log2+1/\exp(1)<3\).
All integrals reduce to finite sums, including when there are no interior sizes or \(b=a+1\).
The constants are uniform in the degree, coefficients, prime, interval, fiber sizes, place and ramification, with only the displayed dependence on \(m_0,N,p,\mu\) in the error.
The proof allows \(\mu=0\), \(a=0\), \(b=p\) and arbitrary coincidences under powering.
Equation (1) gives a lower bound from eligible interior fibers, which can be absent.
A uniform positive lower bound on the total weight and control of repeated charges over multiple intervals remain separate questions.

### Input evidence

The mathematical bodies preceding the decisions in v240, v238 and v236, each with a single terminal line feed, match the respective candidate hashes in [R2915](Yin_R_G2915_v1.md#finding), [R2911](Yin_R_G2911_v1.md#finding) and [R2908](Yin_R_G2908_v1.md#finding).
I checked their coverage of the specific interfaces below after my own derivations.
I found the local source evidence sufficient for the conventions and the cyclotomic and local field facts used here.
Den09 gives the total natural logarithm with zero leading coefficient contribution for monic polynomials, and Smy08 gives the squared unordered differences whose absolute product equals the ordered product here.
The empty and singleton products equal one.
Mil22 applies over the rationals, and the residue fields in the application of The26b give finite separable extensions.
I used the recorded source inspections without a new audit of the original proofs.
This review makes no Task assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v243 · Scope](../../claims/Yin_C_G0933_v243.md#origin) | I checked which costs are localized to one interval. |
| [Finding](#finding) | [C933 v243 · Statement](../../claims/Yin_C_G0933_v243.md#statement) | I checked all hypotheses, the restricted extra sum and (1)–(3). |
| [Finding](#finding) | [C933 v243 · Weights](../../claims/Yin_C_G0933_v243.md#weights) | I checked the cutoff, (4), equivariance, the inertia condition and the conclusions of (1)–(2). |
| [Finding](#finding) | [C933 v243 · Ordered pairs](../../claims/Yin_C_G0933_v243.md#local) | I checked (5)–(6), signed starting coefficients, both endpoints and the orbit sums. |
| [Finding](#finding) | [C933 v243 · Cost](../../claims/Yin_C_G0933_v243.md#kernel) | I checked the kernel application, constants, empty cases and uniformity in (3). |
| [Finding](#finding) | [C933 v240 · Definitions](../../claims/Yin_C_G0933_v240.md#statement) | I checked the unit, measure, discriminant and fiber conventions. |
| [Finding](#finding) | [C933 v240 · Separation](../../claims/Yin_C_G0933_v240.md#translation) | I checked the affine commutator and the character average in (4). |
| [Finding](#finding) | [C933 v240 · Center selection](../../claims/Yin_C_G0933_v240.md#choice) | I checked that the two cutoffs preserve the distance and uniqueness arguments. |
| [Finding](#finding) | [C933 v240 · Intersection comparison](../../claims/Yin_C_G0933_v240.md#overlap) | I compared the square root estimate with the shifted sizes when the intersection exceeds the lower endpoint. |
| [Finding](#finding) | [C933 v240 · Inertia action](../../claims/Yin_C_G0933_v240.md#fibers) | I checked the origin, the multiplier image and the ramification threshold. |
| [Finding](#finding) | [C933 v240 · Real increments](../../claims/Yin_C_G0933_v240.md#products) | I checked the action on shifts and the sign of each unweighted orbit sum. |
| [Finding](#finding) | [C933 v238 · Completion](../../claims/Yin_C_G0933_v238.md#completion) | I checked the product for invariant collections of distinct ordered images, including ties. |
| [Finding](#finding) | [C933 v238 · Restricted place](../../claims/Yin_C_G0933_v238.md#inertia) | I checked the relative inertia index, cyclotomic valuation and fiber product. |
| [Finding](#finding) | [C933 v236 · Quadratic sums](../../claims/Yin_C_G0933_v236.md#split) | I checked the ordered convention and the sum of squared weights. |
| [Finding](#finding) | [C933 v236 · Weighted estimate](../../claims/Yin_C_G0933_v236.md#radii) | I checked (10) at depth reciprocal to the size of the first selected layer. |
| [Finding](#finding) | [C933 v231 · Radial inequality](../../claims/Yin_C_G0933_v231.md#radial) | I checked the two logarithmic cancellations and the depth range in (7). |
| [Finding](#finding) | [C147 v272](../../claims/Yin_C_G0147_v272.md#proof) | I checked the positive kernel identity (7) for all signs of the logarithmic radii. |
| [Finding](#finding) | [C345 v728](../../claims/Yin_C_G0345_v728.md#weights) | I checked the inertia stabilizer index in the local tower. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the recorded one-variable total measure convention from v1, Section 1. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the monic specialization of the polynomial discriminant in Section 9 of the recorded v2 edition. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the recorded statements of Lemma 5.9 and Theorem 5.10 for a primitive root of prime order over the rationals. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the inertia, residue and value group inputs in Tags 09EC, 09ED and 09E8. |
