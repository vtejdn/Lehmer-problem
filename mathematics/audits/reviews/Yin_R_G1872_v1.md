---
author: Yin
---

# Four independent multipliers and all odd inverse images of dyadic signature data

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T12:33 UTC I found [C933 v26](../../claims/Yin_C_G0933_v26.md#statement) supported in full.
Under the explicit dyadic tail identity (1), the bilinear identity (2) holds for every four integers \(a,b,v,w\) individually prime to the given odd \(d\).
For every positive odd \(m\), including those sharing factors with \(d\), the [full inverse images](../../claims/Yin_C_G0933_v26.md#extensions) preserve (1) and satisfy (2) for arbitrary multipliers individually prime to \(md\).
I found no blocking mathematical defect.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, development notes or an author defense.
The assignment identified the target, its digest, the requested checks and the existence of support for v22 in R1869.
I verified SHA-256 **8BD3AFC3F6D11ED4FC0B5BD670400E518C0C287EB3B96E918A3C37C45B41FF0B** before inspection.
This finding covers the 16,823 working bytes of v26, lines 1–329 before any assessment append.
After reading the applicable rules and Task context, I examined the statement, the complete argument and the mathematical inputs, then formed my first findings before opening prior review records.
I subsequently compared the relevant decisions, findings, bindings and source inspections with the inputs used here.
The repository had no `mathematics/erratum.md` at review time.
This is an agent's mathematical review without proof-assistant verification or an adoption decision.

### The two pairings

A nonidentity root of order dividing \(d\) remains nonidentity under a power prime to \(d\).
Inversion changes \(j\) to \(L-j\) in the root sum, and squaring fixes the sum since it permutes the roots.
On the right of (2) inversion adds one to each of the two \(s\)-terms and fixes each \(H\)-term.
Frobenius permutes the inverse pairs, so this sum too is a bit.
Odd denominators exclude the three internal quarter points, giving the asserted open interval for \(\gamma\).
The empty sums work throughout and \(d=1\) forces both sets empty.

At a dyadic level the coefficient of \([3b]\) in \(B\) for angular \(b\) is one exactly when \(3b<N\), by the excluded residue \(-N\bmod3\) in v12.
The augmentation of \(B\) is one, so \(B\) is a unit in the binary group algebra of the cyclic group of order \(N/4\).
The factor \([3^{-1}]B(B^*)^{-1}\) times its involute is one.
Taking the identity coefficient of \(xy^*\) counts each sign pair once, proving the isometry with the stated inversion.
The cumulative polynomial of degree \((t-1)/2\) has reciprocal polynomial \(1+Z+\cdots+Z^{t-1}\), whose nonidentity roots are simple for odd \(t\).
The odd coefficient formula of v12 yields \(Y_{t,N}\) by inversion.
The cumulative unit has the sine quotient with sign bit \(\lfloor tj/N\rfloor\bmod2\).
The formal fixed-unit calculation in v12 and v19 retains the degree bit \(\epsilon_t\) even when \((t-1)/2\ge N/4\).
Hence \(W_N(Y_{t,N})=G_{t,N}\), and (1) and the isometry give \(h_N(t)=0\) on the same tail for every positive odd \(t\), with two zero test vectors at \(t=1\).
The restricted formula v17 (4) alone would not cover these indices.

For \(8\mid L\) prime to \(d\) the odd residues have no fixed point under negation.
All unit translations act on every sign pair, even when the index has an odd common factor with \(L\).
The floors at opposite representatives sum to \(t-1\).
For positive odd \(u,t\) prime to \(L\), writing \(uj=qL+r\) gives the contribution \(tq\equiv q\bmod2\).
Since \(\epsilon_{ut}=\epsilon_u+\epsilon_t\) in the binary field, the second term for \(G\) in (3) evaluates at \(uj\bmod L\).
For \(Y\), the geometric expansion of \(H(\delta Z)\) has just the odd coefficients with denominator \(1+\delta^L\).
Summing over the \(u\) distinct roots filters the odd exponents divisible by \(u\) with coefficient one.
The sum \(H(Z^t)+H(Z)\) reduces through the nonidentity roots alone, whose denominators are units even in the nonreduced quotient.
This remains true after substituting \(Z^u\) since the substitution is an automorphism there.
The middle terms cancel before reduction, and the coefficient at \(j\) after substitution comes from \(u^{-1}j\).
This verifies both translation directions in (3) without requiring \(u,t\) to be mutually coprime.

For projection, the two upper root contributions combine with numerator factor \(1+\delta^L\) and denominator \((1+\delta^L)^2\).
For the floors at \(j,L-j\) the two upper degree bits cancel.
Writing \(z=tj/(2L)\), the floor sum is \((t-1)/2-\mathbf1_{\{z\}>1/2}\), of parity \(\epsilon_t+\lfloor2z\rfloor\).
A tie would make \(tj\) a multiple of \(L\), impossible by parity.
For \(\theta<1/4\) the second upper cut test is void, and for \(\theta>1/4\) the first bit is one and complements the second in the sum.
The result is the strict prefix at \(\|2\theta\|\) because an odd numerator over even \(L\) cannot represent an odd-denominator endpoint.
Folded doubling permutes the cuts.

### The period and the two free modulus residues

For (5) the representatives congruent to one modulo four meet each sign pair once, including all odd nonunits.
Coprimality of \(t,d\) excludes \(\delta\nu=1\).
The progression with ratio \((\delta\nu)^4\) gives the numerator in (5), and subtraction at \(N\equiv L\bmod t\) removes all the \(s(\nu^L)\) terms.
In the series of \(F\), an exponent \(t\ell\equiv1\bmod4\) requires \(\ell\equiv t\bmod4\).
The cases \(t\equiv1,3\bmod4\) therefore give \(F(\delta^t)\) and \(F(\delta^{-t})\), respectively, with \(F(\delta)\) added to remove the identity root.
The exponent sign and the root powers in (6) use only \(t\bmod4d\).

For (7) each positive integer \(j\le\lfloor t\theta\rfloor\) contributes \(R_0(L\theta)-R_0(jL/t)\) odd samples to the floor count.
Neither endpoint can be an odd integer.
The second counts cancel at \(L,N\) since \(4t\mid N-L\), and adding four to an argument changes \(R_0\) by two.
The remaining prefix parities and floor coefficients depend only on the residues in (4).
Since \(h_N(t)=0\), these calculations determine \(h_L(t)\) whenever the matching \(N\) exists.

For fixed \(t,z\) in (8), take \(p\nmid 2dt\), \(B=\operatorname{ord}_{dtp}(2)\) and \(h=v_p(2^B-1)\).
The step \(2tp^h\) is invertible modulo \(d\).
The chosen \(c\) can therefore be positive, odd, prime to \(dtp\) and congruent to \(z\bmod d\) and \(1\bmod tp^h\) simultaneously.
For \(s\ge1\) and \(p\nmid v\) the linear term in \((1+p^s v)^p-1\) has valuation \(s+1\), while all higher terms have valuation at least \(\min(1+2s,ps)>s+1\).
Thus \(2^B\) has order \(p^{n-h}\) for \(n>h\) modulo \(p^n\), exhausting the subgroup congruent to one modulo \(p^h\).
For \(n\le h\), including zero, no extra restriction arises.
For \(K=2^k\) with \(k\ge3\) and every \(n\) we may choose \(N=K2^{Bj}\) arbitrarily high with \(N\equiv K\bmod d\) and \(N\equiv Kc\bmod tp^n\).
Indeed \(2^{Bj}\equiv1\bmod dt\) throughout, and we can make \(2^{Bj}\equiv c\bmod p^n\) along an unbounded progression.
The exponent can vary with \(n\).

Both indices \(p^n,tp^n\) are prime to \(Ld\) for \(L=Kc\).
The residue of \(N\) modulo \(4d\) agrees with that of \(K\), so (4) gives the period \(T=\operatorname{ord}_{4d}(p)\) from \(n=0\) for \(D_L\).
Using \(2K\) gives the same period for \(D_{2L}\).
Equation (3) cancels the terms at \(p^n\) and leaves the opposite translations in (9).

An even common multiple \(j_0\) of \(T\) and the order modulo \(c\) gives \(b_0=v_2(p^{j_0}-1)\ge3\), with the order taken as one for \(c=1\).
Each squaring adds exactly one to this valuation, since the previous power plus one has valuation one.
At every \(k\ge b_0\) the resulting \(j=j_0 2^{k-b_0}\) is a multiple of \(T\) and \((p^j-1)/L\) is odd.
Both \(p^j\) and \(p^{-j}\) thus act modulo \(2L\) by \(1+L\).
This sends each odd \(b\) to \(b+L\), distinct up to sign since \(2b+L\equiv2\bmod4\).
On each two-element fiber the product of the projected entries expands into the two diagonal and two exchanged terms.
Consequently \(h_L(t)=D_{2L}(0)+D_{2L}(j)=0\) by periodicity.
Taking arbitrarily large \(k\) divisible by the order of two modulo \(dt\) now gives (8).
The threshold may depend on \(t,z\), which suffices for two separate choices \(z=4v,4w\).

### The bilinear identity and inverse images

The two moduli are both one modulo \(t\) and their difference is divisible by \(4t\).
Thus precisely the same terms cancel in (5) and (7) as in the period calculation.
The parity of \(R_0(L\theta)\) is that of \(\lfloor2\{v\theta\}+1/2\rfloor\), namely \(\gamma(v\theta)\).
Pairing inverses preserves the difference of the \(s\)-terms and gives \(F(x)+F(x^{-1})=H(x)\), removing \(\sigma_t\) in (10).

Choosing \(t\equiv1\bmod4\) and \(t\equiv2a\bmod d\) is possible with \(t>0\) since \(d\) is odd, and the same holds independently for \(t'\) with \(2b\).
The two choices give units modulo \(d\) with both degree bits zero.
The shifts \(t-2a,t'-2b\) are odd multiples of \(d\), so the shifts of the floors have the same parity for each cut.
The parity of \(\lfloor2a\theta\rfloor\) is \(e(a\theta)\) even for negative \(a\), since a half tie is impossible.
On the root side the \(H(\delta)\) terms cancel.
The remaining product is \((A(\delta^2)+A(\delta^4))C(\delta^4)\) in the notation of v26.
Reindexing the first sum by \(\delta^2\) and the second by \(\delta^4\) gives \(A(\delta)(C(\delta^2)+C(\delta))\) under the sum.
Both reindexings permute the inverse pairs, and the second factor is \(H(\delta^v)+H(\delta^w)\).
Neither congruence choice couples \(a,b\) to \(v,w\).

Each root in \(R\) has \(m\) distinct lifts of order dividing \(md\), and inversion and squaring preserve the full inverse image.
A lifted angle satisfies \(my\equiv\pm\theta\bmod1\), so its denominator divides \(md\).
Folded doubling commutes with folded multiplication and is injective on the sign classes of this odd denominator, hence permutes the finite lifted set.
Summing \(H\) on the coset of the \(m\)-th roots of unity over each \(\delta\) gives \(H(\delta Z^m)\).
At dyadic \(N\) this yields \([m]x_{R,N}\), which \(W_N\) sends to the \([m^{-1}]\) translate of the original output.
The indicator of \(\|my\|<\theta\) changes once at each preimage and is zero near \(1/2\) because \(m\) is odd.
These jumps and that final value determine the sum of the lifted prefixes away from their endpoints.
Distinct cuts have disjoint fibers and no endpoint is sampled.
This gives the same output translation, preserving the original tail in (1).
Applying the theorem with denominator \(md\) gives all four unit choices there.

### Dependency and source scope

The mathematical prefixes of C933 v9, v11, v12, v17, v19 and v22 and C910 v16 matched the SHA-256 values in R1848, R1855, R1858, R1863, R1865, R1869 and R1668 respectively.
I used the pairing and cumulative signs at their inspected scope.
The proof of v26 supplies its own composite-level calculations.
Neither the pushforward conclusion of v22 nor a derivation of (1) from polynomial data enters the implication.
The Vat06 qualification in the v17 decision concerns a separate argument about exponents.
No assertion from v24 or v25 is required.

For the arithmetic behind the sign formula I checked the half-conductor \(N/2\), including \(N=8\).
The translated full cyclotomic polynomial is monic Eisenstein at two.
Distinct valuation fractions of the translated basis powers exclude a dyadic index factor, and conjugation fixes the integral trace subring.
The norm of the unit orbit starts at \(-1\) at eight and stays there by the relative norm and even lower degree.
Its sign rows form a basis since three generates the quotient by signs and the rows translate a vector of odd weight.
At odd primes a unit in the first slot gives trivial symbol against an element of even valuation, by the local norm test in v9.
The real signs of global units therefore recover the dyadic symbol vector via the product formula.
This makes the \(D_N=N/4\) orbit units independent locally.
The two classes \(\pm1\bmod4O\) each lift \(2^{D_N}\) times modulo eight, and \(1+8O\) consists of squares.
A nontrivial norm of least depth in \(1+4\mathbb Z_2\) exists since \(5^{D_N}\) is a norm.
It survives modulo signed squares because squaring after a sign adjustment increases the depth.
This leaves at most \(2^{D_N}\) square classes represented by units of norm a sign, exactly the number from the orbit.

For the cumulative unit, squaring permutes the odd-order roots and the numerator and denominator of the cyclotomic quotient are conjugate.
The fixed-lift norm recursion contributes the degree sign.
In descent from conductor \(2N\) the odd coefficients read the exponents at \(a,N-a\) once, and the relative unit norm contributes the sum of those exponents modulo two.
This verifies the sign orientation and constant in the formal extension.
The comparison of arbitrary lifts using coefficient contraction and \(D_N>g\) is separate from this fixed-unit calculation.
In particular the auxiliary degree need not be bounded as \(t\) varies.

I checked the C917 v42 and v49 mathematical prefixes against R1571 and R1573.
R1565 inspected an earlier v42 candidate.
For v50 the substitution recorded in R1853 at line 281 alone reproduced the digest of R1574's 17,629-byte input in memory.
That qualification affects a different limit and leaves the unit count unchanged.
I checked the elementary valuation and coefficient calculations against the two R562 findings at the passages bound below.

For source completeness I reused the inspected statements in Hun74 for Frobenius over \(\mathbb F_2\), Bel17 for the monic cyclotomic factors, Con26d and Con26e for monic Eisenstein and strict Hensel lifting, and Mil96 for the quadratic norm and product formulas.
At one the dyadic square-root test has derivative two and depth at least three for \(1+8O\), or at least \(3-e/D_N>2\) in the general lift comparison of v12.
Odd residue lifts use a nonzero partial derivative.
The fields contain the second roots of unity.
I used R1869's comparison with PM26, proof of Lemma 2.4 on p. 11 and the exponent calculation on p. 41, only for attribution of the odd-prime lifting step.
Integer depth at least one is strictly greater than \(1/(p-1)\) even for \(p=3\).
The dyadic squaring step starts at depth at least three.
I found no unresolved source reliance at these interfaces and did not re-audit the external proofs.

### Arithmetic limitations

For a reciprocal input of degree \(2g\) retain all coordinates of \(Q_1(t_N)\) with \(D_N>g\).
The trace degree makes evaluation injective on the free coefficients and the triangular trace substitution recovers the original polynomial.
Equation (2) supplies a necessary sign condition, with no converse, classification of cyclotomic parity classes or ideal norm estimate established here.
The exact negation of v11 (6) requires for every \(\varepsilon>0\) fixed \(g,q,f_0\) and one admissible sequence with \(\log\mathrm N J_N<\varepsilon D_N\) throughout a dyadic tail.
An upper limit below the threshold implies that bound, and the bound at half the threshold gives the converse.
The data may depend on \(\varepsilon\), with all support, multiplicity, projection and separation conditions retained.
Even failure of this sufficient estimate would supply no realization by integer polynomials on its own.
Neither alternative of the unrestricted Lehmer contract is resolved by this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- |
| [Finding](#finding) | [C933 v26](../../claims/Yin_C_G0933_v26.md) | Complete working revision identified by the digest above, before any assessment append. |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0933_v26.md#statement) | Both sets, arbitrary common odd denominator, (1) on the tail, the four unit quantifiers, inverse pairs and (2). |
| [Finding](#finding) | [Extension](../../claims/Yin_C_G0933_v26.md#extensions) | All positive odd indices, full inverse images, the dyadic identity and the new multiplier domain. |
| [Finding](#finding) | [Arrays](../../claims/Yin_C_G0933_v26.md#arrays) | All odd sign pairs, symmetry, nonunits, translations, unrestricted test indices and the vanishing of the sum of pairings. |
| [Finding](#finding) | [Products and projections](../../claims/Yin_C_G0933_v26.md#products) | Both actions in (3), regularity in the quotient and projection of all four arrays. |
| [Finding](#finding) | [Period](../../claims/Yin_C_G0933_v26.md#periodic) | Hypotheses in (4), root filters in (5)–(6), strict count (7) and the difference at matching levels. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0933_v26.md#separation) | Independent choice of each residue in (8), both prime-power calculations, (9), the common period and exchange of all lifts. |
| [Finding](#finding) | [Bilinear comparison](../../claims/Yin_C_G0933_v26.md#bilinear) | Cancellations in (10), inverse pairing, both floor shifts and both Frobenius permutations giving (2). |
| [Finding](#finding) | [Inverse images](../../claims/Yin_C_G0933_v26.md#preimages) | Stability, rational denominators, complete fibers, endpoint values and compatibility with inversion in the transform. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v26.md#scope) | Explicit premise, provenance of the auxiliary calculations, observation and limits on the arithmetic conclusions. |
| [Finding](#finding) | [C933 v22 arrays](../../claims/Yin_C_G0933_v22.md#statement) | Angular order, sign pairs, root and cut arrays, and the same transform. |
| [Finding](#finding) | [Pushforward comparison](../../claims/Yin_C_G0933_v22.md#pushforward) | Tail hypothesis and distinction between odd image multiplicities and full inverse images. |
| [Finding](#finding) | [Auxiliary pairing](../../claims/Yin_C_G0933_v22.md#proof) | All positive odd indices, degree bit and common dyadic tail. |
| [Finding](#finding) | [Prime powers](../../claims/Yin_C_G0933_v22.md#lifts) | Odd-prime binomial calculation only, specialized to a fixed starting order in v26. |
| [Finding](#finding) | [Geometric progression](../../claims/Yin_C_G0933_v22.md#residues) | Equations (4)–(5), sign representatives and the two exponents for the filter. |
| [Finding](#finding) | [Prefix count](../../claims/Yin_C_G0933_v22.md#angles) | Equation (8), strict odd cutoffs and ties. |
| [Finding](#finding) | [Dyadic projections](../../claims/Yin_C_G0933_v22.md#translates) | Root projection and inverse translation conventions only. |
| [Finding](#finding) | [Earlier limits](../../claims/Yin_C_G0933_v22.md#limits) | Source roles, observation and distinction between the pairing and its polynomial application. |
| [Finding](#finding) | [v22 selection](../../claims/Yin_C_G0933_v22.md#decision-odd-prime-pushforward) | Selected argument and R1869 at the unchanged passages. |
| [Finding](#finding) | [C933 v19 conventions](../../claims/Yin_C_G0933_v19.md#statement) | Dyadic sign representatives and normalization only. |
| [Finding](#finding) | [All odd indices](../../claims/Yin_C_G0933_v19.md#proof) | Isometry, addition of the degree bit, root coefficients and the formal cumulative formula at arbitrary degree. |
| [Finding](#finding) | [Floor products](../../claims/Yin_C_G0933_v19.md#translates) | Remainder formula and direction of the action, without the later basis argument. |
| [Finding](#finding) | [v19 limits](../../claims/Yin_C_G0933_v19.md#limits) | Role of the rational-label premise and source conventions. |
| [Finding](#finding) | [v19 selection](../../claims/Yin_C_G0933_v19.md#decision-frobenius-stable-angular-cuts) | Selected pairing, translations and R1865. |
| [Finding](#finding) | [C933 v17 conventions](../../claims/Yin_C_G0933_v17.md#statement) | Angular order and normalization of the coefficient vector. |
| [Finding](#finding) | [Isometry](../../claims/Yin_C_G0933_v17.md#pairing) | Formula (3), inverse action, index restriction in (4) and the root filter in (5). |
| [Finding](#finding) | [v17 selection](../../claims/Yin_C_G0933_v17.md#decision-rational-jump-labels) | R1863 and the scope of the unrelated binomial-coefficient qualification. |
| [Finding](#finding) | [C933 v12 conventions](../../claims/Yin_C_G0933_v12.md#statement) | Dyadic fields, real signs, degrees and angular representatives. |
| [Finding](#finding) | [Transform](../../claims/Yin_C_G0933_v12.md#transform) | Two algebras, coefficient and projection conventions, (A) and (1). |
| [Finding](#finding) | [Odd coefficients](../../claims/Yin_C_G0933_v12.md#coefficients) | Euler derivative, multiplicities, excluded residue modulo three and invertibility of the denominator. |
| [Finding](#finding) | [Local classes](../../claims/Yin_C_G0933_v12.md#local) | Sign recovery (6), independence, count of unit classes and the norm quotient. |
| [Finding](#finding) | [Fixed lift](../../claims/Yin_C_G0933_v12.md#lift) | Fixed polynomial identity and signed norm (9), distinguished from the degree requirement in (8). |
| [Finding](#finding) | [Sign recovery](../../claims/Yin_C_G0933_v12.md#proof) | Reduction at twice the conductor, exponent pairs, norm sign and orientation in (A). |
| [Finding](#finding) | [Cumulative product](../../claims/Yin_C_G0933_v12.md#complete) | Simple roots, fixed unit lift, sine quotient and the formal formula beyond the polynomial degree range. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0933_v12.md#projection) | Group reduction, reflected coefficients and projection of the two algebra elements. |
| [Finding](#finding) | [v12 scope](../../claims/Yin_C_G0933_v12.md#limits) | Role of the arithmetic inputs and the stated degree and cost limitations. |
| [Finding](#finding) | [v12 selection](../../claims/Yin_C_G0933_v12.md#decision-binary-signature-transform) | Transform and R1858 at the indicated interfaces only. |
| [Finding](#finding) | [C933 v9 fields](../../claims/Yin_C_G0933_v9.md#proof) | Real degree, relative and absolute unit norms, generator three and the signature basis down to conductor eight. |
| [Finding](#finding) | [Local symbols](../../claims/Yin_C_G0933_v9.md#symbols) | Unit in the first slot, odd valuation test and real sign convention. |
| [Finding](#finding) | [v9 selection](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Field and local symbol inputs inspected in R1848. |
| [Finding](#finding) | [C933 v11 notation](../../claims/Yin_C_G0933_v11.md#statement) | Trace degree, norm and parity projection conventions. |
| [Finding](#finding) | [Sign data](../../claims/Yin_C_G0933_v11.md#signs) | One residue polynomial, one step function and its recursion. |
| [Finding](#finding) | [Admissible sequences](../../claims/Yin_C_G0933_v11.md#chains) | All three conditions, fixed polynomial and tail quantifiers. |
| [Finding](#finding) | [Tower test](../../claims/Yin_C_G0933_v11.md#criterion) | The uniform lower bound on the limsup in (6) as a sufficient condition. |
| [Finding](#finding) | [Negation](../../claims/Yin_C_G0933_v11.md#implications) | Strict eventual bounds and the half-threshold argument. |
| [Finding](#finding) | [Full trace value](../../claims/Yin_C_G0933_v11.md#scope) | Recovery of the original polynomial and the limits of sign data. |
| [Finding](#finding) | [v11 selection](../../claims/Yin_C_G0933_v11.md#decision-compatible-ideal-towers) | Status of the conditional implication and R1855. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Original degree and reciprocal convention. |
| [Finding](#finding) | [Observation](../../claims/Yin_C_G0910_v16.md#observations) | Free dimension and all rational coordinates of a field value. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0910_v16.md#rank) | One primitive orbit, no prefix, triangular change of variables and full rank at the indicated degree. |
| [Finding](#finding) | [Rank selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selected rank calculation and R1668. |
| [Finding](#finding) | [C917 v42 setting](../../claims/Yin_C_G0917_v42.md#statement) | Half-conductor and valuation convention only. |
| [Finding](#finding) | [Cyclotomic basis](../../claims/Yin_C_G0917_v42.md#field) | Degree, ramification and integral basis independently of the size of the polynomial. |
| [Finding](#finding) | [v42 selection](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Field input and distinction between the earlier candidate and the current text. |
| [Finding](#finding) | [C917 v49 setting](../../claims/Yin_C_G0917_v49.md#statement) | Order twice the index, including half-conductor four. |
| [Finding](#finding) | [Real integral basis](../../claims/Yin_C_G0917_v49.md#field) | Conjugation invariants and trace basis only. |
| [Finding](#finding) | [v49 selection](../../claims/Yin_C_G0917_v49.md#decision-simultaneous-small-finite-divisors) | Field argument and R1573. |
| [Finding](#finding) | [C917 v50 setting](../../claims/Yin_C_G0917_v50.md#statement) | Degree convention and separation from the conditional construction. |
| [Finding](#finding) | [Local count](../../claims/Yin_C_G0917_v50.md#local) | Squares modulo eight and the norm quotient by signed squares only. |
| [Finding](#finding) | [Later qualification](../../claims/Yin_C_G0917_v50.md#limits) | Line 281 only for the comparison with the R1574 input. |
| [Finding](#finding) | [v50 selection](../../claims/Yin_C_G0917_v50.md#decision-conditional-split-support) | Selected local passage and scope of R1574. |
| [Finding](#finding) | [C904 v244 setting](../../claims/Yin_C_G0904_v244.md#statement) | Reciprocal powers, unit endpoints and multiplicities. |
| [Finding](#finding) | [Coefficient gain](../../claims/Yin_C_G0904_v244.md#digits) | Gain at two and fixed-lift comparison for the general transform. |
| [Finding](#finding) | [C904 selection](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Contraction and R562 v1967. |
| [Finding](#finding) | [C345 v876 valuation](../../claims/Yin_C_G0345_v876.md#primary) | Odd-prime binomial depth and the dyadic squaring step only. |
| [Finding](#finding) | [C345 selection](../../claims/Yin_C_G0345_v876.md#decision-mixed-prime-cofactor-reviewed) | Valuation calculation reviewed in R562 v1024. |
| [Finding](#finding) | [Hun74 U006](../literature/Hun74/Yin_U006.md#hun74-u006) | Chapter V, §5, pp. 279–281, squaring in finite extensions of the binary field. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Divisor factorization on p. 3 and monic integrality in Theorem 7 on p. 6. |
| [Finding](#finding) | [Mil96 U002](../literature/Mil96/Yin_U002.md#mil96-u002) | Version 4.03, III Theorem 4.4 and Remark 4.8, V Example 5.4, quadratic norm and product formulas. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 on pp. 3–4, monic Eisenstein criterion at two. |
| [Finding](#finding) | [Con26e U001](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1 on p. 18, strict inequality for square roots and simple odd residue roots. |
| [Finding](#finding) | [PM26 edition](../literature/PM26/readme.md#edition) | Hexagon 2612.02055v1 and pagination for the attribution checked in R1869. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Registration of the cited source keys, including Mil20b for the field comparison. |
| [Finding](#finding) | [R1869](Yin_R_G1869_v1.md#finding) | Independent v22 coverage, pairing, lifts, filters, counts and PM26 comparison on pp. 11 and 41. |
| [Finding](#finding) | [R1865](Yin_R_G1865_v1.md#finding) | Independent v19 pairing for unrestricted auxiliary degree and the product rule. |
| [Finding](#finding) | [R1863](Yin_R_G1863_v1.md#finding) | Independent v17 isometry, restricted test indices and scope of the Vat06 issue. |
| [Finding](#finding) | [R1858](Yin_R_G1858_v1.md#finding) | Independent v12 transform, local units, cumulative signs, quotient maps and underlying source checks. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | Independent checks of the common data, trace observation, tower quantifiers and exact negation. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Independent v9 field, generator, signature and local norm calculations. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent observation rank and trace coordinates. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Earlier v42 field argument and attribution in Milne, Algebraic Number Theory, v3.08, Propositions 3.53 and 6.2. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | Current v42 mathematical prefix and dyadic field calculation. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | v49 reviewed prefix and real integral basis including the lowest level. |
| [Finding](#finding) | [R1574](Yin_R_G1574_v1.md#finding) | v50 unit count and signed norm image at the unchanged local passage. |
| [Finding](#finding) | [R1853](Yin_R_G1853_v1.md#finding) | Identification of the separate line 281 change in v50. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Coefficient contraction with multiplicities at two. |
| [Finding](#finding) | [R562 v1024](Yin_R_G0562_v1024.md#finding) | Valuation in the primary period argument. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected Task and scope of this review only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial question and completion boundary only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adopted common objective only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted domain, total measure and both alternatives, without a completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 allocation and observation requirement as context only. |
| [Finding](#finding) | [Tower question](../../strategies/Yin_S_G0020.md#tower) | Scope of the sign test and distinction from a norm bound, for context only. |
