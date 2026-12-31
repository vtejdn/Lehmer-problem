---
author: Yin
---

# Independent review of integral recovery from approximate power sums

## Finding

I find the full argument of Yin_C_G1006_v1 valid under its stated hypotheses, including (2) and (3).
One sufficient absolute choice is $C=230$.
The conclusion requires labels from a common $Q$ with both bounds in force.
The argument does not construct such approximations for shrinking records or decide the original Mahler measure problem.

At 2026-12-30T23:14 UTC I reviewed the working file for Sheng Yin as a separate Codex reviewer with no role in developing the proof.
The SHA-256 of the entire reviewed candidate was A33F911D83CAC7CBC815587727AEBD4D11E234DC10CEC2BA13D14FE9F56BB0D9.
The delegation supplied the scope, prior adoption labels, fixed hash and questions to check.
I formed my initial findings from the candidate and the cited mathematical passage of C1004 v2 before consulting its decision and the cited source records.
I used no proposer dialogue, defenses or prior review conclusions as evidence.

### Uniform estimates and the nodes

Put $L=\log(2n)$, $W=r(r+L)$ and $A=rB=r(H+r+L)$.
Then $s\le r\le M$ whenever $D$ has positive degree, and $M\le101W\le101A$.
The used labels have modulus at most three by (1).
Factoring the difference of powers gives (4) with
$$
\log(1+nj3^{j-1})\le L+\log j+(j-1)\log 3\le220A .
$$
Thus the error for each moment is at most $\delta=\exp(-(C-220)A)$.
The bound of three is needed only for labels occurring in the list.

Removing content, repeats and the factor $X$ leaves the primitive squarefree product $D$.
Primitivity follows by multiplication over $\mathbb Z$ or by taking the nonzero product of the reductions at each prime.
The rational scalar relating $Q$ to the full primitive product with repeats is integral by coprimality of the product coefficients.
Additivity and nonnegativity on integer factors then bound $m(D)$ and every irreducible factor measure by $H$.
If $D=1$, all labels vanish and integrality with error below one forces every $t_j=0$.

Otherwise $\ell(D)\le 2^s e^H\le e^B$, and every node, including an unused one, satisfies $\max(1,|\beta|)\le e^H$.
The formula $d_i(Y)=\sum_{k=i+1}^s D_k Y^{k-1-i}$ gives $\ell(d_i)\le e^B$.
For $j\le s$ we have $|t_j|\le 1+n2^s\le e^B$.
Consequently
$$
\ell(V_a)\le s e^{2B}+ns e^B\le e^{4B}
\qquad (0\le a\le n).
$$
Evaluation of the divided difference at the nodes kills all terms except the one at $\beta$, where the extra power from $S_{i+1}$ gives $n_\beta\beta D'(\beta)$.
Zero labels contribute nothing to these positive moments.
Hence $|V_{n_\beta}(\beta)|\le s e^{B+(s-1)H}\delta\le e^{-(C-223)A}$, uniformly even for $n_\beta=0$.

### The resultant and exact continuation

Take $V=V_{n_\beta}$ and suppose $V(\beta)\ne0$.
Its degree $h$ is at most $s$, and irreducibility of $F$ excludes any common root.
With the $h$ shifted rows of $F$ first and coefficients in descending order, the Sylvester determinant equals $a_F^h\prod_{F(\gamma)=0}V(\gamma)$.
Indeed division by $F$ eliminates the high powers in the remaining rows, leaving $h$ pivots $a_F$ and the matrix of multiplication by $V$ modulo $F$ in row coordinates.
Evaluation at the distinct roots diagonalizes that multiplication.
The formula includes $h=0$, and reversing the two row blocks changes the sign by $(-1)^{h\deg F}$.
The nonzero integer determinant has absolute value at least one.
The factor multiplying $|V(\beta)|$ in its absolute value is at most
$$
\ell(V)^{\deg F-1}e^{h m(F)}\le e^{5A}.
$$
This includes the leading coefficient exactly once through $h m(F)$.
The resulting lower bound $e^{-5A}$ contradicts the preceding upper bound for $C\ge230$.

Thus (6) holds on all of $\Omega$.
At a conjugate $\gamma$, both $V_{n_\beta}$ and $V_{n_\gamma}$ vanish, so $(n_\gamma-n_\beta)\gamma D'(\gamma)=0$.
All nodes are nonzero and simple, forcing constant multiplicity on each class, including classes of multiplicity zero.
The coefficient rows of $D(X)/(X-\beta)$ become a diagonal matrix with nonzero entries $D'(\beta)$ upon evaluation at the $s$ nodes.
They therefore determine the first $s$ moments exactly.
For $1\le j\le M-s$ the true recurrence vanishes and the integer residual for $t$ has modulus at most $e^B\delta<1$.
Forward solution over $\mathbb C$ needs only $D_s\ne0$, so no monicity assumption enters the equality through $M$.

### Divisibility and integrality

If $b=0$ the product is $X^n$.
For $b>0$, the distinct used nonzero nodes give an invertible evaluation matrix since a polynomial of degree below $b$ vanishing there is zero.
In the factorization of $B_0$ all diagonal weights $n_\beta\beta$ are nonzero.
For $u=M-2b\ge98W$, the largest index in $B_u$ is $u+2b-1=M-1$.
Using the ordinary transpose in both factorizations gives the integer determinant $\det(YB_0-B_u)=\det(B_0)\prod_\beta(Y-\beta^u)$ with nonzero leading coefficient.

I checked the primitive-power step of C1004 v2 directly for the primitive product $F=a\prod_\beta(X-\beta)$ of the selected classes.
In the free rank $u$ algebra modulo $X^u-Y$ over $\mathbb Z[Y]$, multiplication by $F$ has integer polynomial determinant.
Evaluation over a splitting field of $\mathbb Q(Y)$ gives this determinant as
$$
\prod_{\rho^u=Y} F(\rho)=(-1)^{b(u+1)}a^u\prod_\beta(Y-\beta^u).
$$
For each prime $p$, the reduction of $F$ is nonzero and every root of that reduction is algebraic over $\mathbb F_p$.
Raising such a root to the power $u$ cannot give the indeterminate $Y$.
Thus multiplication is invertible over $\mathbb F_p(Y)$ even if $p$ divides $u$ or the leading coefficient drops out.
The determinant is primitive, including when several powered values coincide.
The rational multiplier $\det(B_0)/a^u$ of the primitive polynomial with positive leading coefficient must therefore be integral.
This check uses no fixed-degree conclusion or other working Claim.

The determinant expansion gives
$$
\log|\det B_0|\le b\log b+b\log n+2b^2\log 3
\le (1+2\log 3)r^2+r\log n\le5W<u\log 2 .
$$
Divisibility and nonvanishing force $a=1$, hence every selected primitive factor is monic.
Taking each with its common multiplicity and adjoining the zero labels proves (2).
The reverse triangle inequality and the unit Lipschitz bound for $\log\max(1,x)$ on $x\ge0$ give (3) by summing over the same pairing.

### Source scope

The four linked local source records suffice for the uses below.
Den09 supplies the natural logarithmic normalization including the leading coefficient, and Hun74 gives the content law over $\mathbb Z$.
Nat26 identifies the interpolation basis for distinct complex nodes, and JT26 records the resultant convention.
The nodal calculation and the determinant normalization were checked directly above.
I found no outstanding source issue for these uses and did not re-audit the original publications.
This finding covers the intermediate Claim only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Recovery context](../../claims/Yin_C_G1006_v1.md#origin) | The cited recurrence supplies only the primitive-power argument. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1006_v1.md#statement) | I checked the common polynomial, tolerances, arbitrary labels, exact conclusions and measure estimate. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G1006_v1.md#interpolation) | I checked the uniform coefficient and error bounds, all nodes, resultant and conjugate multiplicities. |
| [Finding](#finding) | [Continuation](../../claims/Yin_C_G1006_v1.md#continuation) | I checked the initial invertible system and every integer recurrence through the last moment. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G1006_v1.md#powers) | I checked both matrices, their indices, divisibility, determinant size and restoration of all factors. |
| [Finding](#finding) | [C1004 v2](../../claims/Yin_C_G1004_v2.md#shift) | I rechecked the primitive polynomial on powered roots over every residue field for arbitrary positive shifts. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable convention recorded for Section 1 of the v1 preprint, including the leading coefficient. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 applies to the distinct primitive factors and again to the selected classes over the integers. |
| [Finding](#finding) | [Nat26](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 3.3.1–3.3.2 in version 1.2.8 identify the nodal basis after division by the nonzero derivative. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | The local record for Section 2 of the v1 preprint makes the length and resultant normalization explicit. |
