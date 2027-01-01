---
author: Yin
---

# Independent review of the cubic phase on three copies of a reciprocal order

## Finding

I found no unresolved mathematical gap in the full statement and argument of C926 v62, including (4)–(9) and the final conditional implication.
This finding concerns the intermediate claim only and makes no Task decision.
The proposed subsequential lower bound at the end remains open.

I completed this review for Sheng Yin at 2027-01-01T18:47 UTC as an isolated agent with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0926_v62.md`, lines 1–513, whose SHA-256 over the original file bytes was `7A8E0D4D0C476E328B49BEF9696583D886C5A46CDE0FBA9D82DB4929D45A7492`.
I first read the fixed candidate and the relevant mathematical bodies of its cited claims with assessment histories excluded.
I formed my findings before consulting the selected decisions, prior findings and local source inspections.
I received no proof-development dialogue or author defense and supplied no repair.
The introductory attribution and strategy references supply context only.

### The arithmetic minimum and the cyclic action

The Haar probability integral gives the total natural logarithmic measure by removing monomials at zero and applying the centered Jensen formula at radius one.
Boundary zeros are logarithmically integrable and contribute zero to the correction.
The leading coefficient contributes $\log|a|$ even for a primitive nonmonic polynomial.
At measure at most $\log 2$ each coefficient in degree $j$ is bounded by $2\binom ji$ at distance $i$ from the leading term.
The constant two therefore gives an attained positive minimum at every degree bound, and failure of a gap forces strict drops tending to zero in unbounded degree.

A strict drop below $\log\theta_0$ excludes a removable zero and a positive proper factor of smaller degree.
Both end coefficients have modulus one by the root formula, and Smy71 applies to the monic irreducible minimizer since its root differs from zero and one and $e^\mu<\theta_0$.
Reciprocity gives constant term one, the automorphism $\iota$ of the field and the order, and opposite logarithms with positive and negative masses both $\mu$.
The inverse pairs have no fixed points since either root $\pm1$ would force measure zero by irreducibility.
Thus $0<h\le\mu$ and $0<S\le2\mu h$.

For $x\in K^\times$ the primitive minimal polynomial has degree at most $d$ and $d h_{\rm abs}(x)=[K:\mathbb Q(x)]m(P_x)$.
Length zero forces a monic polynomial and all conjugates of modulus at most one, so the positive powers of $x$ lie in a bounded part of the lattice $\mathbb Z[x]$ and repeat.
This gives a minimum of $\mu$ off torsion, attained by $\alpha$, since the competitors include degree $d$ and nonmonic polynomials.
A cube root in $K$ would be integral by $P(X^3)$ and have positive length $\mu/3$.
A reducible cubic has a root, so adjoining a cube root costs degree three over $K$ and gives degree $3d$ over $\mathbb Q$.
The annihilator $P(X^3)$ of $D$ is therefore irreducible of full degree, proving rational irreducibility.

Identifying slot $j$ with slot zero by $e^{jH/3}$ leaves the same positive factor $e^{H/3}$ in each transition and an orthogonal phase in the wrap from slot two.
The phase and the cyclic permutation commute with this common positive factor.
This gives normality and three logarithmic singular values $\ell_\sigma/3$ per embedding, counting two real dimensions per complex pair in each slot.
Both traces of the positive and negative parts are $\mu$ for all allowed weights.

### Reduction at three

The power basis gives the polynomial presentation modulo three.
The nonzero constant term makes $X$ invertible, and reciprocity makes the product of the selected distinct factors a divisor stable up to a unit under inversion.
This gives the quotient and its involution even when the original reduction has repeated factors.
Cubing is bijective on the field or product of fields obtained this way, so $\tau c=c^{-1}$ by uniqueness.

The trace polynomial is nonzero of degree less than the field size, with image in the prime field and linear over it.
It is onto even in degrees divisible by three, and multiplication by any nonzero element proves nondegeneracy of the trace pairing.
For two distinct factors the evaluations at $\beta,\beta^{-1}$ have coprime kernels and give the two copies of the same field.
The involution swaps them and $c$ scales them inversely.
The cross terms test each coordinate separately, and $2\operatorname{Tr}(a_0)=1$ normalizes the diagonal at $(1,1)$.
A linear self-reciprocal factor has root $\pm1$, for which the ordinary product works.
In higher degree inversion is the unique order-two shift of the Frobenius orbit since $\beta\ne\beta^{-1}$.
Thus $b=2r$ and the shift is the $r$th Frobenius power.
Averaging a trace-one coefficient with its image preserves trace one and gives a nonzero fixed coefficient.
Trace invariance then gives symmetry and $\tau$-invariance, and $c\tau c=1$ gives $c$-invariance.

Taking $x_2=0$ and lifting $y-z,c^{-1}z$ proves surjectivity of $p$.
The $x_2$ term in $c(z+y)$ vanishes in characteristic three, yielding $(cy,c(z+y))$.
For any form satisfying (1) the sum of the phase exponents increases by $q_k(Y)$.
The support is invariant, so the multiplier on the whole tuple is exactly $\omega$ for every $k$.

### Displacing the contour

At width $s$ the derivative uses $2\pi s^{-2}$ times the covariance on the deformed lattice.
Periodization at width one and the two logarithmic Hessians at zero give complementary positive semidefinite covariance matrices after multiplication by $2\pi$.
Gaussian decay dominates every needed derivative on compact positive definite parameter sets.
Each signed part of $H_D$ contributes a trace between zero and $\mu$ in absolute value, so the derivative of the logarithmic mass has modulus at most $\mu$.
The commuting orthogonal factor gives period one, hence the maximum costs at most $e^{\mu/2}$ per triple.
Integrating against $\log C\preceq0$ bounds the mass gain under a positive contraction by $(\det C)^{-1}$.

With the bilinear transpose, the real part of the quadratic form is uniformly positive definite on compact subsets of $|\Im\xi|<3\pi/(4h)$.
The series is locally normally convergent there.
Reindexing by $D$ gives $G(\xi+1)=\omega^{-1}G(\xi)$, hence frequencies $2\pi(n-1/3)$.
The lower displacement for positive frequencies and the upper one for negative frequencies give respective first factors $e^{-4\pi a/3}$ and $e^{-2\pi a/3}$ with common ratio $e^{-2\pi a}$.
Vertical sides cancel and absolute convergence gives the sum at zero.
The square root in the contraction and the three real multiplicities per embedding give the power $-3k/2$ of each cosine.
The bound for $G(0)$ uses $\Theta_{*,s}^k$, so returning to the original denominator costs exactly the ratio in (4).

For fixed $A<3\pi/4$ with $A>0$, set $a=A/h$.
The cosine contribution to the logarithm multiplied by $h$ is $O_{A,k}(S/h)=O_{A,k}(\mu)$.
The normalization costs at most $hk\mu/2$, and the geometric sum contributes $-2\pi A/3+o(1)$ as $h\to0$.
All these bounds are independent of the choices under the supremum.
Taking the upper limit first and then increasing $A$ to $3\pi/4$ gives (5) for fixed $k$.

### Duality and both volume estimates

For $J=\ker p$ the indices of $J$ in $\mathcal L$ and of $\mathcal L^*$ in $\Gamma=J^*$ are both $3^{2b}$.
The character kernel on $\Gamma$ is $\mathcal L^*$ and nondegeneracy gives all labels.
With the negative Fourier sign, summing over $Z$ forces $Y=W$ and cancels $3^{bk}$ of the denominator $3^{2bk}$.
The surviving phase is $\omega^{-B_k(U,W)}$.

Periodizing the translate of $\mathcal L^*$ at width $1/s$ gives the primal character sum at width $s$ times $s^{-3d}\operatorname{vol}\mathcal L$.
The same factor cancels at the zero label.
Summing the cosets and normalizing the dual expectation therefore leaves precisely
$$
3^{-bk}\frac{\Theta_{1/s}(\Gamma)^k}{\Theta_{1/s}(\mathcal L^*)^k}=R(s)^k.
$$
The induced transformation of $V^2$ is invertible, so $DJ=J$.
Precomposition by $D^{-1}$ sends a label to $(c(u-v),cv)$, increasing the negative phase exponent by $q_k(W)$.
The inverse transpose negates the logarithmic singular values and preserves normality.
The same contour estimate applies with the maximum for $\Gamma$ at width $1/s$ and denominator $\Theta_{1/s}(\Gamma)^k$.
Each expectation is bounded by the same minimum of one and the contour estimate.
Taking the lesser of the primal bound and $R(s)^k$ times that bound proves the product of minima in (6).

In C926 v1 irreducibility forces each proper cut to have positive crossing rank.
The maximal increase on the exterior power selects all positive increases and gives a single rank-one block with primitive decomposable factors and a nonzero integral scalar.
Orthogonal lifts preserve this block, so the slope spread is at most the expansion.
The first slope bounds every sublattice slope from below and the rank-weighted mean is $\log v$.
In C926 v8 stationarity on the maximizing image forces the lattice intersection to span it.
The shifted covariance comparison bounds the normalized density by its value at zero times a Gaussian with precision $(I+W)^{-1}+2\varepsilon I$ on that image.
Integration and removal of the penalty at each fixed test matrix give the upper determinant bound after scaling by $\gamma^{-1}$.
With $\gamma=v e^{-\mu}$ and $W=r^2 I$ this proves (13) with width $r$.

The power basis has absolute determinant $|\operatorname{disc}P|^{1/2}$ after each complex pair becomes two real rows scaled by $\sqrt2$.
The extra row factors have product one by the weight normalization and the unit norm.
Thus $\operatorname{vol}\mathcal L=\mathcal D^{3d/2}$ and $\operatorname{vol}\Gamma=3^{-2b}\mathcal D^{-3d/2}$.
A proper nonzero invariant rational subspace for the dual would have a proper nonzero invariant annihilator for $D$, since $\Gamma$ spans the rational dual.
Consequently (13) applies to $\Gamma$ with $v^{-2}=3^{4b/(3d)}\mathcal D$ and $r=1/s$.
The zero vector bounds the denominator from below.
For $b=d$, the eventual bound $3^{4/3}e^{2\mu}\le9/2$ gives $R(s)\le(125/192)^d$ when $s^2\ge8\mathcal D$.
Since $125/192<2/3$ and $\log(3/2)>2/5$, the claimed exponential bound follows.

For equal weights the product of the $d$ terms in a nonzero slot is the squared absolute norm of its entry, at least one.
Thus the energy is at least $d$.
Splitting its exponent in half gives the factor $e^{-\pi d/(2s^2)}$ and leaves width $\sqrt2 s$.
Multiplication by $\alpha$ in this slot is normal and irreducible, with expansion $\mu$ and $v^2=\mathcal D$.
Applying (13), using $\log(1+x)\le x$ and summing the probabilities over $3k$ slots yields (8).

### Reflection, shortest terms and competing powers

The reflection squares to the identity since $\iota(\alpha^{-1})=\alpha$.
Reindexing the embeddings reverses $\ell_\sigma$, sending the shifted energy in slot $j$ to that of slot $3-j$ for $j=1,2$.
The factors $c^{-3}$ and $\tau c=c^{-1}$ give $(\tau y,-\tau z)$, using $2=-1$ in the second coordinate.
This pairs $M_1$ with $M_2$ and leaves the real numerator $M_0-M_1$.

Equality at energy $d$ forces every modulus of $x^3\alpha^j$ to be one, hence its powers lie in a bounded part of the order and repeat.
For $j=1,2$ inverse pairing gives positive length $j\mu/3<\mu$ for $x$, excluded by the arithmetic minimum.
In slot zero exactly the torsion entries qualify for equality, and the support selects $w_1$ of them, including both signs of one.
Only one entry can occur at this energy, giving $k w_1$ terms of phase one.
At fixed input the remaining supported energies exceed $d$ by a positive gap.
Factoring the extra decay from a convergent sum at any fixed $t_0>0$ proves (7).
Local uniform convergence for $\Re t>0$ and the nonzero leading term give isolated zeros there for the numerator, hence isolated zeros on $s>0$ after division by the positive mass.

For $n=3l+j$ every image has the specified entry, and equality of two such images forces the same slot and triple, then the same power and torsion factor since $\alpha$ is nontorsion.
Pairing opposite logarithms gives $\Delta_n=\Delta_{-n}\ge 2n^2 S/9$.
The two disjoint families at $n=1,-2$ both enter $M_1$ and have $\Delta_n\le CS$ for an absolute $C$ by the bounded range of the two arguments of $\cosh$.
Strict domination by the shortest terms requires $2e^{-CtS}<1$.
This proves the stated necessary condition, and $hd/S\ge d/(2\mu)\to\infty$.

### Uniform estimate and remaining question

For a dependent element write $x^a=\zeta\alpha^b$ with $a>0$ and coprime exponents.
Bézout gives $br+au=1$, so $(x^r\alpha^u)^a=\zeta^r\alpha$ and minimality of $\mu$ forces $a=1$.
Multiplication by $\alpha^{-b}$ then puts the torsion factor in $O$ when $x\in O$.
For an independent pair the joint degree is $d$ since $\alpha$ generates $K$.
AD99, Theorem 1.6, has exponent $2(3(3!)^2-2)=212$ on the logarithm in the product bound.
Multiplying by $d^2$ yields $\mu\ell_K(x)\ge c_0^2d/(\log(3d))^{212}$ with $c_0^2=c_{\rm prod}(2)$.
This gives the threshold $L$ including its equality case, and $L/\log(2d)\to\infty$ by its geometric mean lower bound.

In C1023 v2 the normalized pair distances have weighted product $e^{-\ell_K(x)-\ell_K(y)}$ and finite factors at most one.
The Vandermonde row bound at the other infinite places gives $\eta^f\ge e^{-2T-1}$ for $N=\lceil4d\log(2d)\rceil+1$ points of length at most $T$ in a cell of diameter $\eta$ at a place of local degree $f$.
Separating and inverting the outside points preserves pair distances within that set.
Taking $\eta^f=e^{-2T-2}$ gives $O(e^{2T})$ cells, each with fewer than $N$ points.
This proves the count, gives $w_O=O(d\log(2d))$ at zero, and summing unit shells from $L$ at exponent four gives $O(d\log(2d)e^{-2L})$.

Off the torsion multiples of powers, $\sum r_\sigma\ge0$ and $\sum(r_\sigma)_+\ge\ell_K(x)-2\mu/3\ge\ell_K(x)/2$ eventually.
The exponential lower bound and Cauchy–Schwarz give $E_j(x)-d\ge\ell_K(x)^2/(2d)$.
For $t\ge8d/L$ the excess in the exponent is at least $4\ell_K(x)$, making the last shell bound $o(1)$ uniformly after extracting $e^{-td}$.
For a single power times torsion, $c^{3l+j}$ preserves the quadratic value, so exactly $w_1$ multipliers occur per integer $n$ and triple.
When $tS\ge10$, the total relative cost away from $n=0$ is bounded by $2/(e^{20/9}-1)<1/3$.

Allowing all $w_O$ multipliers bounds each nonzero slot mass by $O(w_O e^{-td})$.
Since $td\ge10d/S\ge5d/\mu^2$, even $w_O^2 e^{-td}\to0$.
For fixed $k$ the terms with at least two occupied slots therefore cost $o_k(e^{-td})$ and the denominator is $1+o_k(1)$.
The numerator is real with leading term $k w_1 e^{-td}$ and relative error at most $1/3+o_k(1)$ since $w_1\ge2$.
This proves both constants in (9) uniformly in the stated forms, factors and entire range of $t$.

For the nontorsion unit, (SC17) and (SC20) of C855 v2 give $dS\ge1/10$ with both complex embeddings counted.
Thus $dh\ge1/(20\mu)\to\infty$, which makes the large-scale estimate for $b=d$ smaller than $e^{-C/h}$ for every fixed $C>0$ eventually.
In (9), $htd\ge10hd/S$ diverges and $\log(2kw_1)=O_k(\log(2d))=o(td)$.
The proposed lower bound on a subsequence for some fixed $k$ and $0<C<\pi^2/2$ would contradict (5) on any shrinking sequence.
The two scale estimates leave that existence question undecided.

### Evidence and limits

I found the local source evidence adequate for these uses.
I used Den09 v1 for the integral, Hay59 (1.2) for the root calculation and the degree factors in Smy08 and BGH21 for height.
I accept Smy71 at its strict threshold and the published AD99 theorem at fixed rank two on the recorded primary inspections.
The constant endpoint issue in Smy71's coefficient lemma lies outside its application.
The AD99 inspection covers the statement and applicability only.
LM04 supplies the determinant method and Mil22 supplies the finite field conventions.
I checked the local adaptations directly and did not reopen the original papers or independently audit their proofs.

I checked the selected input decisions and the relevant portions of their findings after my own mathematical pass.
For C926 v5, v8 and v54 the current texts before assessment history, encoded as UTF-8 with LF and one final newline, have SHA-256 prefixes `67FD4CEFA0D9`, `D00EBCC71C04` and `B07FBC383BC3` respectively.
These differ from the digests recorded in R1584, R1605 and R1998.
My checks of the present Gaussian arguments stand on the passages bound below without assuming byte identity or inferring the causes of the differences.
For C855 v2 I used the accepted unit bound and R1086 at the stated arithmetic and capacity interfaces.
I checked its application to $dS$ without repeating the full audit of its antecedents.
This is a mathematical proof review with no formal verification or adoption decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v62 origin](../../claims/Yin_C_G0926_v62.md#origin) | I checked the scope of the introductory claims about repeated factors, nonvanishing and the two estimates. |
| [Finding](#finding) | [C926 v62 statement](../../claims/Yin_C_G0926_v62.md#statement) | I checked all hypotheses, definitions, quantifiers and conclusions (1)–(9), including the scale and weight restrictions. |
| [Finding](#finding) | [C926 v62 forms](../../claims/Yin_C_G0926_v62.md#forms) | I checked inversion, the reduced quotient, both reciprocal cases, both linear roots and trace normalization. |
| [Finding](#finding) | [C926 v62 action](../../claims/Yin_C_G0926_v62.md#action) | I checked minimality, cubic irreducibility, the weighted normal form, surjectivity and (10). |
| [Finding](#finding) | [C926 v62 strip](../../claims/Yin_C_G0926_v62.md#strip) | I checked (11), the strip, both frequency sums, the original denominator and the uniform upper limit. |
| [Finding](#finding) | [C926 v62 dual](../../claims/Yin_C_G0926_v62.md#dual) | I checked the characters, (12), the reciprocal width, the inverse transpose and the two normalized bounds. |
| [Finding](#finding) | [C926 v62 volumes](../../claims/Yin_C_G0926_v62.md#volumes) | I checked (13)–(14), the two covolumes, both scale estimates and the numerical threshold for the full quotient. |
| [Finding](#finding) | [C926 v62 symmetry](../../claims/Yin_C_G0926_v62.md#symmetry) | I checked the involution, equality cases, multiplicity, fixed-input asymptotic and isolated zeros. |
| [Finding](#finding) | [C926 v62 cost](../../claims/Yin_C_G0926_v62.md#cost) | I checked all integer iterates, their distinctness, (15) and the two contributions to the first phase class. |
| [Finding](#finding) | [C926 v62 height](../../claims/Yin_C_G0926_v62.md#height) | I checked the order intersection, excess energy, uniform tails, multiple entries and denominator in (9). |
| [Finding](#finding) | [C926 v62 scope](../../claims/Yin_C_G0926_v62.md#scope) | I checked the input limits, both exponential comparisons and the quantifiers of the conditional implication. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, strict drops, reciprocity and the reduction from the unrestricted problem. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I confirmed the selection of the strict record argument. |
| [Finding](#finding) | [C926 v1 statement](../../claims/Yin_C_G0926_v1.md#statement) | I applied (2) to irreducible normal actions with expansion equal to total measure. |
| [Finding](#finding) | [C926 v1 filtration](../../claims/Yin_C_G0926_v1.md#filtration) | I checked the first slope and the quotient volume formula giving the mean. |
| [Finding](#finding) | [C926 v1 crossings](../../claims/Yin_C_G0926_v1.md#crossings) | I checked the exterior component giving the simultaneous bound on all cuts. |
| [Finding](#finding) | [C926 v1 decision](../../claims/Yin_C_G0926_v1.md#decision-current-lattice-argument) | I confirmed the selection of the simultaneous slope bound. |
| [Finding](#finding) | [C926 v5 gaussians](../../claims/Yin_C_G0926_v5.md#gaussians) | I checked widths, duals and the covariance rescaling. |
| [Finding](#finding) | [C926 v5 duality](../../claims/Yin_C_G0926_v5.md#duality) | I checked periodization, domination, both Hessians and the shifted covariance inequality. |
| [Finding](#finding) | [C926 v5 slope](../../claims/Yin_C_G0926_v5.md#slope) | I matched the least slope and the matrix parameter to the scalar width. |
| [Finding](#finding) | [C926 v5 optimization](../../claims/Yin_C_G0926_v5.md#optimization) | I checked upper semicontinuity and the trace bounds used in the determinant proof. |
| [Finding](#finding) | [C926 v5 decision](../../claims/Yin_C_G0926_v5.md#decision-optimized-gaussian-comparison) | I matched the selected periodization and covariance inputs. |
| [Finding](#finding) | [C926 v8 determinant](../../claims/Yin_C_G0926_v8.md#determinant) | I applied (B) with the lower slope bound and squared width times the identity. |
| [Finding](#finding) | [C926 v8 optimization](../../claims/Yin_C_G0926_v8.md#optimization) | I checked the maximizing support, covariance argument, integration, penalty limit and rescaling. |
| [Finding](#finding) | [C926 v8 scope](../../claims/Yin_C_G0926_v8.md#scope) | I checked the stated attribution and scope of the Gaussian arguments. |
| [Finding](#finding) | [C926 v8 decision](../../claims/Yin_C_G0926_v8.md#decision-determinant-and-affinity) | I matched the selected proof of the determinant bound. |
| [Finding](#finding) | [C926 v54 proof](../../claims/Yin_C_G0926_v54.md#proof) | I checked the adapted mass derivative and holomorphic deformation. |
| [Finding](#finding) | [C926 v54 contour](../../claims/Yin_C_G0926_v54.md#contour) | I checked the displacement signs and the fixed interior parameter before passage to the strip edge. |
| [Finding](#finding) | [C926 v54 angles](../../claims/Yin_C_G0926_v54.md#angles) | I checked the bounded-powers argument for torsion and isolation of the shortest energy. |
| [Finding](#finding) | [C926 v54 decision](../../claims/Yin_C_G0926_v54.md#decision-angular-moments-and-orbit-markings) | I matched the selected deformation, contour and torsion passages. |
| [Finding](#finding) | [C1023 v2 statement](../../claims/Yin_C_G1023_v2.md#statement) | I matched the field minimum, absolute constant and threshold in (1). |
| [Finding](#finding) | [C1023 v2 orders](../../claims/Yin_C_G1023_v2.md#orders) | I checked the strict record and the specialization to the order generated by the unit. |
| [Finding](#finding) | [C1023 v2 direction](../../claims/Yin_C_G1023_v2.md#direction) | I checked the independent height product and the dependent exponent argument. |
| [Finding](#finding) | [C1023 v2 count](../../claims/Yin_C_G1023_v2.md#count) | I checked the local partition in (5) and the bound on torsion. |
| [Finding](#finding) | [C1023 v2 tails](../../claims/Yin_C_G1023_v2.md#tails) | I checked (6) at exponent four and the intersection with the order. |
| [Finding](#finding) | [C1023 v2 decision](../../claims/Yin_C_G1023_v2.md#decision-height-sum-and-one-group-of-powers) | I confirmed the selection of the separation, count and tail bounds. |
| [Finding](#finding) | [C855 v2 statement](../../claims/Yin_C_G0855_v2.md#statement) | I used Part A on the original nontorsion unit at its actual degree. |
| [Finding](#finding) | [C855 v2 raw-p-two-norm-descent](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked the raw norm and the two embeddings per complex place in (SC17). |
| [Finding](#finding) | [C855 v2 reciprocal-and-nonreciprocal-endpoints](../../claims/Yin_C_G0855_v2.md#reciprocal-and-nonreciprocal-endpoints) | I checked the unit conclusion (SC20) used in the large-scale comparison. |
| [Finding](#finding) | [C855 v2 decision](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | I confirmed the selection of the unit estimate in Part A. |
| [Finding](#finding) | [Den09 U001 mahler-measure](../literature/Den09/Yin_U001.md#mahler-measure) | I matched the Haar probability integral in arXiv v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 U001 root-formula-scope](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction for zero, interior and boundary roots with the leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the centered formula (1.2) and the boundary argument on printed pp. 3–4. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, degree factor and local weights. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I matched the polynomial discriminant in §9 to the order covolume. |
| [Finding](#finding) | [Smy71 U001 smy71-statement-and-conventions](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold and positive reciprocity on p. 169. |
| [Finding](#finding) | [Smy71 U001 smy71-u001](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the retained scope on pp. 169–175 and the qualification of the coefficient lemma. |
| [Finding](#finding) | [Mil22 notes](../literature/Mil22/readme.md#finite-fields) | I checked the Frobenius conventions on printed pp. 65–66 for the residue fields. |
| [Finding](#finding) | [AD99 U001 ad99-u001](../literature/AD99/Yin_U001.md#ad99-u001) | I checked the published edition, pp. 145–148, and the limits of the inspection. |
| [Finding](#finding) | [AD99 U001 ad99-height-obstruction-conventions](../literature/AD99/Yin_U001.md#ad99-height-obstruction-conventions) | I checked the absolute coordinate heights and joint degree. |
| [Finding](#finding) | [AD99 U001 exact-selected-statement](../literature/AD99/Yin_U001.md#exact-selected-statement) | I checked Theorem 1.6 for two independent coordinates with exponent 212. |
| [Finding](#finding) | [LM04 U001](../literature/LM04/Yin_U001.md#vandermonde) | I checked the use of Lemma 1 on p. 285 as the source of the determinant method. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the local-degree convention in §2 used through C1023 v2 for elements with denominators. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I used the independent coverage of (SC17)–(SC20) and its stated arithmetic and capacity limits. |
| [Finding](#finding) | [R1584](Yin_R_G1584_v1.md#finding) | I compared the Gaussian normalization and periodization at the earlier reviewed scope. |
| [Finding](#finding) | [R1605](Yin_R_G1605_v1.md#finding) | I compared the support and determinant reasoning and the recorded RS17 and LRR26 checks. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the finding on strict drops and the threshold for C933 v35. |
| [Finding](#finding) | [R1998](Yin_R_G1998_v1.md#finding) | I compared the deformation, covariance and bounded-powers checks at their recorded scope. |
| [Finding](#finding) | [R2462](Yin_R_G2462_v1.md#finding) | I compared the filtration and exterior power checks for the slope spread. |
| [Finding](#finding) | [R3206](Yin_R_G3206_v1.md#finding) | I compared the field minimum, independent pair and shell estimates. |
| [Finding](#finding) | [R3207](Yin_R_G3207_v1.md#finding) | I compared the separation threshold, endpoint and torsion factors in the order. |
