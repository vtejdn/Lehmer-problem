---
author: Yin
---

# Independent review of the product polynomials and uniform bounds in C1024 v6

## Finding

At 2027-01-01T10:03 UTC I found no mathematical gap in the entire working [C1024 v6](../../claims/Yin_C_G1024_v6.md#statement), including (1) through (4) and the examples.
The SHA-256 of the complete file was `49AF58832946ACF7B19854172921D530786DCE03B2020DE1B181EEF4BC973EAC`.
The gap in (4) applies to the specified divisors.
The proof gives no representation of arbitrary integer polynomials of small positive measure and this intermediate review makes no Task decision.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer in a fresh isolated context with no role in proof development or repair.
I received the assignment, fixed path and digest, scope and startup facts from the responsible agent.
I formed my initial findings from v6 and the mathematical passages of its inputs with assessment histories withheld.
The text of v5 identifies its adopted second moment input and R1086.
I inspected the relevant decisions, earlier findings and source evidence after forming my findings.
I used no development discussion or author defense.

### Cancellation and the two directions of the cycle equation

A common root $s$ is nonzero.
Substituting $Z=W+1$ into $1-Z/W-Z=0$ gives $W^2+W+1=0$, so $|s|^a=1$ and $|s|=1$.
Neither real unit is a root since $B(1)=-1$ and $B(-1)$ is odd.
Each conjugate pair with its common multiplicity contributes a power of $X^2-2\operatorname{Re}(s)X+1$ to $D$.
This proves reciprocity, even degree and constant term one, also for the empty product.
Clearing denominators and removing contents from the two monic rational factors of $B$ gives primitive integer factors.
Their product is primitive by Gauss's lemma, so its rational multiplier in $B$ is a sign and both leading coefficients have absolute value one.
Thus $A,D$ are integral, $A(0)=-1$, and $B^*=DA^*$.
Removing the full gcd gives $\gcd(A,A^*)=1$ regardless of multiplicities.

Write $F_t=X^{b+1}A-tA^*$.
Its degree $n=2b+1-\deg D$ is odd, its leading coefficient is one and its constant coefficient is $-t$.
For $t\ne0$ the product of its roots is $t$, and a pole among them would force a common zero of $A$ and $A^*$.
The identity $X^nF_t(1/X)=-tF_{1/t}(X)$ preserves all multiplicities under inversion.
A finite nonzero cycle gives (1) by multiplication of each map equation by its argument.
Conversely $z^r=x$ and $w=u/z$ give $w^r=u^r/x=y$ and both map equations at regular points, including the possibility $z=w$.

### Counting positions and computing both ends

A value of multiplicity $k$ supplies $k(k+\epsilon)/2$ pairs internal to its positions.
Two different values of multiplicities $k,l$ supply $kl$ cross pairs for either sign.
In particular the total is $m_\epsilon=n(n+\epsilon)/2$ and each index occurs $n-1$ times off the diagonal, with two more occurrences when its square is included.
The product of all pair products is therefore $t^{n+\epsilon}$.
The product $J_\epsilon$ is symmetric before specializing the root variables.
For weakly decreasing leading exponents $\lambda_i$, the product of elementary symmetric polynomials with powers $\lambda_i-\lambda_{i+1}$ has exactly that leading monomial with coefficient one, taking $\lambda_{n+1}=0$.
Its subtraction with the required coefficient over $\mathbb Z[t]$ strictly lowers the monomial within a finite homogeneous list.
Specializing to the signed coefficients of $F_t$ gives an integral polynomial even at collisions.

Since $A/A^*$ tends to $-1$ at infinity, the largest root modulus is $O_b(|t|^{1/(b+1)})$.
Even for $b=3,r=1$ the exponent $2/(b+1)$ is strictly below $r$.
Hence $J_\epsilon(t)/t^{rm_\epsilon}\to1$ at infinity.
Inverting each pair gives
$$
 J_\epsilon(1/t)=(-1)^{m_\epsilon}t^{-rm_\epsilon-(n+\epsilon)}J_\epsilon(t).
$$
The lowest term is exactly $(-1)^{m_\epsilon}t^{n+\epsilon}$ by comparison with the leading term.
Division leaves the asserted constant, reversal sign and degree $rm_\epsilon-(n+\epsilon)=d_\epsilon$.
At every nonzero specialization a vanishing factor selects precisely an allowed pair.
Thus $P_1$ detects every solution, and $P_{-1}$ admits an equal value only when two distinct positions carry it.

### The reduced fibers and the uniform constants

Monicity and the signed unit constant of $P_1$ make every product an algebraic unit.
The equation $F_u=0$ then makes both arguments algebraic.
If $D(x)=0$, every image $s$ of $x$ lies on the unit circle and $A^*(s)=s^{\deg A}\overline{A(s)}\ne0$.
Thus $|G(s)|=1$.
Each embedding of $\mathbb Q(u)$ extends to the field of the triple, so the nonzero unit $u$ has height zero and is torsion.
The same reasoning covers $D(y)=0$, including simultaneous cancellation.
For nontorsion $u$ both original denominators are consequently nonzero, and cancellation preserves the values of $G$.

I checked the first inequalities of (2) in v3 and v4 with the original $N=r(2b+1)-2$, the same height and coincident arguments allowed.
In v3 raising the fixed torsion relation to its order gives coefficient one at every embedding on the branch with a relation, as required for the compact projection.
The irrational exponent separates the powers on each coordinate circle, and fixing a modulus on a positive measure set would force algebraic dependence of the base entries over a countable field.
In v4 the error power has height tending to zero at the upper endpoint because $\delta(1+\log(1/\delta))\to0$ for $\delta=(b-a)/b$.
At the lower endpoint $a=o(b)$ and the radial bound stays uniform.
For $p/q$ in lowest terms with $p<q$ and $qa-pb\ne0$, comparing the products of roots in v4 forces $u^N=1$.
At $p=q=1$ the constant term divided by the leading coefficient is $U/R$, giving $u^{(a+b+1)r-2}=1$.
When $qa=pb$ the common torsion divisor is removed first, and the surviving degree $e\ge q+1$ gives $u^{ebr/q+r-2}=1$.
All three exponents are positive even at $r=1$.
These arguments supply neighborhoods with a positive lower bound for $Nh(u)$ simultaneous in all admissible $a,b,r$ and triples.
They cover $[0,1]$, so the minimum over a finite subcover is positive.
No uniformity in the choice of the individual neighborhoods is needed.

In v5 the union over at most two arguments uses each full embedding distribution and also covers ties.
The tail integration gives $18^2+32\cdot36+112\cdot128=15812<16000$.
With $L=\log|\sigma u|$, the radial estimate and the lower bound at the actual degree give
$$
 \frac1{\sqrt{10}}\le d\sqrt{\mathbb E L^2}\le\frac{2d\sqrt{16000}}{br}.
$$
Thus $d\ge br/800>N/2000$ since $N/(br)\le7/3<5/2$.
The norm of a unit has absolute value one, so $\mathbb E L=0$ and $h(u)=\mathbb E|L|/2$ with equal weights on all embeddings.
Cauchy-Schwarz gives $Nh(u)\le(7/3)\sqrt{16000}<300$.
The earlier house estimates play no role in this deduction.

### Total measure and examples

The leading coefficient contributes $\log|c|$ in general and zero for the monic divisors here.
All roots are nonzero units.
A monic irreducible factor is cyclotomic precisely when a root is torsion.
Each remaining factor of degree $d$ and multiplicity $e$ contributes $edh(u)$, so summing (3) gives both inequalities in (4), including equality at zero for $H=1$ or a cyclotomic product.
Positive measure forces at least one such degree $d>N/2000$, giving the strict gap $m(H)>c_0/2000$.

For $a=1,b=3$ a common root would satisfy $s^3=1=s+1$, impossible.
On the positive branch in v1 the inverse $X(v)$ of $-G$ lies above the real root of $B$ greater than one and grows as $v^{1/4}$.
For $s\ge1$ the negative branch gives $v(s)=s^4(s^3-s+1)/(1-s^2+s^3)>0$ with $v(1)=1$ and $v(s)\sim s^4$.
Hence $sX(v(s))-v(s)^r$ changes sign from positive to negative.
At a zero, $x=X(v(s))$, $y=-s$ and $u=-v(s)$ have $|u|>1$ and $xy=u^r$ for odd $r$.
For every admissible triple of parameters $B(1)=B^*(1)=-1$ also gives the allowed diagonal product $u=1$.

### Source evidence and limits

I matched the pre-assessment bodies of v1, v3, v4 and v5 with one terminal line break to the hashes in R3252, R3254, R3256 and R3258 respectively.
I checked the selected input decisions and the relevant findings at the scopes below.
C904 v271 supplies the bounded degrees of quotients in minimal subsums and the phase estimate over $\mathbb Q$.
I used C855 v2 part A with its adopted R1086 coverage for the unit bound at each actual degree, including degree drops under powers.
I did not repeat the underlying capacity audit.

I checked the local source evidence for Hun74, Lemma III.6.11, and Smy08, arXiv math/0701397v2, pp. 322-323, including (5) and the nonzero case of Kronecker's criterion.
The v4 decision supplies the attribution raised in R3256 through Hun74, Theorem III.6.15, at the linear prime of the simple zero.
I used these records at their stated inspection depth and did not reopen the original proofs.
The lexicographic argument proves the needed existence part of the fundamental theorem of symmetric polynomials directly.
I found no external attribution for that result in the permitted v1 and v6 passages.
A precise source for that attribution remains to be checked, with no mathematical premise left open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1024 v6 statement](../../claims/Yin_C_G1024_v6.md#statement) | I checked all parameters, both choices of positions, the exact root sets and the quantifiers in (3) and (4). |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G1024_v6.md#cancellation) | I checked all common roots, reciprocity, the reduced coefficients, the pole exclusions and both directions of the cycle correspondence. |
| [Finding](#finding) | [Product polynomials](../../claims/Yin_C_G1024_v6.md#integrality) | I checked integral specialization, the two pair counts, the order at zero, both degrees and signs and the treatment of collisions. |
| [Finding](#finding) | [Uniform bounds](../../claims/Yin_C_G1024_v6.md#uniform) | I checked the canceled points, the original equations for nontorsion products, compactness at both endpoints, the degree and both height constants. |
| [Finding](#finding) | [Divisors](../../claims/Yin_C_G1024_v6.md#divisors) | I checked the total measure with multiplicity, the strict gap, the zero cases and both examples. |
| [Finding](#finding) | [C1024 v1 fibers](../../claims/Yin_C_G1024_v1.md#fibers) | I checked the integral symmetric reduction and inversion used again with the reduced degree in v6. |
| [Finding](#finding) | [C1024 v1 real cycle](../../claims/Yin_C_G1024_v1.md#trinomial) | I checked the two regular branches, the crossing and the sign of the product for odd powers at the specified exponents. |
| [Finding](#finding) | [C1024 v3 statement](../../claims/Yin_C_G1024_v3.md#statement) | I checked the first bound of (2) at each irrational interior center for all allowed triples. |
| [Finding](#finding) | [C1024 v3 projection](../../claims/Yin_C_G1024_v3.md#compact) | I checked preservation of the fixed relation and the positive measure projection under the phase limit. |
| [Finding](#finding) | [C1024 v3 exclusion](../../claims/Yin_C_G1024_v3.md#rank) | I checked the fixed modulus contradiction in both cases for the number of independent coordinates. |
| [Finding](#finding) | [C1024 v4 statement](../../claims/Yin_C_G1024_v4.md#statement) | I checked the first bound of (2) for rational centers including zero and one with no restriction on the common divisor. |
| [Finding](#finding) | [C1024 v4 error power](../../claims/Yin_C_G1024_v4.md#coordinates) | I checked the endpoint estimates and the division into exact and nonzero errors. |
| [Finding](#finding) | [C1024 v4 products](../../claims/Yin_C_G1024_v4.md#products) | I checked the root product ratios and the positive torsion exponent in all three cases. |
| [Finding](#finding) | [C1024 v5 statement](../../claims/Yin_C_G1024_v5.md#statement) | I checked the hypotheses for (2) and the use of the original parameters after cancellation. |
| [Finding](#finding) | [C1024 v5 radial bound](../../claims/Yin_C_G1024_v5.md#radial) | I checked (4) for each embedding after possible inversion. |
| [Finding](#finding) | [C1024 v5 embeddings](../../claims/Yin_C_G1024_v5.md#inputs) | I checked extension weights and the degree used separately for the product and each power. |
| [Finding](#finding) | [C1024 v5 tail](../../claims/Yin_C_G1024_v5.md#tail) | I checked the full embedding averages and the union over at most two arguments in (13). |
| [Finding](#finding) | [C1024 v5 moment](../../claims/Yin_C_G1024_v5.md#degree) | I checked the integrals, the second moment bound and the comparison of the two degree thresholds. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 for primitive factors over the integers and the resulting leading coefficients. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the root formula, the leading coefficient, embedding weights, the absolute height and the zero case. |
| [Finding](#finding) | [Hun74 simple zero](../literature/Hun74/readme.md#eisenstein) | I checked the recorded attribution for the reduction in the irreducibility argument of v4. |
| [Finding](#finding) | [C904 v271 quotients](../../claims/Yin_C_G0904_v271.md#statement) | I checked the vanishing subsum hypotheses for the small height inputs in v3 and v4. |
| [Finding](#finding) | [C904 v271 phases](../../claims/Yin_C_G0904_v271.md#phases) | I checked the rational base case of (3) for the phase averages in v3 and v5. |
| [Finding](#finding) | [C855 v2 part A](../../claims/Yin_C_G0855_v2.md#statement) | I checked the unconditional bound for nontorsion units at their actual degrees. |
| [Finding](#finding) | [C855 v2 unit norm](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked the embedding normalization and the effect of degree drops in (SC16) through (SC20). |
| [Finding](#finding) | [R3252](Yin_R_G3252_v1.md#finding) | I compared the integral fiber calculation and the real cycle with the v1 passages used here. |
| [Finding](#finding) | [R3254](Yin_R_G3254_v1.md#finding) | I checked the scope of the irrational neighborhood result and the invariant relation in v3. |
| [Finding](#finding) | [R3256](Yin_R_G3256_v1.md#finding) | I checked the endpoint coverage and the attribution qualification for v4. |
| [Finding](#finding) | [R3258](Yin_R_G3258_v1.md#finding) | I checked the actual degree, short arc count and integrated second moment covered for v5. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | I checked the coverage of the phase inequality and the descent for minimal subsums. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I used the existing review of the unit bound in part A at the scope of the actual degree descent. |
