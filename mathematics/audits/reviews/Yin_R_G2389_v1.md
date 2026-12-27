---
author: Yin
---

# Independent review of logarithmic differentiation over a completed Gauss field

## Finding

I found no mathematical gap in the full argument of Yin_C_G0944_v15, including (1)–(4), the change of constants and the examples.
The loss in (1) is valid with an imperfect residue field and with $p$ dividing the local degree.
The comparison of the two derivations requires a common valuation.
This intermediate result gives no estimate between different fibres and leaves the unrestricted Mahler measure question undecided.

I performed this review at 2026-12-27T21:25 UTC as an isolated agent for Sheng Yin with no role in developing the proof.
I checked the working file with SHA-256 `504D38EF6EF5222FF0FF70B7856AC244B2BAE519E708644BC4E906C7394BAB51`.
I first read the fixed proof and the cited mathematical passages in Yin_C_G0345_v216 and Yin_C_G0944_v10 with assessment histories withheld.
I formed my findings before consulting the relevant input selections, the cited Stacks passage and the indicated section of Yin_R_G2381_v1.
I received no proof discussion or author defense and used no earlier verdict to establish a step.

### The valued fields and derivations

Scaling an irreducible polynomial to coefficient maximum one leaves a nonzero reduction.
If both endpoints vanish on reduction, its first surviving exponent $r$ satisfies $0<r<d$.
In the correction equation, reduction modulo $Z^r$ determines $U$ since $Q(0)\ne0$.
The remaining numerator has degree at most $d$ and is divisible by $Z^r$, so the bound $\deg V\le d-r$ permits the missing leading coefficients to lift.
The cross term has order at least $2j\ge j+1$.
Coefficientwise completeness gives an exact product with degrees $r$ and $d-r$, contradicting irreducibility.
This argument needs only coprimality with $Z^r$ over the residue field.

For $s=[J:k]$, the characteristic polynomial of multiplication by $x$ is the monic minimal polynomial to the power $s/d$.
Its values at zero and $-1$ give the two norm identities in the proof.
If the norm root of $x$ is at most one, the endpoint test makes the leading coefficient a unit, giving the same bound for $1+x$.
Scaling proves the ultrametric inequality.
The binomial estimate forces every extending absolute value to be ultrametric, so leading term dominance gives the same unit ball inclusion for each.
Applying it to $x^s/N_{J/k}(x)$ and its inverse gives uniqueness for $x\ne0$.
The value group lies in $s^{-1}v(k^\times)$.

Each conjugate occurs $s/d$ times in the embedding sum by separability and successive extension of embeddings.
Uniqueness makes these embeddings isometric in a common finite normal closure, so the trace has absolute value at most $|x|$.
The trace pairing is nondegenerate since $x$ pairs with $x^{-1}$ to give $s\ne0$.
The resulting dual coordinates and the reverse basis estimate in (5) prove completeness even when $|s|<1$.
These arguments apply first over $\mathbb Q_p$ and then over the completed Gauss field.

Normalized polynomial products have nonzero reduction, which proves Gauss multiplicativity and the quotient formula.
Close approximation preserves the value of a nonzero element and the residue of an integral element.
Thus completion preserves discreteness and the residue field $\kappa_E(\bar T)$.
The same normalization proves the converse Gauss criterion for a unit with transcendental residue.
The coefficient multipliers $i$ and the quotient rule give a contraction, with equality at $T$.
Density and continuity preserve the product rule and determine the extension.
In characteristic zero, (6) determines $Dx$ because the minimal polynomial is separable.
The map $Q\mapsto Q^D(x)+Q'(x)Dx$ satisfies the product rule under evaluation and annihilates the ideal of that polynomial.
This proves existence and uniqueness on adjoining generators and compatibility with embeddings.
Differentiating the embedding sum and product gives both trace commutation and the logarithmic norm identity.

### The maximum and the degree loss

The bound in (5) controls the differentiated coordinates through $|\delta x_i|\le |x_i|$ and the finitely many $|\delta e_i|$.
Hence the nonzero ratios are bounded above in a discrete multiplicative group and include one.
A maximum $R$ exists, and the degrees of maximizers have a least member $d$.
Isometry makes the strict distance condition stable under products and inverses.
Its subgroup $H$ contains $G_b$, so the distinct orbit size $r$ divides $d$ and $|r|\ge |d|$.
If $r>1$, the average is fixed by $H$ and lies in the fixed field of $G_b$, namely $K(b)\subset L$.
Its degree is at most $[G:H]=d/r$.
The strict radius $|d||b|$ survives division by $r$ in the form $|b_0-b|<|b|$.
The bound by $R$ now applies to this difference in $L$, giving $|\delta b_0-\delta b|<|\delta b|$.
Both absolute values defining the ratio are preserved, excluding $r>1$ by minimality.
This step requires no bound for differentiation on the splitting field.

All other conjugates therefore contribute at least $|d||b|$ each to the derivative product.
The symmetric coefficient bounds and contraction on $K$ give $|P^\delta(b)|\le |b|^d$.
Equation (6) yields $R\le |d|^{1-d}$, also for the empty product when $d=1$.
Since $d\mid n\mid M_B$ and $d\le n\le B$, the loss is at most $(n-1)v_p(n)\le (B-1)v_p(M_B)$.
Zero satisfies (1) by convention.
The proof uses neither residue separability nor compactness of the unit ball.

### Residues and the trace error

Passing to a finite coefficient splitting field preserves the Gauss norm.
Differentiating a partial fraction increases its pole order and contributes no simple term.
Thus $g'-c/T$ has simple coefficient $-c$ at zero even if a higher pole occurs there, and zero simple coefficient elsewhere.
Clearing by $PW$ preserves the norm, and division by monic integral $P$ contracts the coefficient maximum.
Since $\bar W(0)=1$, multiplication by $\bar W$ is invertible modulo $T^\ell$ even for repeated roots.
The inverse matrix over the valuation ring has integral entries by the unit determinant test.
The polynomial part and the outside poles, including those of modulus one, vanish modulo $P$ after clearing.
Undoing $W$ leaves a polynomial of degree below $\ell$ whose coefficient of degree $\ell-1$ comes exactly from the simple terms.
This proves the lower norm bound $|c|$ since $|T|=1$, and continuity passes it to $K$.
For the local trace the error maps to $\delta\operatorname{Tr}z-nc$.
Applying (2) to $nc\ne0$ and using trace contraction gives $|\delta z-c|\ge |nc|$, with exactly the stated valuation allowance in (3).

### Completions, common valuation and constants

The finite union argument over the infinite field $E(U)$ gives a generator separating all embeddings.
Separability and the Chinese remainder theorem yield (7).
Each factor contains a dense image of $F$ by coefficient approximation in the powers of that generator.
Conversely a chosen extension of the valuation determines the embedded completion of the base and the minimal factor of the generator there.
The associated complete factor maps isometrically onto the completion of $F$ since its closed image contains $F$.
This gives the bijection with valuations and the local degree bound.
The multiplication matrix retains its trace under scalar extension and decomposes into the local blocks, so every local trace occurs once in the global sum.
Formula (6) ensures agreement on $F$, and (1) supplies continuity on each factor.

At the common valuation, $D_X-A D_Y$ kills $E(Y)$ and hence its separable extension $F$.
Continuity extends the identity to $L$, and evaluation at $X$ gives $A\ne0$ and the reciprocal formula.
Applying (1) to $Y$ and $X$ in the two directions gives respectively the lower and upper bounds in (4).

Independent residues lift to independent elements by scaling a relation to have a unit coefficient.
Consequently the finite extension of constants has algebraic residue extension, preserving transcendence of both residues and the Gauss restrictions.
Inside the chosen compositum the complete finite subfields and density identify the new completions as $K_U E'$ and $LE'$.
The extended basis span is a finite-dimensional domain over the enlarged base, hence a field by injectivity of nonzero multiplication.
This proves both degree inequalities without a disjointness assumption.
The new derivations kill $E'$ and agree on the old fields by density and separability.
Reapplying the estimates with the new degrees avoids assuming monotonicity of $h_p$ under a decrease in degree.

For $Z^n=T$, the disjoint residue exponent classes prove degree $n$ even for $p\mid n$, and $\delta Z=Z/n$ forces loss at least $v_p(n)$.
The zero loss for $p\nmid n$ follows directly from (1).
The substitution $Y=pX$ rules out a common Gauss valuation.
In the quadratic example the discriminant has a simple zero, and $Z(Z-1)$ has coprime factors even at $p=2$.
The two lifts give distinct residues of $a$, both making $\bar X+\bar a$ transcendental.
Substitution gives $a^2+(p-1)a=pY$, and the two degree-one traces of unity sum to two.

### Source scope

I verified the cited attribution directly in the local Stacks snapshot, Section 59.32, item (f) immediately before Definition 59.32.2.
It states factor lifting for a monic polynomial over $\mathbb Z_p$ with coprime reduced factors.
The selected arguments in Yin_C_G0345_v216 and Yin_C_G0944_v10 supply the earlier correction, norm convention and simple-fraction calculation.
Yin_R_G2381_v1 checks the latter calculation with repeated roots in the reduction.
The candidate proves the needed extensions locally, including degree drop and arbitrary pole orders.
I found the cited interfaces adequate and did not audit the original source proof or the unrelated applications in the earlier claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0944_v15.md#origin) | I checked how the cited methods enter the two local estimates. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0944_v15.md#statement) | I checked all quantifiers, normalizations, degree losses and hypotheses of (1)–(4). |
| [Finding](#finding) | [Valuation](../../claims/Yin_C_G0944_v15.md#valuation) | I checked degree drop, the norm root, uniqueness, traces, discreteness and completeness. |
| [Finding](#finding) | [Gauss field](../../claims/Yin_C_G0944_v15.md#gauss) | I checked the residue criterion, completion and norm-one derivation. |
| [Finding](#finding) | [Derivation](../../claims/Yin_C_G0944_v15.md#derivation) | I checked the algebraic extension formula and differentiation of traces and norms. |
| [Finding](#finding) | [Extremum](../../claims/Yin_C_G0944_v15.md#orbit) | I checked attainment, orbit descent inside the field, conjugate separation and the sharper loss. |
| [Finding](#finding) | [Residues](../../claims/Yin_C_G0944_v15.md#residues) | I checked arbitrary pole orders, the limiting inequality and the local trace error. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_G0944_v15.md#completion) | I checked the factor correspondence, local degrees, continuous extensions and global trace sum. |
| [Finding](#finding) | [Variables](../../claims/Yin_C_G0944_v15.md#variables) | I checked proportionality, the reciprocal and both valuation bounds on one completion. |
| [Finding](#finding) | [Constants](../../claims/Yin_C_G0944_v15.md#constants) | I checked Gauss restrictions, composita, new degrees and derivation compatibility. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0944_v15.md#limits) | I checked the power example and both examples concerning common valuations. |
| [Finding](#finding) | [Earlier lifting](../../claims/Yin_C_G0345_v216.md#lifts) | I compared the coprime monic correction equation and the degree bounds for its lifts. |
| [Finding](#finding) | [Gauss convention](../../claims/Yin_C_G0944_v10.md#ratio) | I checked coefficient normalization and passage to rational functions. |
| [Finding](#finding) | [Simple fractions](../../claims/Yin_C_G0944_v10.md#residues) | I checked the earlier class sum and the monic remainder operation. |
| [Finding](#finding) | [Earlier remainder check](Yin_R_G2381_v1.md#residue-classes-and-choice-of-scale) | I checked the stated determinant argument for repeated reduced roots after forming my findings. |
| [Finding](#finding) | [Stacks 03QD](../../literature/pdf/The26b/03QD--20261117.html#etale-cohomology-section-henselian-ring) | I checked item (f) before Definition 59.32.2 for the monic coprime lifting attribution. |
