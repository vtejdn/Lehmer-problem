---
author: Yin
---

# Independent review of growing rows of powers and simultaneous modular tests

## Finding

I found no mathematical gap in (1)–(4) of [C948 v5](../../claims/Yin_C_G0948_v5.md#statement), including the independence assertion and the length range for shrinking strict records, at the input scopes below.
The bounds control the product of moduli supporting the stated relations.
They leave open the existence of even one such modulus on an arbitrary record and give no positive charge at a fraction of at most one half.
This intermediate review makes no Claim adoption or Task decision.

I completed this review at 2026-12-27T23:14 UTC for Sheng Yin (Yin), the human record author, as a delegated Codex reviewer in a fresh isolated context.
I took no part in developing or repairing the proof.
I checked the entire 11,077-byte working file `mathematics/claims/Yin_C_G0948_v5.md` at SHA-256 `9D3353434E46B6A01AA54D7308F39DC70513EC194AD0B7F3966940C731628DC0`.
I received the fixed input, the original question and the requested checks without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs with assessment histories withheld.
I then compared the selected decisions, fixed reviews and local source evidence at the interfaces used here.

### Degrees and the two logarithmic estimates

The measure-one criterion in Smy08 for a primitive irreducible polynomial gives $\mu>0$ for the nonzero nontorsion input.
For $\mu<\log 2$ the positive leading coefficient is at most $e^\mu<2$, so $\alpha$ is integral.
Every embedding of $\mathbb Q(\alpha^i)$ extends to exactly $d/d_i$ embeddings of $\mathbb Q(\alpha)$.
Summing positive logarithms over the latter gives $i\mu=(d/d_i)m(P_i)$, hence $h(\alpha^i)=i h(\alpha)$ even when powers coalesce.
Conjugation preserves this height.

The nonzero coefficients of $P_1$ supply an admissible list, and one term cannot vanish.
In C345 v1006 the divergence of $D=\min_{i\ge1}[\mathbb Q^{\rm ab}(\alpha^i):\mathbb Q^{\rm ab}]$ and of $\lambda_*$ precedes any return hypothesis.
Indeed a bounded length would bound both the term count and the projective coefficient height, since the phases have modulus one everywhere and belong to the abelian closure.
This contradicts C944 v6 (1) with ratio degree one as $D\to\infty$.
Thus $L_*\to\infty$, and base extension gives both $d_a,d_b\ge D$.

For the upper comparison in C345 v1009 the compressed power $z=\alpha^r$ has ordinary degree $D\le s\ll D(\log D)^4$ and $s h(z)=\mu$.
For $N=\lceil 8s\log(2s)\rceil$ its binary sums have at most $(4N)^s e^{(N-1)\mu}$ values.
The real intervals and complex squares there force differences in a common cell to have modulus below one in every embedding, so an integral difference has zero norm.
Each complex pair contributes two coordinate counts.
Since $s\log(4N)/N\to1/8<\log 2$ and $\mu\to0$, a collision gives distinct exponents $ri$ after subtraction and length at most $N$.
This gives the uniform bound
$$
 L_*\le \log\log D+O\!\left(\frac{\log\log D}{\log D}\right)
      \le \log\log d_a+o(1).
$$
In particular $L_*/\log(2d_a)\to0$ for arbitrary powers.

For the lower estimate on the graph height, $d_b>1$ excludes a constant return.
A reduced jointly primitive pair $U,V$ has $V(\alpha^a)\ne0$, so the nonzero primitive pullback is divisible by $P_a$.
The image generates a subfield of $\mathbb Q(\alpha^a)$ of degree $d_b$, hence $e=d_a/d_b$ is a positive integer.
With $q=a,j=b$ in C345 v1009 the selected measure divided by $d_b$ is $eX$, the output height is $Y=b h(\alpha)<X$, and the remaining cost is $B=m(T/P_a)/d_b$ after deleting exactly one copy.
The relative bound $B\gg1+eX$ there uses C345 v1006 for bounded $eX$ and the reduction in C345 v1007 when $eX\to\infty$ and $B=o(eX)$.
In the latter case the four distinct exponents $0,K',N',N'+K'$ with $0<K'<N'$ give a rational relation on the original root, excluded by C901 v620.
The binary estimate also holds with $d_b$ in place of $d_a$, so the minimum of $\log\log d_b$ and $L_*$ in the earlier bound loses at most $o(1)$ from $L_*$.
C345 v1009 (1) thus gives $B\gg L_*$ uniformly.
Its upper estimate follows from $B+eX\le\mathcal H+Y+\log 2$ and $Y<eX$.
Consequently $\mathcal H\gg L_*$ after absorbing $\log 2$.

### A varying graph degree and independence

If $u>d_a/8$, then $u\Omega>\log(2d_a)/8$, which dominates $L_*$.
For $1\le u\le d_a/8$ the integer $t=\lfloor d_a/(4u)\rfloor$ satisfies $d_a/(8u)\le t\le d_a/(4u)$.
In C904 v279 take the ground field $\mathbb Q$, input $\alpha^a$, pair $U,V$, exponent $t$ and side $d_a-tu>tu$.
The enlarged box consists of the $d_a$ power basis elements, the multiple space has dimension $d_a-2tu$, and both costs in (3) have coefficient $d_a$.
The finite coefficient term vanishes by joint primitivity.
The projective value height is $Y$, and division by $td_a$ gives (4) there with input height $X$.
In particular
$$
 \tfrac12\mathcal H
 \le Y+\frac{\log(2(d_a-tu))+2(d_a-tu-1)X}{2t}
 \le X+4u\frac{\log(2d_a)}{d_a}+8uX
 \le 9u\Omega .
$$
This uses the finite comparison illustrated in C345 v1010 before its additional threshold on strict records.
The constants allow varying $a,b,u$ and coefficients.
Failures of a common lower constant or cutoff would give a sequence with $\mu\to0$ and $u\Omega/L_*\to0$, excluded by the two ranges.
Choose $2c$ within the resulting lower bound and decrease $\kappa$ to ensure the preceding tail conditions uniformly.

For $n\Omega\le c L_*$ we have $n/d_a\le cL_*/\log(2d_a)=o(1)$, hence $n<d_a$ after a common cutoff.
The two residues $0,b$ modulo $a$ are distinct.
A dependence gives $A(\alpha^a)=\alpha^b B_1(\alpha^a)$ for rational polynomials of degree at most $n$, at least one nonzero.
A zero evaluation would force both polynomials to vanish identically by $\alpha\ne0$ and $n<d_a$.
The quotient therefore gives a return of degree at most $n$, contradicting (1) since $L_*>0$.

### One determinant at every prime and depth

Independence gives $K=2(n+1)\le d$ and rational rank $K$ in the power basis of $\alpha$.
The invertible Vandermonde matrix of the $d$ original embeddings carries this matrix to the evaluation matrix.
Fix one nonzero minor $D_0$ of order $K$ before any local choices.
It is integral, and the product over the full splitting group of $\sigma D_0$ is a nonzero rational integer.
Factoring its absolute value and dividing by the group order gives
$$
 \sum_p(\log p)\mathbb E_\sigma v_p(\sigma D_0)
 =\mathbb E_\sigma\log|\sigma D_0|
 \le K\big(\tfrac12\log K+(na+b)h(\alpha)\big).
$$
Indeed each row visits each conjugate equally often, the original row norm is at most $\sqrt K\max(1,|\alpha_i|)^{na+b}$, and the mean of $\log^+|\alpha_i|$ is $h(\alpha)$.
This identity allows a separate embedding at each prime.

At a fixed prime keep $A_p$ fixed while permuting the rows.
For $0\le i\le n-l$, translation by $ia$ sends $S_l$ into $S_n$ and gives distinct pivots $ia+j_0$.
In increasing exponent order the replacement matrix reduces to a triangular matrix whose changed diagonal entries are the same nonzero residue of the coefficient at $j_0$.
This includes $j_0=0$ and higher coefficients of positive fractional valuation.
The determinant of the change is a unit even over the larger local coefficient field.

Exactly $K-(n-l+1)=K\tau$ columns remain unchanged.
In each fixed permutation term the number of rows of depth at least $s$ assigned to changed columns is at least $K(u_\sigma(s)-\tau)_+$.
Integrating the actual count up to $M<\infty$ sums the truncated depths on those columns.
The other monomial factors are integral, so this sum bounds the term valuation from below, including for a zero entry.
The ultrametric inequality passes the common lower bound to the determinant.
Averaging gives $\mathbb E_\sigma u_\sigma(s)=f_p(s)$ by transitivity, and convexity bounds the average valuation below by $K\int_0^M(f_p(s)-\tau)_+\,ds$.
Sum over any finite set of primes, divide by $K$ and increase both the set and $M$ by nonnegativity.
This proves the first inequality of (2) also when $l=n$, with one changed column.

### Multiplicity and the prime products

Each finite maximum defining $\Delta_p$ has a nonzero test with an integer lift on the same support.
In Che26c Lemma 6.1 multiplication by this lift modulo the monic $P_1$ has reduced kernel consisting of multiples of $\overline P_1/\gcd(\overline P_1,\overline A)$.
Its reduced rank is $r=d-d\Delta_p$ even with repeated factors.
Integral row operations over $\mathbb Z_p$ give $d-r$ rows divisible by $p$, and the integral inverse preserves divisibility of each order $j$ minor by $p^{(j-r)_+}$.
The corresponding exterior power divided by this factor is integral, so every product of $j$ eigenvalues indexed by distinct roots in characteristic zero has valuation at least $(j-r)_+$.
Taking the $j$ evaluations of valuation below one gives a capped sum at least $d-j+(j-r)_+\ge d-r$, also for $j=0$.
Thus $\int_0^1 f_p(s)\,ds\ge\Delta_p$.
Convexity and monotonicity on this interval of length one give the second inequality of (2).

Fix $t>1$ first and set $n=\lceil tl\rceil$.
Then $n\Omega=o(L_*)$, $(na+b)h(\alpha)\le(n+1)X=o(\log l)$ and $\log K=\log l+O_t(1)$.
Also $\tau\to(1+1/t)/2$.
For fixed $1/2<\delta\le1$ and $t>1/(2\delta-1)$, every prime with $\Delta_p\ge\delta$ contributes at least $(\delta-\tau)\log p$ eventually, with $\delta-\tau$ bounded away from zero.
There are finitely many such primes at each sufficiently late index.
Division by $(\delta-\tau)\log l$ gives
$$
 \limsup\frac{\sum_{\Delta_p\ge\delta}\log p}{\log l}
 \le \frac{1/2}{\delta-(1+1/t)/2}=\frac1{2\delta-1-1/t}.
$$

For $p^j$ exactly dividing $Q$, evaluation of $A=P_1F+p^jG$ with $F,G$ integral gives depth at least $j$ on every root at that prime.
The stipulated unit coefficient permits this test in the first inequality of (2), and the constant one works at other primes.
The total charge is at least $(1-\tau)\log Q$, also for $Q=1$.
This yields $\limsup (\log Q)/\log l\le 1/(1-1/t)$ uniformly over the allowed $Q$ and tests.
In each argument the upper limit along the sequence comes first, and then $t\to\infty$ gives the respective exponents $1/(2\delta-1)$ and $1$ in (3) and (4).
No uniform error in growing $t$ is needed.

For $l\to\infty$ and $l=O(1/\Omega)$ we have $lX\le l\Omega=O(1)$ while both $\log l$ and $L_*$ diverge.
For a shrinking strict record, a zero root or proper factorization would supply a lower degree positive competitor of measure at most $\mu$.
If $E=\mathbb Q(\alpha^a)$ were proper in $F=\mathbb Q(\alpha)$, all extensions of an embedding of $E$ would agree on the modulus of $\alpha$.
Thus the integral norm $\gamma=\mathrm N_{F/E}\alpha$ satisfies $\mu=[E:\mathbb Q(\gamma)]m(P_\gamma)$, where $P_\gamma$ is its minimal polynomial.
Its degree is below $d$ and its measure is positive and at most $\mu$, contradicting strict decrease even at equality.
Hence $d_a=d$ and $1/\Omega=d/(\log(2d)+a\mu)$ there.

### Source evidence and scope

I found the local source identifications sufficient for these uses.
Den09 v1 §1, pp. 1–2 supplies the probability integral and total measure convention.
Smy08 v2, pp. 322–323 supplies the division by the actual degree and the finite place normalization.
Che26c, Hexagon 2612.04014v1, §6.1, p. 14 supplies the capped comparison for integer lifts.
The original column estimate through (6.4) concerns one prime and capped depths.
I checked the modifications for the translated columns and unrestricted depths directly.

I checked the selected decisions of the five direct Claim inputs.
The mathematical prefixes of C904 v279, C345 v1010, C948 v2 and C933 v35 match the working digests in their selected findings.
For C345 v1009, restoring the line break and twelve spaces before the relation sum in memory reproduces the 10,476 bytes and digest in R2373.
This layout change preserves the admissible lists.
I used the current divergence and phase estimates in C345 v1006 within the scope checked in R2373.
The clarification of its final record specialization does not enter those estimates.

I relied on the fixed input results within their reviewed scopes.
The Ope26u Jacobian input retains statement and applicability evidence, with the external challenge comparison concerning the final higher abc theorem.
The two Ser26 Witt steps retain the reported external kernel checks and the assumed correspondence between the pinned source and the solution export.
The reference traversal in J218 supplies no type check.
I did not reopen external originals, reprove all antecedent results or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C948 v5 context](../../claims/Yin_C_G0948_v5.md#origin) | I checked how the independent rows provide the extra columns for translates. |
| [Finding](#finding) | [C948 v5 statement](../../claims/Yin_C_G0948_v5.md#statement) | I checked the definitions, quantifiers, independence, (1)–(4) and the two length ranges. |
| [Finding](#finding) | [Return and independence](../../claims/Yin_C_G0948_v5.md#degree) | I checked the two logarithmic comparisons, degree loss, the estimate for varying degrees and the common cutoff. |
| [Finding](#finding) | [Translated columns](../../claims/Yin_C_G0948_v5.md#shifts) | I checked the minor, norm, local substitution, integration, averaging and multiplicities. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0948_v5.md#product) | I checked the strict threshold, the prime power hypothesis, the order of limits and strict records. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0948_v5.md#limits) | I checked the use of the original degree and the undetected range. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength, the leading coefficient and the root formula. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked positivity, division by degree, conjugation and power scaling. |
| [Finding](#finding) | [C345 v1009 statement](../../claims/Yin_C_G0345_v1009.md#statement) | I checked (1) for one deleted copy with the actual degrees of both powers. |
| [Finding](#finding) | [C345 v1009 relative bound](../../claims/Yin_C_G0345_v1009.md#relative) | I checked the two ranges for the normalized measure of the selected factor. |
| [Finding](#finding) | [C345 v1009 binary sums](../../claims/Yin_C_G0345_v1009.md#length) | I checked the compressed degree, collision, dilation and uniform double logarithm bound. |
| [Finding](#finding) | [C345 v1009 upper bound](../../claims/Yin_C_G0345_v1009.md#inverse) | I checked the unconditional upper estimate and the subtraction of the selected measure. |
| [Finding](#finding) | [C345 v1009 scope](../../claims/Yin_C_G0345_v1009.md#limits) | I checked the restriction to one prescribed factor and the inherited source limits. |
| [Finding](#finding) | [C345 v1009 decision](../../claims/Yin_C_G0345_v1009.md#decision-uniform-cost-outside-one-power) | I checked the recorded line join against the reviewed digest. |
| [Finding](#finding) | [C904 v279 statement](../../claims/Yin_C_G0904_v279.md#statement) | I checked the height normalization, coprime pair and exact finite inequality (4). |
| [Finding](#finding) | [C904 v279 specialization](../../claims/Yin_C_G0904_v279.md#one) | I checked the independent power basis and both coefficients in the specialization of (3). |
| [Finding](#finding) | [C345 v1010 comparison](../../claims/Yin_C_G0345_v1010.md#minimum) | I checked the floor and the bound before the additional threshold is imposed. |
| [Finding](#finding) | [C345 v1010 power degrees](../../claims/Yin_C_G0345_v1010.md#images) | I checked the common field and the degree calculation for shrinking records. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), irreducibility and the relative norm under a hypothetical degree drop. |
| [Finding](#finding) | [C948 v2 determinant](../../claims/Yin_C_G0948_v2.md#determinant) | I checked the indexed rank, transitivity, original row bound and full norm identity. |
| [Finding](#finding) | [C948 v2 substitution](../../claims/Yin_C_G0948_v2.md#local) | I checked the pivot after reduction and the depth argument for one set of translates. |
| [Finding](#finding) | [C948 v2 multiplicities](../../claims/Yin_C_G0948_v2.md#gcd) | I checked the exterior power estimate and the normalized capped sum. |
| [Finding](#finding) | [Che26c U001 multiplicity](../literature/Che26c/Yin_U001.md#multiplicity) | I checked Lemma 6.1 for monic input and integer lifts, including repeated residue factors. |
| [Finding](#finding) | [Che26c U001 columns](../literature/Che26c/Yin_U001.md#columns) | I compared the full rank construction through (6.4) with the local argument in v5. |
| [Finding](#finding) | [C345 v1006 statement](../../claims/Yin_C_G0345_v1006.md#statement) | I checked the unconditional divergence assertions and the minimum in (1). |
| [Finding](#finding) | [C345 v1006 phases](../../claims/Yin_C_G0345_v1006.md#phase) | I checked the coefficient heights with separate phases and the two residue classes. |
| [Finding](#finding) | [C944 v6 statement](../../claims/Yin_C_G0944_v6.md#statement) | I checked the bounded length implication with ratio degree one. |
| [Finding](#finding) | [C944 v6 compression](../../claims/Yin_C_G0944_v6.md#compression) | I checked the ordinary degree and total measure in (3) and the ensuing degree bound. |
| [Finding](#finding) | [C345 v1007 reduction](../../claims/Yin_C_G0345_v1007.md#statement) | I checked the forward hypotheses and the four exponents on the original root. |
| [Finding](#finding) | [C901 v620 gap](../../claims/Yin_C_G0901_v620.md#statement) | I checked applicability to a nontorsion factor with arbitrary dilation and coefficients. |
| [Finding](#finding) | [C345 v1003 upper estimate](../../claims/Yin_C_G0345_v1003.md#statement) | I checked the primitive normalization and the unconditional part of (1). |
| [Finding](#finding) | [R2373](Yin_R_G2373_v1.md#finding) | I checked coverage of the lower and upper costs, binary bound and current phase argument. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | I checked coverage of the height and dimension calculation for a pair. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | I checked coverage of the two error terms in the one-variable inequality. |
| [Finding](#finding) | [R2382](Yin_R_G2382_v1.md#finding) | I checked coverage of the record field and the graph comparison at small degree. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked coverage of the strict minimum and power preservation. |
| [Finding](#finding) | [R2406](Yin_R_G2406_v1.md#finding) | I checked coverage of the determinant, the reduction pivot and the valuation distribution. |
| [Finding](#finding) | [R2363](Yin_R_G2363_v1.md#finding) | I checked the degree and phase qualifications retained in C345 v1009. |
| [Finding](#finding) | [R2367](Yin_R_G2367_v1.md#finding) | I checked the scope of the forward reduction with possible degree loss. |
| [Finding](#finding) | [R2366](Yin_R_G2366_v1.md#finding) | I checked the scope of the four-term factor bound and its arithmetic evidence. |
| [Finding](#finding) | [Ope26u U001](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the stated evidence limit for the Jacobian input. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the limits of the reported kernel checks and source correspondence. |
