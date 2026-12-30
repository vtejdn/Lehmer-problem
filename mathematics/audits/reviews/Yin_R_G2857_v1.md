---
author: Yin
---

# Cyclotomic multiples with only odd interior exponents

## Finding

At 2026-12-30T10:38 UTC I found the full argument of [C1000 v1](../../claims/Yin_C_G1000_v1.md#statement) mathematically sound at its stated scope.
The finite test is necessary and sufficient for the given polynomial.
The sharper estimates (7) and (14) use the accepted external input specified below.
The argument leaves open whether simultaneous success occurs on a subsequence of every hypothetical shrinking record sequence.

Sheng Yin is the human record author.
I worked as an isolated Codex reviewer outside proof development and repair.
I checked the entire working candidate, lines 1–515, at SHA-256 `D35797C2386B89ACB7E0F28EAFDA808708787AEA3E002D729C87339B4C60892B`.
I first examined its statement, proof and the relevant mathematical bodies of its local inputs with assessment histories withheld.
I formed my initial findings before consulting earlier decisions, source evidence and review findings.
I received no proof-development dialogue or defense.
This review concerns an intermediate Claim and makes no Task decision.

### Domain and common division

The total measure includes the logarithm of the absolute leading coefficient and counts every root with multiplicity.
For strict records the coefficient bound at multiplicative measure at most two gives attainment in each bounded degree.
Below $\log 2$ the extreme nonzero coefficients have modulus one, a zero root is removable, and a proper factorization would give a lower-degree positive competitor by additivity.
Smyth's strict threshold gives reciprocity eventually, and inversion pairs the roots without fixed points.
For $K=\mathbb Q(\alpha)$ and $L=\mathbb Q(\alpha^j)$, the extensions of any embedding of $L$ have the same modulus on $\alpha$.
Thus for $\gamma=N_{K/L}\alpha$ one has $\mu=[L:\mathbb Q(\gamma)]m(\gamma)$, counting each embedding of $\mathbb Q(\gamma)$ with that multiplicity.
A proper $L$ gives a lower-degree unit with positive measure at most $\mu$, contradicting strict decrease even at equality.
The subsequent test uses the stated algebraic hypotheses alone.

Distinct conjugate squares exclude a common root of $P$ and $P_-$.
Irreducibility and positive measure exclude every torsion root.
In (1) the monic common divisor $G$ divides $1+z^N$ over the rationals and hence over the integers by monicity.
For $N=2^a u$ with $u$ odd, the orders dividing $2N$ and missing $N$ are exactly $2^{a+1}b$ with $b\mid u$.
They are divisible by four, so negation preserves each orbit.
Consequently $G$ is squarefree, even and reciprocal, and belongs entirely to $C$.
Division gives coprime $A,A_-$ and $E(A)=H$ of degree $n\ge d$.
This excludes every remaining order divisible by four and simultaneous use of both members of an odd pair.
Even degree forces even multiplicity at the linear pair, so the sign in $F_1=1-z$ preserves monicity and reciprocity of the product.
Conversely the selected pairs give disjoint opposite root sets, and every allowed odd multiple $u$ makes $H\mid 1+z^{2^a u}$.
The quotient restores (1), with common divisor exactly $G$ and unchanged measure.
These are all lifts, with no upper bound on the lifted degree.

### Norms, cutoff and reduction modulo two

At a root $\xi$ of the selected order $j_r$, evaluation of $2E(A)$ gives (5) with the opposite order $k_r$.
Both fields coincide and have degree $\varphi(r)$.
By the absolute cyclotomic resultant formula, $q_b/j_r$ can contribute only at $b=r$, with norm $2^{\varphi(r)}$.
The selected factor at $-\xi$ contributes the same norm per copy, including the pair $1,2$.
All other odd parts differ from $r$, so the other norms are odd positive integers dividing a power of two.
They equal one, which excludes opposite signs at indices with odd prime power ratio.
Taking the norm of the scalar two supplies the remaining $2^{\varphi(r)}$ in (6).

The selected factor vanishes at $\xi$, so its value at $-\xi$ belongs to $2\mathbb Z[\xi]$ by congruence of the arguments.
For $r\in B$, the order of $\xi^{2^a}$ is $r$, so $\Phi_{2r}(\xi^{2^a})$ also vanishes modulo two.
Each of these quotients by two has absolute norm one, so its multiplication matrix on the power basis has an integral inverse.
Thus $P(-\xi)$ is a unit times exactly $2^{1+\mathbf1_{r\in B}-e_r}$.
Exponent one gives zero remainder modulo two by the basis on $-\xi$, including every factor of $\bar\Phi_r$.
Exponent zero gives an inverse modulo $\bar\Phi_r$.
In the first case $\varphi(r)\le d$ and $\varphi(r)^2\ge r$ by the odd prime power calculation, also for $r=1$.

In the second case the absolute norm of $\Phi_{k_r}(\alpha)$ is one.
Stewart's Theorem 1 applies to the coprime ideals of $\alpha,1$ in the full integer ring, with nontorsion ratio of degree $d$.
Above $\max\{2(2^d-1),\exp(452)d^{67}\}$ the primitive prime ideal has order exactly $k_r$ and must divide the factor of that index.
This contradicts the unit norm.
Together with $k_r\le 2d^2$ in the first case and $\exp(452)<3^{452}$, this verifies the inclusive cutoff $X_d$.

The order factorization gives $\Phi_{2^{a+1}b}(z)=\Phi_{2b}(z^{2^a})$.
Reduction gives $\bar\Phi_b^{2^a}$, independently of all signs.
Separability for odd indices and divisor factorization identify disjoint sets of simple primitive roots.
The monic even part has degree $n>0$ and constant term one, so (2) fixes both the common multiplicity and the nonempty set of orders.
Testing the entire factors up to $b\le(n/2^a)^2$ with $2^a\le n$ is finite and checks all primitive roots of each order.
The degree identity follows from $\varphi(q_b)=2^a\varphi(b)$.
This establishes finiteness using (3) independently of the asymptotic and height estimates.

### The two stages of sign choice

All series divisions are valid at zero because the denominators have constant coefficient one.
Over $\mathbb F_2$, $D=O$, $E=1+D$ and $D^2=D$, giving $Dt_r=t_r+t_r^2$.
The simple nonzero roots of the distinct odd factors give disjoint simple poles of the $t_r$ and disjoint double poles of the $g_r$.
This proves injectivity of each map from switch indicators to its sum.
For simple switches the multiplier is $1-2T_r$, and double switches disappear modulo four.
After division by two, the product rule gives $E(\bar A_0 f)=\bar A_0(f^2+t_A f)$.
The kernel in (8) lies in $\{0,t_A\}$, with only zero when $O(\bar A_0)=0$.

For a fixed solution of (8) the double multipliers are $1+4w_r$.
Each $g_r=Dt_r$ has only odd powers, so the change divided by four reduces to $O(\bar A_0)g$.
Equation (9) is injective in $g$ if this coefficient is nonzero.
Otherwise (8) has at most one solution and (9) tests divisibility by eight.
Writing $V=E(F_r)$ and $W=O(F_r)$, averaging $w_r(z)$ and $w_r(-z)$ gives $E(w_r)/2=V^2W^2/(V^2-W^2)^2$.
This reduces to $g_r^2$, and the odd part contributes $K_1g_r$ after division by two.
Mixed products contain sixteen, so adding the changes gives exactly (10).
Its kernel lies in $\{0,K_1/\bar H\}$ since $\bar H\ne0$.
Squaring is additive over $\mathbb F_2$, clearing fixed denominators preserves the equations, and an empty index set permits only the zero sum.
Thus each pattern has at most two surviving choices in total, including the case $K_1=0$.
For two distinct exact choices the changed product $T$ is coprime to $T_-$ and nonconstant.
The common part $J$ contains $P$, and $J_-$ is coprime to $P$.
Hence $2O(J)O(T)\ne0$, contradicting equality of the two even parts.

### Heights and residue orders

All selected orders are divisible by four, so both evaluations in (4) are nonzero.
Reciprocity and even degree make their ratio real at every embedding of the cyclotomic field, which proves total reality of the generated subfield.
In the divisor inversion for $F_r$, every $\eta=\zeta^j$ with $j\mid r$ has order $l$ divisible by four.
The exponent $1+l/2$ interchanges $\eta$ and $-\eta$, and the two geometric sums give integral inverse ratios.
This proves the finite-place cancellation for the cyclotomic factors, also at $r=1$.

Adding the local formulas for $h(U_b)$ and $h(U_b^{-1})$ in $L$ gives (11) since the two heights coincide.
The finite weights are $[L_v:\mathbb Q_p]/\varphi(q)$ with $|p|_p=p^{-1}$, and the primitive-root mean counts both embeddings at every complex place.
A switch negates its logarithm, so only the absolute value of the resulting affine sum enters the mean.
For $U_b\ne\pm1$, the conjugate reciprocal of $z-U_b$ is nonproportional to it.
In the corrected first case of Schinzel's Theorem 2 the denominator ideal contributes to the height, leaving exponent $(1-1/\sqrt5)/2>0$ on the product of numerator and denominator norms.
This gives $2h(U_b)\ge\log((1+\sqrt5)/2)$ even for nonintegral $U_b$.
Strict inequality in (4) leaves $\pm1$, and the sign at the chosen embedding forces $-1$.
One such value per orbit gives all irreducible factors of $H$ in $E(A)$, and monicity and degree give (3).
Conversely (3) gives $-1$ and height zero on each orbit.

At an odd residue prime, for $p\nmid t$ the reduction of $\Phi_{p^j t}$ has precisely the order-$t$ roots with multiplicity one for $j=0$ and $p^j-p^{j-1}$ otherwise.
This follows by cancelling the Frobenius powers of $\bar\Phi_t$ in the displayed product identity.
If $H(\alpha)$ is a local unit, integrality and the unit factor two force both left factors in (12) to be units.
Otherwise removing the entire $p$-part leaves the order divisible by $2^{a+1}$ with odd quotient.
Negation preserves that order.
Every root of the reduction of $C_0$ has order with at most one factor of two.
Thus $C_0(-\alpha)$ is always a unit there.
The equality of valuations sums the actual orders of vanishing of every evaluated factor, allowing several indices at the same prime.
Reduction multiplicities determine the polynomial factors over the residue field and do not by themselves determine these valuations.
Direct substitution at each root of $\bar P$ proves both directions of (13) even for a repeated root.
The common value $a+1\ge2$ is necessary across all odd primes, which can be restricted to divisors of the nonzero resultant.
The argument gives no analogue of (12) above two.

### Uniform estimates and the source boundary

I checked the selected argument for (1) of C933 v2 and the record section of v35.
Their first 192 and 438 lines respectively match the SHA-256 digests in R1812 and R1890.
I compared the equal-field statement, normalization and evidence in the rolling Ope26u unit with the local copy at the digest in R1812.
All three sections agree.
I accept relative Theorem B at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` at that recorded external scope.
The equal-field triple $(x,-1,1-x)$ for a unit twist $x\ne1$ has relative degree one, exceptional polynomial one and zero relative ramification charge.
Its height dominates $h(x)$ and its radical counts each ideal dividing $1-x$ once after division by the field degree.
For fixed positive error and rate the constant precedes the varying field.

For index $M\ge d^{1+\delta}$ put $\rho=\delta/(1+\delta)$ and $T=\varphi(M)\mu/d$.
Voutier gives $\mu>2/\log^3(3d)$, hence $T\ge M^{\rho-o(1)}$ and $d/\varphi(M)\le M^{-\rho+o(1)}$ by the divisor estimate.
In C933 v2 the small squarefree part is at most $M^{\rho/8}$ and the enlarged field has degree at most $M$.
The tower basis of integral elements bounds the normalized log discriminant by $\log M+2\mu$.
Distinct twists have disjoint contacts away from primes of that squarefree part, and the sum of relative residue degrees is bounded by the extension degree.
At rate $\rho/4$ the relative error is therefore bounded for fixed parameters by a constant times $M^{3\rho/8}((1+\log M)/T+d/\varphi(M))=o(1)$.
The extra cyclotomic factors cost $o(T)$ by their excess degree and the summed coefficient estimate.
Taking the limit before decreasing the fixed error gives the uniform radical and log norm asymptotics.
The indicator bound $\mathbf1_{v=1}\ge2-v$ for positive valuations and the loss of at most $\log M$ above divisors of $M$ give the same asymptotic for simple primitive weight.

At $M=k_r$ this excludes a unit norm uniformly for sufficiently large indices in that range.
In the other case $r/\varphi(r)\le\tau(r)\ll_s r^s$ with $s=\delta/(1+\delta)$ gives $r\ll_\delta d^{1+\delta}$.
Summing twice the totients with the index bound at $\delta/2$ gives (7), also for empty $I$.
For (14) take $M=q_b$.
Exact order forces residue characteristic prime to $M$, hence odd, and (12) places all the counted ideals in the support of $P(-\alpha)$.
The Chinese remainder quotient bounds their normalized weight by $d^{-1}\log|\operatorname{Res}(P,P_-)|$.
The two separate Vandermonde determinants have modulus at least one by their nonzero integral discriminants.
The combined row bounds give $(2d)^d\exp(2(2d-1)\mu)$ because both polynomials have measure $\mu$.
For $\mu\le1$ the normalized logarithm is at most $\log(2d)+4$, which contradicts the power lower bound as $M\to\infty$ in the stated range.
Bounded exceptional indices are absorbed into the constants in both estimates.
These estimates apply to the reduced data of a solution and impose no such bound on $N$.

### Boundary checks and conclusion

For delay eight I verified $(z-1)P=z^8(z^3-z-1)-(1-z^2-z^3)$.
The trace quintic $t^5+t^4-5t^3-5t^2+4t+3$ has no linear factor modulo two and has remainder $t$ modulo $t^2+t+1$ there.
This excludes every proper factorization of the quintic.
I checked that the endpoint signs are opposite in each of the five cited rational brackets, placing four traces in $(-2,2)$ and one above two.
A negative discriminant at an interior trace forces the quadratic extension, and the exterior trace gives exactly one simple exterior root.
The product with $\Phi_6$ has exponents $0,5,6,7,12$ with the three middle signs negative.
The even part is $\Phi_{36}$, and multiplication by $1+z^6$ leaves precisely the four negative interior terms displayed in the candidate.

At either primitive fourth root $i$, $A(i)=3$ and $\Phi_6(i)=-i$, so $P(i)=3i$ and $|N_{K/\mathbb Q}(\alpha^2+1)|=9$.
Every prime dividing $\alpha^2+1$ lies above three and has residue degree at least two by order four.
There is therefore one such prime, of norm nine, with $v(\alpha^2+1)=1$.
Writing $P(z)=3z+(z^2+1)D(z)$, one has $2=A'(i)=2iD(i)(-i)$ in characteristic three.
Thus $D(i)=D(-i)=1$ in the residue field and $v(3)=v(\alpha^2+1)=1$.
Substitution of $3\alpha=-(\alpha^2+1)D(\alpha)$ gives $P(-\alpha)=(\alpha^2+1)(D(\alpha)+D(-\alpha))$ of valuation one.
Also $v(\Phi_{36}(\alpha))=1$ by $\Phi_{36}(\alpha)=(1+\alpha^6)^2-3\alpha^6$.
This checks (12) and (13) where the reduction of $\Phi_{36}$ is $(z^2+1)^6$.

For the quartic the trace roots $-2\pm\sqrt{15}$ give a negative discriminant at one embedding and a single expanding root at the other.
In both examples every embedding fixing a positive power of the exterior root must fix that root by its modulus, proving the degree condition.
For $P_*$ the two even coefficient lists in increasing even degree are $(1,0,0,1)$ and $(1,-16,-16,1)$.
Here $a=1$, $B=\{1,3\}$ and $O(\bar A_0)=0$.
In (10) the nonzero switch gives $g=z/(1+z^2)$ and $K_1=z+z^3+z^5=\bar H g$.
Both signs survive modulo sixteen, and only the factor $(1+z)^2$ gives equality.
The opposite values $1$ and $-15$ also separate the choices in (6).

I found the cited source identifications and applicability sufficient at the indicated scopes.
I used the recorded source inspections and checked their statements and local specializations without a new audit of the original proofs or a local Lean replay.
The observation about individual lines uses $[-\alpha]=[\alpha]$ modulo torsion.
No gap for a sum or for three lines enters the proof.
Agreement of the residue orders alone supplies no simultaneous solution, and the test for an individual input settles neither alternative of the unrestricted Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1000_v1.md#origin) | I checked the role of opposite arguments and the absence of a gap assumption. |
| [Finding](#finding) | [Exact test](../../claims/Yin_C_G1000_v1.md#statement) | I checked the input class, the three steps, both implications, all quantifiers and the necessary conditions. |
| [Finding](#finding) | [Common division](../../claims/Yin_C_G1000_v1.md#division) | I checked the common factors, surviving pairs, linear normalization and all lifts in (1). |
| [Finding](#finding) | [Norms](../../claims/Yin_C_G1000_v1.md#orders) | I checked (5) and (6), the sign restriction, the unit quotients and the complete remainder test. |
| [Finding](#finding) | [Cutoffs](../../claims/Yin_C_G1000_v1.md#bounds) | I checked both norm cases, the effective integer cutoff and the two uniform bounds in (7). |
| [Finding](#finding) | [Reduction modulo two](../../claims/Yin_C_G1000_v1.md#parity) | I checked (2), its finite recovery, the common multiplicity and the degree in (3). |
| [Finding](#finding) | [Simple switches](../../claims/Yin_C_G1000_v1.md#simple) | I checked the simple poles, the projected first variation and the kernel of (8). |
| [Finding](#finding) | [Double switches](../../claims/Yin_C_G1000_v1.md#double) | I checked (9), the exceptional division in (10), both kernel counts and exact uniqueness. |
| [Finding](#finding) | [Orbit heights](../../claims/Yin_C_G1000_v1.md#height) | I checked (4) and (11), the local weights, total reality, the unit ratios and the strict threshold. |
| [Finding](#finding) | [Opposite roots](../../claims/Yin_C_G1000_v1.md#collisions) | I checked (12) and (13) for all odd residue characteristics, including overlapping factors and arbitrary ramification. |
| [Finding](#finding) | [Surviving orders](../../claims/Yin_C_G1000_v1.md#large) | I checked the support inclusion, determinant estimate and uniform contradiction in (14) for the stated measure range. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G1000_v1.md#examples) | I checked both input polynomials, degree retention, all products, the order in characteristic three and the ambiguity modulo sixteen. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1000_v1.md#limits) | I checked the distinction between necessary tests, simultaneous equality and existence along record sequences. |
| [Finding](#finding) | [C995 v1](../../claims/Yin_C_G0995_v1.md#statement) | I used only the definition of a line modulo torsion. |
| [Finding](#finding) | [C995 v1 context](../../claims/Yin_C_G0995_v1.md#cost) | I checked the meaning of individual roots in the cited context without invoking a cost estimate. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient, absolute height, field independence and local weights. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, (9), reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selected scope for strict records. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I verified the reviewed input and the coverage of the record argument. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the lower-degree norm and the multiplicity in (17)–(19). |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the recorded self-review scope for the norm descent. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the integral divisor factorization and power basis on pages 3 and 6–7. |
| [Finding](#finding) | [Mil22](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked rational irreducibility and the degree from Lemma 5.9 and Theorem 5.10. |
| [Finding](#finding) | [Lou97](../literature/Lou97/Yin_U001.md#lou97-u001) | I checked the absolute resultant on pages 75–77 including index one and the corrected counting step. |
| [Finding](#finding) | [Ste77](../literature/Ste77/Yin_U001.md#ste77-theorem-one) | I checked the strict bound and the prime ideal formulation of Theorem 1 on page 79. |
| [Finding](#finding) | [Sch73](../literature/Sch73/Yin_U001.md#theorem-2) | I checked the first case on page 386 with the 1975 correction on page 331. |
| [Finding](#finding) | [Sch73 specialization](../literature/Sch73/Yin_U001.md#linear-height) | I checked the denominator contribution and the lower bound for nonzero totally real elements other than the two roots of unity. |
| [Finding](#finding) | [C933 v2](../../claims/Yin_C_G0933_v2.md#statement) | I checked both uniform asymptotics used in (7) and (14) for the original field. |
| [Finding](#finding) | [C933 v2 inputs](../../claims/Yin_C_G0933_v2.md#inputs) | I checked the equal-field unit triple and the order of quantifiers in (3). |
| [Finding](#finding) | [C933 v2 scale](../../claims/Yin_C_G0933_v2.md#size) | I checked the divisor bound and estimates (4) and (5). |
| [Finding](#finding) | [C933 v2 twists](../../claims/Yin_C_G0933_v2.md#twists) | I checked the degree cost, discriminant and descent of the radical in (6)–(8). |
| [Finding](#finding) | [C933 v2 transfer](../../claims/Yin_C_G0933_v2.md#transfer) | I checked the normalized error, radical comparison and removal of excess factors. |
| [Finding](#finding) | [C933 v2 simple divisors](../../claims/Yin_C_G0933_v2.md#simple) | I checked the valuation-one weight and exact residue order after omitting primes above the index. |
| [Finding](#finding) | [C933 v2 selection](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | I checked the selected proof and acceptance scope for (1). |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | I verified the reviewed input, bindings and external evidence limits for the uniform estimate. |
| [Finding](#finding) | [Ope26u](../literature/Ope26u/Yin_U001.md#equal-field) | I checked relative Theorem B with relative degree one and constant exceptional polynomial. |
| [Finding](#finding) | [Ope26u normalization](../literature/Ope26u/Yin_U001.md#normalization) | I checked the triple height and one normalized charge per prime ideal. |
| [Finding](#finding) | [Ope26u evidence](../literature/Ope26u/Yin_U001.md#evidence) | I checked the accepted theorem revision and the limits of the published comparison evidence. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 for the total measure of a nontorsion unit of degree at least two. |
| [Finding](#finding) | [C883 v8](../../claims/Yin_C_G0883_v8.md#lehmer) | I checked the exact degree-ten polynomial used in the example. |
| [Finding](#finding) | [L462 v3](../../ledger/Yin_L_G0462_v3.md#minus-delay-progression) | I checked the delay-eight specialization and the stated exterior root property. |
| [Finding](#finding) | [C578 v1](../../claims/Yin_C_G0578_v1.md#plastic-tree-all-root-cost) | I checked the single exterior root at index nine in the shifted indexing. |
| [Finding](#finding) | [C399 v1](../../claims/Yin_C_G0399_v1.md#lehmer-infinite-core-proof) | I checked the quintic, irreducibility and real root brackets in the algebraic input. |
| [Finding](#finding) | [L170 v1](../../ledger/Yin_L_G0170_v1.md#lehmer-infinite-core-proof) | I checked the retained trace identity and the five rational intervals only. |
