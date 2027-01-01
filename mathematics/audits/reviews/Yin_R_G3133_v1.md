---
author: Yin
---

# Independent review of the truncated simultaneous remainder index

## Finding

At 2027-01-01T02:29 UTC I found the full argument of [C926 v61](../../claims/Yin_C_G0926_v61.md#statement) sound under its stated hypotheses.
The fixed working file had 24,713 bytes and 428 lines with SHA-256 `FDC23A588B94017D6107D282ECE508E052A5AFAF7B0BB31DD4F41A53454CC03A`.
The bounds (1) and (2), the sufficiency of (3) and its two indicated tests, and the control family estimates (4) through (6) hold at the stated scales.
The extra divisibility required on shrinking strict records remains open.
This finding covers the intermediate proof and makes no Claim adoption or Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I received the fixed locator, digest, objective, scope and questions for inspection.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories and selectors withheld.
I then checked the applicable decisions, the relevant portions of the older C231 proof following its history, the cited source evidence and the corresponding review findings.
I used no development dialogue or author defenses.

### Truncation and the two lower bounds

Positive measure excludes torsion and the field degree hypothesis gives exactly one embedding over each image of $\alpha^a$.
The full powered conjugate list thus gives $m(P_a)=a\mu$.
These distinct measures separate the irreducibles, so a common kernel polynomial is divisible by their degree $D$ product.
At $k=D$ the determinant ratio of the combined and separate Vandermondes leaves exactly the cross differences in the resultant product of C926 v22.
For arbitrary $k$ a basis of the integral row span gives a square matrix $B$ of rank $k$.
Each maximal minor is an integral multiple of $\det B$, and expansion of $\det B$ in the original rows gives the reverse gcd divisibility.
The coefficient lattice is $B^{-1}\mathbb Z^k$, so its index over $\mathbb Z^k$ is $I_k$.

Reduction commutes with monic division even at multiple roots.
The kernel in degrees below $k$ consists of multiples of the monic least common multiple, with the largest multiplicity at each root.
Its dimension is $(k-r_p)_+$, including zero at equality.
A nonzero maximal minor modulo $p$ exists exactly at rank $k$.
In each square submatrix the rank defect is at least the global defect, and lifting invertible row operations modulo $p$ supplies that many rows divisible by $p$ at no valuation cost.

The monic columns in the new order form a unit triangular basis even when the last block is cut short.
The coefficient map for powering by $p$ is the coordinatewise $p$-th power plus $p$ times integral polynomials.
It fixes integer vectors modulo $p$ and gains one digit on inputs agreeing modulo $p^h$ for $h\ge1$.
For a column of level valuation $s$ and any remaining level $c=up^t$ with $t\ge s$, all $up^h$ with $0\le h<s$ occur earlier.
Chaining C911 (3) gives $P_{up^h}\equiv P_c\bmod p^{h+1}$, so their product contributes $\sum_{h<s}(h+1)=s(s+1)/2$ digits in the free quotient at $c$.
Earlier remainders vanish.
Among the first $k$ positions the increment $j$ occurs $(k-D+d\lfloor H/p^j\rfloor)_+$ times since the last $d\lfloor H/p^j\rfloor$ columns have $s\ge j$.
This gives $F_p(k)$ as a lower bound, with the maximum in (1) allowing overlap with the rank defect.

### The upper bound and the detection threshold

The $D$ distinct complex nodes give a positive definite real norm on the $k$ coefficients.
Each monomial has squared norm at most one by the pointwise weights, so the Gram volume of their parallelepiped is at most one.
The covolume of $\Lambda_k$ in these coordinates is at most $I_k^{-1}$.
The closed symmetric ball has volume at least $(2/\sqrt{k})^k$ in orthonormal coordinates.
Minkowski's upper product bound gives $\lambda_1^k\le k^{k/2}/I_k$, including $k=1$.

A nonzero rational polynomial attaining that first minimum can lose only whole irreducible levels and leaves at least $b_k\ge1$.
On each surviving level the integral remainder acts by an integral multiplication matrix whose eigenvalues are its values at the $d$ distinct roots.
Its nonzero determinant has absolute value at least one.
The geometric mean of the positive weighted squares is therefore at least $\exp(-2a(k-1)\mu/d)$.
Applying convexity of $-\log$ to the finite uniform distribution and summing with level weight $1/H$ gives the lower norm bound in the candidate.
Comparison with the first minimum yields (2) with the stated half logarithms.

At each bounded degree the coefficient bounds $2\binom ji$ for degree $j$ at $M\le2$ and the constant competitor $2$ give attainment.
Failure of a uniform gap forces infinitely many strict drops to zero.
Below $\log 2$ the leading coefficient has modulus one, a zero root is removable, and the nonzero constant coefficient has modulus at most $M<2$.
Strict decrease excludes both a removable root and a factorization giving a smaller degree positive competitor.
After sign normalization the minimizer is an irreducible unit polynomial.
For $K=\mathbb Q(\alpha)$ and a proper power subfield $L'=\mathbb Q(\alpha^n)$, the extensions of any embedding of $L'$ give equal moduli on $\alpha$.
Thus $\gamma=N_{K/L'}(\alpha)$ has $m(\gamma)=\mu/[L':\mathbb Q(\gamma)]>0$ at lower degree, contradicting strict decrease even at equality of measures.
This reduction retains all integer competitors and the total logarithmic normalization.

For $k=\lfloor3D/4\rfloor$ one has $b_k>H/4$.
With $H=\lfloor\sqrt{\log d}\rfloor$, both $\log H$ and $H^2\mu$ are $o(\log d)$ along every such shrinking sequence.
Consequently (2) contradicts (3) on any subsequence with a fixed positive excess.
The defect sum is bounded by $\log I_k$, and eventually the primes with $r_p\le\lfloor5D/8\rfloor$ all divide $I_k$.
A product exceeding $d^4$ forces a coefficient greater than $4(k-\lfloor5D/8\rfloor)/k$ in units of $\log d$ after division by $k$.
This last ratio tends to $2/3$, giving every fixed $0<\epsilon<1/6$ eventually.

### The control family and residual multiplicities

For $L=2N$ the parent is exactly the one in C1005 v2.
In the product equation $(z^{L-1}-1)(z^{L+1}-1)=z^L$ the normalized positive real product increases from zero to infinity above one by the two hyperbolic sine factors.
Equality in both reverse triangle bounds at maximal radius forces the phase to have order dividing $\gcd(L-1,L+1)=1$.
This proves uniqueness at maximal modulus and hence degree preservation by the embedding count for every power.
C879 applies to $XG$ with fixed endpoint $X$ of multiplicative measure one, middle coefficient polynomial $X^2+X+1$ and exponent $2N$.
The selected rational irreducible factor has positive measure because $\alpha>1$, so the individual factor bounds give $d\gg N$ and a uniform positive lower bound for $\mu$.
Divisibility gives $d\le4N$.

The shortest integral relation for $(1,2N)$ has maximum norm $2N$, so the fixed Laurent polynomial specialization applies along these composite exponents.
The quadratic in the second variable has trace $1+2\cos t\ge-1$ and contributes a positive logarithm exactly for $\cos t>1/2$.
Symmetry gives the integral $I$ in C1005 with factor $1/\pi$.
The comparison in C345 gives $3I\le\operatorname{arcosh}(1/2+3\sqrt3/(2\pi))<3\log\theta_0$, since the argument is below $27/20<\cosh(3\log\theta_0)$.
Nonnegativity of the integral cofactor's measure gives the strict upper bound for $\mu$ eventually, and Smyth's threshold gives reciprocity.

Since $6\mid L$, cancellation of $\Phi_6(\alpha)\ne0$ in the parent identity gives $(\alpha^L-1)((X^L-1)/\Phi_6(X))(\alpha)=\alpha^{L-1}$.
Hence $\alpha^L-1$ and all its conjugates are units.
Every residue $x$ of a root of $P$ satisfies $x^L\ne1$.
For $p=2,3$ the Euler operator $X\,d/dX$ applied to $X^{-L}G$ at a multiple root forces $x^2=1$ since $p\mid L$.
Evenness of $L$ then excludes all such roots from $S$, including coincidences with any other factor of $G$.

For $p\ge5$ the squared derivative relation gives a polynomial in $t=x+x^{-1}$ with linear coefficient $2L^2$ if $p\nmid L$ and quadratic coefficient $-1$ otherwise.
This gives at most four possible nonzero multiple roots.
Multiplicity at least five would annihilate the first five Euler derivatives starting at order zero.
Grouping by exponent residue gives a Vandermonde system on at most five distinct field elements, so every group sum must vanish.
At least one of the three middle terms is alone in its residue class and cannot vanish.
The multiplicity is therefore at most four, giving at most sixteen lost labels even when several roots of $P$ reduce together.

### Collisions and all lifted differences

For $p\nmid uv$, equality $x^u=y^v$ also equates the two Laurent expressions $A_u(x)$ and $A_v(y)$ by the parent equation.
For $u\ge v$ there are $g=\gcd(u,v)$ choices of the quotient $x^{u'}/y^{v'}$.
On each component the stated Bézout identity recovers a parameter $w$ with $x=\zeta w^{v'}$ and $y=w^{u'}$.
In $C_u(1+T)-C_u(T)$ the leading term is $uT^{u-1}$ by monicity.
The leading Laurent coefficient of $A_u$ is therefore $u$ at exponent $u-1$, including $A_1=1$.
For $u>v$ the two top exponents differ by $(u-v)/g>0$.
For $u=v$ only the diagonal component is omitted, and $u(\zeta^{-1}-1)\ne0$ on every other component.
For $u=v=1$ there are no remaining pairs.
Clearing negative powers bounds the number of ordered pairs by $2g(u-1)v'\le2uv$.
This includes equal residues when the exponents differ.

Substitution of $Z+Z^{-1}$ detects the leading term and gives $C_p(T)\equiv T^p\bmod p$.
The numerator of $B_p$ has leading coefficient $p$ in degree $p-1$, so reduction of the quotient retains that degree.
The outer $C_p$ sends congruence modulo $p$ to congruence modulo $p^2$ by the binomial expansion.
Applying this to both inner compositions proves (8) for every $r\ge1$, including $r=1$.
At two, $C_2(1+U)-1+C_2(U)=2(U^2+U-2)$ proves (9) with the same substitution.
The sign change in $G(-z^{2^r})$ uses even $L$.
Dividing the parent evaluations by the corresponding unit powers of $z$ gives the left sides of (8) and (9) by $z^L+z^{-L}=1+z+z^{-1}$.
Each excluded trace has at most two preimages, so these two tests together cost at most $2(p-1)+4$ simple labels.
Frobenius preserves all exclusions, and raising a nonzero reduced test value to any power of $p$ keeps it nonzero.

Thus the indicated evaluations of $G$ have valuation exactly one for every $r$, with $\nu(p)=1$ even at ramified places.
Frobenius preserves the multiplicities in both reductions, so the common simple residue selects exactly one factor $X-z'$ of $G$ and this root belongs to $P$.
All other factors are units at the tested point, also at the negative point for $p=2$.
For $w=z^{p^r}/z'$ this gives $\nu(w-1)=1$ and at two also $\nu(w+1)=1$.
The geometric sum for the prime-to-$p$ power $u$ is a unit.
At two the alternating sum is a unit as well, so $\nu(w^{2u}-1)=2$.
For odd $p$ starting at valuation one, and for $p=2$ starting at two, the linear term in the next binomial expansion has uniquely least valuation.
This proves (10) with value $1+i$ for every $i\ge0$ and every gap $r\ge1$.

### Surviving rows, the determinant and the limit

After removing the multiple roots, each further omission costs one label.
For each fixed $u$ the collision count is at most $uH(H+1)\le2H^3$, so the total per level is at most $20+2H+2H^3\le24H^3$.
For $p>H$ the trace exclusions are unnecessary.
The loss over the $H$ levels is at most $R=24H^4$ separately for each prime.
The Frobenius permutation on $S_u$ gives a unique $x_j$ with $x_j^{p^j}=x$ for every admissible $j$.
These choices partition the retained labels into groups with distinct residues $x^u$.
For $i<j$ in one group, (10) applies with $z=z(x_j)$, $z'=z(x_i)$ and $r=j-i$.
Thus earlier nodes cost $1+i$ each, while pairs across groups cost zero.

Evaluation of the integral remainder uses coefficients in the valuation ring, so multilinearity bounds the determinant valuation from below by $v_p(I_k)$.
The ordinary Vandermonde identity gives its exact valuation from all pairwise differences.
Each group contains every admissible level starting at zero, with successive costs $j(j+1)/2$.
Choosing the least $k$ retained costs respects these initial segments even at a tie.
At least $k$ of the first $k+R$ original labels survive when $k+R\le D$.
Their nonnegative formal costs give the upper bound $F_p(k+R)$ for the least retained sum, proving (4) with no shared choice of rows required across primes.

If $k+R\le D/2$ all upper costs vanish, so $I_k=1$.
For $H\to\infty$ and $H^3=o(d)$ one has $R=o(D)$ and $d=o(D)$.
At $k=\lfloor3D/4\rfloor$ every $p^j\ge5$ gives a nonpositive argument bounded above by $-D/20+R$ eventually, uniformly at both endpoints of (4).
The weighted term at $4$ is at most $2R$.
The terms at $2$ and $3$ are $D/4+O(d+R)$ and $D/12+O(d+R)$, respectively, including the floor errors.
Only these two primes remain, so division by $k\sim3D/4$ gives exactly $(\log 2)/3+(\log 3)/9$.
The calculation of $F_p(k)$ alone also applies at the record scale, where $H^3=o(d)$.
The control family has measure bounded away from zero and requires no relation between $H$ and $N$ beyond the stated size conditions.

### Evidence and limits

I found the local source evidence sufficient at the interfaces below.
I accepted the recorded theorem statements and checked their hypotheses and conventions without a fresh audit of the original external proofs.
Den09 supplies the normalized integral, and the centered Jensen formula in Hay59 gives the root sum after removing zero roots, with integrable boundary zeros and the term $\log|c|$ retained.
The ordinary Vandermonde identity also holds integrally by alternation, total degree and the coefficient of the ascending monomial, so its reduction is valid in the multiplicity argument.
The ordering reference supplies terminology only.
I checked the selected input decisions and the indicated review coverage at their actual scopes.
The pre-assessment texts of C933 v35 and C1005 v2 through their final text lines match the digests recorded in R1890 and R3020.
I used C879 at its reviewed factor bound and did not re-audit its underlying arithmetic inequality.
The present pre-assessment text of C926 v22 differs in digest from the working file identified in R1646.
I verified the full-degree determinant identity directly in the present text and used R1646 only for the scope of the comparison and its source identification.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0926_v61.md#origin) | I checked the full degree comparison and the restriction to common polynomials. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v61.md#statement) | I checked the normalization, all hypotheses, the three sufficient tests and the ranges in (1) through (6). |
| [Finding](#finding) | [Coefficient lattice](../../claims/Yin_C_G0926_v61.md#index) | I checked full rank, the gcd, the inverse lattice and the exact modular rank defect. |
| [Finding](#finding) | [Truncated columns](../../claims/Yin_C_G0926_v61.md#columns) | I checked every digit, the partial final block and the weighted count. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_G0926_v61.md#volume) | I checked the metric, the successive minimum and each surviving integral norm. |
| [Finding](#finding) | [Detection threshold](../../claims/Yin_C_G0926_v61.md#records) | I checked the subsequence quantifiers, both floors and the strict product threshold. |
| [Finding](#finding) | [Multiple roots](../../claims/Yin_C_G0926_v61.md#residues) | I checked both small characteristics and the uniform bound on lost labels. |
| [Finding](#finding) | [Collisions](../../claims/Yin_C_G0926_v61.md#pairs) | I checked the component parametrization and both leading term cases. |
| [Finding](#finding) | [Valuation of differences](../../claims/Yin_C_G0926_v61.md#depth) | I checked (8) through (10), both signs at two and all exponent gaps. |
| [Finding](#finding) | [Row count](../../claims/Yin_C_G0926_v61.md#rows) | I checked the exclusions, Frobenius permutations and partition at each prime. |
| [Finding](#finding) | [Valuation ring minor](../../claims/Yin_C_G0926_v61.md#minor) | I checked divisibility, initial segments and comparison with the original costs. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0926_v61.md#limits) | I checked the unit index range, uniform cutoff, floor errors and both limiting constants. |
| [Finding](#finding) | [G0002 v1](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted domain solely for the conditional implication. |
| [Finding](#finding) | [C926 v22 evaluation](../../claims/Yin_C_G0926_v22.md#evaluation) | I compared the simultaneous image of one integral polynomial. |
| [Finding](#finding) | [C926 v22 index](../../claims/Yin_C_G0926_v22.md#indices) | I checked the full determinant and resultant product as context. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#statement) | I checked the powered list of Part A and the norm identity of Part D. |
| [Finding](#finding) | [C231 v1 powered roots](../../claims/Yin_C_G0231_v1.md#powered-order-index) | I checked the embedding multiplicities in (1) at full degree. |
| [Finding](#finding) | [C231 v1 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17) through (19) at a putative degree drop of a record. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | I checked (3) on the full powered lists for every successive exponent. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | I checked the integral coefficient contraction including repeated residual roots. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment over all integer polynomials and the norm contradiction. |
| [Finding](#finding) | [C1005 v2](../../claims/Yin_C_G1005_v2.md#statement) | I checked (1) and the unit assertion of (2) for the stated multiples of six. |
| [Finding](#finding) | [C1005 v2 root](../../claims/Yin_C_G1005_v2.md#root) | I checked the maximal radius and all power degrees. |
| [Finding](#finding) | [C1005 v2 bounds](../../claims/Yin_C_G1005_v2.md#measure) | I checked the individual factor bounds and strict reciprocity threshold. |
| [Finding](#finding) | [C1005 v2 units](../../claims/Yin_C_G1005_v2.md#orders) | I checked cancellation at the selected root for the exponent equal to twice the parameter. |
| [Finding](#finding) | [C879 v1](../../claims/Yin_C_G0879_v1.md#statement) | I checked the fixed rational template and the positive factor hypothesis. |
| [Finding](#finding) | [C879 v1 estimates](../../claims/Yin_C_G0879_v1.md#factor-bounds) | I checked the passage from the reviewed moment bounds to an individual rational factor. |
| [Finding](#finding) | [C345 v306](../../claims/Yin_C_G0345_v306.md#limit) | I checked the integral and strict comparison independently of primality. |
| [Finding](#finding) | [Den09 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm conventions. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with zeros on the circle. |
| [Finding](#finding) | [Hen02](../literature/Hen02/Yin_U001.md#minima) | I checked Theorem 1.3 for a full rank lattice and the symmetric real unit ball. |
| [Finding](#finding) | [BV04](../literature/BV04/Yin_U002.md#jensen-probability) | I checked (3.5) on the positive finite list at each surviving level. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the number field valuation convention of Tag 09E8 allowing ramification. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-fields) | I checked the finite field Frobenius action used to permute the two root multisets. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked Lemma 4 with all multiplicities one and no factorial factors. |
| [Finding](#finding) | [LY25](../literature/LY25/readme.md#order) | I compared the prime ideal cost in Definition 3.2 solely for terminology. |
| [Finding](#finding) | [Den09 specialization](../literature/Den09/Yin_U002.md#den09-u002) | I checked Theorem 14 for the fixed Laurent polynomial with torus zeros. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold for the selected algebraic integer. |
| [Finding](#finding) | [R1646](Yin_R_G1646_v1.md#finding) | I checked the scope of the full determinant comparison and its source identification. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review coverage of the embedding and norm identities. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | I checked coverage of the exponent valuation in the coefficient congruence. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked coverage of strict records and the degree descent. |
| [Finding](#finding) | [R3020](Yin_R_G3020_v1.md#finding) | I checked coverage of the selected factor, measure bounds, powers and unit identity. |
| [Finding](#finding) | [R1104](Yin_R_G1104_v1.md#fixed-template-whole) | I checked the scope of the reviewed rational factor bounds. |
| [Finding](#finding) | [R562 v306](Yin_R_G0562_v306.md#prime-signature-obstruction-review) | I checked coverage of the fiber integral and strict comparison. |
