---
author: Yin
---

# Independent review of the rotation bounds and their lattice consequences

<a id="finding"></a>
## Finding on C957 v5

At 2026-12-28T07:11 UTC I found the full [argument of C957 v5](../../claims/Yin_C_G0957_v5.md#statement) supported, including (1) through (8).
I checked the working file before assessment at SHA-256 `57E421F4A4515E843E018DEEE518E8E37F1657A3BEEFBF7BFBEBB09286EA3A27`.
I reviewed for Sheng Yin in a separate agent context and took no part in development or repair.
I formed and reported my initial findings from the fixed text and necessary mathematical passages before consulting dependency decisions, prior findings, source evidence or the question in S39.
I received no development dialogue or defense.

The constants are absolute for sufficiently small positive total logarithmic measure under the stated degree assumptions.
The determinant test in trace coordinates works for real orthogonal maps without rationality.
The divisibility argument there requires an integral output and absence of the eigenvalue \(-1\).
Equation (7) also inherits the exterior count restriction of (6), whereas (1) has no such restriction.

### One rotation at a time

The determinant quotient for a single rotation is \(1-(e^{i\phi}-1)(a-1)/2\) by the rank-one determinant identity, giving the indicated expression in \(\Theta\).
In a unitary eigenbasis, \(a\) is a convex combination of the scalar transforms \((1+z\lambda)/(1-z\lambda)\).
The real part is positive in the disk and zero on the circle off finitely many points.
Thus \(\Theta(0)=0\), its modulus is bounded by one and the boundary values are unimodular almost everywhere.
The mean value identity on concentric circles passes to the limit for each positive power by domination.
Conjugation supplies negative powers and density of trigonometric polynomials identifies the image probability with Haar probability.
Both logarithms have the indicated branches because their arguments inside the disk have positive real part.

The two logarithmic singularities lie at circular distance \(\theta\).
For \(\theta<1/4\) the union of their \(2\theta\) neighborhoods lies within \(3\theta\) of each, so the two individual absolute integrals there are \(O(\theta(1+|\log\theta|))\).
Elsewhere the segment of translation stays at least half the nearer distance from a singularity, and the derivative bound integrates to the same order.
The separate absolute means suffice for the remaining angles.
The jump of the argument of a linear factor is \(-\pi\) in the positive direction.
The single imaginary increment consequently has absolute mean \(\theta(1-\theta/(2\pi))\), also for a half turn, and absolute value at most \(\pi\).
The normalized analytic logarithms telescope since all vanish at zero.
For \(i\le j\), bounding the first factor in supremum norm and the second in absolute mean charges each pair at most \(\pi\theta_j\), giving the weight \(2j-1\) in (4).

### The two lower bounds

Both matrices have determinant of modulus one and the same singular values because \(B^*B=A^*A\).
Normality of \(A\) gives singular expansion \(\mu\), so the errors from C950 v1 (1) are at most \(\mu\) and \(2\mu-m(Q)\), and \(0\le m(Q)\le\mu\).
The two distinct monic integral polynomials have the same degree, and irreducibility of \(P\) implies coprimality.
Thus \(Q\) has span at most \(d\) and gives an absolute resultant at least one.
The nonnegative bounded weight in C933 v183 (17) with span parameter one yields (18) for \(Q\).
Its even parameter can be chosen asymptotic to \((2/\mu)^{1/3}\).
The bound applies along every shrinking sequence, which gives a uniform smallness threshold by contradiction.
Inversion sends the quotient to \(F_B/F_A\) on the circle, and its positive logarithmic part is bounded in mean by the rotation cost plus \(3\mu\).
Absorbing this last error gives (1).
Each summand is increasing up to \(\pi\) and bounded by \(\pi\), proving the first rank estimate.

The squared factor inequality has slack \((1-|x|)^2\).
Taking products for \(B\) therefore gives a nonnegative log modulus difference from its radial projection, of mean \(m(Q)\) even at zero measure.
This yields \(\|X\|_1\le3\mu\).
The arguments of the two projected lists have equal slopes off their nodes, and the remaining jumps count the inverted spectra with multiplicities.
The discrepancy on arcs with regular endpoints bounds the oscillation by \(\pi D\).
The zero mean of \(Y\) then bounds its absolute value by the same quantity.

For each fixed pair of lists the stated radial majorant is in \(L^4\) because logarithmic singularities have integrable fourth powers.
This justifies both moment identities without requiring any uniform bound on that majorant in the degree.
The fourth moment gives \(\|X\|_4^4\le 6\|X\|_4^2\|Y\|_4^2\).
Using \(\|Y\|_4^4\le(\pi D)^2\|Y\|_2^2\) in the interpolation step gives (5) after division when \(\|Y\|_2>0\), and otherwise (5) is immediate.

Both reversed polynomials have constant term one, and \(F_B/F_A\) has a nontorsion pole since \(P\) has an exterior root.
Use C909 v7 (3) with \(p=1\), the radial rule, trivial corrections and zero error on the prefix.
The sum of the measures lies in \([\mu,2\mu]\), within the required range after decreasing the threshold.
The coefficients are those of \(-\log(G_B/G_A)\), whose full norm \(Z\) dominates the prefix norm.
For \(Z<1/\mu\) its double logarithm factor is bounded by \(L\), and otherwise \(Z\ge R\) for small \(\mu\).
This proves \(Z\gg R\).
Only positive frequencies occur, so the squared norm of the imaginary part is \(Z^2/2\).
The squared triangle inequality through \(F_{B_0}\) now gives (2) from (4) and (5).

### Counting eigenvalues with a common form

The condition \(\bar x_i x_j=1\) on nonzero entries of the form is preserved by radial projection, making \(U\) an isometry of that form.
The exterior and interior spaces of \(A\) are separately totally isotropic, giving \(\operatorname{rank}(B-B_0)\le2\kappa\).
For an arc with regular endpoints the common Cayley transform is defined, is self-adjoint for the form and preserves algebraic multiplicities.
Writing it as \(2i(I-\omega M)^{-1}-iI\) preserves the rank bound on the difference.
The increasing function \(-\cot(t/2)\) sends the complementary arc to the upper real interval at the second endpoint.

Moving a sufficiently high power across the form shows orthogonality of primary spaces except at conjugate eigenvalues.
Nondegeneracy then holds on each real primary space and each conjugate pair.
Each open half-plane contributes an isotropic sum of dimension at most \(\kappa\).
On a real primary space the shifted operator stays invertible when its nilpotent part is scaled to zero, so the error in using positive inertia to count eigenvalues above the threshold is the negative index of the restricted form in absolute value.
The total error is at most \(\kappa+2\kappa\) per transform.
Intersecting positive subspaces with the kernel of the difference bounds the change of inertia by \(2\kappa\).
This gives \(8\kappa\) for circle counts and at most another \(2\kappa\) for the radial images of the off-circle eigenvalues of \(B\), which correspond to the nonreal eigenvalues of its Cayley transform.
Unitarity of \(B_0\), equality of the total counts and a one-sided shift of the endpoints give (3), including repeated nodes and nontrivial Jordan blocks.
Taking \(c_0\) small absorbs \(10\mu\kappa\) into the lower bound in (2), and \(\sum j\theta_j\le\pi h(h+1)/2\) gives \(h\gg R\).

### Trace coordinates and variable nullity

For a trace eigenvalue \(t\), rescaling the second coordinate by \(\sqrt{|4-t^2|}\) gives a symmetric block for \(|t|>2\) and an orthogonal block for \(|t|<2\).
No trace equals either endpoint, and the number outside the interval is \(\ell\).
Multiplication verifies preservation of the signed form by both factors.
The determinant calculation uses right multiplication of the Schur complement by \(zI-H/2\), without commuting \(H\) and \(T\).
Each row on the minus eigenspace gives a factor \(z^2-1\).
Otherwise evaluation at both endpoints divides the original values by \(\Delta\), with each conjugate pair contributing \(\sec^2(\theta/2)\).
Thus each nonidentity \(T\) changes the polynomial and (6) follows in the required range.
This includes \(\ell=1\) eventually because \(R^2/\mu\) diverges.
For integral output without minus rows, the same integer combination of the two new values gives \(g/\Delta\ge1\).
Integration gives \(\log\sec(\theta/2)\ge\theta^2/8\), so (6) and Cauchy–Schwarz imply \(R^2\ll h^{3/2}\sqrt{\log g}\), as needed for (7).

The degree threshold in the rational classification is uniform at measure ceiling one and is reached by finiteness of bounded degree coefficient lists.
In C957 v2 the real and nonreal embedding argument for the \(F\)-linear subgroup uses no nullity bound.
For any other member the rescaling gives the same trace model, with the overall sign disappearing on squaring.
Primitivity of \(\Lambda\) and (4) of v2 bound the reduced rank by \(k\).
The minor divisibility and the product over eigenvalues other than \(1,-1\) therefore give the upper bound \(k\log 2/\log(2/\sqrt3)\) in v2 (5) for arbitrary \(k\).
If the square acts nontrivially, lattice preservation gives an integral output and the trace test gives a distinct polynomial.
The lower rank bounds just checked contradict this upper bound when \(k\le c_1 r_*\) for a sufficiently small absolute \(c_1\) in both branches.

Consequently all elements square to the identity and commute.
For two different moving lines the projections onto the minus spaces would commute and have product zero.
The product of the two normalized isometries would then have minus space in no single \(F\)-line and fixed space containing no \(F\)-line, as in v2.
This proves the common line conclusion, with the inclusions on \(\Lambda\) supplied by lattice preservation and (4) of v2.
Both \(EH\) and \((I-E)H\) preserve \(\Lambda\) by inclusion, so their two compressions have integral characteristic polynomials.
The determinant identity gives integral outputs for both signs even if one of the isometries does not preserve the lattice.
Rationality is available here for strict decrease in v1, and smaller degree forces zero measure on strict records.
Applying the lower rank bound to both changes gives \(\min(r,n-r)\gg r_*\) uniformly for proper splittings.
For odd \(S(0)\), invertibility of \(H\) modulo two gives \(E\Lambda\subseteq\Lambda\).
For each nontrivial character a minus projection first sends \(2L\) into \(\Lambda\), so the remaining commuting factors give a separate sign change preserving \(L\).
These changes test independence, and the characters separate the normalized subgroup.
If there are at least two such characters, each moving dimension is proper and their sum is at most \(n\), giving (8).
With at most one character or only \(F\)-linear members the group has order at most four.
Since \(r_*\) and \(n\) tend to infinity, (8) implies \(\log |G|=o(n)\).

<a id="attribution"></a>
### Source evidence and limits

The pushforward calculation in the rotation argument is the disk case of Löwner's lemma.
For attribution I checked the statement in [FPR96, §1, printed p. 49](https://msp.org/pjm/1996/172-1/pjm-v172-n1-p03-s.pdf#page=2), the published 1996 article by Fernández, Pestana and Rodríguez.
Here \(\Theta\) fixes zero and the boundary measures in the statement are normalized, as required.
The argument here proves that case directly and uses no capacity estimate from the paper.
I found no missing mathematical premise or further source issue for the applications checked.

I checked the existing proofs and review scopes at the interfaces below.
In particular R2307 treats C933 v181 (7) as a hypothesis, and R2306 covers that inequality at the same digest, reproduced by the first 24016 bytes of v181.
The consequence \(G\ge(1/512-o(1))k\) there uses \(0\le q\le G\).
In C909 v7 I checked the present radial factorization, divisor matrix, crossing inequality and integral correction on the prefix against R1483, including the small measure qualification.
The restricted Gram bound uses Theorem 5 in LR17b as recorded, with no extra normalization by cardinality.
I used the recorded source inspections for Jensen's formula with circle zeros, the resultant convention, degree growth and reciprocity of small records.
For the last application the strict degree minimum also excludes degree loss under powers, since the norm to a proper power field would have smaller degree and positive measure at most \(\mu\).

I did not re-audit the full ancestry of the reviewed inputs, original external proofs or unrelated assertions of earlier versions.
The result supplies necessary conditions and no construction of an integral output of positive measure.
This review makes no Task completion or novelty determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C957 v5 origin](../../claims/Yin_C_G0957_v5.md#origin) | The arbitrary support question and comparison with the earlier polar argument. |
| [Finding](#finding) | [C957 v5 estimates](../../claims/Yin_C_G0957_v5.md#statement) | All assumptions, uniformity, (1) through (3), both rank bounds and zero output measure. |
| [Finding](#finding) | [C957 v5 rotations](../../claims/Yin_C_G0957_v5.md#rotation) | Rank-one determinant, boundary distribution, branches, both signs, first moment and all mixed terms of (4). |
| [Finding](#finding) | [C957 v5 means](../../claims/Yin_C_G0957_v5.md#mean) | Polar factors, separation, radial projection, jumps, fourth moments, interpolation in (5), prefix and Parseval. |
| [Finding](#finding) | [C957 v5 index](../../claims/Yin_C_G0957_v5.md#index) | Form preservation, common Cayley transform, primary spaces, threshold counts, endpoint shifts and (3). |
| [Finding](#finding) | [C957 v5 traces](../../claims/Yin_C_G0957_v5.md#trace) | Both metrics, real orthogonal changes, both endpoints, integrality, (6), (7) and the separate range of (1). |
| [Finding](#finding) | [C957 v5 lattices](../../claims/Yin_C_G0957_v5.md#lattice) | Both nullity regimes, all four inherited assertions, uniform dimensions, (8), bounded groups and remaining scope. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict minimum over all lower degrees, normalization, reciprocity and preservation of every power degree. |
| [Finding](#finding) | [C934 v15 phase](../../claims/Yin_C_G0934_v15.md#phase) | Individual normalized logarithms, slope, jump and radial limits. |
| [Finding](#finding) | [C950 v1 polar estimate](../../claims/Yin_C_G0950_v1.md#polar) | Equation (1) for invertible matrices of determinant modulus one with the same singular values. |
| [Finding](#finding) | [C933 v183 conventions](../../claims/Yin_C_G0933_v183.md#statement) | Monic reciprocal input and total measure normalization. |
| [Finding](#finding) | [C933 v183 hypotheses](../../claims/Yin_C_G0933_v183.md#records) | Shrinking inputs, power degrees, even parameter and linear lower bound. |
| [Finding](#finding) | [C933 v183 separation](../../claims/Yin_C_G0933_v183.md#separation) | Equations (17) and (18) for one integral nonmultiple of span at most the degree. |
| [Finding](#finding) | [C933 v181 hypotheses](../../claims/Yin_C_G0933_v181.md#statement) | Degree, even parameter and prediction quantities in (7). |
| [Finding](#finding) | [C933 v181 growth](../../claims/Yin_C_G0933_v181.md#linear) | Lower bound at twice the degree completing the premise used by R2307. |
| [Finding](#finding) | [C909 v7 quotient](../../claims/Yin_C_G0909_v7.md#support) | Constant terms, total measure, surviving divisor and trivial corrections. |
| [Finding](#finding) | [C909 v7 coefficients](../../claims/Yin_C_G0909_v7.md#coefficients) | Radial rule and (3) at zero error on the strict prefix. |
| [Finding](#finding) | [C909 v7 analytic factors](../../claims/Yin_C_G0909_v7.md#analytic) | Existence of crossing, radial cancellation and small measure bound (5). |
| [Finding](#finding) | [C909 v7 matrix](../../claims/Yin_C_G0909_v7.md#matrix) | Absolute quadratic norm bound of (6). |
| [Finding](#finding) | [C909 v7 crossing](../../claims/Yin_C_G0909_v7.md#crossing) | Divisor identity and lower estimate (8) on the prefix. |
| [Finding](#finding) | [C909 v7 corrections](../../claims/Yin_C_G0909_v7.md#integers) | Integral rounding and restricted Gram estimate (9) with zero second part. |
| [Finding](#finding) | [C957 v1 real traces](../../claims/Yin_C_G0957_v1.md#real) | Rescaling and normalization of the rational lattice action. |
| [Finding](#finding) | [C957 v1 trace model](../../claims/Yin_C_G0957_v1.md#strict) | Matrix and form for general real changes, strictness only for rational complementary changes. |
| [Finding](#finding) | [C957 v1 determinant](../../claims/Yin_C_G0957_v1.md#test) | Block elimination, minus factors, both endpoints and the involution case. |
| [Finding](#finding) | [C957 v2 group](../../claims/Yin_C_G0957_v2.md#statement) | Lattices, metrics, nullity and the four conclusions extended in v5. |
| [Finding](#finding) | [C957 v2 rank](../../claims/Yin_C_G0957_v2.md#rank) | Comparison with the bounded rank result and its polar estimates only. |
| [Finding](#finding) | [C957 v2 square](../../claims/Yin_C_G0957_v2.md#square) | Both embedding types, trace scaling and the full dependence on nullity in (4) and (5). |
| [Finding](#finding) | [C957 v2 common line](../../claims/Yin_C_G0957_v2.md#line) | Involutions, uniqueness, projections and inclusions on the primitive lattice. |
| [Finding](#finding) | [C957 v2 compressions](../../claims/Yin_C_G0957_v2.md#compressions) | Both integral outputs and both strict comparisons without a lattice assumption on the second sign change. |
| [Finding](#finding) | [C957 v2 characters](../../claims/Yin_C_G0957_v2.md#characters) | Separate signs for odd constant trace term and the count of independent characters. |
| [Finding](#finding) | [C926 v47 classification](../../claims/Yin_C_G0926_v47.md#statement) | Necessity in (1) and (2) with measure ceiling one and no nullity condition. |
| [Finding](#finding) | [R1854](Yin_R_G1854_v1.md#finding) | Independent classification at a fixed measure ceiling. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent strict record reduction and power degree argument. |
| [Finding](#finding) | [R1954](Yin_R_G1954_v1.md#finding) | Boundary argument convention in C934 v15. |
| [Finding](#finding) | [R2428](Yin_R_G2428_v1.md#finding) | Independent polar determinant comparison and boundary formula. |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | Independent bound (7) of C933 v181 and consequence for the shorter determinant. |
| [Finding](#finding) | [R2307](Yin_R_G2307_v1.md#finding) | Independent separation estimate conditional on the specified bound in v181. |
| [Finding](#finding) | [R1483](Yin_R_G1483_v1.md#finding) | Independent small measure prefix estimate for the radial rule and its restricted divisor input. |
| [Finding](#finding) | [R2444](Yin_R_G2444_v1.md#finding) | Real trace normalization, strict comparison for rational changes and endpoint determinant in v1. |
| [Finding](#finding) | [R2445](Yin_R_G2445_v1.md#finding) | Independent proof of v2 at bounded nullity, including both complementary outputs and character separation. |
| [Finding](#finding) | [FPR96](../../literature/pdf/FPR96--published.pdf#page=2) | Published §1, p. 49, statement of Löwner's lemma specialized to the disk for attribution only. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Recorded centered formula (1.2) with integrable circle zeros. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Monic resultant product with multiplicities. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the degree range of C933 v183. |
| [Finding](#finding) | [LR17b](../literature/LR17b/Yin_U001.md#lr17b-u001) | Recorded Theorem 5 specialization to the unnormalized finite gcd matrix. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold in the published statement on p. 169. |
| [Finding](#finding) | [S39 question](../../strategies/Yin_S_G0039.md#returns) | Context of arbitrary supports and many small rotations only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identity of the continuation cited in v5. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and distinction from the unrestricted question. |
