---
author: Yin
---

# Independent review of separation by integer-valued polynomials in many trace coefficients

## Finding

At 2026-12-31T05:27 UTC I found the full argument of [C1010 v6](../../claims/Yin_C_G1010_v6.md#statement) sound at its stated scope.
The same polynomial works on the entire indicated set of integral inputs for each choice of parameters in (1) or (2).
The proof gives $\eta=1/16000$ and absolute degree constants, including when $J$ grows through $d$ and $\sigma$ tends to zero.
The application of (26) assumes shrinking strict records, and (27) limits the estimate used for this particular family of substitutions.
This intermediate review makes no Claim adoption or Task decision.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh context with no role in proof development or repair.
The assignment supplied the fixed locator, digest, review questions and project context including earlier adoption notices.
I inspected all 787 lines of the 52,781-byte working file with SHA-256 `479B09E9091F9E9C77333930FDD7BD7979C3AA838B4CADEFDFC50CF8DBA6E873`.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment histories withheld, without proposer dialogue or defenses.
I then checked the relevant decisions, source evidence, question statements and prior findings at their actual interfaces.
The proof texts of C1010 v2, C933 v35 and C1005 v2 through the last lines before their assessment appends match the digests in R3034, R1890 and R3020 respectively.
The corresponding text of C1010 v3 matches the corrected digest in the source clarification of R3033.

### The small polynomials and the parameter ranges

At either endpoint of the trace interval the inverse pair consists of a repeated root counted twice.
The lift $P_c$ is monic of degree $2g$ with constant coefficient one, and on $K_g$ all its roots and their powers lie on the circle.
For total logarithmic measure the centered Jensen formula after removal of zero roots adds the interior corrections to the logarithm of the modulus of the remaining constant term.
This cancels exactly the negative logarithmic radii, keeps the leading coefficient and permits boundary zeros.

In (3) the worst upper bound for $w\log(L+G)$ is $O(D^4\log D)=o(G)$, while $G^2/L\le D^{-1990}$.
Also $\log G/\log L=1/(400J)$.
These bounds allow a single absolute $D_0$ even for $g=1$.
Iterated forward differences at zero extract the coefficients in the binomial basis, and the negative integer binomial identity gives integrality in the other direction.
In the expansion of $y^a$ in the roots of $Y$, the leading monomial has exponents $\lambda_i=\sum_{j\ge i}a_j$ and coefficient of modulus one.
Successive differences biject these lists with the indices of total degree at most $L$.
Each lower term from the binomial products decreases the list, so in descending order a zero prefix of a lattice difference forces the corresponding integer basis coefficients to vanish.
The next coordinate then lies in $(1/a!)\mathbb Z$.

Averaging a translated cube over a lattice cell gives a translate containing at least $\prod_a x_a$ points for $x_a=\epsilon a!$.
All point differences lie in $W$.
At a coordinate where the dimension of the projected complex span stays fixed, equality of earlier coordinates forces equality there.
Each rank increase allows at most $1+x_a$ choices per prefix by the spacing just checked.
Dividing the product of all $1+x_a$ by the lower count gives (5).
For $|a|>s$, convexity and the factorial integral bound give $\log(a!)\ge0.96L\log(0.96L/(eG))\ge0.95Z$ for $Z=L\log L$.
Thus each such missing index costs at least $0.05Z$, while the entire right side of (5) is at most $\mathcal D_s(0.90Z+\log 2)+o(1)$ since $\log\mathcal D_L=o(Z)$.
Allowing every low index to be missing still gives (4).
The basis can be chosen from the small rational lattice vectors themselves, and at most $G!$ monomials per orbit with separate degree at most $L$ give (6).

### One exponent and one derivative choice for each qualifying input

The factorial count in the central binomial coefficient gives the upper bound for the dyadic increment of $\psi$ and the lower bound for $\psi(2n)$ with loss $\log(2n+1)$.
Summing upwards to the next dyadic endpoint costs at most $4x\log 2$ for $\psi(x)$.
Removing higher powers costs at most $\sqrt x\log x$ since each base contributes at most $\log x$.
Thus the interval in (7) supplies at least $(4\log 2-o(1))X$ in prime logarithms.
Here $X\ge100\log L$, so halving that sum suffices uniformly, and stopping at the first crossing bounds the count independently of $\sigma$.

In each multiplicity layer a collision at $p$ gives a quotient of exact order $p$ since the roots are nonzero.
The product of one such quotient for each colliding prime has order equal to the product of those primes.
Its Galois orbit has size $\prod(p-1)$ over those primes, including size one for the empty product.
The image of the base root has at most $d$ choices and each companion then has at most $r_p-1$ choices by invariance of the layer and fibre size.
This upper count requires no independence between the choices and gives (9).

Inside a class of equal full powers all weights are equal, and varying just the $p$ coordinate describes an entire $p$ fibre.
For a prefix of size $n$ and a suffix admitting digits $T$, the sum of $r_p n_i/n$ over those digits is $|T|\sum_{a\in T}n_a/n\le |T|$.
Summing over suffixes and using $\log u\le u-1$ bounds the sum of $\log r_p$ by the drop in the sum of logarithmic prefix sizes.
Telescoping gives at most $|B_0|\log |B_0|$ per class.
Weighting only within classes and adding layers proves (10), so the strict crossing in (7) leaves at least half the total weight for one common prime.
At a powered root at most one survivor per layer can contribute, and the number of such layers is at most the capped sum of all preimage multiplicities.
The factor $p$ in its weight therefore gives (8) even across different factors with unequal multiplicities.

By the Chebyshev recurrence the product of the powered quadratics has coefficients that are integral symmetric polynomials of separate degree at most $p$ in the traces.
Leading monomial subtraction gives ordinary coefficient degree at most $p$ and preserves integrality.
At multiplicity $a$ the term with $j=\min(a,J)$ contributes a nonzero coefficient of $t^j$ at order $(a-J)_+$.
No other derivative has that power of $t$, so at most $dJ$ parameter values fail across all roots.
The remaining choice gives (12) with $b\ge p\sigma/2>50\log L$.
Monic factorization makes $U,R$ integral with unit constant terms, and monic division gives integral $V$ coprime to $U$.
The divided derivatives have binomial coefficients, so the substitutions (13) preserve integrality and degree at most $p$ in $c$.
Only the fixed term $z^hE$ supplies degree $G$ in $z$.

### Circle and multiplier estimates

Expansion over labelled roots proves (14) with repetitions.
For $c\in K_g$ the set with $\Delta<e^{-v}$ has probability at most $\min(1,de^{-v})$ for $v\ge0$ by the chord bound.
Its integral in $v$ is at most $1+\log d$.
The logarithm of $|Y/E|$ is used off the finite root set, where it is the difference of two integrable logarithms.
Beyond $0.8\log L$ the loss in (15) is at most $(10+4J)\log D+O(1+J)$, within $0.02\log L$ uniformly.

For (16) reflecting the roots as specified preserves the boundary modulus and hence every entry of the shift Gram matrix.
The first $m_0$ rows have determinant $e^{m_0 b}$ and their inverse uses truncated geometric series with coefficients bounded by $e^{-b}(m_0+1)^d$.
The last block has at most $d$ rows and entries bounded by $e^b2^d$.
After multiplication by the inverse its norm is at most $m_0^2(4m_0)^d$, giving the stated Gram determinant bound by rank.
Taking the $m_0$-th root of the original real covolume costs at most $e^b\exp(O(d^2\log D/m_0))$.
A translated cube with side length twice this root of the covolume yields a nonzero integer combination of the independent shifts with norm at most $e^b D^3$.

Every denominator product in (14) divides the truncated $U$ because it uses at most $J$ labelled roots.
Division by one factor costs at most $w+1$ in Euclidean norm by solving from the leading term for modulus at most one and from the constant term otherwise.
The sum of losses for $C_0V$ is bounded relative to $C_0U$ by $J(4D^6)^J$ since $t\le2D^2$.
This proves (16) with $D^{20J}=L^{0.01}$.
The extension to exceptional $t$ keeps the integral input and the stated multiplicities in $U$.
The identity $V/U=B_t/E$ suffices for this estimate even with further cancellation.

### Arbitrary complex projections and the row equations

The independent $h$ shifts in the first block give $j\ge k-d$.
The real span of the adjoined integer vectors complexifies inside the kernel, so $j\le r$ even for nonreal projections.
The lattice $\Lambda$ is saturated by intersection with $\mathbb Z^N$.
Integer reduction of a primitive vector and induction extend a basis to the ambient integer lattice.
Projecting the complementary basis onto $W_0^\perp$ gives covolume $1/H_0$ by block triangularity, and the dual there is exactly $\Lambda^\perp$.
This proves (17), with $H_0\ge1$ from the integral Gram determinant.

At termination distinct projected points of one fibre have distance greater than $\rho$, since their difference would otherwise give another admissible vector.
Packing in radius $\sqrt N M+\rho/2$ bounds their number by $N^{5r}$.
Reverse rounding along the successive orthogonal directions bounds the covering radius by $\sqrt N\rho/2\le M/N^2$ even if the chosen vectors generate only a sublattice.
Nearest point cells of volume $H_0$ therefore fit into the enlarged slice up to null overlaps.
The real sum of squared minors gives an injective coordinate projection with volume factor at least $\binom Nr^{-1/2}$, including the empty minor for a point.
Counting cells gives $H_0\le e^2N^{6r}L^k M^{-r}$.
Since $r\ge1$, $N\le2D^5$ and $M\ge L^{0.8}/2$, the overhead per lost dimension is at most $2+6\log N+\log 2\le0.05\log L$.
Thus (19) gives $r\le4k/3$.

For $0\le i<h-w$ the largest possible index of $\lambda$ in the row calculation is $i+w+d\le G-1$.
The coefficient of $\lambda_{i+l}$ is precisely the coefficient of degree $l$ in $V_0E-U_0B_t=0$.
The complex rows of $\pi T$ satisfy (20) and annihilate the real span $W_0$ under ordinary multiplication.
Their real and imaginary parts lie in $W_0^\perp$.
In a basis of $\Lambda^\perp$ the equations have an integer matrix whose rational and complex ranks coincide by minors.
Clearing a rational kernel basis gives solution rank at least $j$ without assuming a rational quotient.

Each independent integer equation multiplies covolume by the norm of its projected normal divided by the positive generator of its image on the current lattice.
At most $r-j$ equations cost a factor up to $e^bL^{0.1}$ each, and the $4w$ endpoint constraints have unit normals.
This gives (21) with $q\ge j-4w>0$.
The endpoint zeros put the entire Laurent support in $[0,h-1-w]$, exactly the indices covered by (20).
After cancelling $C_0(z^{-1})$, coprimality in the Laurent ring gives $U^\vee\mid u$ there, and $u=0$ would force $v=0$.
The constant coefficient one of $U^\vee$ removes the possible power of $z$ in the denominator, and its leading coefficient $\pm1$ makes the quotient integral.
Inversion preserves the circle mean and a nonzero integer quotient has nonnegative measure.
Concavity and orthogonality give $\|(u,v)\|_2\ge\|u\|_2\ge e^{m(u)}\ge e^b$ for every nonzero solution.

A cube of side below $e^b/\sqrt q$ contains at most one point of a lattice translate, so averaging and taking the limit gives the lower covolume bound.
Since $q\le N$ and $b>\tfrac12\log N$, comparison with (19) and (21) gives (22).
The coefficient of $b$ after rearrangement is $2j-r-4w\ge2k/3-2d-4w\ge k/3$.
The other side is at most $2k\log L$, incompatible with $b\ge50\log L$.
This proves (18) for every surjective complex quotient of the stated rank.

### Components, interpolation and the uniform polynomial

A finite basis of the span of the defining equations suffices.
On an integral projective closure a proper positive-degree hypersurface cut has pure codimension one by the principal ideal theorem and the dimension formula.
For a component of dimension $a>0$ the difference $P(n)-P(n-l)$ has leading coefficient $l\deg(Z_0)/(a-1)!$.
Passing to the reduced section can only decrease this coefficient by eventual nonnegativity for the kernel sheaf.
Distinct components of that dimension intersect in smaller dimension, so the exact sequence for a union adds their top coefficients.
Discarding components at infinity, duplicates and contained pieces can only decrease the sum of degrees.
A component already in the hypersurface retains its weight, and a point either survives or disappears.
Thus $\sum_Z\deg(Z)L^{\dim Z}$ never exceeds its initial value $L^G$, giving the required count even for many equations.

Zero in $S$ makes the $X_i$ increasing, and translation of defining polynomials gives $X_i+s'\subseteq X_{i+1}$.
Among the $G+2$ dimensions in the range from zero to $G$, some consecutive pair must agree.
At equality each translate of a top component is a top component of the next set since proper closed subsets of an irreducible variety have smaller dimension.
The stabilizer is closed under complex scaling because every defining polynomial vanishes along every integer translate in a stabilizing direction, hence along the entire complex line.
Using both signs gives equality under translation.
Consequently $x+V_1\subseteq Z_1$, and the quotient by $V_1$ has rank $k\ge G-a$.
Two shifts have the same image exactly when they give the same translate, whence $|\pi(S)|\le L^{G-a}\le L^k$.
By (18) this forces $k<30w$.

Every polynomial of degree at most $L$ vanishing on $(G+1)S$ vanishes on the resulting affine subspace in $X_{G+1}$.
Extending affine coordinates proves surjectivity of restriction with that degree bound.
Comparing the binomial products and deleting $30w$ dimensions bounds $\log(\operatorname{rank}/\mathcal D_s)$ from below by $G\log(L/(s+G))-30w\log(L+G)$, asymptotic to $G\log(1/0.96)$.
The shifts, reversal and summed coefficient boxes in (13) preserve this lower bound.
A kernel of codimension exceeding $100\mathcal D_s$ cannot contain $W$, so at least one chosen basis element survives for the selected pair.

All boxes, primes, derivative parameters and basis elements in (24) are fixed before evaluation.
At every integral input each summand is an integer square.
For each qualifying input the surviving summand is positive.
On $K_g$ each unsquared value is bounded by $\mathcal D_LG!e^{-0.08Z}\le e^{-0.07Z}$.
The log count of summands is $O(G\log L)=o(Z)$ independently of $\sigma$.
Thus $\|H\|_{K_g}\le e^{-0.10Z}$ and $\ell\le1600Z/\sigma$.
The input $x^{g-1}(x-5)$ contributes a root with logarithm greater than one, so the strict norm bound excludes a constant.
Using the actual degree gives (1) since $1600Z\le L^2$ and $\log D=O(\log d)$ with absolute $D_0$.

For (2) the cutoff $J=d$ leaves all multiplicities intact.
Otherwise monic irreducible factors have unit constant term, and all linear or torsion factors have zero measure.
Every remaining factor of degree $d'\ge2$ is separable with common repetition count on its conjugates.
Voutier gives $m(P_0)=d'h(\alpha)>2/\log^3(3d')\ge2/\log^3(3d)$, including degree two.
A count at least $J$ therefore supplies more than $\sigma$ after truncation, and in the remaining case the total measure is preserved.
The ceiling covers $J=1$, and $J\le1+\sigma\log^3(3d)/2$ gives the absolute bound in (2) also for $\tau>1$.

### Repetitions and limitations

C933 v35 uses all integer competitors through each degree, with finite coefficient bounds at multiplicative measure at most two.
Strict drops below $\log 2$ give monic irreducible units after normalization, and the strict Smyth threshold eventually gives reciprocity and even degree.
For a degree drop to $L'=\mathbb Q(\alpha^n)$, extensions of each embedding of $L'$ give equal moduli on $\alpha$.
The relative norm $\gamma$ would satisfy $m(P_0)=[L':\mathbb Q(\gamma)]m(\gamma)$, contradicting strict minimality even at equality of measures.
Thus the powered conjugates of each hypothetical record are distinct for every prime used here.
Pairing the coefficients after division by $z^g$ gives the integral monic trace representation also for the repeated polynomial.

With $r_0=\lceil\tau/\mu\rceil$ eventually greater than fixed $J$, total measure reaches $\tau$ while $\mu_J=J\mu$ tends to zero.
For every $t$, each differentiation removes at most one copy per root, so division by $f^{r_0-J}$ is integral even at exceptional choices.
Taking $U=f^J$ gives $b/\log L\le800J\mu/\sigma=o(1)$ uniformly in $p$ for fixed $\tau$.
For a fixed pair $(p,t)$, division followed by multiplication by the same nonzero $C_0$ is injective on the distinct outputs.
The coefficient bound in (16) gives exponent at most $0.8+0.01+10/(2000J)+o(1)<0.83$ in base $L$ after summing the shifted multiples.
Since $m_0/G\to0$, counting the resulting integer lists and then summing over the pairs gives (26).
Meanwhile $\log(s/G)\ge0.99\log L$ eventually.
Rank below $\mathcal D_s$ defeats the sufficient comparison with (4) and leaves actual nonvanishing on $W$ undecided.

For $E=(z-1)^d$ the ratio of each preceding absolute term at zero to the next is at most $J/(d-J+1)$ for $t\ge1$.
When $J=o(d)$ the geometric tail is eventually less than half the final term.
The constant coefficient bound and $\binom dJ\ge(d/J)^J$ give (27).
For $J\to\infty$ in this range, $J\log(d/J)/\log d$ is at least $J/2$ when $J\le\sqrt d$ and at least $\sqrt d/\log d$ eventually otherwise.
Thus every fixed polynomial budget for $L$ fails to maintain (15) on this family.

The integral root expansion of $l!Q$ has a nonzero coefficient by triangularity, giving $S_Q\ge1/l!$ by orthogonality.
The separate degree bound permits reversal at each exterior root and the disk maximum bound in every variable.
For $m(Y)>\log L$ and $1\le l\le L$, the resulting upper estimate has right side at least $e^{lm(Y)}/l!>1$.
This leaves room for cancellation and gives no universal degree lower bound.

C1010 v2 gives rates arbitrarily close to a given threshold, with (3) stated for thresholds at most one.
Its scalar degree obstruction uses integrality of the outer polynomial at every integer in the interval $[2,\binom{4g}{2g}]$.
The positive measure bound in C1005 v2 belongs to the individual irreducible factor for sufficiently large multiples of six.
Separability gives $\mu_1=m$ there, and adjoining cyclotomic factors preserves this contribution whenever the lift still exists, with the full degree used in (1).
For the original factors C1010 v3 applies with house parameter $B=1$ eventually and rate $\eta\sigma$, so the fixed-rate lower bound of order $g/\log g$ is compatible with (1).
The linear degree question remains open.
On shrinking records the strict maximum estimate in C1010 v2 applies by starting with an exterior member of an inverse pair.
A nonzero test value and positive degree exclude a constant reversed polynomial by inversion symmetry.
Integrality then gives $1\le |H(c)|<e^{\ell m(P_0)}\|H\|_{K_g}$.
Taking $\sigma=m(P_0)$ gives a guaranteed rate tending to zero and supplies no independent threshold.

### Source scope

I found the cited local evidence sufficient for the uses above.
Den09 supplies the normalized integral, and its source unit derives the root formula using Hay59 (1.2) with the boundary argument.
The Sha23 statements cover complex factorization and the closed disk application.
I used the Mil22 statements for monic rational factors and Galois orbits in characteristic zero, with the cyclotomic degree inspection applied to one primitive root in the splitting field.
The symmetric polynomial comparison, prime conventions, lattice translation, real minors and Landau inequality have local calculations at the needed scope.
The proof of the component bound extends the hypersurface calculation in ND26 U004 using the 21 October 2025 Vak25 draft.
As recorded in C1010 v6, the weak Nullstellensatz and Noetherian decomposition apply to affine algebraic sets over $\mathbb C$, and the dimension and principal ideal theorems apply on integral charts.
The Hilbert polynomial calculation uses Theorem 18.6.1 and the degree comparisons on pages 518–520 of that draft.
I used the draft locators at that recorded depth and Vou96 Corollary 2 at the inspected author-edition statement scope.
I checked the local records and interfaces without reopening private originals, reauditing the external proofs or numerical inputs, or repeating the full upstream project reviews.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1010 v6 context](../../claims/Yin_C_G1010_v6.md#origin) | I checked the scalar obstruction and the question about one test for a prescribed threshold. |
| [Finding](#finding) | [C1010 v6 statement](../../claims/Yin_C_G1010_v6.md#statement) | I checked the domains, natural logarithm, capped root counts, quantifiers and degrees in (1) and (2). |
| [Finding](#finding) | [Auxiliary degree](../../claims/Yin_C_G1010_v6.md#parameters) | I checked (3) uniformly through the largest derivative order and the smallest trace dimension. |
| [Finding](#finding) | [Dimension estimate](../../claims/Yin_C_G1010_v6.md#space) | I checked the lattice spacing, translate count, missing dimensions and orbit estimate in (4)–(6). |
| [Finding](#finding) | [Exponent list](../../claims/Yin_C_G1010_v6.md#primes) | I checked the prime interval, strict crossing and count uniform in the threshold in (7). |
| [Finding](#finding) | [Power collisions](../../claims/Yin_C_G1010_v6.md#collisions) | I checked the orbit count, weighted prefix argument and surviving multiplicities in (8)–(10). |
| [Finding](#finding) | [Two multiples](../../claims/Yin_C_G1010_v6.md#derivatives) | I checked the exceptional parameters, monic common divisor and coefficient domains in (11)–(13). |
| [Finding](#finding) | [Circle estimate](../../claims/Yin_C_G1010_v6.md#circle) | I checked the labelled expansion, singularities and simultaneous bound in (14)–(15). |
| [Finding](#finding) | [Common multiplier](../../claims/Yin_C_G1010_v6.md#multiple) | I checked the Gram estimate, exact division and use of (16) with exceptional parameters. |
| [Finding](#finding) | [Lattice volumes](../../claims/Yin_C_G1010_v6.md#volume) | I checked (17), the rank loss under equations and the shortest vector estimate. |
| [Finding](#finding) | [Projection fibres](../../claims/Yin_C_G1010_v6.md#fibres) | I checked (18)–(19) for arbitrary complex quotients including the zero-dimensional slice. |
| [Finding](#finding) | [Row equations](../../claims/Yin_C_G1010_v6.md#equations) | I checked all indices, rational ranks, forced divisibility and the contradiction in (20)–(22). |
| [Finding](#finding) | [Components](../../claims/Yin_C_G1010_v6.md#components) | I checked the Hilbert polynomial argument and the treatment of retained and discarded components. |
| [Finding](#finding) | [Evaluation rank](../../claims/Yin_C_G1010_v6.md#rank) | I checked stabilization of dimension, the translation quotient and interpolation in (23). |
| [Finding](#finding) | [Uniform choice](../../claims/Yin_C_G1010_v6.md#uniform) | I checked the order of choices, nonvanishing, norm and actual degree in (24)–(25). |
| [Finding](#finding) | [Multiplicity cutoff](../../claims/Yin_C_G1010_v6.md#cutoff) | I checked the use of the individual factor degree and the endpoint choices giving (2). |
| [Finding](#finding) | [Repeated records](../../claims/Yin_C_G1010_v6.md#repetitions) | I checked the conditional count (26) uniformly over all selected primes and derivative parameters. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1010_v6.md#limits) | I checked (27), the factorial obstruction to the estimate and the two applications. |
| [Finding](#finding) | [C1010 v2 statement](../../claims/Yin_C_G1010_v2.md#statement) | I checked the definitions and the comparison with the earlier rate and degree bounds. |
| [Finding](#finding) | [C1010 v2 roots](../../claims/Yin_C_G1010_v2.md#roots) | I checked the leading exponent correspondence and strictness of (8) for a nonzero test value. |
| [Finding](#finding) | [C1010 v2 powers](../../claims/Yin_C_G1010_v2.md#powers) | I checked powered coefficients, inverse pairs, reflection and the scalar obstruction in (7). |
| [Finding](#finding) | [C1010 v2 binomial basis](../../claims/Yin_C_G1010_v2.md#binomial) | I checked finite differences on the full integer lattice, (9) and the volume argument. |
| [Finding](#finding) | [C1010 v2 decision](../../claims/Yin_C_G1010_v2.md#decision-optimal-rate) | I confirmed the selected support for the coefficient and rate inputs. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I confirmed the inclusion of the strict record reduction in the selected argument. |
| [Finding](#finding) | [C1005 v2 statement](../../claims/Yin_C_G1005_v2.md#statement) | I checked the particular family, reciprocity and positive lower bound in (1). |
| [Finding](#finding) | [C1005 v2 decision](../../claims/Yin_C_G1005_v2.md#decision-powers-and-units) | I confirmed the selected support for the individual factor estimate. |
| [Finding](#finding) | [C1010 v3 statement](../../claims/Yin_C_G1010_v3.md#statement) | I checked the house, degree and rate assumptions for the comparison with (3)–(6). |
| [Finding](#finding) | [C1010 v3 decision](../../claims/Yin_C_G1010_v3.md#decision-small-house-denominator) | I confirmed the selected support for the necessary degree bounds. |
| [Finding](#finding) | [R3034](Yin_R_G3034_v1.md#finding) | I checked the reviewed scope of the C1010 v2 coefficient, lattice, degree and strict maximum arguments. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the coverage of the lower-degree norm contradiction for strict records. |
| [Finding](#finding) | [R3020](Yin_R_G3020_v1.md#finding) | I checked the coverage of the fixed positive measure bound for the chosen minimal polynomial. |
| [Finding](#finding) | [R3033](Yin_R_G3033_v1.md#finding) | I checked the coverage of the degree estimates and the original family with house parameter one. |
| [Finding](#finding) | [R3033 clarification](Yin_R_G3033_v1.md#confirmation-of-the-source-clarification) | I checked the confirmed attribution change and the digest of the corrected proof. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the arXiv v1 Haar probability and natural logarithm conventions. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derivation with zero roots removed and the leading coefficient restored. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the treatment of boundary zeros in the electronic edition. |
| [Finding](#finding) | [Sha23 polynomial results](../literature/Sha23/readme.md#polynomials) | I checked the stated factorization and disk maximum hypotheses on pages 54 and 88. |
| [Finding](#finding) | [Mil22 symmetric polynomials](../literature/Mil22/readme.md#symmetric) | I checked the comparison with Theorem 5.36 over the integers. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked Theorem 3.10 and Remark 3.14 for the orbit after repeated factors are removed. |
| [Finding](#finding) | [Mil22 book edition](../literature/Mil22/readme.md#editions) | I checked the scope of Proposition 1.14 for monic rational factors of monic integral polynomials. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Lemma 5.9 and Theorem 5.10 for the product of the distinct prime orders. |
| [Finding](#finding) | [Fuk19 volume argument](../literature/Fuk19/readme.md#edition) | I checked the attribution to Section 1.3 and verified the translate average directly. |
| [Finding](#finding) | [Dus10 prime powers](../literature/Dus10/readme.md#prime-powers) | I checked the v1 conventions for the two prime sums used in the elementary argument. |
| [Finding](#finding) | [Kni14 minors](../literature/Kni14/readme.md#edition) | I checked the real transpose convention in v3 identity (1). |
| [Finding](#finding) | [MV226 U001](../literature/MV226/Yin_U001.md#mv226-graeffe-transform) | I checked the integer Landau estimate in Section 2 of version 1.0 at 25cfec7. |
| [Finding](#finding) | [ND26 U004](../literature/ND26/Yin_U004.md#nd26-u004-degree) | I checked the projective hypersurface degree calculation used for the component bound. |
| [Finding](#finding) | [Vak25 draft](../literature/Vak25/readme.md#edition) | I checked the draft identification and the use of its recorded dimension and Hilbert polynomial statements. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 for a nontorsion root of a primitive factor of degree at least two. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited resumption as context for the unchanged objective. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the threshold hypothesis with the unrestricted total measure question. |
| [Finding](#finding) | [S74 rate](../../strategies/Yin_S_G0074.md#rate) | I checked the question about polynomial degree at fixed threshold. |
| [Finding](#finding) | [S74 separation](../../strategies/Yin_S_G0074.md#separation) | I checked the scope of the linear degree question on the selected family. |
