---
author: Yin
---

# Odd prime quotients of the dyadic signature equation and two prime-square exclusions

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T13:28 UTC I found the full [C933 v34 theorem](../../claims/Yin_C_G0933_v34.md#statement), its [criterion](../../claims/Yin_C_G0933_v34.md#criterion) and the [entire calculation J213](../../computations/programs/Yin_J_G0213/readme.md#statement) supported at their stated scopes.
For either conductor \(1093^2\) or \(3511^2\) and every admissible choice of \(\chi,\zeta,c\), some coset \(D\) gives \(\Delta_8(1)=1\).
That same pair fails at every higher dyadic level, and exactly one of its tests with lift factors one and three fails.
I found no blocking mathematical, computational or source defect.
This finding makes no Claim or Task decision.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof and program development and repair, without collaborator dialogue, development discussions or an author defense.
I received the task context, fixed locators, digests and requested checks.
I verified each SHA-256 before inspecting its file.
These are the working inputs, with the claim taken before any later decision append.

| Input | Lines | Bytes | SHA-256 |
| --- | ---: | ---: | --- |
| C933 v34 | 1–404 | 22369 | `A83003FCB5CAD261436FDC3973EB85C19B20DB6D06AABC324B1E8D0397D1C36E` |
| J213 readme.md | 1–96 | 5291 | `0A224837A5FFF94175261AB6DDBF957BA7774090DD74EFB09B38D6F1726D5F5D` |
| J213 fibers.py | 1–63 | 1990 | `6BABBC162A59DF81A49015FCF465E26BD7664F29D3F1BCE6A09369B973FEA7D0` |
| J213 direct.py | 1–53 | 1682 | `462B8130D6EDD399446502B9C67EE1E312361C1C8B35698399220F5AA374336C` |

After the applicable rules and Task context I read the candidate with its own references, then the J213 entrance and both programs.
I ran the programs, checked the mathematical inputs and source passages and recalculated both pairs of arrays independently.
I formed my first findings before consulting prior project verdicts.
I then compared the selected dependency decisions, findings and bindings with the versions used, checked additional source and comparison passages and tested the identities at a composite conductor.
There was no local `mathematics/erratum.md`.
This is a mathematical review by an agent without proof-assistant verification.

### The arrays and the constant character

Since signs and \(2\) lie in the kernel, each angular class is stable under folded doubling and each root class under inversion and squaring.
Every root has odd order \(f>1\), so no dyadic denominator vanishes.
The cuts have odd denominator and cannot equal a sample.
Squaring permutes the terms of each root sum, making it a bit, and inversion identifies the entries at \(b,N-b\).
Each sign pair is counted once in a vector.

I checked the unit and orientation in v12 and v17.
For \(X+1\) multiplication of the proposed symmetric odd array by \(1+Z^2+Z^{-2}\) in the cyclic coefficient ring gives \(Z+Z^{-1}\), including the wrap at the endpoints.
In the first \(D=N/4\) odd positions the excluded residue occurs \(l\) times if \(D=3l+1\) and \(l+1\) times if \(D=3l+2\).
Both counts are odd since \(D\) is even.
The order of \(3\) modulo signs is \(D\) by successive squaring from \(9\) and exclusion of \(-1\) modulo eight.
Thus \(B\) has augmentation one in \(K[T]/((1+T)^D)\) with \(T=[3]\).
The coefficient at \([3b]\) in \(B\) is one precisely for \(3b<N\), yielding the factor \([3^{-1}]\) and the reversed exponents in \(W_N\).
The involution fixes every scalar in \(K\).

At the trivial character the unions of the disjoint sets give exactly order \(f\) on both sides.
I checked the v25 complete-order argument with the full degree bit.
For odd \(m\mid f\), the cumulative reciprocal polynomial is the geometric sum with \(m\) terms, with simple nonidentity roots modulo two.
At a sufficiently high level the degree \((m-1)/2\) is below \(D\).
The fixed cumulative lift is a unit at the trace by the quotient of conjugate cyclotomic factors.
Its sine quotient has sign bit \(\lfloor mb/N\rfloor\bmod 2\).
Adding the degree bit gives the count above the sample, including the empty contribution at \(m=1\).
Subtracting proper divisors in increasing order isolates the exact order.

Reduction from \(2N\) adds the angular entries \(b,N-b\), commutes with inversion and carries the unit and its inverse to the lower ones.
For the root terms reflection replaces \(N-b\) by \(N+b\) upstairs, so addition cancels one factor \(1+\delta^N\) in the denominator.
For a cut \(\theta\) the two bits test \(b/N<2\theta\) and \(b/N>1-2\theta\).
Their parity is the lower cut at \(\|2\theta\|\), by separating the two sides of \(1/4\).
This gives coherence for the stable sets independently of agreement.
It both extends the complete-order calculation down to eight and shows that a discrepancy downstairs precludes equality upstairs for the same pair.

### Nonunit frequencies and the equations for a single shift

For every \(e\mid f\), a unit modulo \(e\) lifts by retaining its residue and avoiding zero at primes of \(f\) absent from \(e\).
This includes the trivial quotient at \(e=1\).
For \(k\ne0\bmod\ell\) the \(k\)-th power of the label character is faithful on \(Q\).
Descent to \(U_e\) would preserve triviality on signs and, by surjectivity of reduction, have image in \(\mu_\ell(K)\).
Inverting the label isomorphism would then give the forbidden descent of \(\chi\) for \(e<f\).

For a nonunit frequency \(y\), put \(e=f/\gcd(f,y)\).
The kernel of \(U_f\to U_e\) fixes \(y\) under multiplication and contains an element \(v\) with \(\psi_k(v)\ne1\).
Reindexing the entire Fourier sum by \(v\) scales it by this nonidentity scalar and leaves all zero weights zero.
The sum vanishes, also at \(y=0\).
For a unit \(y\), changing variables by multiplication by \(y\) gives the inverse character in (7).
The second transform gives reflection times \(f=1\) in \(K\), by the geometric sum at every frequency.
Evenness and evaluation at one therefore give \(\tau_k\tau_{-k}=1\).

On the addition fiber over a unit \(y\), division of both indices by \(y\) gives \(\psi_{r+s}(y)J_{r,s}\).
On a nonunit fiber the same kernel argument now uses the product character, since simultaneous multiplication fixes the sum and scales the weight by \(\psi_{r+s}(v)\).
This needs \(r+s\ne0\).
The opposite-index case already follows from the second transform.
All indicated Jacobi sums are consequently nonzero.
Iterating up to \(j=\ell-2\) and then pairing \(\ell-1\) with \(1\) gives (3), including \(P_1=1\).
The same iteration in steps of \(k\) gives the product in (6).

For a single root class put \(h(j)=\sum_{\delta\in R}\delta^j\).
In v25 (4), at \([fb]\) the substitution \(\xi=\delta^N\) gives the sum of \(\xi^{-n}/(1+\xi)\) with \(n=\lfloor fb/N\rfloor\).
The initial sum counts inverse pairs modulo two, equal to \(\sum_{j=1}^{(f-1)/2}h(j)\) by the geometric sum for each pair.
Successive differences are \(h(n)\) by reflection.
Hence just \(j>n\) survive, with the forward action \([f]\), also at both endpoint values of \(n\).
This uses no sampling lower bound.

Summing the prefixes over classes with the \(k\)-th character weights gives exactly (7) at each index \(j\), so the lower-order labels contribute zero for \(k\ne0\).
The change from \(D\) to \(cD\) contributes \(u^{-k}\), unchanged through the linear map \(W_N\).
The character sum over \(0\le k<\ell\) on a quotient of two labels is zero for distinct labels and \(\ell=1\) in \(K\) otherwise.
Together with the trivial character this proves both directions of (2) for the same \(c\) throughout any nonempty collection of levels.

If all nontrivial angular components vanish, their opposite components vanish as well, so every shift works.
Otherwise changing the isomorphism by a nonzero power puts a nonzero entry in component one.
On the full tower \(f\ge7\), and for dyadic \(N_*\ge4f\) the indicated interval has length at least four and lies inside the angular half.
Its odd sample omits only \(1\) from a character sum of zero, giving \(a_*=1\).
In general the chosen entry forces \(u=\tau_1t_*/a_*\).
The first condition of (4) makes this an \(\ell\)-th root of unity and excludes \(t_*=0\).
Substitution using \(P_k\tau_k=\tau_1^k\) gives precisely the remaining equations, reversibly.
No other angular entry has to be nonzero, and the recovered label is unique for fixed \(\zeta\).
Even for an infinite collection this is a single choice followed by pointwise equalities.

### Level eight and the prime-square obstruction

The sum over \(G_f\) of each nontrivial character vanishes by translation, so the first entry at eight is \(A_k\).
The sum of the two entries detects the open middle interval \((1/8,3/8)\) on the angular half.
Its indicator there is \(\gamma(2a/f)\).
Evenness of \(\gamma\) and triviality on doubling replace the argument by \(a/f\) in the weighted sum.
Each doubling orbit has length \(h=\operatorname{ord}_{G_f}(2)\).
Telescoping \(e(x)+e(2x)\) on a signed lift leaves the same bit on every orbit, determined by whether \(2^h\) is \(1\) or \(-1\) modulo \(f\).
The sum of the orbit weights vanishes on \(G_f/\langle2\rangle\) by nontriviality.
This argument never divides by the orbit length.
Thus both entries equal \(A_k\), and \([f]\) and \(W_8=[3^{-1}]\) preserve these constant vectors.
This proves (5) and the necessity of (6), also when some sums vanish.

At \(p^2\) a primitive quotient must see the order-\(p\) kernel generated by \(1+p\), forcing \(\ell=p\).
Choosing its generator image to be \(\omega=\zeta^p\) works for every allowed quotient and root.
The product of nonzero residues is invertible modulo \(p\), giving the divisibility in \(q_p\) by permutation.
Multiplication modulo \(p^2\) gives additivity, and the binomial expansion gives \(q_p(1+pt)=-t\).
Evaluating the character on \(a^{p-1}\) forces the exponent \(-q_p(a)\).
Conversely this exponent kills signs, gives a generator on \(1+p\) and kills \(2\) precisely under the stated doubling congruence.

In the unique decomposition \(r(1+pt)\) the exponent of \(\omega\) in the inner sum is \((k+r)t\).
Only \(r=p-k\) survives, with multiplicity \(p=1\) in \(K\).
Hence \(\tau_k^p=\omega^{-k}\), with the negative sign for the positive Fourier exponent.
Evaluation of \(C\) at \(\omega^k\) gives \(A_k\), so (6) requires equality in (8) on all nonidentity roots.
At one the two sides already agree.
Since \(X^p-1\) is separable, the representative of degree below \(p\) of their difference vanishes.
The involution followed by multiplication by \(X^{-1}\) sends index \(i\) to \(p-1-i\).
Here \(p\) is the ordinary exponent in the binary quotient ring.

### Exact verification of J213

I inspected both complete Python programs and ran all three commands in the J213 reproduction section from the repository root with Python 3.13.15.
Each standalone run and the comparison completed successfully.
Both primality loops cover every possible least divisor of a composite input.
The two tests of doubling use modular powering and exact integer powering followed by reduction, respectively.
In both cases \(2^{p-1}\bmod p^2=1\).
The strict interval ends at \(L=(p^2-1)/8\), and \(\lfloor L/p\rfloor=\lfloor(p-1)/8\rfloor\) by division into residue classes of odd \(p\) modulo eight.

In `fibers.py` the ranges for \(r+tp\) cover each unit of the interval once.
Reduction of the power before exact division preserves its quotient modulo \(p\).
Factoring out \(r\) gives the exponent \(t r^{-1}-q_p(r)\), so toggling the corresponding bit counts the required parity.
Each iteration of multiplication removes one set bit and adds the associated shift by exclusive OR.
The unreduced degree is at most \(2p-2\), so a single fold reduces all terms.
The successive powers are \(C^{2^i}\), and multiplying for each selected bit accumulates exponent \(p\).

In `direct.py` the scan includes \(L\) and skips precisely the multiples of \(p\).
The numerator \(1-(n^{p-1}\bmod p^2)\) is divisible by \(p\), so floor division introduces no rounding error even when it is negative.
At each selected bit the shifts are the indices of \(C(X^{2^i})\) modulo \(p\).
A fresh array adds every occupied pair once, retaining the parity of all collisions.
The coefficient strings in both programs have length \(p\) in ascending index order.
I verified the term counts, both support sizes and both tested positions, and compared the full strings for both polynomials at both inputs.

| \(p\) | \(p^2\) | \(L\) | Units | Weight of \(C\) | Weight of \(C^p\) | \(b_0\) | \(b_{p-1}\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1093 | 1194649 | 149331 | 149195 | 579 | 533 | 0 | 1 |
| 3511 | 12327121 | 1540890 | 1540452 | 1730 | 1774 | 0 | 1 |

For a separate in-memory check I used \(x_r=r^p\bmod p^2\), verifying \(x_r\equiv r\bmod p\) and \(x_r^{p-1}\equiv1\bmod p^2\) for every \(1\le r<p\).
For each \(0\le t<p\) I counted the least positive residues of \(x_r(1+pt)\) below \(p^2/8\).
These residues exhaust the units without repetition as \(r,t\) vary, and their exponent is \(t\).
I also counted the interval units by the gcd and checked the two primes and \(2^p\equiv2\bmod p^2\) separately.
For powering from the most significant bit I encoded each binary factor in radix \(2^{16}\).
Each ordinary product coefficient is at most \(p<2^{16}\), so integer multiplication has no carries between coefficients.
Adding digits \(i,i+p\) modulo two gives the reduced coefficient at \(i\) before the next multiplication.
Both complete arrays agreed with each program for each prime.
The two retained programs have the same developer, and my calculation served as an independent check of their finite results.

### The discrepant coset and the two inverse images

The unequal coefficients violate a necessary identity for every choice of normalized character and primitive root.
For any proposed \(c\), some \(k\) therefore violates (5).
At entry one the weighted sum of the binary discrepancies with weights \(\iota(cD)^k\) is \(\tau_k A_{-k}+u^k A_k\ne0\).
At least one discrepancy is one.
Projection preserves the underlying pair, so this same \(D\) works at every higher level.
The choice may depend on \(c\).

I checked the unconditional identities of v30 at \(h=4,\ N=16\).
All four multipliers are units modulo \(mf\) for odd \(m\).
The substitutions in v26 give exactly the two factors involving \(\gamma\) and \(H\).
Each lifted sign pair has one representative over the chosen signed angle, and each inverse pair has one root over the chosen \(\delta\).
Including every lift preserves stability under squaring and folded doubling, even when \(m\) shares a prime with \(f\).
The tests are bits because squaring permutes the inverse pairs.

The mixed angular product changes at the odd sixteenths in the support of \(\gamma\), since the second factor vanishes near the quarter endpoints.
Their images under \(m\) are distinct, and the fiber sum starts at zero by opposite pairing.
This gives the terms \(\gamma(j/16)w_{E,16}(mj)\).
For the mixed root product the numerator over \(1+Z^{16}\) is \(Z^5+Z^7+Z^9+Z^{11}\).
After translation by \(16i\) for \(0\le i<m\), summing on the whole root fiber keeps exactly the exponents \(mj\), each with weight \(\delta^j\).
Pairing \(j,16-j\) therefore gives the terms \(\gamma(mj/16)x_{R,16}(j)\).
For the remaining squares the quarter endpoints are permuted and the root filter gives \(\sum_{\eta^m=\delta}H(\eta)=H(\delta)\).
Squaring gives the indicated constant contribution independent of \(m\).

In v30 (8) the mixed sum is consequently the coefficient of \([m]\) in \(\Delta_{16}\gamma_{16}^*\).
I also checked the fixed vector directly.
Writing \(T=[3]\) at sixteen gives \(T^4=1\), \(B=1+T+T^2\), \(B^*=T^2B\), and \(W_{16}(x)=Tx^*\).
Thus \(W_{16}\) fixes \(\gamma_{16}=T^2+T^3\).
The support \(\{5,7\}\) goes to \(\{1,5\}\) under multiplication by three modulo signs.
The two constants and both entries at five cancel in \(F_1+F_3\).
The remaining indices \(1,7\) lie over \(1\) at eight, giving (9) without assuming a matching.
Since these are bits, discrepancy one means exactly one failed test.
No fixed choice between the two lift factors is asserted.

As a diagnostic I also checked \(f=91\) in the binary field defined by \(X^{12}+X^6+X^4+X+1\), verifying that the powers of \(X\) exhaust the 4095 nonzero elements.
I used the sum modulo three of discrete logarithms to bases \(3\bmod7\) and \(2\bmod13\), which kills signs and doubling and is nontrivial on both local factors.
For all 72 primitive roots I checked (7) for both nontrivial characters at every residue, the Jacobi fibers, the weighted discrepancies at \(8,16,32\) and projection.
Direct enumeration of both full inverse images verified (9) for all 648 choices of root, shift and class.
These checks on a small grid are separate from the proof for arbitrary odd \(f\).

### Dependency evidence and source completeness

The mathematical prefixes of C933 v9, v11, v12, v17, v22, v25, v26, v29, v30, v31 and C910 v16 matched the SHA-256 values recorded respectively in R1848, R1855, R1858, R1863, R1869, R1871, R1872, R1876, R1875, R1878 and R1668.
I used the earlier independent findings only for the unchanged passages specified below.
The source qualification in R1863 concerns a binomial coefficient in a different argument.
The projected hypothesis of v30, the v31 reduction from an incomplete pair and the v25 rank computations through 4095 play no role in the proof of v34.

For the underlying cumulative sign formula I checked the v12 passage from local unit classes to the group coefficients with the prior independent coverage of its arithmetic inputs.
The dyadic polynomial after translation is monic Eisenstein at two.
The norm of the unit orbit stays \(-1\) starting at eight, giving a signature basis by odd augmentation.
The quadratic product formula leaves the real signs for a global unit at the unique dyadic place since the odd unit symbols are trivial.
The square test at one for \(1+8O\) has depth at least three against derivative valuation one.
The kernel modulo eight is given by the two classes \(\pm1\bmod4O\), and the norm image modulo signed squares is nontrivial by the minimal positive depth argument in v12.
This bounds the classes of norm a sign by the size of the span of the signature basis.
The norm recurrence applies to the fixed cumulative unit.
After reduction one level above, logarithmic differentiation kills the square and the two exponents over each class contribute once each.
Taking the norm contributes the degree and the sum of those combined exponents, giving the degree correction used above.
I relied on the indicated source inspections and earlier checks for the underlying field and symbol results.

I found the source coverage adequate.
I inspected Hungerford III.2.25 on printed p. 131 directly and compared R1833.
The integers have an identity and powers of distinct prime ideals are pairwise comaximal, giving the required simultaneous residues.
I checked the finite-field passages on pp. 279–281 against U006, including Frobenius by squaring and the nonzero prime-field power identity.
The latter also follows from the permutation calculation in v34.
I did not re-audit the external proofs.

I checked the rendered journal pages of OPP17 against the references in v34.
Equations (1) and (12)–(13) have the indicated Jacobi convention, positive exponential and primitive-product quotient.
The start of the proof of Theorem 2.2 through (27) gives the unit twist by the inverse character and the nonunit vanishing for prime powers.
In (6)–(7), (14) and (20)–(22), the primitive generator gives \(p\nmid R_1\) for odd \(p\), and \(m=2,\ j=1\) is permitted.
Evaluating the character on \(a^{p-1}=1+pR_1\) gives \(c\equiv kR_1\bmod p\) in the source notation.
Equation (22) therefore selects \(-k\bmod p\).
These are comparisons with complex sums.
The binary argument supplies its own scalar factors and its own vanishing proof for general odd moduli.

### Limits of the conclusion

The negation of the matching on a specified collection is that each shift has some failing class and level in that collection.
The two examples exclude even a matching at any single dyadic level by projection.
They give neither a classification of prime-square conductors nor an exclusion at all odd prime indices.

At the original reciprocal degree \(2g\) the full value \(Q_1(t_N)\) for \(D_N>g\) retains rank \(g\).
Indeed the trace substitution is triangular and a nonzero difference of degree below \(g\) cannot vanish at an element of degree \(D_N\).
The proof makes no reconstruction claim from the signatures alone and gives no lower estimate for ideal costs.
For v11 (6), the exact negation requires for every \(\varepsilon>0\) a choice of \(g,q,f_0\) and one admissible sequence with \(\log\mathrm N J_N<\varepsilon D_N\) eventually on the dyadic tower.
The data may depend on \(\varepsilon\) and must hold throughout the tail, including the global prime budget, all projected signs and the required separation.
A limsup strictly below the threshold gives the tail condition, and using the tail condition at half the requested threshold gives the strict limsup inequality.
Even this negation would supply no realization by integer polynomials.
Neither alternative for unrestricted positive total logarithmic Mahler measure is decided here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v34](../../claims/Yin_C_G0933_v34.md) | The entire working revision above, including the opening scope and provenance. |
| [Finding](#finding) | [Common shift](../../claims/Yin_C_G0933_v34.md#statement) | All hypotheses, arrays, level and quotient quantifiers, (1)–(3) and the entire theorem through the two exclusions. |
| [Finding](#finding) | [Shift criterion](../../claims/Yin_C_G0933_v34.md#criterion) | Both cases of (4), uniqueness, full tower, (5)–(6), the two conductors and the lift alternative. |
| [Finding](#finding) | [Fourier and Jacobi sums](../../claims/Yin_C_G0933_v34.md#fourier) | Primitivity, all frequencies in (7), double transform, every addition fiber and the products in (3) and (6). |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0933_v34.md#proof) | Trivial and nontrivial components, translation, inversion, relabeling, nonzero entry and both directions of (4). |
| [Finding](#finding) | [First eighth](../../claims/Yin_C_G0933_v34.md#eight) | Folded orbits, both endpoint signs, constant vectors, vanishing cases and (5)–(6). |
| [Finding](#finding) | [Prime-square conductor](../../claims/Yin_C_G0933_v34.md#square) | Kernel of reduction, forced index and the entire reflection argument. |
| [Finding](#finding) | [Principal units](../../claims/Yin_C_G0933_v34.md#normalization) | Every quotient and primitive root, sign, additivity, converse construction and doubling criterion. |
| [Finding](#finding) | [Gauss factor](../../claims/Yin_C_G0933_v34.md#evaluation) | Decomposition, surviving residue, (7a), all evaluations including one and the reflection (8). |
| [Finding](#finding) | [Two exclusions](../../claims/Yin_C_G0933_v34.md#exclusions) | Both primes, the coefficient obstruction, weighted discrepancy, dependence on the shift and all higher levels. |
| [Finding](#finding) | [Odd inverse images](../../claims/Yin_C_G0933_v34.md#lifts) | Full fibers, four units, orientation of the mixed terms, constant cancellation and exactly one failure by (9). |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G0933_v34.md#inputs) | Actual dependency scope and the published complex comparisons for attribution. |
| [Finding](#finding) | [Limitations](../../claims/Yin_C_G0933_v34.md#scope) | Negation of matching, unresolved general conductors, observation rank and exact negation of the proposed estimate. |
| [Finding](#finding) | [J213](../../computations/programs/Yin_J_G0213/readme.md) | All working bytes of the entrance, including the two original runs and their checking relationship as recorded. |
| [Finding](#finding) | [Finite question](../../computations/programs/Yin_J_G0213/readme.md#statement) | Exactly the two input primes, strict interval, signs, polynomial ring and coefficient test. |
| [Finding](#finding) | [Files](../../computations/programs/Yin_J_G0213/readme.md#programs) | Both complete programs, fixed inputs, independence of code, returned arrays and exception conditions. |
| [Finding](#finding) | [Reproduction](../../computations/programs/Yin_J_G0213/readme.md#run) | Both standalone runs and full comparison under Python 3.13.15 from the repository root. |
| [Finding](#finding) | [Enumeration and products](../../computations/programs/Yin_J_G0213/readme.md#arithmetic) | Both interval counts, modular quotients, bit operations, cyclic convolution and ordinary exponentiation. |
| [Finding](#finding) | [Results](../../computations/programs/Yin_J_G0213/readme.md#outcome) | Both full output rows, bounds, unit counts, both array comparisons and finite limits. |
| [Finding](#finding) | [Residue program](../../computations/programs/Yin_J_G0213/fibers.py) | All 63 lines, primality, doubling, residue ranges, powers, packed multiplication, output and checks at both primes. |
| [Finding](#finding) | [Direct program](../../computations/programs/Yin_J_G0213/direct.py) | All 53 lines, primality, doubling, direct scan, divisibility, Frobenius factors, convolution, output and checks at both primes. |
| [Finding](#finding) | [C933 v25 conventions](../../claims/Yin_C_G0933_v25.md#statement) | Angular representatives, group action and binary transform. |
| [Finding](#finding) | [Stable sets](../../claims/Yin_C_G0933_v25.md#spaces) | Odd grid, arrays, folded doubling, sign pairs and complete orders. |
| [Finding](#finding) | [Finite Fourier formula](../../claims/Yin_C_G0933_v25.md#fourier) | Odd root sums, prefix constant, reflection, direction of (4) and its use below the sampling threshold. |
| [Finding](#finding) | [Trivial character](../../claims/Yin_C_G0933_v25.md#complete) | Cumulative signs with the degree correction, removal of proper divisors and applicability down to eight. |
| [Finding](#finding) | [Same pair](../../claims/Yin_C_G0933_v25.md#projection) | Projection of both arrays, compatibility of the transform, persistence and the fiber over one at eight. |
| [Finding](#finding) | [Earlier finite range](../../claims/Yin_C_G0933_v25.md#range) | Scope comparison only for the separate rank result through 4095. |
| [Finding](#finding) | [C933 v26 test](../../claims/Yin_C_G0933_v26.md#statement) | The functions and the two sides of (2) with multipliers \(1,2,4,1\), without imposing equality. |
| [Finding](#finding) | [Inverse images](../../claims/Yin_C_G0933_v26.md#extensions) | Exactly the two full lifted sets for every positive odd multiplier. |
| [Finding](#finding) | [Root filter](../../claims/Yin_C_G0933_v26.md#products) | Rational identity for the sum of \(H\) on a fiber and the two projection formulas. |
| [Finding](#finding) | [Lift stability](../../claims/Yin_C_G0933_v26.md#preimages) | Orders, denominators, complete fibers and translation conventions. |
| [Finding](#finding) | [C933 v29 scalar convention](../../claims/Yin_C_G0933_v29.md#linear) | The binary matrix extends linearly to \(K\) and inversion fixes coefficients. |
| [Finding](#finding) | [C933 v30 tests](../../claims/Yin_C_G0933_v30.md#statement) | Odd grid, inverse pairs, discrepancy, full inverse images and the two sides of (2). |
| [Finding](#finding) | [Angular fibers](../../claims/Yin_C_G0933_v30.md#proof) | Changes of the two functions, initial value and both identities of (3) at \(h=4\). |
| [Finding](#finding) | [Root fibers](../../claims/Yin_C_G0933_v30.md#roots) | Filter (4), inverse pairing, mixed coefficient (5) and constant (6) at \(N=16\). |
| [Finding](#finding) | [Fixed vector](../../claims/Yin_C_G0933_v30.md#fixed) | Unconditional identities (7)–(8) and the coefficient at \([m]\) for lift factors one and three. |
| [Finding](#finding) | [Matching to be tested](../../claims/Yin_C_G0933_v30.md#quotient) | The sets and relative shift in (12) restricted to odd prime index. |
| [Finding](#finding) | [Conductor](../../claims/Yin_C_G0933_v30.md#conductor) | Reduction of full units, descent through signs and the local restriction at a prime square. |
| [Finding](#finding) | [Projected premise](../../claims/Yin_C_G0933_v30.md#projected) | Comparison only to distinguish (11) from the matching being tested. |
| [Finding](#finding) | [C933 v31 comparison](../../claims/Yin_C_G0933_v31.md#alternative) | The common quotient matching in (3) only, without invoking the reduction from an incomplete pair. |
| [Finding](#finding) | [C933 v22 arrays](../../claims/Yin_C_G0933_v22.md#statement) | Reflected indices, one coefficient per sign pair and the two stability conditions. |
| [Finding](#finding) | [Projection comparison](../../claims/Yin_C_G0933_v22.md#translates) | Termwise root projection and the two cases for a single angular cut. |
| [Finding](#finding) | [C933 v17 transform](../../claims/Yin_C_G0933_v17.md#pairing) | Coefficient order, scalar conventions and formula (3), independently of the special congruence in (4). |
| [Finding](#finding) | [C933 v12 setting](../../claims/Yin_C_G0933_v12.md#statement) | Angular order, degree restriction and signs. |
| [Finding](#finding) | [Two algebras](../../claims/Yin_C_G0933_v12.md#transform) | Symmetric odd coefficients, group coefficients, unit division and degree correction (A). |
| [Finding](#finding) | [Binary unit](../../claims/Yin_C_G0933_v12.md#coefficients) | Root formula, endpoints, residue count and invertibility of \(B\) in (5). |
| [Finding](#finding) | [Unit classes](../../claims/Yin_C_G0933_v12.md#local) | Signature basis, norm classes and (6) for the cumulative unit. |
| [Finding](#finding) | [Fixed lift](../../claims/Yin_C_G0933_v12.md#lift) | Fixed cumulative polynomial, unit norm and sign in (8)–(9). |
| [Finding](#finding) | [Exponent recovery](../../claims/Yin_C_G0933_v12.md#proof) | Paired exponents at the higher level and degree bit in (A). |
| [Finding](#finding) | [Cyclotomic units](../../claims/Yin_C_G0933_v12.md#complete) | Geometric sum, integral trace product, fixed lift and sign of the sine quotient. |
| [Finding](#finding) | [Group reduction](../../claims/Yin_C_G0933_v12.md#projection) | Symmetric coefficients, group homomorphism and compatibility with unit inversion. |
| [Finding](#finding) | [C933 v9 dyadic field](../../claims/Yin_C_G0933_v9.md#proof) | Trace degree, norm sign, generator and binary cyclic algebra. |
| [Finding](#finding) | [C933 v11 notation](../../claims/Yin_C_G0933_v11.md#statement) | Trace field, ideal cost, odd degree-one support and parity projection. |
| [Finding](#finding) | [Sign data](../../claims/Yin_C_G0933_v11.md#signs) | One fixed binary polynomial and initial step function with the prescribed recursion. |
| [Finding](#finding) | [Admissible sequences](../../claims/Yin_C_G0933_v11.md#chains) | All three conditions on a common tail and the distinction from actual polynomial realizations. |
| [Finding](#finding) | [Open estimate](../../claims/Yin_C_G0933_v11.md#criterion) | Absolute lower bound in (6) and its sufficient role. |
| [Finding](#finding) | [Exact negation](../../claims/Yin_C_G0933_v11.md#implications) | Order of choices, strict tail bound in both directions and limitation of the implication. |
| [Finding](#finding) | [Original observation](../../claims/Yin_C_G0933_v11.md#scope) | The entire trace value at the original degree, independently of signature data. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Original reciprocal degree and hypotheses for the deficient-rank comparison. |
| [Finding](#finding) | [Rational observations](../../claims/Yin_C_G0910_v16.md#observations) | All field coordinates count in the rank of the rational affine map. |
| [Finding](#finding) | [Full rank](../../claims/Yin_C_G0910_v16.md#rank) | One primitive orbit with no coefficient prefix, trace change and saturation for \(D_N>g\). |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Checked Hun74 and OPP17 edition identities. |
| [Finding](#finding) | [Hungerford III](../../literature/pdf/Hun74.pdf#page=157) | Printed p. 131, Theorem 2.25 for simultaneous integer residues at coprime moduli. |
| [Finding](#finding) | [Hungerford V](../../literature/pdf/Hun74.pdf#page=305) | Printed pp. 279–281, finite subgroups, finite fields and the Frobenius convention. |
| [Finding](#finding) | [Finite fields](../../literature/pdf/Hun74.pdf#page=306) | Printed p. 280, Lemma 5.5 and Proposition 5.6 including the prime-field power identity. |
| [Finding](#finding) | [Prime-field specialization](../../literature/pdf/Hun74.pdf#page=307) | Printed p. 281, Proposition 5.10 and Exercise 2 for the prime-field congruence. |
| [Finding](#finding) | [Hungerford U006](../literature/Hun74/Yin_U006.md#hun74-u006) | Squaring on finite splitting fields in characteristic two. |
| [Finding](#finding) | [Hungerford U005](../literature/Hun74/Yin_U005.md#main-proof-chain) | IV.6.11 for the coprime decomposition compared in v30, with integer reduction checked separately. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic divisor factorization and monic integrality for the cumulative unit. |
| [Finding](#finding) | [Conrad on irreducibility](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic Eisenstein criterion for the translated dyadic polynomial. |
| [Finding](#finding) | [Conrad on lifting](../literature/Con26e/Yin_U001.md#con26e-u001) | Strict derivative inequality in the dyadic completion and the simple-root specialization at odd primes. |
| [Finding](#finding) | [Milne](../literature/Mil96/Yin_U002.md#mil96-u002) | Quadratic local norms, real sign and global product with the second roots of unity present. |
| [Finding](#finding) | [OPP17 identity](../../literature/pdf/OPP17.pdf#page=1) | Journal edition and Jacobi sum on printed p. 227, (1). |
| [Finding](#finding) | [Character parameters](../../literature/pdf/OPP17.pdf#page=2) | Printed p. 228, (5)–(7) for odd \(p\). |
| [Finding](#finding) | [Complex comparison](../../literature/pdf/OPP17.pdf#page=4) | Printed p. 230, (12)–(13), exponential sign and primitive-product hypotheses. |
| [Finding](#finding) | [Prime-power formula](../../literature/pdf/OPP17.pdf#page=5) | Printed p. 231, (14) and Theorem 2.1, (20) for \(m=2,\ j=1\). |
| [Finding](#finding) | [Stationary residue](../../literature/pdf/OPP17.pdf#page=6) | Printed p. 232, (22) and the specialization to \(-k\bmod p\). |
| [Finding](#finding) | [Primitive twist](../../literature/pdf/OPP17.pdf#page=7) | Printed p. 233, Theorem 2.2 and the twist identity at the start of the proof. |
| [Finding](#finding) | [Nonunit twists](../../literature/pdf/OPP17.pdf#page=8) | Printed p. 234 through (27), prime and higher prime-power cases for comparison only. |
| [Finding](#finding) | [R1871](Yin_R_G1871_v1.md#finding) | Independent v25 check of (4), complete orders at all levels and projection, separate from J211. |
| [Finding](#finding) | [R1872](Yin_R_G1872_v1.md#finding) | Independent v26 review of the four factors, root sum and full preimages. |
| [Finding](#finding) | [R1875](Yin_R_G1875_v1.md#finding) | Independent v30 review of (3)–(8), conductor restriction and scope of (12). |
| [Finding](#finding) | [R1876](Yin_R_G1876_v1.md#finding) | Independent v29 review of scalar extension. |
| [Finding](#finding) | [R1878](Yin_R_G1878_v1.md#finding) | Independent v31 finding on the common shift as context only. |
| [Finding](#finding) | [R1869](Yin_R_G1869_v1.md#finding) | Independent v22 array and projection checks. |
| [Finding](#finding) | [R1863](Yin_R_G1863_v1.md#finding) | Independent v17 orientation and pairing checks, with the separate source qualification excluded. |
| [Finding](#finding) | [R1858](Yin_R_G1858_v1.md#finding) | Independent v12 review of the unit, square classes, fixed lift, signs and projection. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | Independent v11 checks of the common data, limsup condition and strict negation. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Independent v9 field, norm, generator and signature checks. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent C910 v16 rank and trace-coordinate checks. |
| [Finding](#finding) | [R1833](Yin_R_G1833_v1.md#finding) | Prior inspection of Hungerford III.2.25 for integer residues only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active assignment only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure, primitive normalization and completion limits. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adopted common objective only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and both alternatives, without a completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 2026-12-15 classification and full-observation requirements as context. |
| [Finding](#finding) | [Classification](../../strategies/Yin_S_G0020.md#classification) | Context of the finite signature question. |
| [Finding](#finding) | [Multiplier tests](../../strategies/Yin_S_G0020.md#multipliers) | Context for the two tests and common coset shift. |
| [Finding](#finding) | [Prime quotients](../../strategies/Yin_S_G0020.md#quotients) | Comparison with the general reduction only. |
| [Finding](#finding) | [Tower estimate](../../strategies/Yin_S_G0020.md#tower) | Separate arithmetic cost question. |
