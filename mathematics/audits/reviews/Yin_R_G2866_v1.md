---
author: Yin
---

# Independent review of the pole count on selected strict records

## Finding

At 2026-12-30T11:15 UTC I found no mathematical gap in the full argument of [C904 v310](../../claims/Yin_C_G0904_v310.md#statement) for (1)–(3), the example or the final conditional implication.
I reviewed the working file with SHA-256 `96FCB6E5DC090CE4123260D42A41A189342465EB539DA1C14C0CBED9358CCEB7` for Sheng Yin in a separate agent context.
I took no part in developing the proof.
I formed my initial findings from the pinned candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the relevant decisions, source evidence and prior findings at their actual interfaces.
I verified that the mathematical texts of C933 v35, C995 v1, C904 v309 and C147 v303 through their final prose newlines match the digests in R1890, R2840, R2861 and R2544 respectively.
I used the recorded source inspections at statement and applicability depth without rechecking the external proofs.
This is an intermediate proof review and leaves the Task decision to the responsible author.

### Selection and normalization

The constant two supplies a ceiling, and the bound $2\binom ji$ on the coefficient of degree $j-i$ at that ceiling proves attainment in bounded degree.
A strict drop below $\log 2$ forces degree $d$, unit leading and constant coefficients after excluding a removable zero, and irreducibility by additivity on integral factors.
For sufficiently small positive $\mu$, Smyth's strict threshold gives reciprocity, and inversion has no fixed root.
If $L=\mathbb Q(\alpha^n)$ were proper in $K=\mathbb Q(\alpha)$, all extensions of each embedding of $L$ would give $\alpha$ equal modulus.
Thus $\gamma=N_{K/L}\alpha$ would be a unit of smaller degree with total measure $\mu/[L:\mathbb Q(\gamma)]>0$, contradicting strictness even in the equality case.

Under failure of the gap one can take the cutoff $d_0$ large enough that $M(\lfloor\sqrt{d_0}\rfloor)<\log 2$.
The first degree attaining the minimum through the smaller cutoff is then a strict drop and has a monic minimizer.
If every late record failed (1), the successive penalties before the first degree below $d_0$ would sum to at most $2/\log d_0$, since going backwards at least doubles the logarithm of the degree.
The last minimum is at least $M(d_0)$, giving the claimed positive lower bound on every starting minimum.
Infinitely many selected degrees therefore exist under failure, and their minima tend to zero by monotonicity.

### A fixed linear form on moving evaluations

For the action on the rational splitting field in C995 v1, take the measure ceiling and auxiliary degree parameter both equal to one.
It supplies pure even permutations on a block of inverse labels and the uniform bound $u\ll(\log(3d))^{36}$.
It imposes no degree condition on the coefficient field $k$.
The common monomial shift costs nothing at any place and preserves every order off zero.
In C904 v309 the choice $\tau=c e^{-4H}$ with a single absolute $c$ gives the strict determinant contradiction also at $H=0$.
The resulting rank bound gives $h_{\rm coeff}(U,V)\le 2s_0H$.
If $q<s_0$ then $2+q\le 2s_0$, so the first strict hypothesis of (3) forces $q\ge s_0$ for large enough $C$.
The second gives $\log(2s_0)=O((\log d)^{2/3})$.
Thus $b\ge d^{2/3}>10s_0+10$ uniformly on the tail.
A monomial $V$ gives $q=0$, including the case $s_0=1$.
A monomial quotient also has $q=0$ even if both rows contain a common factor.

At a pole the nonzero denominator vector annihilates its evaluation vector, so $s_0$ poles from distinct pairs give a dependence.
The rank is unchanged on passing from the splitting field to $\mathbb C$.
In a minimal dependence any vector lies in the span of the others over the splitting field.
The choice of distinct pairs lets a supported three-cycle send $x$ to any other allowed $y$ while fixing every other vector, using a spare label.
Applying the automorphism to this span relation leaves the tested coefficient vectors of the Laurent polynomials in their original embedding.

At a nonzero point $z$, the leading derivative term of $\partial^j$ is $z^j(d/dX)^j$ at $z$.
The least denominator order $l$ on the dependence makes every form from $\partial^jV$ for $j<l$ vanish on the fixed span.
At $x$ the form from $\partial^a U$ is nonzero for $a=\operatorname{ord}_x U<l$, since its value is $x^a U^{(a)}(x)$.
This includes $a=0$, as occurs for a monomial numerator.
If it vanished at $s_0$ points of the chosen half, at most $s_0-1$ of their vectors would span them.
Moving an extra point to $x$ while fixing that basis contradicts this nonvanishing.
Outside at most $(t-1)+(s_0-1)$ exceptions one has $\operatorname{ord}_yU\le a<l\le\operatorname{ord}_yV$.
This handles arbitrary common zeros and multiple poles.

### Simultaneous preservation and height

The pole set occupies at least $1/(4u)$ of the orbit.
Transitivity in a common finite Galois field bounds the probability of missing any point after the $A$ independent choices by $d e^{-A/(4u)}\le1/2$.
At each point the coefficient of the highest polar term is a nonzero polynomial in the phase, since even repeated choices use distinct powers.
The finite union of its exceptional sets misses some root of unity.
At every covered point the sum retains the maximum order, and it is regular wherever all summands are regular.
Every embedding after adjoining the phase permutes the entire orbit and preserves nonzero leading terms.
Consequently all conjugates have exactly the required nontorsion pole set, allowing different orders.

For each prime of $k$, extension multiplies a local log maximum by the ramification index times the residue degree at each prime above it.
These products sum to the extension degree, which is also the number of extensions of each embedding into $\mathbb C$.
Division by the absolute field degree therefore preserves both heights.
Conjugation permutes places and the phase is a unit of modulus one everywhere.
Relative to the product of the pair maxima, the coefficient cost is at most $A s_0^A$ at infinity and one at finite places.
This gives (5) with no field degree loss, and adding the $A$ exponents puts both rows in the same translated box of radius $AR$.

### The integer order class and the degree bound

For either row, reducing a conjugate basis on pivot columns gives rational rows by uniqueness and Galois invariance.
For rank $p\le l_0$, the projective height of each row is at most $p B_0+\log(p!)$ by the maximal minors.
Primitive scaling and the length bound by $l_0$ times the largest modulus give $H_0$, including full rank.
Vanishing to at least a specified order imposes linear conditions on the row space, so the minimum order is independent of the generating list.
On $\Omega$ each conjugate denominator order is at least the paired numerator order plus one, hence $v_0\ge u_0+1$.
Off $\Omega$ at a nonzero nontorsion point, using a conjugate minimizing the numerator order gives $v_0\le u_0$.
This proves (7) even for different minimizing embeddings.

Every integral row has constant order across $\Omega$ by irreducibility and separability.
The resulting vector $e$ has a positive component, and (7) excludes every other nonzero nontorsion point from its class.
Thus $D_e(w)=P$ with simple roots and the required primitive normalization.
A row vanishing there has at least two terms, forcing $w\ne0$.
Removing the common shift and choosing one preimage per exponent recovers all rows with their lengths unchanged.
C147 v303 (1) applies to the whole list with radius $AR$ and logarithmic length bound $H_0$.
Preservation of relations on the difference box prevents collisions under $w'$.
The class remains nonempty and its measure satisfies (3).
A row with positive component of $e$ contains all its distinct roots, bounding the new degree by $2nAR\|w'\|_\infty$.

Put $E=e^{4H}$.
Then $\log l_0=O(E^2+E\log(2A))$ and $\log(2+B_0)=O(E^2+\log(2A))$.
Using $\log(l_0!)\le l_0\log l_0$ gives $\log(2+H_0)=O(E^2+E\log(2A))$.
The short vector estimate multiplies these costs and $\log(1/\epsilon)$ by $O(E)$, yielding (3) since $\log(2A)\ll\log\log(3d)$.
With $\epsilon=1/\log d$ and $E^3<(\log d)/C$, the last two costs in (3) together are $O((\log d)^{2/3}\log\log(3d))$ uniformly for $C\ge1$.
For the absolute implied constant $K$ in (3), impose also $C\ge4K$.
Then $\log(2\deg D)\le(\log d)/4+o(\log d)$, giving $\deg D\le\lfloor\sqrt d\rfloor$ eventually.
The positive measure of $D$ then contradicts (1).

Since $q\le d/2$, either alternative bounds $\log(2+q)$ by an absolute multiple of $e^{12H}$, and at most $2q$ distinct orbit points are poles.
In the example, synthetic division by $X-\alpha$ gives integral coefficients over the root field and both rows are monic.
At each embedding $m(F^\sigma)=\mu-\log^+|\sigma(\alpha)|$, so the remaining maximum contributes at most $\log 2+\log^+|\sigma(\alpha)|$ and $q=1$.
The result bounds distinct locations, with multiplicities unrestricted.
The proposed construction with bounded height and unbounded pair count would contradict the selected sequence furnished by failure of the gap.
The construction remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0904_v310.md#statement) | I checked the selection, the unrestricted coefficient field, actual poles, all quantifiers and both conclusions (2) and (3). |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0904_v310.md#origin) | I checked the comparison with the persistent pole criterion and the role of the proposed construction. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0904_v310.md#selection) | I checked the first attaining degrees, geometric sum, stopping case and convergence. |
| [Finding](#finding) | [Block](../../claims/Yin_C_G0904_v310.md#block) | I checked (4), fixed spans, supported permutations, both Euler derivative tests and the count of exceptions. |
| [Finding](#finding) | [Cover](../../claims/Yin_C_G0904_v310.md#cover) | I checked transitivity, simultaneous avoidance of cancellation, extension of scalars, the box and (5). |
| [Finding](#finding) | [Integer list](../../claims/Yin_C_G0904_v310.md#short) | I checked (6) and (7), the single order class, the lift, the relative error and the degree in (3). |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G0904_v310.md#conclusion) | I checked the uniform contradiction, the count, the moving pole example and the conditional implication. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I used the Section 1 convention for normalized arclength, integrability and the total logarithm including the leading coefficient. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment for all integer competitors, reciprocity, strict drops and the norm descent for powers. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked the two height conventions on the original pair with possible common factors. |
| [Finding](#finding) | [C995 v1 hypotheses](../../claims/Yin_C_G0995_v1.md#statement) | I checked the strict record assumptions and the choice of auxiliary degree bound for the rational action. |
| [Finding](#finding) | [C995 v1](../../claims/Yin_C_G0995_v1.md#actions) | I used the block count at ceiling one and pure supported permutations on actual roots over the rationals. |
| [Finding](#finding) | [C904 v309 conventions](../../claims/Yin_C_G0904_v309.md#statement) | I checked the height normalization and the use of one Laurent variable. |
| [Finding](#finding) | [C904 v309 box](../../claims/Yin_C_G0904_v309.md#box) | I checked the uniform height dependence and the common support in one variable. |
| [Finding](#finding) | [C904 v309 product](../../claims/Yin_C_G0904_v309.md#sparse) | I checked the place estimates in (4) and the additional cost of summing the products. |
| [Finding](#finding) | [C904 v309 descent](../../claims/Yin_C_G0904_v309.md#descent) | I checked the use of (5) and (6) for the two separate conjugate spans. |
| [Finding](#finding) | [C904 v309 orders](../../claims/Yin_C_G0904_v309.md#minima) | I checked the inequalities in (9) for minima over independent generating lists. |
| [Finding](#finding) | [C147 v303](../../claims/Yin_C_G0147_v303.md#statement) | I checked (1) for the entire integral list with arbitrary row count and one specified nonempty class. |
| [Finding](#finding) | [C147 v303 class comparison](../../claims/Yin_C_G0147_v303.md#classes) | I checked that the relative error for one class involves no summation over rows. |
| [Finding](#finding) | [C147 v303 iteration](../../claims/Yin_C_G0147_v303.md#iteration) | I checked the uniformity of the summed error and the stopping bound in (1). |
| [Finding](#finding) | [C904 v309 comparison](../../claims/Yin_C_G0904_v309.md#orders) | I checked the scope of (8) for the primitive maximum pole polynomial in the introductory comparison. |
| [Finding](#finding) | [C147 v300](../../claims/Yin_C_G0147_v300.md#records) | I checked that this comparison concerns degrees at least the selected degree. |
| [Finding](#finding) | [C904 v286](../../claims/Yin_C_G0904_v286.md#statement) | I checked the comparison with the prime chosen for powered evaluations allowing other roots. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold on printed page 169 at the monic irreducible minimizer. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the unit and nonzero constant term conditions for this use. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total measure convention for primitive class polynomials and the linear factor integral. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I checked the finite prime weights and field extension convention in (1). |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I used the recorded field, fixed field and orbit facts in Propositions 2.7 and 3.2, Theorem 3.10 and Remark 3.14. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the adopted evidence for strict records and the relative norm. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I checked the adopted evidence for the number of blocks and pure lifts. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked coverage of the height, exponent box, rational rows and minima. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | I checked coverage of simultaneous preservation, including repeated rows and a uniform error. |
