---
author: Yin
---

# Independent review of the simultaneous movement comparison in C345 v964

## Finding

At 2026-12-26T15:57 UTC I completed this isolated agent review for Sheng Yin of the entire working [C345 v964](../../claims/Yin_C_G0345_v964.md#statement), SHA-256 `85FADC0E6ABDA80ACEF61968E21B27802A940EF932BB0F8C79458794E4D2B9C3`.
I had no role in developing the proof.
I formed my initial findings from this candidate and the relevant mathematical arguments in v268 and v270, taking the two external statements as quoted for that first pass.
Only then did I compare the source units, edition notes, fixed input decisions and relevant earlier findings.
I received no proof-development dialogue or defenses.

I find no gap in (1), the stronger fixed-point estimates (5) in their stated case, the deduction of (2), or the stated arithmetic specialization.
One joint law works for every group element, with an absolute constant and minimum block size independent of \(u\) and \(|X|\).
The review covers this intermediate result only.

### Kernels and the order of the choices

Quotienting by the kernel on \(X\) preserves the action on \(Y\) by hypothesis.
The simplicity argument works for \(b\ge9\).
The first nontrivial commutator has support at most six.
If it sends \(i\) to \(i'\ne i\) and fixes \(j,k\), the next commutator is \((i'\,j\,k)(i\,k\,j)\), a three-cycle.
The commutator test inside each simple factor extracts every factor on which a normal subgroup of \(D\) projects nontrivially.
Block transitivity and \(C_Q(D)=1\) then force every nontrivial normal subgroup of \(Q\) to contain \(D\).
The index bound follows since a proper subgroup of \(A_b\) of index below \(b\) would give an injection of \(A_b\) into \(S_{b-1}\).

The \(N\)-orbits have equal size.
When \(D\) acts nontrivially on their set, the action there of \(Q\) is faithful, and lifting a uniform orbit to a uniform point can only reduce the fixed-point event in (1).
Otherwise \(R\), the kernel on the orbits, maps onto a subgroup containing \(D\).
If one \(\pi P_C\) contained \(D\), all would, and
\[
 [P_C,R]\le P_C\cap R,\qquad
 \pi[P_C,R]\supseteq[D,D]=D .
\]
Each intersection is normal in \(R\), so iterating commutators retains \(D\) in the image while forcing pointwise fixation of all \(X\), a contradiction.
For a missing factor \(A_B\), the normal subgroup \(\pi P_C\cap D\) has trivial \(B\)-projection.
An element of \(\pi P_C\) moving \(B\) would give a nontrivial such projection upon commutation with a nonidentity member of \(A_B\).
An element preserving \(B\) must centralize \(A_B\) there, hence fix \(B\) pointwise.
Normality extends this to \(Y_C\), on which the induced group still contains all the separate alternating factors.

The choice of \(Y_C\) transports equivariantly because \(J_C\) preserves it.
The mixture of the conditional uniform laws on \(Y_C\) is therefore uniform on \(Y\), even if these sets overlap.
For a moved orbit the conditional mismatch is zero and the conditional movement on \(X\) is one.
On a preserved orbit the kernel on \(Y_C\) contains the transitive group \(N\) on \(C\).
This gives the required averaging for both inequalities with the same conditional product law.

As a test, take \(u\) copies of the affine action in the candidate, with independent affine groups and all permutations of the copies, on the disjoint unions of the point sets and of the label sets.
The translation kernel has these copies as orbits, and the pointwise stabilizer of one copy contains the full affine groups on the other copies.
For even \(u\), apply a coordinate derangement on half the copies and the identity on the rest.
A product law on the two full sets has mismatch at least \(1/4\).
The construction instead pairs the same copy on both sides, exactly as the missing-factor argument requires.

### Faithful action of the label group

One can fix the block and, in the intransitive case, a particular smallest orbit at the original base point, resolving ties there.
Transport by the same uniform \(w\) precedes the test of any \(g\).
In a transporter coset \(A_Bw_0\), the remaining \(v\) is uniform in \(A_B\), giving uniform \(y\) on \(B\) after averaging over \(v\), also for the subset choice.
Thus the conditional label movement is \(t/b\).
Bounding failure of the stabilizer test below by \((1-\epsilon)t/b\) and its joint success with label movement above by \(\epsilon\) suffices.

If \(t=0\) the two requirements are immediate.
With \(t>0\), \(H\cap A_B=1\) and \(gB=B\), two successful conjugates coincide since their quotient belongs to this intersection.
Fixing a moved letter while varying its image gives at least \(b-1\) conjugates.
When \(gB\ne B\), write \(s=kv\).
The quotient in the candidate is \(v^{-1}k^{-1}v(gkg^{-1})\) because the second factor is supported off \(B\).
For fixed \(k\) the first factor is unique if it exists, giving at most \(|C_{A_B}(k)|\) pairs.
Separating \(k=1\) yields the stated second moment and \(O(b^{-1/2})\) success.
For a test with linked blocks, take \(Q=(A_b\times A_b)\rtimes\langle\tau\rangle\) with the block swap \(\tau\), and \(H=\operatorname{diag}(A_b)\rtimes\langle\tau\rangle\).
The coset action is faithful since every nontrivial normal subgroup contains \(D\) and \(H\cap D=\operatorname{diag}(A_b)<D\).
Conjugating \(\tau\) by \((v,1)\) gives \((v^{-1},v)\tau\), so every \(v\) with \(v^2=1\) succeeds.
This rules out uniqueness of the conjugate in this test but is covered by the pair count.

For nontrivial proper \(L\), the restriction \(P\) normalizes \(L\), excluding \(A_B\le P\) by simplicity.
For a moved block the quotient in the opposite order restricts to \(s^{-1}v\), placing all successful choices in a single coset of \(P\cap A_B\) in \(A_B\).
For a preserved block with \(t>0\), consider the three possible types of \(P\).

* If \(P\) is primitive and has a nonidentity element of support at most twelve, then \(\mu(P)<b/3\) for large \(b\).
  The EFK16 statement gives the indicated product action with \(q=\binom m k\) and \(b=q^a\), where complementation allows \(1\le k\le m/2\).
  A coordinate permutation with a nontrivial cycle fixes at most \(b/q\) tuples.
  A nonidentity base permutation separates a moved pair in at least \(2\binom{m-2}{k-1}q^{a-1}\) tuples.
  For \(a\ge2\) one has \(q^{a-1}\ge\sqrt b\), and for \(a=1,\ 2\le k\le m/2\) the binomial factor is at least \(m-2\) with \(m\to\infty\).
  The natural action would contain \(A_B\).
  Thus the support bound is impossible uniformly.
  The identity and suitable three-cycles fixing \(i\) give \(b-1\) distinct images of \(i\) under the conjugates.
  Two such conjugates have nonidentity quotient of support at most twelve, a product up to conjugacy of a permutation of support at most six and a conjugate of its inverse.
  At most one test can succeed for each common \(v\), and each \(sv\) is uniform.
* In the intransitive case parity adjustment makes the transported orbit a uniform \(s\)-subset.
  Given \(y=i\) it is uniform among those containing \(i\).
  For moved \(i\) success requires \(gi\) in the subset, giving mismatch at most \((t/b)(s-1)/(b-1)\) when \(s\le b^{2/3}\).
  Subtracting mismatch from \(t/b\) gives a lower bound on failure.
  For larger \(s\) and \(t\le b^{2/3}\), separation of one moved pair forces failure with probability \(2s(b-s)/(b(b-1))\ge t/b\), while mismatch is at most \(t/b\).
  When both sizes exceed \(b^{2/3}\), each cycle of length \(d\ge2\) contributes \(\lfloor d/2\rfloor\) disjoint edges, for at least \(t/3\) in total.
  Independent membership at density \(s/b\) gives agreement probability at most \(1-s/b\) per edge.
  Size \(s\) is a binomial mode of mass at least \(1/(b+1)\), proving (4) and exponential decay up to a polynomial factor.
* For an imprimitive transitive \(P\), an odd within-part swap ensures uniformity over all equal partitions.
  The part \(U\) of a fixed moved letter \(i\) is uniform among \(s\)-subsets containing \(i\).
  If \(g\) permutes the parts, either \(gi\in U\) or every letter of \(U\) moves.
  The first event has probability \((s-1)/(b-1)\), and a uniform other member of \(U\) bounds the second probability by \((t-1)/(b-1)\).
  For \(t\le b^{2/3}\) the sum is at most \(1/2+o(1)\), enough for failure at least \(t/b\).
  For larger \(t\), preservation costs at most \((s-1)/(b-1)\) for \(s\le b^{2/3}\), or (4) times \(b/s\) for \(s>b^{2/3}\).
  Conditional on \(U\), the other parts are a uniform partition of its complement.
  For \(k=b/s\ge3\) a specified disjoint \(gU\) occurs with probability \((k-1)/\binom{b-s}s\), at most \((k-1)/\binom{b-s}2=O(1/b)\).
  This includes \(s=2\), where the probability is \(1/(b-3)\).
  For \(k=2\) an exchange requires opposite memberships on the disjoint edges, with probability \(1/2\) per edge before conditioning.
  Even a fixed-point-free involution gives just \(2^{b/2}/\binom b{b/2}\) for exchange, since one chooses one letter of each pair and conditioning on \(i\) halves both counts.

Here a small absolute success probability \(\delta\) bounds mismatch and gives failure at least \((1-\delta)t/b\).
All small-\(t\) cases also have mismatch at most \(t/b\).
These estimates require no union bound over elements or blocks.

### Transitive kernel and primitive action

If the kernel on a proper system of parts maps trivially to \(Q\), the action on parts satisfies kernel containment and its fixed fraction dominates that on points.
Otherwise the kernel maps onto a subgroup containing \(D\).
Transitivity of \(N\) gives \(\pi J_C=Q\) and transitivity of \(N\cap J_C\) on each part.
Now \(\pi P_C\) is normal in \(Q\), so exclusion of \(D\) by the earlier commutator argument forces \(\pi P_C=1\).
Induction within preserved parts uses exactly the same \(s(g)\) and bounds, with zero fixed points elsewhere.
Both inductions decrease the degree and introduce no accumulating error.

In the faithful primitive case a minimal nontrivial \(G\)-normal subgroup \(M\le N\) is transitive, and for \(g\) with a fixed point \(x_0\) the stabilizer \(H\) maps onto \(Q\).
When \(s(g)\ge b^{2/3}\), the disjoint directed edges or a whole moved block yield \(U\) disjoint from \(gU\) of odd size \(n\ge s(g)/3-2\).
The \(n\)-cycle is even and conjugating the chosen triple yields consecutive three-cycles.
The overlapping first two generate \(A_4\), and transitivity on ordered pairs supplies all triples involving each new letter.
The two lifted commutators preserve \(U\) on labels and restrict to the inverse generators there.
Consequently \(V\) surjects onto \(A_U\), which is nonabelian simple for the sizes in use.
The proof needs only this quotient.

An abelian \(M\) is elementary abelian by minimality and regular by faithfulness.
The action of \(H\) by conjugation is faithful since \(Mx_0=X\).
For \(r=\operatorname{rank}(g-I)>0\) the fixed fraction is \(p^{-r}\).
Each commutator has displacement rank at most \(2r\) by subadditivity for products and invariance under inversion and conjugation.
The sum \(W\) of the two images is invariant because each generator changes every vector by an element of \(W\).
In the kernel on \(W\), any two displacement maps compose to zero, so the kernel is abelian and has trivial image in the nonabelian simple group \(A_U\).
Thus \(n!/2\le|\mathrm{GL}(W)|\le p^{16r^2}\), giving \(r\log p\ge\sqrt{\log(n!/2)\log 2}/4\).
This exceeds \(\log b\) uniformly for large \(b\) by the lower bound on \(n\).

For nonabelian \(M\), the distinct conjugates of a minimal normal subgroup of \(M\) commute pairwise and generate \(M\).
Each is centerless by minimality and noncommutativity, hence intersects the product of the others trivially.
Normality inside one direct factor now implies normality in \(M\), proving simplicity.
The factor action of \(H\) is transitive since \(G=MH\).
If \(C=C_G(M)\) has nontrivial image, primitivity and commutation with transitive \(M\) make \(C\) regular.
Parametrizing by \(C\) and projecting uniform measure to \(\pi C\) bounds the fixed fraction by the fraction centralizing \(\pi(g)\).
For \(\pi(g)\ne1\) this centralizer misses part of some \(A_B\le\pi C\), giving index at least \(b\).

If \(\pi C=1\), in the kernel \(R\) on factors the simultaneous inner actions are exactly \(MC\), by cancelling their components with one element of \(M\).
Schreier applies to the finite nonabelian simple factor \(T\).
Thus \(R/(MC)\le\operatorname{Out}(T)^k\) is solvable, and its image \(\pi R\), normal in \(Q\), is trivial.
A nontrivial label action moves \(t\ge2\) factors.
Since \(R\le N\), for large \(s(g)\) the map \(V\to A_U\) factors through \(V/(V\cap R)\).
The two generators move at most \(2t\) factors each, so the factor image has order between \(n!/2\) and \((4t)!\), implying \(4t\ge n\).

### Fixed cosets

The conjugation action on \(M/M_{x_0}\) follows from \(gx_0=x_0\).
For proper projections a uniform representative in \(M\) gives independent uniform projected cosets, and fixedness descends to their tuple.
Each cycle of length \(h\ge2\) has at most one continuation per initial coordinate, giving the factor \(2^{1-h}\le2^{-h/2}\).

For surjective projections the kernel of forgetting the last factor is normal in that factor.
A full kernel separates it, while a trivial kernel gives a graph with exactly one earlier simple diagonal factor mapping onto \(T\), since the images are commuting normal subgroups.
The classes are intrinsic by the two-coordinate projection criterion.
A singleton class would force all factors into the point stabilizer by transitivity.
Class cosets are independent, each uniform on \(|T|^{h-1}\) possibilities for a class of size \(h\).
In a cycle of \(l\ge2\) classes, the first coset determines the others at a fixed point, giving probability at most \(|T|^{-(h-1)(l-1)}\le|T|^{-hl/4}\) since \(h\ge2\).

In a preserved class, identifying the diagonal coordinates forces the same automorphism \(\psi\) on each factor.
Equality of left cosets permits one common right multiplier \(a\).
If \(j\ge3\) factors move, there are at most \(\lfloor j/2\rfloor\) free moved coordinates for fixed \(a\), giving the bound \(|T|^{1-\lceil j/2\rceil}\le |T|^{-j/4}\).
For \(j=2<h\) one unmoved coordinate fixes \(a\), leaving at most one choice for the second moved coordinate given the first.
For \(j=h=2\) the uniform coordinate \(z_1z_2^{-1}\) goes to \(\psi(z_1z_2^{-1})^{-1}\).
If the set \(I\) inverted by \(\psi\) has density above \(3/4\), then for nonidentity \(v\in I\) more than half of \(T\) lies in \(I\cap v^{-1}I\).
Inverting \(v,z,vz\) forces \(vz=zv\), impossible for this many \(z\) since \(T\) is centerless.
Independence across cycles and \(2^{-1/4}\le\sqrt{3/4}\) now give \((3/4)^{t/2}\), at most \(1/b\) when \(4t\ge n\) in the large-support range.
This proves both bounds in (5).
For smaller support with nontrivial label image, \(f_X(g)\ge1/4\) dominates \(f_Y(g)\le b^{-1/3}\) for large \(b\), and the latter bounds mismatch.

### Nested subgroups and limits of the application

For a uniform element of \(I_i\), the conditional movement probability at \(x\) is \(1-1/|I_i x|\).
Nesting makes this profile nonincreasing, and its positive values are at least \(1/2\).
A positive tail past \(2a\) therefore forces the initial integral to be at least \(a\), proving (3), including \(a=0\) and zero-length intervals.
Under the common coupling, convexity gives \(\mathbb E[(F_y-F_x)_+]\le\epsilon\) at each time by averaging the mismatch over the subgroup.
By monotonicity and the Lipschitz bound, the difference of the expected initial positive parts in the direction \(Y-X\) is at most the integral of this bound, \(2a\epsilon\).
The relative inequality applies directly to the expected tail.
Discarding \(\epsilon\) times the nonnegative initial contribution on \(Y\) gives (2) at the same \(a\), without any restriction on the total weight.

The affine transposition fixes half the vectors.
For every given pair \(x,y\), translation conjugacy randomizes the tested vector while leaving the moved label set unchanged.
Averaging therefore gives mismatch \(f_Y(g)/2\) for any coupling of the uniform laws, ruling out a simultaneous relative mismatch error tending to zero.

Under v270's bounded positive measure and large compressed degree assumptions, \(v=d/w\), \(w\le2\) and \(u\ll_M\log^{212}(3d)\) give \(b=v/u\gg_M d/\log^{212}(3d)\).
Hence \(\epsilon\log d=o(1)\).
For several primes the additive charge is \(2\epsilon\sum_p a_p\), whose smallness requires control of the sum.
The comparison supplies a lower bound on \(X\) and proves no existence assertion about fields or Mahler measures.

### Input evidence

I checked the selected proved decisions and the relevant independent findings for v268 and v270 against the cited passages after the initial mathematical check.
The elementary factor arguments apply here without importing the arithmetic exclusions in v268.
I used the reviewed block statement of v270 only at its stated arithmetic scope.
I accept the Liebeck–Saxl statement in EFK16, author manuscript p. 31, Theorem 7.2, and Schreier's theorem as reported in Byo15, printed p. 891 after (3), at the statement scope of the cited source units.
I checked the hypotheses and deductions against those records and their edition locators.
I did not reopen the original papers, audit the classification proofs or repeat the upstream arithmetic proof chain.
JT26b provides motivation only.
This finding makes no Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v964.md#statement) | Both estimates in (1), uniformity, kernel containment and all filtrations, weights and thresholds in (2). |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_G0345_v964.md#layers) | Identity (3), averaging, additive and relative losses and the affine obstruction. |
| [Finding](#finding) | [Orbit reduction](../../claims/Yin_C_G0345_v964.md#structure) | Simplicity, normal subgroups, both orbit actions, missing factors and equivariant mixing. |
| [Finding](#finding) | [Faithful coupling](../../claims/Yin_C_G0345_v964.md#faithful) | Choice before testing the element, conditioning on transporter cosets and uniform marginals. |
| [Finding](#finding) | [Free factor](../../claims/Yin_C_G0345_v964.md#free) | Successful conjugates for preserved blocks and the pair count for moved blocks, including linked swaps. |
| [Finding](#finding) | [Proper projection](../../claims/Yin_C_G0345_v964.md#projection) | Normalizer, index test, primitive minimum support and averaging the small conjugations. |
| [Finding](#finding) | [Subsets and partitions](../../claims/Yin_C_G0345_v964.md#subsets) | Conditional membership, (4), equal partitions, disjoint images and complements in both support ranges. |
| [Finding](#finding) | [Transitive kernel](../../claims/Yin_C_G0345_v964.md#kernel) | Induction for (5) with unchanged label parameters and deduction of (1). |
| [Finding](#finding) | [Commutators](../../claims/Yin_C_G0345_v964.md#commutators) | Odd disjoint support, generation, lifts, restriction quotient and choice of a transitive minimal normal subgroup. |
| [Finding](#finding) | [Abelian case](../../claims/Yin_C_G0345_v964.md#affine) | Regularity, faithful linear action, displacement ranks and uniform factorial bound. |
| [Finding](#finding) | [Simple factors](../../claims/Yin_C_G0345_v964.md#factors) | Factor transitivity, regular centralizer, solvable quotient and the support of the two generators. |
| [Finding](#finding) | [Cosets](../../claims/Yin_C_G0345_v964.md#cosets) | Projected cosets, subdirect classes, fixed tuples, inversion and multiplication over disjoint cycles. |
| [Finding](#finding) | [Arithmetic scope](../../claims/Yin_C_G0345_v964.md#scope) | Block growth, logarithmic thresholds, summed losses and direction of comparison. |
| [Finding](#finding) | [C345 v268 normal subgroups](../../claims/Yin_C_G0345_v268.md#normal) | Minimal normal decomposition, transitivity on factors and subdirect diagonal induction only. |
| [Finding](#finding) | [C345 v270 statement](../../claims/Yin_C_G0345_v270.md#statement) | Independent alternating action and block size at bounded positive measure and large compressed degree. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Simple-factor and centralizer arguments for the unique minimal normal subgroup and the bound on block size. |
| [Finding](#finding) | [EFK16 U001](../literature/EFK16/Yin_U001.md#efk16-u001) | Theorem 7.2, strict one-third threshold and the two inclusions in product action. |
| [Finding](#finding) | [Byo15 U001](../literature/Byo15/Yin_U001.md#schreier) | Solvability of outer automorphism groups of finite nonabelian simple groups. |
| [Finding](#finding) | [EFK16 edition](../literature/EFK16/readme.md#edition) | Author manuscript and page locator for Theorem 7.2. |
| [Finding](#finding) | [Byo15 edition](../literature/Byo15/readme.md#yin) | Printed page 891 and PDF page 9 for the Schreier statement. |
| [Finding](#finding) | [C345 v268 decision](../../claims/Yin_C_G0345_v268.md#decision-primitive-standard-actions-reviewed) | Selected reasoning and review for the normal subgroup argument. |
| [Finding](#finding) | [C345 v270 decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Selected block statement, partition argument and review. |
| [Finding](#finding) | [R562 v268 finding](Yin_R_G0562_v268.md#finding) | Relationship and coverage of the simple factors and subdirect products. |
| [Finding](#finding) | [R562 v270 finding](Yin_R_G0562_v270.md#finding) | Relationship and coverage of the block bound, independent factors and centralizer. |
