---
author: Yin
---

# Exact orders, primitive characters and the seven dyadic signature tests

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T13:03 UTC I found all three parts of the [C933 v29 theorem](../../claims/Yin_C_G0933_v29.md#statement), the necessary identity (A), the polynomial equivalence (2) with its two limiting conclusions, and the [whole J212 computation](../../computations/programs/Yin_J_G0212/readme.md#statement) supported at their stated scopes.
I found no blocking mathematical defect or unresolved source premise.
Restriction and descent hold at arbitrary odd denominators under the specified hypotheses.
The completeness conclusion uses only the five specified primes, with arbitrary nonnegative exponents.
This finding makes no Claim or Task decision.

Yin is the human record author.
I worked in a separate Codex context outside development and repair of the proof and both programs, without collaborator dialogue, proponent reports or defenses.
I received the fixed locators, digests, Task context and requested checks.
I verified the four SHA-256 values below before inspecting the respective files.
After the applicable rules and Task materials, I read v29, the J212 README and both programs and ran the programs.
I then checked the mathematical inputs, independently recalculated the witnesses and checked the sources.
I formed my first findings before reading the prior project verdicts.
I then compared the selected dependency decisions, earlier findings and bindings with the actual inputs and checked the further interfaces below.
The mathematical input for v29 precedes any later decision append.
There was no local `mathematics/erratum.md`.

| Input | Lines | Bytes | SHA-256 |
| --- | ---: | ---: | --- |
| C933 v29 | 1–607 | 36995 | `8D0D872707029CEF093D4165937CC879DA5B0B42215504A943458972F471C1E2` |
| J212 README | 1–150 | 8200 | `7252D43750046F160A755B38BB9683E94EE9EFA1FA40C07C720383F7B33DF808` |
| J212 Python | 1–178 | 5647 | `74684F98F5679F7134DB7764B771DDD0A1C9DC048EB34CF8F60F5FB79C316496` |
| J212 JavaScript | 1–83 | 2637 | `1FBD9D1A157CE43C43C0888EA984592B04CDB42E9621FA0FD4794F1E2C6EEC62` |

### Arrays and exact orders

A nonzero residue has odd order greater than one, so no dyadic power makes its denominator vanish.
Inversion gives the same root array at \(b,N-b\), and squaring permutes its summands for binary labels.
The orbit indicators under sign and doubling therefore give binary matrices for both arrays.
The involution in \(W_N\) fixes scalar coefficients.
Expanding the finitely many label values in a binary basis of their span gives separate binary equations on the original tail.
Conversely a finite combination uses a common tail.
This verifies the scalar extension, including the use of binary injectivity over \(K\).

A largest differing cut detects unequal prefix sets on an open interval.
For roots, each inverse pair gives a distinct nonzero trace by its quadratic, and squaring permutes these traces.
Take \(N/4\) above both individual squarefree trace degrees.
Equality of the transformed arrays gives signatures equal up to a constant by v12 and v17.
For a nonsquare product the least odd exponent \(j\) gives order \(2j\le N-4\) at \(Z+1\) in v12, incompatible with either zero or the all-ones odd array of order \(N-2\).
A square product forces the two squarefree inputs to coincide.
These are the two injectivity results in v22, including empty sets.

The cumulative product of odd index \(n\) gives the bit \((n-1)/2+\lfloor nb/N\rfloor\) by v19, including its degree term.
The strict count on the angular half is \((n-1)/2-\lfloor nb/N\rfloor\), of the same parity since no sample is a cut.
Removing proper orders inductively therefore gives each complete pair.
Embedding preserves the actual roots and fractions.
The v22 pushforward theorem permits all odd primes, including common factors with the orders, and finite composition with identity images discarded.
Pushing by an odd representative of \(u^{-1}\) gives \(\tau_u\) on both coordinates.

For the Fourier transform, the sum at frequency zero cancels by inversion, and reindexing preserves the two invariances.
Summing powers over all residues gives \(\mathcal F_d^2 f(j)=d f(-j)=f(j)\).
On binary labels squaring the transform sends \(j\) to \(2j\), hence fixes the transform.
For (3) the \(d\) even integers in \((-d,d)\) are a complete residue system.
The representative \(A\) of \(-aN\) gives the even midpoint \((aN+A)/d\) at distance strictly below one from the unfolded cut.
For fixed \(d\) the distinct cuts separate from one another and the endpoints and center on a tail.
Reflection supplies both orientations, with zero difference at \(0,N/2\).
After substitution by \(Z^d\), the midpoint exponent becomes \(A\bmod N\) and its weight is \(E(A)=E(a)\) by sign and doubling.

Projection adds the two upper tests \(y<2\theta\) and \(1-y<2\theta\) for \(y=b/N\).
Their parity is the lower test at \(\|2\theta\|\), with no ties, so doubling invariance gives coherence.
In the resulting series at one, the difference polynomial is \(V_E\).
In v19 (12) the positive odd exponents in the class of \(A\) start at \(A+d\) and increase by \(2d\).
The root filter therefore gives the quotient as the sum of \(H_0(Z/\xi)\) weighted by \(V_E(\xi)\).
The term at \(\xi=1\) vanishes, and inversion changes the negative powers in the coefficient formula to the positive powers of \(x_{\mathcal F_d E,N}\).
Cancellation of \(Z^d+Z^{-d}\) is valid in the power series domain, even though multiplication by this element loses information in a finite quotient.
This verifies (3) for arbitrary labels, independently of any polynomial realization.

The multiplier of \(x^*\) has product one with its involute, giving both \(W_N^2=1\) and the inverse translation.
Thus (3) for \(E\) and for \(\mathcal F_dR\) gives the partner \((\mathcal F_d E,\mathcal F_d R)\).
For \(m=d/e\), the root at \(e\) is \(\zeta^m\).
Each pair above a nonzero reduced sign class contributes exactly one orientation to the chosen residue, while the zero fiber cancels in opposite pairs.
Consequently the folded pushforward is precisely the residue sum \(P_m\) and
\[
  \mathcal F_e P_m\mathcal F_d f(j)
     =\mathcal F_d^2 f(mj)=f(mj).
\]
The two partner swaps restore the coordinate order.
The residues \(mj\) have exactly the orders dividing \(e\), and subtraction of the already isolated proper orders works in increasing divisor order.
The restriction to \(e=1\) is zero.

### Descent from the units

For \(d=pe\) reduction on units is surjective, with \(p\) lifts if \(p\mid e\) and \(p-1\) otherwise.
The inducing functions therefore inherit both symmetries.
For the full preimage the sum over \(\gamma^p=\delta\) keeps the unique \(j\in[0,p-1]\) with \(p\mid b+jN\).
The surviving exponent is odd, strictly between zero and \(N\) after division by \(p\), and represents \(p^{-1}b\).
The coefficient is \(p=1\) in \(K\).
For a cut, the indicator of \(\|py\|<\theta\) toggles at each preimage and is false near \(1/2\) by oddness of \(p\).
These facts give respectively \([p]\) and \([p^{-1}]\) on the arrays for arbitrary inducing functions.
Thus (4) holds before any assumption that the lower defect vanishes.

When \(p\mid e\) every lift is primitive and the translation is invertible.
When \(p\nmid e\) the omitted lifts are exactly \(pi\) for \(i\in U_e\), carrying the values at \(pi\bmod e\).
They embed \(\tau_p\) of the lower data, giving (5) with this direction of translation.
Pushing the primitive part alone would give a zero multiplicity \(p-1\) in \(K\).
Each \(p^i\bmod e\) lifts to a unit at \(d\), so the translated primitive pair also solves (1).
There are only \(k=\operatorname{ord}_e(p)\) translations to consider on a common tail.
Iteration returns to the original lower data and gives (6), including \(k=1\).

The two upper root coefficients add with factor \((1+\delta^N)/(1+\delta^{2N})=1/(1+\delta^N)\).
The group quotient preserves \(B\), its inverse and the involution.
Together with folded doubling this gives coherent defects.
Successive squaring from \(3^2=9\) and exclusion of \(-1\bmod8\) give order \(N/4\) modulo signs.
Hence the quotients with \(\pi=1+[3]\) are the truncations of \(K[[\pi]]\) at degrees \(N/4\).
The element \(1+[p^{-k}]\) is nonzero in the inverse limit since the fixed positive integers \(p^k-1,p^k+1\) cannot be divisible by arbitrarily large powers of two.
The domain property kills the defect in the limit and therefore at every level of the tail.
No finite-level cancellation of a zero divisor is used.
Each intermediate inducing pair still factors through the final \(U_e\), so repeated prime removal proves the stated descent for every \(e>1\).

As a finite check I also used the binary field modulo \(X^{12}+X^6+X^4+X+1\), verifying that the powers of \(X\) exhaust the 4095 nonzero residues before returning to one.
I took \(\zeta_d=X^{4095/d}\) for the 19 divisors \(d\le315\) of 4095.
For all 102 nonzero sign-and-doubling orbits I evaluated the sums directly and checked Fourier inversion, (3) at \(N=32,128\) and all 728 orbit and divisor restrictions by \(\mathcal F_e P_m\mathcal F_d\).
For the unit orbits downstairs I checked the omitted fibers and both full preimage arrays at those levels in 12 cases with \(p\mid e\) and 66 with \(p\nmid e\), counting each level separately.
These finite checks test the orientations and do not supply the infinite descent.

### Minimality and the necessary identity

At a least incomplete divisor all proper components are complete, so the exact-order solution space \(M\) has nonzero quotient by the common constant pair \(z\).
Changing the primitive root reindexes the first coordinate without changing the array or completeness.
On a minimal nonzero invariant subspace over \(K\), each commuting operator has a nonzero invariant eigenspace and thus acts by a scalar.
The eigenvalues define a character trivial on \(-1,2\), of odd order since they belong to one finite field.
For a nontrivial character, \(\tau_u-1\) kills the error in \(Kz\) and acts on the chosen quotient vector by \(\chi(u)-1\ne0\).
Evaluation at one and both injectivities give \((\chi,c\chi)\) with \(c\ne0\).

For the trivial character the binary fixed-vector equations already have a nonzero binary solution by coefficient comparison.
Differences of its lift are \(\lambda(s)z\), with \(\lambda\) additive under multiplication since all translates fix \(z\).
A zero homomorphism would give constants, forced equal by comparison with \(z\) and injectivity.
Subtracting \(R(1)z\) gives the claimed pair with the fixed bit \(\epsilon=E(1)+R(1)\).
A proper factorization through \(U_e\) with \(e>1\) descends both coordinates and preserves nonconstancy by surjectivity.
A nonconstant scalar coordinate has a nonconstant binary coefficient, contradicting minimality in the binary problem.
Factorization through \(U_1\) is trivial.
This argument needs no semisimplicity.

For the direct test, coprime orders allow unbounded exponents giving \(N,N'\) with residues \(1,2\bmod d\) and both \(1\bmod t\).
The threshold is fixed for the pair.
In v22 (4) there are no poles since \((t,d)=1\).
The common \(\nu\)-terms cancel and \(s(\delta)+s(\delta^2)=H(\delta)\).
Filtering the powers \(4j+1\) gives the exponent \(t\) or \(-t\) according to its residue modulo four, with \(F(\delta)\) added to remove the identity.
Pairing the two orientations uses \(F(x)+F(x^{-1})=H(x)=H(x^{-1})\), leaving the root side of (A) once per pair.

In v22 (8) the inner counts cancel because \(4t\mid N'-N\).
For even \(b\), \(\lfloor b/d\rfloor\) has parity \(g_d(b)\), and \(Na/2,Na\) are even.
Thus the remaining count at \(N\) has parity \(V(Na)\), and the analogous one at \(N'\) has parity \(V(2a)\).
The degree term sums to zero by the doubling permutation with the given weights.
The remaining coefficient is \(\lfloor ta/d\rfloor\bmod2=g_d(ta)+g_d(a)\), invariant under sign.
For arbitrary positive odd \(t\) prime to \(d\), v26 (10) allows \(4v=1,4w=2\bmod d\) independently.
Here \(e(j/d)=g_d(2j)\) in the notation of v26, so \(\gamma(j/d)=V(4j)\), giving exactly the same identity.
The case \(t=1\) has both sides zero.
Binary coefficient comparison extends (A) to the scalar space.

### Five primes and the coefficient calculation

For \(p=1+2^j\) in the list, \(2^j=-1\bmod p\) and \(2j\) is a power of two, forcing order \(2j\).
The identity \(2^{2j}-1=p(p-2)\) gives depth one.
At depth \(b\ge1\) the binomial linear term for a \(p\)-th power has depth \(b+1\) and the higher terms have depth at least \(\min(2b+1,pb)>b+1\).
An exponent prime to \(p\) preserves the depth.
Thus (7) holds also at three, and the least common multiple of the local orders contains the full odd part of the unit group order.
This excludes the odd character.
The additive homomorphism kills each odd reduction kernel, forcing squarefree \(d\) by primitivity.
Each prime must contribute its nonzero local homomorphism, uniquely determined by the two cosets of the squares.
The sign condition removes three and the value at two then removes five.
I checked the three square roots of two specified in v29.
This leaves exactly seven nonempty subsets, irrespective of the original exponents.
The denominator one has only the zero pair.

At each remaining prime the complete Fourier sum is the unit indicator.
The weighted sum at a multiple of that prime is zero since \((p-1)/2\) is even.
Elsewhere multiplication by the argument changes the weighted sum by the local nonsquare bit.
Squaring fixes its value at one.
Factoring with the Chinese remainder idempotents gives (9), including simultaneous vanishing at nonunits and the possible bit \(\kappa\) for any primitive root.

For \(d\equiv1\bmod4\) halving the two parities of the representative gives \(V(j)=\lfloor\rho_d(j)/2\rfloor\bmod2\).
The pattern \(0,0,1,1\) gives neighbor sum one at nonzero residues, including \(d-1\), and zero at zero.
It gives \(L(1)=0\) by evenness and \(L(\xi)=H(\xi)\) at each other \(d\)-th root.
Since \(t\) is a unit the cyclic product times \(X^t+X^{-t}\) is \(L\), and \(C_0=0\) by sign cancellation.
Taking \(z=(2k-1)t\) in the coefficient equation accumulates all the increments through \(k\), including those at nonunits.
The square contributes \(V(z/2)\).
The coefficients satisfy \(T_z=T_{-z}\) and \(T_0=0\), so opposite exponents together supply the full transform against the half sum in (11).
This counts each pair once in characteristic two.
Multiplication by \(2t\) permutes sign pairs, allowing \(z=2kt\) on the root side.
The angular index remains \(k\), giving precisely (12) and (13).

### Independent verification of J212

I read both programs in full and ran the following commands at the repository root with Python 3.13.15 and Node.js 22.22.2.

```text
python -B mathematics/computations/programs/Yin_J_G0212/verify.py
node mathematics/computations/programs/Yin_J_G0212/direct.mjs
```

Both exited successfully and produced the seven rows in the README and v29.
The Python checks include trial division through each integer square root, first return of powers of two, all 31 nonempty prime subsets, both vanishing conditions and comparison of the exact surviving set with the supplied rows.
Taking the minimum of the two integer upper bounds and \(h_d\) ends each block at the last unchanged pair of quotients.
Inside it the prefix increments alternate, so four sum to zero.
Both weights repeat after four steps and the final prefix uses precisely the residual length modulo four.
The count starts at the first \(bm\) with \(m\ge\lceil k_0/b\rceil\) and \(m\equiv bk_0\bmod4\), since \(b^2\equiv1\bmod4\).
The signed divisor count selects units and its reduction modulo two cancels every nonunit also in the extended character sum.
For \(p\nmid b\) the step \(4b\) permutes residues over a period of even character weight, justifying the inverse-step offset, reduced length and two-period table.
For \(p\mid b\) the local extension vanishes.
The twist \(\lambda(2t)\) is added with the unit count parity.
The direct small convolutions at 17 and 257 use the original index.

In JavaScript the verified full cycles of three give exponent parity for nonsquares, with the sentinel only at zero.
The loop visits exactly \(1\le k\le h_d\) and updates \(S_k\) before skipping a nonunit.
It looks up the two label arguments separately and uses modular halving and residue parities.
All products are bounded by \(2^{35}\), strictly within exact binary64 integer range, with positive remainders or zero, exact halving and only bits in the bitwise updates.
Both implementations check the half-unit counts and compare computed values to the embedded expectations.

I independently recalculated the four sums for **every** row in memory with Python integers, without either program's prefix recursion, twist or divisor sieve.
I used the original half indices \(1\le z\le h_d\) in (11) and computed
\[
  T_z=V(z/2)+\sum_{j=0}^{d-1}V(j)V(z-tj).
\]
For \(w=0,\ldots,t\) I intersected \(0\le j<d\) with
\[
  \left\lfloor\frac{z+(w-1)d}{t}\right\rfloor<j
       \le\left\lfloor\frac{z+wd}{t}\right\rfloor .
\]
These disjoint ranges give \(0\le z-tj+wd<d\).
Within each range I counted each residue of \(j\bmod4\) with its exact multiplicity.

I needed only the first \(\min(8t,h_d)\) coefficients.
Indeed when \(1\le z\le h_d-8t\), substitute \(j+8\bmod d\) for the summation index at \(z+8t\).
Only \(j=d-i\) for \(1\le i\le8\) can change the first factor.
The difference terms \((V(8-i)+V(d-i))V(z+it)\) cancel in pairs \(i,i+4\) since all arguments stay in the representative range.
The halved representative shifts by \(4t\), preserving its bit.
This proves the period on the required interval.

I formed local bits by modular powers with exponent \((p-1)/2\), verifying the residues giving one against the enumerated nonzero squares and checking the other nonzero outputs were minus one.
In blocks of at most \(2^{20}\) consecutive indices I masked out multiples of each prime and added the local bits by XOR.
For the angular weight I intersected the repeating \(V(z)+V(2z)\) with the intervals of odd \(\lfloor tz/d\rfloor\).
I counted set bits in each masked weight and in its intersection with the character, reducing totals modulo two.
The independent counts and parities were as follows.

| \(d\) | \(t\) | \(\operatorname{ord}_t2\) | \(\operatorname{ord}_d2\) | Unit pairs | \(P\) | \(Q\) | \(P_1\) | \(Q_1\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 17 | 7 | 3 | 8 | 8 | 1 | 0 | 0 | 0 |
| 257 | 23 | 11 | 16 | 128 | 0 | 1 | 0 | 0 |
| 4369 | 47 | 23 | 16 | 2048 | 0 | 1 | 0 | 0 |
| 65537 | 47 | 23 | 32 | 32768 | 1 | 0 | 0 | 0 |
| 1114129 | 23 | 11 | 32 | 524288 | 0 | 1 | 0 | 0 |
| 16843009 | 49 | 21 | 32 | 8388608 | 0 | 1 | 0 | 0 |
| 286331153 | 73 | 9 | 32 | 134217728 | 1 | 0 | 0 | 0 |

All auxiliary indices are odd and prime to the indicated denominator, and their orders of two are coprime to the respective denominator orders, including at \(49\).
In each row \(P_1=Q_1=0\) and \(P\ne Q\), so neither the orientation bit nor either angular constant can restore (13).
The minimal-order reduction is what extends these finite exclusions to arbitrary powers of the five primes.

### Polynomial consequence and dependency checks

In the v12 transform the odd coefficients are read once per sign pair.
The Euler derivative kills the monomial correction and even multiplicities, and inversion gives exactly \(x_{R,N}\).
The coefficient of \(B\) at \([3b]\) is \(1+S_N(1,b)\), so the inverse exponents in \(W_N\) reproduce (A) of v12 with \(w_N=\eta_N(q)+g\mathbf1\).
The augmentation of \(B\) is one, making the group division valid.
I checked the underlying normalization at half-conductor \(N/2\), including \(N=8\).
The Eisenstein translate has constant two, the translated basis powers have distinct valuation fractions, and conjugation fixes the integral trace subring.
This gives real degree \(D_N=N/4\) and a unique dyadic place.
The relative norm of each orbit unit is the negative lower unit.
The base product is \(-1\), so the odd-weight signature row and its translates form a basis.
At odd places the symbol of a unit against an element of even valuation is trivial by the norm test.
The global product formula thus recovers the real signs for the required global representatives.

The two classes \(\pm1\bmod4O\) above the square identity modulo eight have \(2^{D_N}\) lifts each.
The rational unit \(5\) has norm \(5^{D_N}\ne1\) in \(1+4\mathbb Z_2\).
A norm of least positive depth there survives modulo signed squares, so the \(D_N\) independent unit classes exhaust the image for norm a sign.
In the fixed lift the paired cross terms of the squared-root polynomial give the gain of one digit even with repeated roots.
The fourth-power comparison gives depth at least \(3-\ell/D_N>2\), enough for the square test.
Evaluation of the fixed reciprocal identity at \(1\) and then at \(i\) gives \(R(0)^2=1\) in v12 notation, so the signed norm recursion ends at a sign.
Reduction one level higher and norm descent combine the two exponents over each class and give the degree correction above.
For the cumulative unit the sign formula extends to unrestricted auxiliary index without applying the general lift comparison out of its degree range.

For the bounded direction the disjoint pairs of lifted gaps and the extra central gap give monotonicity and hence stabilization.
The v17 rationality conclusion applies to precisely these coherent labels.
I checked the common period in the level, the rounded carry, the identical futures with distinct pasts, and the order of quantifiers in the limiting identity.
For fixed window length the paired reductions are eventually exact at each fixed test modulus, and projection from twice that modulus kills a constant error.
After clearing denominators the exponents separate in a finite quotient.
The common congruence uses a finite list of slopes independent of window length, permitting both the infinite progression argument and the growing finite interval exclusion.
No analytic interchange of geometric expansions is required.

This supplies the rational-label premise of v19.
There the larger conductor can be chosen separately for each lower level and auxiliary power.
The periodic pairing cancels the carry endpoints, and the translated tests determine the difference up to a constant killed by projection.
The replacement numerators have absolute value below the common odd denominator, so the even midpoints and the actual cuts have the same strict odd samples.
The resulting fixed cuts are permuted by doubling.
For v22 the lift argument includes primes common to the denominators.
The exclusions of poles precede the root sums, and folded prefix ties contribute only to the common periodic error.
Its period is independent of the lower level, so the translate annihilator projects to zero on every fixed level.
For v24, when one maximum \(p\)-exponent exceeds the other positive one, multipliers fixing the first set permute the second through all \(p\) oriented preimages of the chosen nonzero image.
The odd fiber survives and gives the contradiction by induction.
The reverse uniqueness gives the opposite divisibility.
Thus the actual least common denominator is \(d_R\), including prime powers.
In v26 the auxiliary even levels include all odd indices, and exchange of the two lifts by \(1+L\bmod 2L\) gives the independent residue choices for (10).
The preimage calculations used for descent are separate array identities.

Consequently bounded variation supplies a pair at \(d_R\).
Completeness puts each inverse pair of a given exact order in the same multiplicity parity class.
The quadratic at a nonzero trace has two simple roots, and distinct inverse pairs have distinct traces.
The factors \(\overline H_n\) are squarefree, disjoint and prime to \(X\) for the stated odd \(n>1\).
Removing precisely the orders of odd parity leaves a square over \(\mathbb F_2\).
Conversely these complete factors have distinct simple nondyadic cut angles.
Each eventually contributes its degree in changes, counted without a closing comparison.
An unbounded nondecreasing count tends to infinity.
The constant \(q=1\), pure \(X\)-powers and an empty parity set all give zero changes, with \(d_R=1\) in the empty case.

### Source completeness and limits

I matched the mathematical prefixes of C933 v9, v11, v12, v17, v19, v22, v24, v26 and C910 v16 against the digests of the respective findings below and checked their relationships and applicable bindings.
For C917 v42 and v49 the 12017-byte and 23320-byte prefixes match R1571 and R1573.
R1565 concerns an earlier candidate.
For v50 replacing the opening of line 281 through the comma by “Along any unbounded sequence satisfying (I)” in memory as in R1853 reproduced the 17629-byte R1574 digest.
The change is outside the local count.
I checked the contraction and valuation passages directly against the two R562 findings.
No earlier verdict supplies the new restriction, descent or seven exclusions.

I accept the scoped source statements below for their checked hypotheses.
I read Hungerford's III.2.25 on printed p. 131 directly.
Over the integers the ideals for distinct prime powers are comaximal, as are the two order moduli in the direct test, and the ring has an identity.
I used the recorded Frobenius and cyclotomic checks, with odd-order separability in characteristic two.
The local square tests use the strict inequality in the actual completions and the quadratic product formula requires only the second roots of unity.
The odd-prime binomial calculation meets the depth condition \(b>1/(p-1)\) even at three.
I reused the field, unit and lifting comparisons only at the cited scopes.

I checked the algebraically closed field convention and Corollary 2.3.12 with its argument in the Etingof et al. author version.
It applies to the commutative algebra of translations on the finite-dimensional quotient and serves as attribution for the direct eigenspace proof.
I checked Theorem 1 in the AR10 preprint and the [published text on p. 1832](https://www.numdam.org/article/AIF_2010__60_5_1831_0.pdf#page=3).
It assumes odd characteristic and distinct reduced characters, so it supplies no inference here.
I confirmed the omission of \(n!\) in the coefficient display on p. 5 of the Vat06 author version.
The v17 decision records the qualification, and the finite reduction proof does not depend on that display.
I found no further source issue for v29.
This was a mathematical and computational review without a proof assistant or an audit of entire external works.

The two alternatives at a minimal divisor give a necessary disjunction in general.
Identity (A) is necessary and carries no sufficiency assertion.
A failure of completeness requires an actual incomplete solution on a dyadic tail.
For the fixed monic reciprocal input of v11, the full \(Q_1(t_N)\) retains rank \(g\) because the trace change is triangular and \(D_N>g\).
The control bit \(Q_1\) in (12), the residue polynomial and the signatures supply no such recovery argument.
No lower bound for ideal cost follows.
The exact negation of v11 (6) requires for each \(\varepsilon>0\) fixed \(g,q,f_0\) and one admissible sequence with \(\log\mathrm N J_N<\varepsilon D_N\) throughout a sufficiently large dyadic tail.
The data can depend on \(\varepsilon\), and using the tail bound at \(\varepsilon/2\) gives the strict limsup inequality at \(\varepsilon\).
This does not produce integer polynomials with positive total log Mahler measures tending to zero.
Neither alternative of the unrestricted Task is settled.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v29](../../claims/Yin_C_G0933_v29.md) | Whole identified working file, including the introductory scope. |
| [Finding](#finding) | [Theorem and polynomial consequence](../../claims/Yin_C_G0933_v29.md#statement) | All conventions, thresholds, three assertions, (1), (2), limiting count and divergence. |
| [Finding](#finding) | [Scalar extension](../../claims/Yin_C_G0933_v29.md#linear) | Coefficient comparison, both injectivities, complete pairs, embeddings and translates. |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_G0933_v29.md#restriction) | Fourier invariances, (3), reflected gaps, series cancellation, partner exchange, pushforward and isolation of exact orders. |
| [Finding](#finding) | [Prime descent](../../claims/Yin_C_G0933_v29.md#descent) | Both array identities, primitive and omitted lifts, translations, (4)–(6), the inverse limit and iteration. |
| [Finding](#finding) | [Minimal divisor](../../claims/Yin_C_G0933_v29.md#characters) | Quotient, characters, both lifts, fixed binary vectors and primitivity. |
| [Finding](#finding) | [Necessary identity](../../claims/Yin_C_G0933_v29.md#test) | Every term in (A), both derivations, pole and tie exclusions, scalar extension and all allowed test indices. |
| [Finding](#finding) | [Five primes](../../claims/Yin_C_G0933_v29.md#family) | Primality, exact valuation and order (7), both character types, local restrictions in (8) and all exponents. |
| [Finding](#finding) | [Binary evaluation](../../claims/Yin_C_G0933_v29.md#coefficients) | Seven squarefree domains, unit support and the convention of one member per sign pair. |
| [Finding](#finding) | [Primitive root](../../claims/Yin_C_G0933_v29.md#orientation) | Local complete and weighted sums, nonunits and the orientation bit in (9). |
| [Finding](#finding) | [Cyclic product](../../claims/Yin_C_G0933_v29.md#recurrence) | Neighbors, endpoints, (10), inclusion of nonunit increments, halving and (11). |
| [Finding](#finding) | [Seven witnesses](../../claims/Yin_C_G0933_v29.md#witnesses) | All rows, (12)–(13), both control bits, contradiction, both directions of (2) and all degenerate and limiting cases. |
| [Finding](#finding) | [Inputs and comparisons](../../claims/Yin_C_G0933_v29.md#inputs) | Selected versions, prior evidence, exact uses, attribution and external comparison. |
| [Finding](#finding) | [Limitations](../../claims/Yin_C_G0933_v29.md#scope) | General alternatives, full arithmetic observation, ideal estimate, precise negation and Task boundary. |
| [Finding](#finding) | [J212](../../computations/programs/Yin_J_G0212/readme.md) | Whole fixed README and compatibility of the statements and executable inputs. |
| [Finding](#finding) | [Finite question](../../computations/programs/Yin_J_G0212/readme.md#statement) | All nonempty subsets, character restrictions, auxiliary orders and scope. |
| [Finding](#finding) | [Program inventory](../../computations/programs/Yin_J_G0212/readme.md#programs) | Both self-contained implementations and embedded inputs. |
| [Finding](#finding) | [Reproduction](../../computations/programs/Yin_J_G0212/readme.md#run) | Both root commands, versions, execution and standard output. |
| [Finding](#finding) | [Four sums](../../computations/programs/Yin_J_G0212/readme.md#arithmetic) | Order of prefix update, original and permuted indices and unit restriction. |
| [Finding](#finding) | [Blocks](../../computations/programs/Yin_J_G0212/readme.md#blocks) | Both strict quotient bounds, periods, partial blocks and final prefix. |
| [Finding](#finding) | [Progressions](../../computations/programs/Yin_J_G0212/readme.md#progressions) | Divisor signs, offsets, two-period sums, twist, counts and small convolutions. |
| [Finding](#finding) | [Full scan](../../computations/programs/Yin_J_G0212/readme.md#scan) | Generator test, nonunit sentinel, modular halving and integer range. |
| [Finding](#finding) | [Results](../../computations/programs/Yin_J_G0212/readme.md#outcome) | Reproduced every bit and order independently for the seven specified pairs. |
| [Finding](#finding) | [Python verifier](../../computations/programs/Yin_J_G0212/verify.py) | All 178 lines, prime and order checks, exact subset coverage, arithmetic, controls and execution. |
| [Finding](#finding) | [JavaScript verifier](../../computations/programs/Yin_J_G0212/direct.mjs) | All 83 lines, local cycles, each full half interval, exact integer operations, coverage and execution. |
| [Finding](#finding) | [v26 theorem](../../claims/Yin_C_G0933_v26.md#statement) | Arbitrary common odd denominator and full dyadic premise. |
| [Finding](#finding) | [v26 lifts](../../claims/Yin_C_G0933_v26.md#extensions) | All odd preimages, including common factors with the denominator. |
| [Finding](#finding) | [v26 arrays](../../claims/Yin_C_G0933_v26.md#arrays) | All odd indices of even moduli and the auxiliary pairings. |
| [Finding](#finding) | [v26 products](../../claims/Yin_C_G0933_v26.md#products) | Opposite translations, full root filter and projections. |
| [Finding](#finding) | [v26 periodicity](../../claims/Yin_C_G0933_v26.md#periodic) | Congruence hypotheses, geometric filter and strict prefix cancellation. |
| [Finding](#finding) | [v26 independent residues](../../claims/Yin_C_G0933_v26.md#separation) | Arbitrary test index, matching powers, common period and exchanged fibers. |
| [Finding](#finding) | [v26 (10)](../../claims/Yin_C_G0933_v26.md#bilinear) | Independent residues \(4v=1,4w=2\bmod d\) and extension of (A) to all odd units. |
| [Finding](#finding) | [v26 preimages](../../claims/Yin_C_G0933_v26.md#preimages) | Two separate array identities before assuming a lower solution. |
| [Finding](#finding) | [v26 selection](../../claims/Yin_C_G0933_v26.md#decision-four-independent-multipliers) | Inspected decision and R1872 at those interfaces. |
| [Finding](#finding) | [v24 dichotomy](../../claims/Yin_C_G0933_v24.md#statement) | Bounded case of (1), exact least common multiple and empty case. |
| [Finding](#finding) | [v24 induction](../../claims/Yin_C_G0933_v24.md#denominators) | Oriented fibers, survival by odd size and both divisibilities. |
| [Finding](#finding) | [v24 (5)–(6)](../../claims/Yin_C_G0933_v24.md#correspondence) | Closure, uniqueness, fixed cuts, exact denominator and folding under projection. |
| [Finding](#finding) | [v24 selection](../../claims/Yin_C_G0933_v24.md#decision-exact-odd-denominators) | Inspected denominator and projection evidence with R1870. |
| [Finding](#finding) | [v22 arrays](../../claims/Yin_C_G0933_v22.md#statement) | Both sets, reflected representatives, stability, parity and discarded identities. |
| [Finding](#finding) | [v22 theorem](../../claims/Yin_C_G0933_v22.md#pushforward) | Every odd prime, no coprimality condition, finite composition and translation. |
| [Finding](#finding) | [v22 pairing](../../claims/Yin_C_G0933_v22.md#proof) | Common tail and all odd auxiliary products with degree correction. |
| [Finding](#finding) | [v22 valuations](../../claims/Yin_C_G0933_v22.md#lifts) | Binomial depth at odd primes, conductor choices and common period. |
| [Finding](#finding) | [v22 (4)–(6)](../../claims/Yin_C_G0933_v22.md#residues) | Geometric pairing, root filter, exponent signs and exclusions. |
| [Finding](#finding) | [v22 poles](../../claims/Yin_C_G0933_v22.md#poles) | Regular differences, periodic Laurent coefficients and identity cancellation. |
| [Finding](#finding) | [v22 (8)–(11)](../../claims/Yin_C_G0933_v22.md#angles) | Prefix counts, endpoints, lift sums and folded images. |
| [Finding](#finding) | [v22 translations](../../claims/Yin_C_G0933_v22.md#translates) | Uniform period, group quotient, coherent defects and annihilator argument. |
| [Finding](#finding) | [v22 uniqueness](../../claims/Yin_C_G0933_v22.md#radical) | Both recoveries on a common tail, squarefree traces and empty cases. |
| [Finding](#finding) | [v22 selection](../../claims/Yin_C_G0933_v22.md#decision-odd-prime-pushforward) | Inspected pushforward, recovery and pairing evidence with R1869. |
| [Finding](#finding) | [v19 conditional theorem](../../claims/Yin_C_G0933_v19.md#statement) | Rationality premise, fixed cuts, folded doubling and exact tail equation. |
| [Finding](#finding) | [v19 pairing](../../claims/Yin_C_G0933_v19.md#proof) | Unrestricted odd cumulative index, degree bit and (3)–(4). |
| [Finding](#finding) | [v19 indices](../../claims/Yin_C_G0933_v19.md#indices) | Auxiliary powers and permissible order of conductor choices. |
| [Finding](#finding) | [v19 carries](../../claims/Yin_C_G0933_v19.md#carries) | Period sums, negative residues, both carry endpoints and (8). |
| [Finding](#finding) | [v19 prefixes](../../claims/Yin_C_G0933_v19.md#prefixes) | Initial bit, folded coherence and unfolded prefix equality. |
| [Finding](#finding) | [v19 comparison](../../claims/Yin_C_G0933_v19.md#comparison) | Strict prefix ranges at both levels and (9)–(10). |
| [Finding](#finding) | [v19 translates](../../claims/Yin_C_G0933_v19.md#translates) | Translated basis, constant removal and recovery of the original labels. |
| [Finding](#finding) | [v19 samples](../../claims/Yin_C_G0933_v19.md#cuts) | Even midpoint distance, strict samples and uniqueness. |
| [Finding](#finding) | [v19 (11)–(12)](../../claims/Yin_C_G0933_v19.md#orbits) | Complete even representatives, substitution, root filter and cancellation in the series ring. |
| [Finding](#finding) | [v19 selection](../../claims/Yin_C_G0933_v19.md#decision-frobenius-stable-angular-cuts) | Inspected conditional scope and R1865. |
| [Finding](#finding) | [v17 rationality](../../claims/Yin_C_G0933_v17.md#statement) | The implication from bounded changes to rational nonzero coherent labels up to sign, including the empty set. |
| [Finding](#finding) | [v17 jumps](../../claims/Yin_C_G0933_v17.md#proof) | Cofinal reduction and the doubled gap count. |
| [Finding](#finding) | [v17 (3)–(5)](../../claims/Yin_C_G0933_v17.md#pairing) | Multiplier, inverse action, isometry and the more limited auxiliary indices in (4). |
| [Finding](#finding) | [v17 period](../../claims/Yin_C_G0933_v17.md#periodic) | Moving endpoints and one period independent of test modulus. |
| [Finding](#finding) | [v17 prefixes](../../claims/Yin_C_G0933_v17.md#prefixes) | Reflection, constant cancellation and (8). |
| [Finding](#finding) | [v17 tails](../../claims/Yin_C_G0933_v17.md#tails) | Rounding, carry at the endpoint and coherent reductions in (9). |
| [Finding](#finding) | [v17 windows](../../claims/Yin_C_G0933_v17.md#digits) | Phase, equal futures, unequal pasts and binary ambiguity. |
| [Finding](#finding) | [v17 (10)](../../claims/Yin_C_G0933_v17.md#limits-of-windows) | Fixed window and test modulus, constant removal by projection and the series identity. |
| [Finding](#finding) | [v17 independence](../../claims/Yin_C_G0933_v17.md#independence) | Finite separation, cleared denominators, ordered expansions and the Vat06 qualification. |
| [Finding](#finding) | [v17 (11)–(12)](../../claims/Yin_C_G0933_v17.md#congruences) | Simultaneous stabilization and a modulus independent of window length. |
| [Finding](#finding) | [v17 odd cardinality](../../claims/Yin_C_G0933_v17.md#odd-groups) | Maximal slope, isolated intersections and choice of direction. |
| [Finding](#finding) | [v17 even cardinality](../../claims/Yin_C_G0933_v17.md#even-groups) | Maximal rational ratio, growing interval and survival of a term. |
| [Finding](#finding) | [v17 selection](../../claims/Yin_C_G0933_v17.md#decision-rational-jump-labels) | R1863 and the explicit exclusion of the misprinted coefficient convention. |
| [Finding](#finding) | [v12 conventions](../../claims/Yin_C_G0933_v12.md#statement) | Angular order, no closing comparison, degree range and \(\eta_N(1)=0\). |
| [Finding](#finding) | [v12 transform](../../claims/Yin_C_G0933_v12.md#transform) | Two algebras, coefficient and projection conventions, (A), (B), (1) and (2). |
| [Finding](#finding) | [v12 coefficients](../../claims/Yin_C_G0933_v12.md#coefficients) | Odd logarithmic derivative, multiplicities, special denominator, augmentation and cyclic algebra. |
| [Finding](#finding) | [v12 square classes](../../claims/Yin_C_G0933_v12.md#local) | Product formula, independent unit images and signed norm count for (6). |
| [Finding](#finding) | [v12 lift](../../claims/Yin_C_G0933_v12.md#lift) | Power contraction, depth, fixed norm and the sign of the monomial factor. |
| [Finding](#finding) | [v12 recovery](../../claims/Yin_C_G0933_v12.md#proof) | One higher level, norm before reduction, convolution orientation and degree term. |
| [Finding](#finding) | [v12 (2)](../../claims/Yin_C_G0933_v12.md#injectivity) | Individual degree bounds, product order and both constant arrays. |
| [Finding](#finding) | [v12 exact orders](../../claims/Yin_C_G0933_v12.md#complete) | Cumulative signs, squarefree trace partition, fixed unit and eventual jump count. |
| [Finding](#finding) | [v12 quotient](../../claims/Yin_C_G0933_v12.md#projection) | Reflection, group division and the normalized signature. |
| [Finding](#finding) | [v12 changes](../../claims/Yin_C_G0933_v12.md#variation) | Gap pairing, central gap, monotonicity and coherent labels. |
| [Finding](#finding) | [v12 selection](../../claims/Yin_C_G0933_v12.md#decision-binary-signature-transform) | Inspected transform evidence with R1858, independently of J209. |
| [Finding](#finding) | [v11 setup](../../claims/Yin_C_G0933_v11.md#statement) | Dyadic fields, angular characters, parity and absolute norm conventions. |
| [Finding](#finding) | [v11 sign data](../../claims/Yin_C_G0933_v11.md#signs) | Fourth-power lift in (1), degree restriction and fixed real data. |
| [Finding](#finding) | [v11 admissibility](../../claims/Yin_C_G0933_v11.md#chains) | All three conditions on one tail, with fixed data and all projected levels. |
| [Finding](#finding) | [v11 (6)](../../claims/Yin_C_G0933_v11.md#criterion) | Uniform limsup bound as an open sufficient condition. |
| [Finding](#finding) | [v11 negation](../../claims/Yin_C_G0933_v11.md#implications) | Strict eventual bounds and the half-threshold converse. |
| [Finding](#finding) | [v11 observation](../../claims/Yin_C_G0933_v11.md#scope) | Full trace value and the limits of residue and sign information. |
| [Finding](#finding) | [v11 selection](../../claims/Yin_C_G0933_v11.md#decision-compatible-ideal-towers) | Definition and scope evidence with R1855. |
| [Finding](#finding) | [v9 field](../../claims/Yin_C_G0933_v9.md#statement) | Real degree, angular order, units and signature matrix. |
| [Finding](#finding) | [v9 (6)](../../claims/Yin_C_G0933_v9.md#proof) | Norm sign, cyclic generator and signature basis. |
| [Finding](#finding) | [v9 local test](../../claims/Yin_C_G0933_v9.md#symbols) | Norm criterion for a unit at odd places and real signs. |
| [Finding](#finding) | [v9 selection](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Field and sign interfaces only, with R1848. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Denominator obstruction under the indicated polynomial hypotheses. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational coordinates and rank on the \(g\) free coefficients. |
| [Finding](#finding) | [Exact rank](../../claims/Yin_C_G0910_v16.md#rank) | Triangular trace change and one primitive orbit, with no prefix. |
| [Finding](#finding) | [Rank selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Observation and rank interfaces with R1668. |
| [Finding](#finding) | [C917 v42](../../claims/Yin_C_G0917_v42.md#field) | Half-conductor, power basis, valuations and ramification. |
| [Finding](#finding) | [C917 v49](../../claims/Yin_C_G0917_v49.md#field) | Real integral basis by conjugation down to half-conductor four. |
| [Finding](#finding) | [C917 v50](../../claims/Yin_C_G0917_v50.md#local) | Local square count and signed norm image only. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | One-digit gain and fixed lift at two with multiplicities. |
| [Finding](#finding) | [C345 v876](../../claims/Yin_C_G0345_v876.md#primary) | Odd-prime binomial valuation with base two. |
| [Finding](#finding) | [Hun74 U006](../literature/Hun74/Yin_U006.md#hun74-u006) | Chapter V, §5, pp. 279–281, finite extensions and arithmetic Frobenius. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Divisor factorization on p. 3 and integrality by Theorem 7 on p. 6. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic Eisenstein criterion in Theorem 4.1 at two. |
| [Finding](#finding) | [Con26e U001](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1 for strict square lifting at two and simple roots at odd places. |
| [Finding](#finding) | [Mil96 U002](../literature/Mil96/Yin_U002.md#mil96-u002) | Version 4.03, III Theorem 4.4 and Remark 4.8, V Example 5.4, quadratic norm and product formulas. |
| [Finding](#finding) | [PM26 edition](../literature/PM26/readme.md#edition) | Hexagon 2612.02055v1 for the local valuation comparison inspected in R1869. |
| [Finding](#finding) | [Hun74 III.2.25](../../literature/pdf/Hun74.pdf#page=157) | Printed p. 131, Chinese remainder theorem for pairwise comaximal ideals of the integers. |
| [Finding](#finding) | [EGHLSVY11 field](../../literature/pdf/EGHLSVY11--author.pdf#page=16) | Section 2.2, p. 8, algebraically closed fields including characteristic two. |
| [Finding](#finding) | [EGHLSVY11 corollary](../../literature/pdf/EGHLSVY11--author.pdf#page=20) | Corollary 2.3.12 and proof on pp. 12–13 for attribution only. |
| [Finding](#finding) | [EGHLSVY11 proof end](../../literature/pdf/EGHLSVY11--author.pdf#page=21) | Scalar action on every subspace and dimension one. |
| [Finding](#finding) | [AR10 preprint](../../literature/pdf/AR10--arxiv-v1.pdf#page=2) | Section 1, Theorem 1, setting on pp. 1–2 and exclusion of characteristic two. |
| [Finding](#finding) | [Vat06 comparison](../../literature/pdf/Vat06--author.pdf#page=5) | Display following Lemma 2.3.1 and scope of R1863. |
| [Finding](#finding) | [Bibliographic entries](../../literature/references.bib) | Cited source identities and the [AR10 published comparison](https://www.numdam.org/article/AIF_2010__60_5_1831_0.pdf#page=3), §1, Theorem 1, p. 1832. |
| [Finding](#finding) | [R1872](Yin_R_G1872_v1.md#finding) | v26 arbitrary moduli, independent residues, (10) and the two preimage actions. |
| [Finding](#finding) | [R1870](Yin_R_G1870_v1.md#finding) | v24 oriented fibers, two inductions, fixed cuts, exact denominator and projection. |
| [Finding](#finding) | [R1869](Yin_R_G1869_v1.md#finding) | v22 pushforward at every odd prime, both recoveries, pairing and PM26 and Nat26 comparisons. |
| [Finding](#finding) | [R1865](Yin_R_G1865_v1.md#finding) | v19 conditional proof, arbitrary auxiliary degree, exact cuts and orbit identity. |
| [Finding](#finding) | [R1863](Yin_R_G1863_v1.md#finding) | v17 rationality, isometry, order of limits and Vat06 qualification. |
| [Finding](#finding) | [R1858](Yin_R_G1858_v1.md#finding) | v12 transform, local units, complete products, injectivity, projection, variation and source scope. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | v11 fixed data, admissible sequences, full observation and negation. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | v9 field, units, generator and local signs. |
| [Finding](#finding) | [R1833](Yin_R_G1833_v1.md#finding) | Hungerford III.2.25 for simultaneous prime-power coordinates only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Rational observation rank and trace coordinates. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Earlier v42 field comparison with Milne, Algebraic Number Theory, v3.08, Propositions 3.53 and 6.2. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | Identification of the current v42 mathematical text and the dyadic field calculation. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | v49 real integral basis and smallest half-conductor. |
| [Finding](#finding) | [R1574](Yin_R_G1574_v1.md#finding) | v50 unchanged square count and signed norm quotient. |
| [Finding](#finding) | [R1853](Yin_R_G1853_v1.md#finding) | Identification of the separate v50 line 281 change. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Coefficient contraction with arbitrary multiplicities. |
| [Finding](#finding) | [R562 v1024](Yin_R_G0562_v1024.md#finding) | Odd-prime valuation in the primary period argument. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected scope of work only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure, primitive normalization and completion boundary. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adopted common objective only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and both alternatives, without a completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 classification and full-observation requirements as context only. |
