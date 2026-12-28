---
author: Yin
---

# Independent review of order selection under singular substitutions

## Finding

At 2026-12-28T14:00 UTC I found the full argument of [C147 v291](../../claims/Yin_C_G0147_v291.md#box) valid for (1)–(6) with absolute constants.
I reviewed the unassessed file with SHA-256 `EB5C990DE7CE4FD364B096B84A123C38BF3C39FAD0C47EBD68E6EF327825841E` for Sheng Yin as a separate Codex agent outside proof development.
I formed and reported my initial findings from the candidate and the mathematical passages of its inputs before consulting their assessment histories, reviews and source evidence.
I received no development discussion, author defenses or prior verdict on the candidate.

### From complex coefficients to an integral selection

The signed order is constant on each rational conjugacy orbit and \(\sigma(0)=0\).
The selection therefore gives a finite product of primitive minimal polynomials with the prescribed multiplicities, of positive logarithmic measure when nonempty.
Nonemptiness excludes a monomial quotient, hence also the cases \(a=0\) and \(k=1\).

For each row with \(h\ge2\) terms, normalization by its circle supremum and the measurable-set inequality give lower-tail probability at most \(A e^{-t/(h-1)}\) at modulus \(e^{-t}\).
Integration against \(2t\,dt\) bounds the squared logarithmic norm by \(2A(h-1)^2\).
A normalized monomial has modulus one on the circle.
Centering decreases the norm, eliminates the scalar and permits subtraction of the two logarithms even with common zeros, since the identities hold almost everywhere.
The centered difference has first absolute moment \(O(k)\) on the probability circle.
Restoring the mean \(m(N)-m(D)\) and using \(2\max(x,y)=x+y+|x-y|\) proves (2).

The rotation estimate in C345 v1006 is a separate finite inequality valid for arbitrary \(k\), with no return or asymptotic hypothesis.
After absorbing the scalar and shift, the two lists of distinct monomials multiplied by \(D,-N\) are separately independent.
A minimal dependence crosses the rows and has a primitive integer generator because the coefficient matrix is integral.
For the \(t\le2k\) columns of this minimal dependence, evaluations at roots of unity span dimension \(t-1\), since a further annihilator would give a second polynomial identity.
The signed minors of the rotated matrix are the generator times a nonzero common polynomial up to a Laurent shift.
Primitivity expresses the multiplier as an integral combination of the minors, so the norm of its nonzero leading coefficient has absolute value at least one.
Averaging the logarithmic integrals over embeddings and expanding each minor bounds the logarithm of the largest generator entry by \(\log((t-1)!)+(t-1)h(N,D)\), since every constant block has modulus one.

Undoing the separate support translations preserves orders on \(\mathbb C^\times\).
Distinct exponents in a row have distinct chosen preimages, so both specialized rows remain nonzero and the log length costs at most an additional \(\log k\).
The rule \(\sigma(e_1-e_2)\le e_1+e_2\) is admissible with \(\ell=2\), including at common roots.
The bounds on \(H_0\) and \(k\) give \(\log(2+H_0)\ll n\log(2R)+\log(2+M)\) and \(Z\le C Z_*\) with \(C\ge1\).
Since \(g(x)=\log(2+x)/x\) decreases on positive arguments, \(g(Z)\ge g(CZ_*)\ge g(Z_*)/C\).
This gives (1) without a coefficient restriction on the original rows.

### A presentation in the original lattice

The sublevel bound gives integrable logarithms, and iterating the one-variable leading coefficient bound after a Laurent shift gives \(m(F)\ge0\), hence \(H\ge0\).
The decreasing regularized logarithms have a common upper bound for \(0<\epsilon\le1\).
Their limiting mean is between \(H\) and \(H+\tfrac12\log 2\), giving the asserted slack by monotone convergence after subtraction from that upper bound.
Smoothness gives Fourier decay of order greater than \(r\) by integrating repeatedly in a coordinate of maximal frequency.
Reality and inversion symmetry pair the positive and negative frequencies in the lexicographic order, so the real part of the exponent defining \(Z\) is \(-w\).
Absolute summability permits exponentiation by convolution, and sums of strictly positive indices cannot produce zero.
Thus the constant coefficient is \(e^{-\widehat w(0)}\).
Integrating the absolutely convergent products with their conjugates gives the combined squared coefficient norm
\[
 \int\frac{|F|^2+|G|^2}{\epsilon+|F|^2+|G|^2}\le1.
\]
At the least exponent of a finite nonzero integral combination \(FU_1+GU_2\), multiplication by \(Z\) multiplies the coefficient by \(e^{-\widehat w(0)}\).
No infinite support needs a least element.

For the two real arrays indexed by \(\mathbb Z^r\) take the rounding mesh \(q=e^{-H-1}/4\) and digit radius \(M_d=\lceil e^{C_3(2+H)}\rceil\) in C934 v7.
With tail threshold \(\eta=c(q/M_d)^8\), a failed translate test adds mass greater than \(\eta\) disjoint from all earlier recorded sets.
The covering argument on box images thus stops within \(D_1=\lceil2/\eta\rceil\) additions, even when generators have relations.
The output weights have total squared mass at most \(2\#S\), and the entropy cost off \(T\) is at most \(2C_2(M_d/q)^4\sqrt\eta\,\#S\le\#S\).
On \(T\) the cost is at most \(\tfrac32\#S(\log(M_d/q)+C_1)\).
For large absolute \(C_3\) the sum is below \(2\#S\log(2M_d+1)\), and square summability leaves only finitely many possible nonzero rounded coordinates over the finite input set.
Two inputs collide and give differences with output bounded by \(q<e^{-H-1}\), forcing \(FU_1+GU_2=0\).
Both differences are nonzero since the Laurent ring is a domain and the inputs differ.
Their common translate has at most \(D_1\) generators and radius at most \(2J_1(2J_1+1)^{D_1}\).
As \(\log D_1\ll1+H\), the log radius and the generator count satisfy (3), including a singleton after adjoining a zero generator.

### Successive initial coefficients and the companion

A separating integer vector exists by avoiding finitely many proper hyperplanes.
After clearing a common power, distinct powers of \(1+y\) are independent over \(\mathbb C((t))(z)\).
This ensures that both auxiliary images have a first coefficient in \(y\), even if both constant terms vanish.
The original images have order zero in \(y\).
Each factor in the resulting identity belongs to \(\mathbb C((t))[z^{\pm1}]\), so its finitely many nonzero coefficients have a least \(t\)-order.
First coefficients multiply at both stages, even for negative \(t\)-orders.
A term of exponent \(u\) contributes only the exponent \(a\cdot u\) in \(z\), with no size restriction on its multiplier.
Thus cancellation only shrinks the projected supports, and the projected generators are \(a\cdot b_i\).
If all these generators vanished, both rows would be monomials and the selection would be empty.
Putting \(L=1+H\), (3) gives \(n^3\log(2nR)\le e^{O(L)}\), so \(Z_*\le e^{O(L)}(1+\log(2+M))\).
Taking the positive logarithm of the reciprocal bound in (1) gives (4).

For \(0<m(F_*)<\log 2\) the integer content has modulus one by nonnegativity on the primitive part.
Clearing negative powers of \(G\) by a monomial preserves the hypothesis of Boyd's characterization.
Choosing \(w\) nonorthogonal to the finitely many nonzero arguments gives \(F^\circ=F_*\) and a nonzero initial coefficient for every factor of \(G\).
For a nonzero projected exponent, taking an integer power preserves torsion preimages and inversion costs only a Laurent unit.
At exponent zero the factors contribute \(\Phi_l(1)\ne0\) for \(l>1\) and \(w\cdot v\ne0\) at order one for \(l=1\).
The product keeps all multiplicities and its possibly large integer scalar is allowed in (4).
After reduction \(m(D)=0\), \(M=m(N)=m(F_*)\) and the positive signed orders retain this entire measure.
Equation (4) gives (5) since \(M<\log 2\), and enlarging the absolute constant covers all larger measures and nonzero constants.

For each fixed number \(s\ge2\) of target variables, every fixed nonzero integer relation on \((1,k,\ldots,k^{s-1})\) can hold for only finitely many \(k\).
This gives both eventual separation of the finite support and divergence of the shortest relation by finiteness in each bounded box.
Lawton applies even with circle zeros.
The measures converge in logarithmic units and the alternative in (5) is closed with the same threshold for all projections.

### Determinants and scope

The Hermitian symmetry and integral entries are exactly those used in C934 v6.
There \(\Delta_B\le4e^{2B}\), and distinct selected principal blocks are uncoupled, so interlacing bounds their summed measures by \(B\).
Each costs at least the absolute \(c_0\) and deletes at most \(10(1+\Delta_B)\) labels with neighbors.
The terminal minor has measure zero, with determinant one in the empty case.
The successive cofactor ratios telescope in the direction \(F_{C_0}/F_A\), and each costs at most \(K(3)+\log 2\) in integrated positive logarithm.
Consequently \(1+H\ll (1+B)e^{2B}\), also when no deletion occurs.
Applying (5) to the complete nonzero specialization gives (6) even if the minor specializes to zero.
The integral and the deletion bound use the independent variables before substitution.
An individual factor need not carry the full positive measure, and the unrestricted problem supplies no such bounded presentation as a hypothesis.

### Source evidence and limits

I checked the selected decisions and the relevant arguments and independent findings listed below.
I inspected Ringer's Hexagon 2612.06106v1, p. 97, directly.
His logarithm is \(2w\) in the present notation and his analytic factor is \(e^{\widehat w(0)}Z\).
This verifies the attribution without adopting his simultaneous completion theorem.
I also checked the published Boy81, §5, p. 459 and the statement of monotone convergence in the preliminary Tao11, p. 107.
The sign in the measure-one characterization is immaterial, and any constant factors in that decomposition have modulus one.
For the remaining external inputs I used the indicated source evidence at statement and applicability depth.
I found no outstanding source issue affecting these deductions.
I did not re-audit the original source proofs, the matrix enumeration, all upstream project proofs or development history.
This finding covers the intermediate Claim only and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0147_v291.md#origin) | The coefficient growth in a transverse expansion and the role of the integral selection estimate. |
| [Finding](#finding) | [Complex presentation](../../claims/Yin_C_G0147_v291.md#box) | All primitive coprime pairs, signed order selections and common box images with separate translates in (1)–(2). |
| [Finding](#finding) | [Original lattice](../../claims/Yin_C_G0147_v291.md#presentation) | All nonzero integral Laurent pairs, the analytic factor and absolute bounds in (3) independent of dimension. |
| [Finding](#finding) | [Initial quotient](../../claims/Yin_C_G0147_v291.md#specialization) | Every permitted Laurent series substitution, nonzero images, rationality up to scalar and monomial, and (4). |
| [Finding](#finding) | [Companion](../../claims/Yin_C_G0147_v291.md#zero) | All coefficient-one monomial maps with nonzero first image, arbitrary behavior of the companion and (5). |
| [Finding](#finding) | [Determinants](../../claims/Yin_C_G0147_v291.md#matrix) | All sizes, independent measure, complete nonzero specializations, (6) and its limitation for factors. |
| [Finding](#finding) | [Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted total measure only for the comparison with (6). |
| [Finding](#finding) | [Haar convention](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability Haar measure and Laurent shifts. |
| [Finding](#finding) | [Kronecker](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficients, multiplicities and positivity for nonempty nontorsion selections. |
| [Finding](#finding) | [Content](../literature/Hun74/readme.md#primitive-products) | Primitive products and removal of the scalar over the integers. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Integral conjugacy orbits and nonvanishing at one for orders greater than one. |
| [Finding](#finding) | [Sublevels](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1 for arbitrary complex coefficients and purely imaginary frequencies. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_G0147_v204.md#blocks) | The logarithmic second moment for a single normalized row. |
| [Finding](#finding) | [Pair integral](../../claims/Yin_C_G0147_v199.md#height) | Identity (1) on the probability circle, including common zeros. |
| [Finding](#finding) | [Translate lists](../../claims/Yin_C_G0345_v1006.md#statement) | Rational normalization and repeated constant blocks with complex scalar coefficients. |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0345_v1006.md#rotations) | The independent finite bound (6) for the primitive vector of a minimal relation. |
| [Finding](#finding) | [Integral selection](../../claims/Yin_C_G0147_v290.md#selection) | Both rows in the budget, with arbitrary nonnegative rules bounded by the sum of orders. |
| [Finding](#finding) | [Sumsets](../../claims/Yin_C_G0147_v290.md#sumsets) | The positive branch of (1), uniformity of constants and monotonicity of the logarithmic ratio. |
| [Finding](#finding) | [Logarithmic tails](../../claims/Yin_C_G0904_v276.md#sublevel) | Integrability and null zero sets for each fixed Laurent polynomial. |
| [Finding](#finding) | [Leading coefficient](../../claims/Yin_C_G0904_v279.md#volume) | Iterated leading coefficient estimate after shifting and scaling. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Reversed slices with nonzero center and possible boundary zeros. |
| [Finding](#finding) | [Monotone convergence](../../literature/pdf/Tao11--author-preliminary.pdf#page=123) | Theorem 1.4.44 for increasing nonnegative differences. |
| [Finding](#finding) | [Ringer edition](../literature/Rin26/readme.md#edition) | Identity and SHA-256 of Hexagon 2612.06106v1. |
| [Finding](#finding) | [Analytic factor](../../literature/pdf/Rin26--hexagon-v1.pdf#page=97) | Section IV.3, the ordered exponential, energy and first coefficient argument. |
| [Finding](#finding) | [Digit relation](../../claims/Yin_C_G0934_v7.md#digits) | Group box images, (8)–(9), real arrays, common translate and radius at termination. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0147_v203.md#rounding) | Uniform digit moments, both entropy bounds and collision threshold. |
| [Finding](#finding) | [Transverse expansion](../../claims/Yin_C_G0934_v6.md#resonance) | Equations (13)–(16), leading products and nonunit scalars. |
| [Finding](#finding) | [Boyd](../../literature/pdf/Boy81--published.pdf#page=7) | Section 5, p. 459, multiplicative measure one after clearing Laurent powers. |
| [Finding](#finding) | [Lawton](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 for fixed nonzero Laurent polynomials and divergent relation minima. |
| [Finding](#finding) | [Matrix hypotheses](../../claims/Yin_C_G0934_v6.md#statement) | Integral symmetry, independent variables and unrestricted coefficient-one substitutions. |
| [Finding](#finding) | [Spectral comparison](../../claims/Yin_C_G0934_v6.md#proof) | Independent logarithmic integral and monotonicity under principal compression. |
| [Finding](#finding) | [Row bound](../../claims/Yin_C_G0934_v6.md#rows) | The bound on nonzero positions per row in terms of the independent measure. |
| [Finding](#finding) | [Principal witness](../../claims/Yin_C_G0934_v6.md#witness) | Positive independent measure for a block on at most ten labels and its absolute lower bound. |
| [Finding](#finding) | [Matrix classification](../literature/MS12/Yin_U002.md#ms12-u002) | Order bound on minimal noncyclotomic symmetric integer matrices. |
| [Finding](#finding) | [Independent gap](../../claims/Yin_C_G0934_v1.md#pencil) | The case of denominator one in (3). |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_G0934_v6.md#deletion) | Disjoint blocks, the count in (4) and the terminal zero-measure minor. |
| [Finding](#finding) | [Height comparison](../../claims/Yin_C_G0934_v6.md#height) | One absolute cost per deleted label and the telescoping direction through (9). |
| [Finding](#finding) | [R1481](Yin_R_G1481_v1.md#finding) | Independent sublevel and centering check in v204. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Independent check of the pair identity. |
| [Finding](#finding) | [R2363](Yin_R_G2363_v1.md#finding) | Independent determinant argument for the integral scalars. |
| [Finding](#finding) | [R2519](Yin_R_G2519_v1.md#finding) | Independent coverage of the v290 selection bound and the lattice count behind it. |
| [Finding](#finding) | [R2209](Yin_R_G2209_v1.md#finding) | Independent lower-tail induction for v276. |
| [Finding](#finding) | [R2210](Yin_R_G2210_v1.md#finding) | Independent checks of the difference polynomial and integrable truncations. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | Independent check of iteration in lexicographic order. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | Independent Jensen and logarithmic integrability checks for v279. |
| [Finding](#finding) | [R1939](Yin_R_G1939_v1.md#finding) | Independent verification of the group shifts and rounding estimates. |
| [Finding](#finding) | [R1942](Yin_R_G1942_v1.md#finding) | Independent coverage of the deletion, resolvent and resonance arguments, including the source qualifications. |
