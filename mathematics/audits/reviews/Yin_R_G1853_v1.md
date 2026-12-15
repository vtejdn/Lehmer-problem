---
author: Yin
---

# Quadratic character cancellation on dyadic grids and the four-prime computation

<a id="finding"></a>
## Independent mathematical finding

At 2026-12-15T11:00 UTC I found that the proof supports all three statements of [C933 v10](../../claims/Yin_C_G0933_v10.md#statement), including (1)–(6).
I independently verified J208 at its stated finite scope.
The cost discussion on lines 463–478 has one necessary domain qualification.
The minimization is over **nonempty products passing the signature test**.
A literal minimum over every tested product on line 472 would be false, as witnessed below.
This affects no displayed theorem or density calculation.
I make no Claim assessment or Task completion decision.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof and program development and repair, with no collaborator dialogue, proposer discussion or defense.
I received the task scope, fixed locations and digests, checked all three hashes before reading the files, and examined the statements, proofs, computations, relevant dependency arguments and direct source passages.
During that inspection I received the local paths to the Miller and Goldstein–Guralnick–Isaacs editions.
I formed my first findings before consulting prior project verdicts and then compared the selected dependency decisions, findings and bindings at the scopes below.
There was no local `mathematics/erratum.md`.
This is a mathematical review with exact computation checks, without proof-assistant verification.

| Working input before any later decision | Bytes | SHA-256 |
| --- | ---: | --- |
| C933 v10, lines 1–489 | 35796 | `322F650188C57461FA9EB09EA7E162AC4EE734887C65D2436E6B38008AF9F929` |
| J208 README, lines 1–96 | 5573 | `EF147DAA6F8E8253897EDC994894BE2E32C641F63D194474ADF5E90103926984` |
| J208 verifier, lines 1–151 | 5647 | `D1FEC360798B21FA8C3346254ACA341C17FF647698D1E173AB82D6AA43E655DC` |

### The dyadic condition and the signature

The half-conductor in C917 is \(N/2\).
Eisenstein at two for \((1+Z)^{N/2}+1\) gives the full degree \(2D\), total ramification and \(v_2(1-\zeta)=1/(2D)\).
The derivative excludes odd index factors and the distinct valuation fractions of the translated basis exclude a dyadic one.
Conjugation on \(c+d\zeta\) over \(\mathbb Z[t_N]\) fixes exactly the first summand.
The real degree is \(D\), and \(v_2(2-t_N)=1/D<1\) gives the same valuation for \(t_N\) and \(2+t_N\).
At odd primes the primitive roots remain distinct and traces identify exactly inverse pairs, giving a free transitive orbit of \(D\) primes for either allowed residue class.

The circular index is the ordinary class number.
The \(D\) generators modulo squares and the \(D\) independent signs make the sign map on \(C/C^2\) bijective.
If a unit squares into \(C\), its square has positive signs and is a circular square, so the unit itself lies in \(C\) since \(-1\in C\).
This gives odd index and identifies \(U/U^2\) with the same sign space.
At \(N=8\) the norm of the chosen unit is \(-1\), and each higher step contributes an even number of minus signs in the product over pairs of lifts.
Successive squaring from \(3^2=9\) and reduction modulo eight give order \(D\) modulo signs.
The signature rows in power order are translates of an odd-weight vector, a unit modulo \((1+T)^D\).
Thus the \(u_a\) form a basis modulo squares and \(S\mathbf1=\mathbf1\).

I checked (7) directly at all \(D\ge2\).
The map from circular classes to local unit square classes has invariant kernel in the regular sign module because the dyadic place is unique.
Any nonzero such kernel contains the all-ones vector represented by \(-1\).
The full cyclotomic completion has degree \(2D\) over \(\mathbb Q_2\) and is obtained from the degree-\(D\) completion of \(K\) by adjoining \(i\), excluding this kernel.
For \(j\ge3\), the equation \(x+2^{j-2}x^2=y\) lifts one binary digit at a time even over the nonreduced quotient modulo two.
The kernel of squaring modulo eight consists of the two disjoint classes \(\pm1\bmod4O\), since the smaller valuation of \(u\pm1\) is at most one.
Each has \(2^D\) lifts, giving \(2^{D+1}\) unit square classes by the equality of kernel and cokernel sizes and the lifting just checked.
A unit whose square has norm a sign itself has norm a sign, since \(-1\) is nonsquare in \(\mathbb Q_2\).
The norm image contains \(-1\) and \(5^D\).
In the intersection of this image with \(1+4\mathbb Z_2\), choose \(w\ne1\) minimizing \(e=v_2(w-1)\).
Every square of a norm is one modulo \(2^{e+1}\) since one can choose its root in that intersection by changing sign.
Negative squares are three modulo four, so \(w\) lies outside the signed squares of the norm image.
Thus the \(2^D\) circular classes exhaust the image of \(\mathcal H\) modulo squares.
Iteration in the finite 2-group modulo eight proves the approximation without a class-number bound or a large-conductor hypothesis.

The norm of a generator of \(I^h\) is \(\pm(\mathrm N I)^h\).
The rational sign in the proof puts this norm in \(1+16D\mathbb Z_2\) up to sign, so exactly \(\log_2D\) successive roots of its adjusted inverse give \(a\in1+16\mathbb Z_2\).
The unique dyadic place makes \(av\) of norm a sign.
Approximating its inverse by a circular unit gives \(cv\equiv1\bmod8\) locally and globally, preserving the ideal and making the local class trivial.

For any competing radicand, local square removal reduces all finite valuations modulo two, including negative ones.
At an odd prime with odd valuation the two terms in the quadratic basis have distinct valuation fractions when nonzero, giving the integral basis, discriminant exponent one and square residue for every unit norm.
A nonzero square residue lifts by the unit derivative.
At the other finite places, including an unramified dyadic algebra, units are norms.
The real symbol is negative exactly for two negative entries, so the product formula gives \(Ss_y=c(I)\) with embeddings indexing the columns.
The quotient of two candidates is totally positive with square fractional ideal.
Odd class number makes the ideal square root principal and the remaining totally positive unit is a square.
This includes the empty support, forces splitting even under the weaker local condition and proves both identities in (8).

### Ordinary class characters and the module

For nonempty support and zero signature, the odd valuations force a quadratic extension.
All real places and the dyadic place split, and precisely the \(t\) indicated primes ramify.
In (9) the denominator tests norms of elements.
The cyclic Hasse norm theorem and the local calculations give the matrix \(C_I^{\mathsf T}\) on \(U/U^2\), hence index \(2^{\operatorname{rank} C_I}\).
Extension of the norm of a prime ideal gives the pair product at split primes and the square at both inert and ramified primes.
Since the base class number is odd, \(\tau\) therefore acts by inversion on the 2-primary subgroup.
Its fixed part there is exactly the subgroup killed by two, giving (2), also when \(t=1\).

For a cancelling subset, the ramification indices make all odd-place valuations even upstairs.
The dyadic squares and positive signs persist, so reciprocity at modulus one gives ordinary class characters trivial above two.
Multiplying roots gives linearity, and Artin surjectivity detects precisely the squares in \(L_I\).
The cross term in \((a+b\sqrt{y_I})^2\) leaves only the empty and full classes in the kernel.
The dimension of the quotient equals the dimension of the dual by counting kernel and image of doubling, so these exhaust the characters.
This proves the minimal-support criterion for odd class number.

For full fibers \(P_0\equiv1\bmod4N\) by even \(m\), and its odd valuations preclude a square in \(K\).
Its class is \(x_{I_0}\) by uniqueness.
The lift fixing its square root has order \(D\).
Conjugation of Frobenius carries the sign for \(B\) to that for \(\sigma B\) with inverse action on the argument ideal.
The resulting \(R\)-linear row has a unit last entry.
Projection gives \(R^{m-1}\) for its kernel, and the full support projects to the constant tuple of \(\Omega\)'s.
Since \(T\Omega=\Omega\), elementary coordinate additions leave exactly one copy of the binary line \(R\Omega\) to divide out.
This gives (6) and rank \((m-1)D-1\) even for \(m=2\), without retaining the labelling or determining the entire class group.

### Label distribution and simultaneous tests

Reduction at \(\sigma^i\mathfrak q\) uses the index \(j-i\), giving multiplication by \(T^i\).
The augmentation records the character of \(-1\), hence is one in the negative progression.
The sign basis gives Kummer degree \(2^D\).
The only possible overlap with \(F\) beyond \(K(i)\) would be the whole maximal elementary subextension \(\mathbb Q(\zeta_{2N})\).
Indeed the eight exponents over \(K\) have square subgroup generated by \(1+2N\).
The extra generator \(\sqrt{2+t_N}\) is impossible in \(E\) since its radicand has integer dyadic valuation one and every product of the units has valuation zero.
This proves (11), including \(N=8\).

The compositum is unramified at odd primes and its group has \(2^{D+2}\) elements.
Restriction gives exactly the pairs agreeing on \(i\), on which the signs multiply as required by \(\prod u_a=-1\).
At degree one the arithmetic Frobenius exponent on \(F\) is \(p\), and on each radical the residue ratio is its quadratic character.
Thus there are \(2^{D-1}\) compatible singleton classes above exponent \(-1\).
Chebotarev gives equal asymptotic counts for fixed \(N\).
Removing at most \(D\sqrt X\) primes of higher degree preserves these asymptotics.
Each surviving rational prime has exactly \(D\) labels, and repeated rational primes have probability tending to zero for fixed \(m\).
This gives the product law for ordered distinct primes with uniform labels.

Writing \(v_i=1+w_i\) for \(w_i\in\lambda R\) gives the constant term \(\sum_i B_i\) in (13).
For a nonzero row of multipliers the remaining linear map on \((\lambda R)^m\) has image \(\lambda^{e+1}R\) because a multiplier of minimum valuation generates \(\lambda^eR\).
The uniform mass per attainable value is \(2^{1+e-D}\), including the singleton case \(e=D-1\).
The coefficient of \(\lambda^e\) vanishes exactly for an even number of minima.
The translate-basis covering argument for (14) applies in characteristic two since the ideal generated by \(B\) has dimension \(D-\nu(B)\), with no semisimplicity assumption.

The angular target count chooses the first bit and at most \(k\) of \(D-1\) cuts.
Padding ordered lists gives the bounds \(2D^k\) and \((D+1)^k\) even when \(k\ge D\).
For even \(m\), zero sum fixes one admissible last unit for each list of the first \(m-1\), leaving that list uniform and independent at event probability \(2^{1-D}\).
Every unequal pattern then has a nonzero difference multiplier of weight at most \(2k\), so \(D-e\ge\lceil D/(2k)\rceil\).
The union bound over the angular targets and at most \((D+1)^{km}\) patterns is exactly the claimed upper estimate \(\eta\).
The unconditional estimate for nonempty patterns uses weights at most \(k\).
The singleton test forces zero sum for any successful labelling, and testing the shifted singletons in the original successful labelling forces all shifts equal.
Conversely a common shift permutes the tested ideals and preserves equality of the sets.
Thus the label fraction on a successful tuple is \(D^{1-m}\), giving (4) without assuming invariance of \(J\).
The no-hit property itself is label independent.
All events involve a finite space at each fixed \(N,k,m\).
Condition (5) makes \(\eta<1\), and the displayed even floor choice eventually exceeds one and contributes at most \(D/(4k)\) to the first term of (5).

### Exact check of J208

After reading the entire README and verifier I ran `python -B mathematics/computations/programs/Yin_J_G0208/verify.py` from the repository root with Python 3.13.15.
The four inputs, congruences, trial division endpoints and trace recurrence agree with the specified ideals.
In odd characteristic \(t_{64}=-2\) forces \(z^{64}=-1\), hence order 128.
The inverse exponents exhaust the 32 trace labels, and the explicit square sets, nonzero tests, starting masks, odd augmentations and left rotations check the full character array.
The integer inequalities for the negative arc are strict with no endpoint ties.
The row operations pivot on the low half and the coordinate tests verify the inverse.
The mask after shifting keeps precisely the 31 adjacent comparisons and discards the high bit paired with a shifted-in zero.
The complementary prefixes give all 64 distinct targets.
The loop includes omissions and compares both tests on every ordered choice, requires both vectors zero at a hit and checks the entire solution list before reporting.
All checks raise on failure.
The logarithm calculation uses rational inputs throughout, \(h=61\), odd powers through 39 and a positive tail bounded by \(2z^{41}/(41(1-z^2))\).
The decimal comparisons are exact.

I separately recomputed the result in memory without importing the verifier.
I sieved through 233983 and used the field \(\mathbb F_p[Z]/(Z^2-aZ+1)\) for each displayed pair after checking its nonsquare discriminant.
Binary powering gave \(Z^{64}=-1\) and \(Z^{128}=1\).
Computing traces of powers by \(\operatorname{Tr}(b+cZ)=2b+ca\) and using [Euler's criterion](../../literature/pdf/Mil96--v4.03.pdf#page=252) in angular row order gave all four displayed masks after conversion to power order.
I indexed the trace at exponent \(\ell\) by the unique \(i\) with \(\ell 3^i\equiv\pm1\bmod128\).
I formed the 64 targets directly from strings with at most one cut and the least absolute residue threshold 43.
Matching the first two fibers' sums against sums from the last two fibers translated by each target, keeping every index pair, covered \(1089^2=1\,185\,921\) choices.
Both this calculation and the retained run gave exactly the 33 equal-index solutions, each with zero signature, including the empty choice.
For \(P=2610738738922634753\) I also checked both decimal bounds by exponential comparison.
For \(x\) equal to half of each decimal endpoint, I bounded \(e^x\) by its degree-24 Taylor sum and that sum plus \(x^{25}/(25!(1-x/26))\), since successive tail ratios are at most \(x/26\).
The 64th power of the upper estimate at the lower endpoint was below \(P\), and the 64th power of the lower estimate at the upper endpoint was above \(P\).
The example satisfies (3) although (5) fails, and supplies no asymptotic estimate.

### Which minimum and which limit

For the nonempty zero-signature problem, passage to a minimal cancelling subset respects all upper bounds on multiplicities and cost.
By (1)–(2) it gives exactly the stated discriminant restriction, with the converse following from odd local discriminant exponents, dyadic splitting and total reality.
The unit ideal allowed in (1) is excluded from this minimization as in C933 v9.
For (3) the nonempty products **with** \(J\le k\) have common nonempty set \(A\) and cost \(\#A\sum_i\log p_i\).
This proves the minimum on line 472 in that domain.
If “tested products” includes rejected choices, the actual nonempty minimum is \(\min_i\log p_i\).
For example the J208 choice \((1,0,0,0)\) has cost \(\log3583\).
Its signature mask `a82c6cb6` in increasing angular order from the low bit maps under \(S\) to `e892a110` in power order and has 19 changes.
I exclude that broader reading from this finding.

For a nonempty passing product the lower bound is \(m\log(4N-1)\).
The given floor choice has \(m=D/(4k^2\log_2(D+1))+O(1)\), yielding the stated normalized limit \((\log 2)/(4k^2)\).
The slower even choice satisfies (5) eventually and makes the normalized lower estimate tend to zero.
Neither choice bounds the first primes from above as \(N\) varies.
Negating the single common threshold in C933 v9 requires for each \(\varepsilon>0\) a fixed \(k\) with strict witnesses below \(\varepsilon D\) on the entire sufficiently large dyadic tail.
This is unresolved.
For the polynomial application, a single exact \(Q_1(t_N)\) gives the whole primitive orbit by conjugation and rank \(\min(g,D)=g\) for \(D>g\) at the original degree \(2g\).
The constructed ideals alone give no such observation or small-measure realization.
Failure of that sufficient ideal bound would leave both alternatives of the unrestricted total-measure problem to be decided.

### Source checks and prior evidence

I accept the classical inputs at the exact statement and applicability scopes below.
In the 25 February 2016 author version of CDPR16, [Lemma 2.7 and Theorem 2.8](https://web.eecs.umich.edu/~cpeikert/pubs/logunit.pdf#page=8) and [Appendix A](https://web.eecs.umich.edu/~cpeikert/pubs/logunit.pdf#page=22) identify the real generators, common logarithmic kernel and ordinary real index at prime-power conductor \(N>2\).
DDK19 (1) and Proposition 3 supply the matching generators and dyadic rank, whereas its local U001 treats odd conductors.
Mil14 §2 attributes oddness to Weber.
I used the parity deduction in C917 v49.
I checked the field comparisons in Mil20b v3.08, [Proposition 3.53](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=68) and [Proposition 6.2](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=98), and [Theorem 4.4](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=72) for class group finiteness.
I checked the Mil96, Lem13, Sut21c, Conrad and KW22 passages directly, including which class group and which norm map occur.
I read Theorem B of GGI05 and its full translate-basis proof for arbitrary fields and transitive right actions.
I found no missing source premise for these uses.
I did not re-audit the underlying class field theory, class number theorems, Weber's original proof or the analytic proof of Chebotarev.

The mathematical prefixes of C933 v9, C910 v16 and C917 v49 match the digests in R1848, R1668 and R1573.
The 12017-byte C917 v42 prefix matches R1571, while R1565 concerns an earlier candidate.
For C917 v50, restoring only the opening of line 281 through the comma to “Along any unbounded sequence satisfying (I)” in memory reproduced the 17629-byte input digest of R1574.
The local argument is unchanged.
I checked its range independently, including \(N=8\) here.
The polynomial weight asymptotic, its external inputs, the single-prime clique reduction and the conditional construction in v50 are unnecessary for the present deductions.
The earlier reviews supply comparisons only at the indicated interfaces.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Square classes](../../claims/Yin_C_G0933_v10.md#statement) | All hypotheses, angular conventions, admissible ideals including the empty support, (1), (2) and the odd-class criterion. |
| [Finding](#finding) | [Tuple assertions](../../claims/Yin_C_G0933_v10.md#patterns) | Simultaneous quantifiers, both densities, (3)–(5), growth of even m and relabelling on proper subsets. |
| [Finding](#finding) | [Module assertion](../../claims/Yin_C_G0933_v10.md#modules) | Full fibers, specified contragredient action and (6) for every allowed tuple. |
| [Finding](#finding) | [Field and units](../../claims/Yin_C_G0933_v10.md#units) | Both conductor conventions, unit and sign bases, all levels of (7) and local index. |
| [Finding](#finding) | [Representatives](../../claims/Yin_C_G0933_v10.md#square) | Signed norm adjustment, global congruence, discriminant, symbols, unramified uniqueness and (8). |
| [Finding](#finding) | [Class characters](../../claims/Yin_C_G0933_v10.md#classes) | All ramified places, (9), unit kernel, fixed subgroup, Artin quotient, dyadic triviality and surjectivity. |
| [Finding](#finding) | [Label law](../../claims/Yin_C_G0933_v10.md#characters) | Translation (10), Kummer intersection (11), Frobenius, degree-one counts and ordered distinct sampling. |
| [Finding](#finding) | [Product distribution](../../claims/Yin_C_G0933_v10.md#law) | Convolution (12), affine image, masses and zero criterion in (13), and (14) in the repeated-root ring. |
| [Finding](#finding) | [Counting](../../claims/Yin_C_G0933_v10.md#count) | Both union bounds, conditioning, exact labelling multiplicity and existence of limits. |
| [Finding](#finding) | [Module proof](../../claims/Yin_C_G0933_v10.md#module-proof) | Rational square class, equivariance, projection and quotient, including two fibers. |
| [Finding](#finding) | [Costs and scope](../../claims/Yin_C_G0933_v10.md#limits) | Discriminant equivalence for nonempty support, line 472 only for passing products, J208, both scales, negation and full arithmetic observation. |
| [Finding](#finding) | [J208 README](../../computations/programs/Yin_J_G0208/readme.md) | Entire frozen record, finite specification, retained verification method, outcome and limits. |
| [Finding](#finding) | [J208 inputs](../../computations/programs/Yin_J_G0208/readme.md#statement) | All four primes, trace labels, masks, character indexing and omissions. |
| [Finding](#finding) | [J208 files](../../computations/programs/Yin_J_G0208/readme.md#files) | Retained program, exact operations and absence of external inputs. |
| [Finding](#finding) | [J208 command](../../computations/programs/Yin_J_G0208/readme.md#reproduction) | Root invocation and actual Python 3.13.15 run. |
| [Finding](#finding) | [J208 arithmetic](../../computations/programs/Yin_J_G0208/readme.md#arithmetic) | Order, trace coverage, label direction, residues and rotation tests. |
| [Finding](#finding) | [J208 exhaustion](../../computations/programs/Yin_J_G0208/readme.md#enumeration) | Binary inverse, 31 adjacent pairs, all target strings and full Cartesian product. |
| [Finding](#finding) | [J208 result](../../computations/programs/Yin_J_G0208/readme.md#outcome) | Every solution, common norm, rigorous log interval, failure of (5) and finite limits. |
| [Finding](#finding) | [J208 verifier](../../computations/programs/Yin_J_G0208/verify.py) | Entire frozen program, constants, all functions and entry point, execution and independent arithmetic comparison. |
| [Finding](#finding) | [C933 v9 selection](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Exact selected definitions and grid arguments used here, with conditional gap distinguished from its premise. |
| [Finding](#finding) | [C933 v9 definitions](../../claims/Yin_C_G0933_v9.md#statement) | Angular order, residue symbols, exclusion of the empty support and the sufficient hypothesis (1). |
| [Finding](#finding) | [C933 v9 grid](../../claims/Yin_C_G0933_v9.md#proof) | Trace factorization, inverse pairs, unit norms, power ordering and signature invertibility. |
| [Finding](#finding) | [C933 v9 translation](../../claims/Yin_C_G0933_v9.md#fibers) | Reduction by inverse action and augmentation only, independently of the size and one-prime assumptions later used there. |
| [Finding](#finding) | [C933 v9 negation](../../claims/Yin_C_G0933_v9.md#gap) | Quantifiers and strict threshold in (9), without an implication back to polynomial existence. |
| [Finding](#finding) | [C933 v9 observation](../../claims/Yin_C_G0933_v9.md#transfer) | Original reciprocal degree, trace coordinate and exact observation only. |
| [Finding](#finding) | [C917 v42 notation](../../claims/Yin_C_G0917_v42.md#statement) | Half-conductor, full and real fields and valuation normalization. |
| [Finding](#finding) | [C917 v42 field](../../claims/Yin_C_G0917_v42.md#field) | Eisenstein, power basis, Galois action and ramification independently of the polynomial cutoff. |
| [Finding](#finding) | [C917 v49 notation](../../claims/Yin_C_G0917_v49.md#statement) | Real field and degree at half-conductor at least four. |
| [Finding](#finding) | [C917 v49 field](../../claims/Yin_C_G0917_v49.md#field) | Real integral basis, circular generators, ordinary index, signatures and parity. |
| [Finding](#finding) | [C917 v50 notation](../../claims/Yin_C_G0917_v50.md#statement) | Original block restrictions distinguished from the local hypotheses. |
| [Finding](#finding) | [C917 v50 approximation](../../claims/Yin_C_G0917_v50.md#local) | Whole local proof through iteration, applied with depth three and the lifting identity for arbitrary stated depth. |
| [Finding](#finding) | [C910 v16 domain](../../claims/Yin_C_G0910_v16.md#statement) | Original monic reciprocal polynomial at the given even degree. |
| [Finding](#finding) | [C910 v16 data](../../claims/Yin_C_G0910_v16.md#observations) | All rational coordinates on the original monic reciprocal space. |
| [Finding](#finding) | [C910 v16 rank](../../claims/Yin_C_G0910_v16.md#rank) | Formula (2), no prefix, one primitive orbit, triangular inversion and saturation. |
| [Finding](#finding) | [C901 v111 comparison](../../claims/Yin_C_G0901_v111.md#norms) | Nonsplit real norm conditions in the comparison only. |
| [Finding](#finding) | [Con26d unit](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic Eisenstein criterion at two. |
| [Finding](#finding) | [Con26d](../../literature/pdf/Con26d--author.pdf#page=3) | Theorem 4.1 on p. 3 for the translated prime-power polynomial. |
| [Finding](#finding) | [Sut21c unit](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Full integer-ring hypothesis and degree-one trace primes. |
| [Finding](#finding) | [Sut21c factorization](../../literature/pdf/Sut21c.pdf#page=9) | Theorem 6.14, p. 9, at the monogenic real trace order. |
| [Finding](#finding) | [Sut21c norms](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7, p. 4, principal ideal compatibility and multiplicativity. |
| [Finding](#finding) | [Sut21c prime norms](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11, p. 5, residue degrees and extension. |
| [Finding](#finding) | [DDK19 unit](../literature/DDK19/Yin_U001.md#ddk19-u001) | Odd-conductor scope only, insufficient for the dyadic rank. |
| [Finding](#finding) | [DDK19 generators](../../literature/pdf/DDK19.pdf#page=4) | Section 3, (1), p. 287, real prime-power generators. |
| [Finding](#finding) | [DDK19 rank](../../literature/pdf/DDK19.pdf#page=8) | Proposition 3 and following paragraph, p. 291, dyadic signature rank and the distinct Hasse example. |
| [Finding](#finding) | [Mil14](../../literature/pdf/Mil14.pdf#page=1) | Section 2, p. 381, attribution of oddness to Weber only. |
| [Finding](#finding) | [GGI05](../../literature/pdf/GGI05--arxiv-v1.pdf#page=3) | Theorem B and proof, arXiv v1 p. 3, for the regular cyclic action over the binary field. |
| [Finding](#finding) | [Con26e unit](../literature/Con26e/Yin_U001.md#con26e-u001) | Complete non-Archimedean field and simple-root specialization. |
| [Finding](#finding) | [Con26e](../../literature/pdf/Con26e.pdf#page=18) | Theorem 9.1, p. 18, nonzero residue root at odd primes with unit derivative. |
| [Finding](#finding) | [Mil96 U002](../literature/Mil96/Yin_U002.md#mil96-u002) | Quadratic symbol, local norm criterion and product orientation. |
| [Finding](#finding) | [Mil96 U001](../literature/Mil96/Yin_U001.md#mil96-u001) | Arithmetic Frobenius and real places in the ordinary class field. |
| [Finding](#finding) | [Mil96 I.1.1](../../literature/pdf/Mil96--v4.03.pdf#page=29) | Local reciprocity, p. 20, prime elements and the norm kernel. |
| [Finding](#finding) | [Mil96 I.1.8](../../literature/pdf/Mil96--v4.03.pdf#page=31) | Unramified composita and Frobenius, pp. 22–23. |
| [Finding](#finding) | [Mil96 I.1.9](../../literature/pdf/Mil96--v4.03.pdf#page=32) | Trivial unit action in unramified local extensions, p. 23. |
| [Finding](#finding) | [Mil96 III.4.4](../../literature/pdf/Mil96--v4.03.pdf#page=122) | Quadratic norm characterization and order of arguments, pp. 113–114. |
| [Finding](#finding) | [Mil96 III.4.4(d)](../../literature/pdf/Mil96--v4.03.pdf#page=123) | Degree-two norm argument and Artin interpretation, p. 114. |
| [Finding](#finding) | [Mil96 III.4.8](../../literature/pdf/Mil96--v4.03.pdf#page=124) | Real quadratic case, p. 115. |
| [Finding](#finding) | [Mil96 V.5.4](../../literature/pdf/Mil96--v4.03.pdf#page=188) | Product formula with the second roots of unity, p. 179. |
| [Finding](#finding) | [Mil96 V.3](../../literature/pdf/Mil96--v4.03.pdf#page=165) | Arithmetic Frobenius and ideal Artin map, p. 156. |
| [Finding](#finding) | [Mil96 V.3.5–3.6](../../literature/pdf/Mil96--v4.03.pdf#page=167) | Reciprocity, defining modulus and surjective Artin map, p. 158. |
| [Finding](#finding) | [Mil96 V.3.9](../../literature/pdf/Mil96--v4.03.pdf#page=168) | Ordinary ideal classes at modulus one, p. 159. |
| [Finding](#finding) | [Mil96 VII.A.3](../../literature/pdf/Mil96--v4.03.pdf#page=235) | Kummer subgroup, degree and full kernel on square classes, p. 226. |
| [Finding](#finding) | [Mil96 VII.A.5](../../literature/pdf/Mil96--v4.03.pdf#page=236) | Unramified radicals at odd primes for global unit radicands, p. 227. |
| [Finding](#finding) | [Mil96 VIII.3.1](../../literature/pdf/Mil96--v4.03.pdf#page=243) | Cyclic Hasse norm theorem for elements, p. 234. |
| [Finding](#finding) | [Mil96 VIII §5](../../literature/pdf/Mil96--v4.03.pdf#page=252) | Euler's criterion on nonzero residues at odd primes, p. 243, for the direct Frobenius calculation and the independent finite check. |
| [Finding](#finding) | [Lem13](../../literature/pdf/Lem13.pdf#page=1) | Theorem 1, (1) compared with (2), arXiv v1 p. 1, including infinite places. |
| [Finding](#finding) | [KW22 unit](../literature/KW22/Yin_U001.md#kw22-u001) | Fixed Galois extension, absolute norm cutoff and natural density. |
| [Finding](#finding) | [KW22](../../literature/pdf/KW22--arxiv-v2.pdf#page=1) | Section 1 first display, arXiv v2 p. 1, fixed-field counting asymptotic only. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Source identities including CDPR16 pp. 8 and 22 and Mil20b pp. 66, 70 and 96 at the online editions linked above. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Earlier v42 field calculation and source comparison only. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | Matching v42 mathematical prefix and dyadic field interface. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | C917 v49 field, signatures, ordinary index and parity, with the v42 conductor calculation. |
| [Finding](#finding) | [R1573 sources](Yin_R_G1573_v1.md#source-completeness-and-inspection-limits) | CDPR16 real groups, DDK19 dyadic rank, Mil14 attribution and Mil20b field facts. |
| [Finding](#finding) | [R1574](Yin_R_G1574_v1.md#finding) | Unchanged v50 local approximation, displayed assumptions and scope of the later limit clarification. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | C910 v16 rank and joint exact coordinates. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | C933 v9 grid, translation, original observation and negation only. |
| [Finding](#finding) | [R562 v1171](Yin_R_G0562_v1171.md#finding) | C901 v111 comparison of real norm conditions only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected research scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial, nonprimitive reduction and total logarithmic measure. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted quantifiers and distinction from the sufficient ideal mechanism. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 direction and full original arithmetic observation only. |
