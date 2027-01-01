---
author: Yin
---

# Signs of Artin orders and Frobenius returns in C387 v3

## Finding

At 2027-01-01T04:24 UTC I independently reviewed the entire working version of [C387 v3](../../claims/Yin_C_G0387_v3.md#statement) for Sheng Yin.
The SHA-256 of the file was `BE5D9F14F8773BBBD82D23D521BC21A7F6BF086584470235E5F2C454EE91EACB`.
I was the isolated Codex reviewing agent and took no part in developing the proof.
I formed my first findings from the fixed candidate and the mathematical passages of its dependencies with prior decisions and findings withheld.
I then compared the relevant fixed selections, their supporting findings and the cited source evidence.
I received no proof-development discussion or author defense.

I find the stated implications valid at their specified hypotheses.
The conclusion about both signs is conditional on the explicit analytic assumptions.
The return estimates and the permutation bound use no zero hypotheses.
Their application to shrinking records uses the additional inputs stated in (12).
The proposed lower bound for the complementary returns remains open.
This finding addresses the intermediate claim only.

### The spectral calculation

Removing factors of the variable preserves the log modulus on the unit circle.
In the centered Jensen formula the interior corrections cancel precisely the negative root logarithms in the constant term of the remaining polynomial.
Boundary zeros have integrable logarithms and zero correction.
This gives the total measure including the leading coefficient.

A trace determines the two roots of its quadratic, and equality of the two would give a torsion root.
Irreducibility and reciprocity give the inverter on \(K\) and transitivity on roots and pairs.
Inversion commutes with the action even if it is absent from \(G\).
Pair sums afford \(\chi_F\) and pair differences afford \(\chi_K-\chi_F\), with one invariant line in the former and none in the latter.
Each flipped fixed pair contributes two to \(M\), so \(M(1)=0\), \(m_M=1\) and \(M(c)=r\) for any inverse-pair action in the statement.
No assumption on the kernel of that action enters here.
The split, inert and ramified factors of the quadratic quotient in C387 v2 give respectively zero, positive odd-power and positive all-power coefficients in its negative logarithmic derivative.
For \(s\ge3\) the scalar bound at mean one has zero lower endpoint since the largest allowed even value below \(s\) is at least two.
At \(s=2\) that largest even value is zero, so positive mean does force a match.

For both permutation characters I used the hypotheses on their irreducible constituents before subtracting any common terms.
Averaging over inertia gives real traces for the virtual character at every prime and makes the chosen lift immaterial.
The permutation Euler products and direct sums give the zeta functions first in the half-plane of absolute convergence and then by continuation, so orders add even at common zeros.
The two genuine conductors multiply to \(D_K\).
Their signed logarithmic difference is \(-A\) since \(D_K=D_F^2 N_{F/\mathbb Q}\mathfrak d_{K/F}\).
The two signed dimensions at infinity sum to zero and differ by \(r\).

In the beta integral the same exponential majorant with a logarithmic factor works for the derivative at each fixed \(w\) in the right half-plane.
The summable remainders in the modulus expansion bound the logarithm on both sides, so division by the limiting gamma value is legitimate.
The chain factor \(1/2\) changes the two denominators into those of (8), and subtraction removes the constant terms.
The absolute sum of the paired exponential integrands is \(e^{-x\Re z}/(1+e^{-x})\).
At \(\Re z=1/2\) the resulting cosine kernel is integrable.
The damping kernel has mass \(2\pi\), so the cosine integral gives \(\pi(\psi(x)+\psi(-x))\), cancelling the prefactor in (7).
Thus the full gamma term is \(-k\int\psi(x)/(2\cosh(x/2))\,dx\), including at zero.
For \(k=r/2\) this gives \(-r c_\phi\).
The support omits even the first prime and the pole multiplicity is one.
The normalized autocorrelation gives the required tests and \(c_\phi>0\) by continuity at zero.
Nonnegativity of the transform gives the variation inequality, which grows at least linearly for \(r=d-2\) since \(A\ge0\).

After combining equal ordinates, polynomial growth permits integration of the rapidly decreasing weights against both parts.
Translation and scaling give exactly the phase and the factor \(\varepsilon\) in the matrix.
For fixed \(S\) the continuous terms are \(O_{V,S,\phi}(\varepsilon)\).
Local finiteness separates every other prime power from the chosen centers, including the logs of ratios of distinct primes.
The diagonal retains \(\log q_V\) and each off-diagonal entry meeting the origin retains precisely \(-v_p\).
For a class with \(V\ne0\), subtracting the two fixed-field counting asymptotics gives a positive multiple of \(X/\log X\) primes asymptotically in \((X,2X]\).
Each contributes at least a fixed positive multiple of \((\log X)^2/X\) to the squared norm.
Any prescribed finite set of exceptional primes can be avoided in this choice.
Choose the finite set before taking the limit so that \(\lVert v\rVert_2>|\log q_V|\).
The two eigenvalues on the indicated plane then have opposite signs even for conductor one.
Each part gives a positive semidefinite matrix, and finite mass of either part would make its matrix tend to zero entrywise.
Closedness of the two semidefinite cones excludes both alternatives.
This gives no bound uniform in the field on the primes used.

For the example I get \(Q(0)=3\), \(Q(2)=Q(-2)=-1\), no linear factor modulo two and remainder \(Y\) modulo the irreducible quadratic there.
The trace polynomial is irreducible of degree five and the embedding sending \(t\) into \((0,2)\) precludes a square \(t^2-4\) in the trace field.
The root above two yields a root of \(P\) above one.
The order discriminant has absolute norm one, forcing \(A=0\).
Modulo three the two factors of \(Y\Phi_5(Y)\) are separable and coprime and avoid both endpoint traces.
The ten distinct reductions force inertia to act trivially.
Exactly the two roots of \(X^2+1\) have fourth power one among these reductions, so Frobenius exchanges their lifts with their inverses.
This verifies the actual \(M(g_3)=2\) and the two eigenvalues \(\pm2\log(3)/\sqrt3\) under (7), independently of any freedom to choose other group lifts.

### Counting the returns

Changing the place conjugates Frobenius and permutes all the roots in the test together.
For \(\ell=1\) the residue order divides \(p^j-\sigma\) and hence \(m\).
For a larger cofactor the order may only divide \(\ell m\), so the explicit congruence at \(m\) is essential.
Each counted root already returns at \(m/p^{v_p(m)}\) since the residue multiplicative group has order prime to \(p\).
Unramifiedness gives integral depth at least one, and \(\min(a_0+1,pa_0)\ge a_0+1\) includes equality of the two arguments at \(p=2,\ a_0=1\).
Cancellation can only help this lower bound.
The rational norm multiplies all original embeddings once, even when reductions coincide at a prime dividing the power-basis index.
Thus the depth count is bounded by \(v_p(C_m)\) and summing gives \(W_B(m)\le\log C_m\).

All witnesses satisfy \(p^j\le1+Bm\).
For each contributing prime the maximum witnessing exponent exists even when the sign, exponent and cofactor depend on the root.
Every occupied pair cycle has length dividing some witnessing exponent and hence at most \(j_p\).
There are at most \(2j_p C(g_p)\) distinct roots to charge.
For each divisor of each \(\ell m\), adding a specified sign gives at most one possible prime power with positive exponent.
In particular the divisor one gives \(2^1\) for the plus sign and zero for the minus sign.
A resulting value of one, as for the divisor two with the minus sign, is no prime power of positive exponent.
Counting all cofactors bounds the number of primes by \(2\tau(m)B(1+\log B)\).
The extra depth costs at most \(\tau(m)-1\) in the sum of the depth multipliers.
Using \(j_p\log p\le\log(1+Bm)\) gives the constant six in (2), also when \(B=m=1\).
An empty prime range contributes zero.

In the determinant each distance \(h\) occurs \(T-h\) times and \(\sum h(T-h)=T(T^2-1)/6\).
The row norm bound on the circle and the maximum principle for the polynomial and its reverse give the estimate before any cyclotomic factors are discarded.
The original embeddings contribute \(a\mu\) to the sum of positive log moduli at the powered roots even with a degree drop.
Division by \(T(T-1)/2\) gives both coefficients of (3), including \(T=2\).
Solving this single inequality for \(\mu\) gives precisely the certification test (4).

Write \(X=aT\) and \(Y=1+BX\).
Using \(\tau(ah)\ll_\epsilon X^{\epsilon/2}\) and absorbing both logarithms into \((BX)^{\epsilon/2}\) gives (11) and the same bound on \(D_*\) without \(R(Y)\).
For the numerical condition \(J\le D_*d/2\), the lower bound \(J\ge X\lambda_d/3\) forces
\[
 X^{1-\epsilon}\ll_\epsilon d^{1+\theta(1+\epsilon)}/\lambda_d .
\]
This makes the set of triples finite at fixed degree and gives \(X\le d^{1+\theta+o(1)}\) uniformly by taking the upper limit before decreasing \(\epsilon\).
Also \(J\ge2\sqrt{da\lambda_d\log(2)/3}\), so \(J/D_*\ge d^{1/2-\theta-o(1)}\) uniformly.
The maximum range and minimum threshold thus depend only on the numerical data.
For any successful choice the maximum \(R(Y)\) is at least \(J/D_*>0\), so some prime up to \(Y_d\) meets the threshold fixed in advance.

### The group estimate and the remaining target

At each fixed degree bound only finitely many integer polynomials have measure at most \(\log 2\), by the coefficient estimate.
Strict decrease rules out a zero root and a proper factorization, and the leading and constant coefficients have modulus one below that ceiling.
Smyth's threshold gives reciprocity eventually.
If \(E=\mathbb Q(\alpha^n)\) were proper in \(K\), all extensions of an embedding of \(E\) would give the same modulus on \(\alpha\).
Thus for \(\gamma=N_{K/E}\alpha\) one has \(\mu=[E:\mathbb Q(\gamma)]m(\gamma)\), contradicting strict decrease at a lower degree.
A torsion quotient would collapse two images at a positive power, and a torsion product would give a torsion quotient with the inverse partner.
Consequently the compressed degree is \(d\) and \(w=2\) in the cited block estimates.
C345 v270 at ceiling one gives independent natural alternating groups on the pairs.
For different labels in one block the joint degree is at most \(2d(b-1)\) since fixing the first root fixes its block.
The height estimate of C901 v150 uses curve dimension one in ambient dimension two, giving exponent 18 before squaring.
Its (2) applies to any such block, including the full set, with \(d/(2(b-1))>u\).
This gives (12), and once \(b\ge4\) a three-cycle has a fixed pair and excludes regularity even in the Salem case.

Uniform projection and conditioning on one coset leave independent maps of specified parities on the source blocks.
For each block cycle, fixing all maps except one gives a uniform product in its parity class.
The first return to a chosen block identifies the cycles on its letters with the cycles on that whole union.
Disjoint block cycles use independent maps.
Insertion gives the moment factor \(1+(z-1)/i\) at size \(i\), and conditioning on parity costs at most two per block cycle, also for \(b=2\).
Taking \(z=R/(uH_b)\ge1\) gives (6) after discarding \(e^{-uH_b}\).
With \(uH_b\ll\log^{37}(3d)\), the negative term \(-R_d\log(R_d/(e uH_b))\) dominates \(u\log 2\) and gives the asserted bound for every fixed \(0<\xi<1/2-\theta\).
The conclusion concerns uniform group counting for the nonempty numerical set of triples.

Outside the event the function contributes at most zero to its mean.
Cauchy–Schwarz on the event and orthogonality obtained by averaging on the complex Hom spaces give (13) after subtracting the squared trivial coefficient.
The prescribed separate charges therefore exceed even \(b_0 x\log x\) eventually throughout \(2\le x\le Y_d\), since \(\sqrt{x}\log x\) grows at most polynomially there.
A surjection has equal fibers, so the same comparison holds on a covering group.
It excludes a positive certificate from those charges alone and leaves actual errors and prime occurrence undetermined.

The complementary count excludes every pair admitting any witness in (10) with \(\ell\le\lfloor d^{1/3}\rfloor\).
Its actual congruence suffices for the same valuation argument, with finite support from \(C_m\) even without the size restriction on \(p\).
For \(a=1\) and \(T=\lceil\sqrt{d\log d}\rceil\), division of (3) by \(\sqrt{d\log d}\) gives constant term \(1/2+o(1)\) and coefficient \(1/3+o(1)\) on \(\mu\).
The proposed triangular mean would therefore imply \(\mu\ge3\eta-o(1)\).
The preceding bounds leave the proposed lower estimate unproved.

### Source evidence and limits

I used the retained statement and applicability evidence for Den09, Hay59, JR17 and KW22.
Hay59 supplies the centered formula and the boundary argument despite the defective general display in the electronic edition.
The selected JR17 identities agree across the recorded editions despite the bibliographical discrepancy.
I checked the determinant locally and used R1255 for the attribution to Dub01.
The record application retains the cited proof boundaries, including the primitive action exclusions used in C345 v270 and the height theorem used in C901 v150.
I checked their application here without repeating the underlying classification or the source proofs.
The earlier self-reviews of C383, C387 v2, C388 and C389 retain that relationship.
In the comparison with C901 v32, the twelfth-root twist multiplies total measure by the relative compositum degree \(1,2\) or \(4\).
Incompatibility would cost at least half the nonreciprocal threshold, and the compatible basis has discriminant \(-1\).
I use no assertion that the output preserves strict minimality.

For the tensor papers I used the notes on the editions of 30 December 2026.
The retained Paper I note agrees with the transform sign, positive conductor term, inertia traces and conjugate coefficients in (7).
I checked the hypotheses in the form explicitly imposed in C387 v3.
I did not inspect the original PDFs or establish the primitive formula, holomorphy or zero locations.
The note covers the later formula and leaves the separate attribution of the arithmetic Frobenius convention to Theorem 8.8(1) on page 152 unchecked here.
This locator limitation does not affect the conditional calculation.
The four tensor comparisons concern common powers, averaged local gains, limiting ranks and prescribed split-prime diagrams.
None supplies the missing valuation estimate or enters the proof as a theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Spectral and arithmetic bounds](../../claims/Yin_C_G0387_v3.md#statement) | I checked all domains, normalizations, quantitative assertions and dependencies of (1) through (6). |
| [Finding](#finding) | [Inversion character](../../claims/Yin_C_G0387_v3.md#origin) | I checked how the two questions use the earlier observable and its scalar limitation. |
| [Finding](#finding) | [Explicit formula](../../claims/Yin_C_G0387_v3.md#formula) | I checked the primitive hypotheses, inertia averages, zero multiplicities, conductors and real places. |
| [Finding](#finding) | [Gamma term](../../claims/Yin_C_G0387_v3.md#gamma) | I checked (8), the limit at zero, transform constants, admissible tests and the variation bound. |
| [Finding](#finding) | [Two spectral signs](../../claims/Yin_C_G0387_v3.md#signs) | I checked every center in (9), the order of choices and the exclusion of finite mass for either sign. |
| [Finding](#finding) | [Trivial relative discriminant](../../claims/Yin_C_G0387_v3.md#example) | I checked irreducibility, both reductions and the specific unramified Frobenius at three. |
| [Finding](#finding) | [Common exponent](../../claims/Yin_C_G0387_v3.md#returns) | I checked (10), actual return, both signs, varying witnesses, valuation depth and divisor counting. |
| [Finding](#finding) | [Determinant and size](../../claims/Yin_C_G0387_v3.md#norms) | I checked all embedding multiplicities, the constants of (3) and the uniform estimates in (5) and (11). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0387_v3.md#records) | I checked the record descent, the two cited inputs to (12) and the nonregularity consequence. |
| [Finding](#finding) | [Permutation cycles](../../claims/Yin_C_G0387_v3.md#cycles) | I checked the parity conditioning, (6), the finite set of triples and the exponential estimate. |
| [Finding](#finding) | [Character errors](../../claims/Yin_C_G0387_v3.md#comparison) | I checked (13), the hypothetical charges and the scope under pullback. |
| [Finding](#finding) | [Remaining arithmetic question](../../claims/Yin_C_G0387_v3.md#scope) | I checked the comparisons and the implication of the proposed lower bound for returns without witnesses. |
| [Finding](#finding) | [C387 v2 (1)](../../claims/Yin_C_G0387_v2.md#matching-induced-character) | I used the two eigenspaces of inversion and the trivial multiplicity for a general reciprocal input. |
| [Finding](#finding) | [C387 v2 (4)–(7)](../../claims/Yin_C_G0387_v2.md#matching-small-field-euler-product) | I checked the three quadratic Euler factors and the conductor of the difference space. |
| [Finding](#finding) | [C387 v2 (12)–(13)](../../claims/Yin_C_G0387_v2.md#matching-scalar-moment-stop) | I checked the earlier scalar obstruction at its matching threshold as motivation. |
| [Finding](#finding) | [C345 v73](../../claims/Yin_C_G0345_v73.md#relative) | I checked the discriminant tower and the endpoint bound from the relative order. |
| [Finding](#finding) | [C388 v1 (13)](../../claims/Yin_C_G0388_v1.md#lehmer-nonregular-joint-control) | I used the polynomial and its trace, then determined the actual lift at three directly. |
| [Finding](#finding) | [C383 v1 (10)](../../claims/Yin_C_G0383_v1.md#matching-union-local-cost) | I checked the original norm convention and the single-prime lifting argument extended here. |
| [Finding](#finding) | [C147 v6](../../claims/Yin_C_G0147_v6.md#harmonic) | I used the determinant estimate with parameter T before truncation. |
| [Finding](#finding) | [C933 v35 (9)](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, reciprocity and preservation of degree at every positive power. |
| [Finding](#finding) | [C345 v264](../../claims/Yin_C_G0345_v264.md#labels) | I checked the definitions of compression, labels and blocks used in the two group inputs. |
| [Finding](#finding) | [C345 v270 (1)](../../claims/Yin_C_G0345_v270.md#statement) | I checked the bounded-measure hypothesis and the natural action on the actual labels. |
| [Finding](#finding) | [C345 v270 block kernel](../../claims/Yin_C_G0345_v270.md#partition) | I checked the exclusion of linked diagonal factors at the cited primitive action inputs. |
| [Finding](#finding) | [C901 v150 (2)](../../claims/Yin_C_G0901_v150.md#statement) | I checked the unrestricted block bound with two roots per label. |
| [Finding](#finding) | [C901 v150 height argument](../../claims/Yin_C_G0901_v150.md#curve) | I checked the joint-degree substitution and constants in the block estimate. |
| [Finding](#finding) | [C995 v1](../../claims/Yin_C_G0995_v1.md#actions) | I compared the initial passage to the pair action at ceiling one. |
| [Finding](#finding) | [C389 v1](../../claims/Yin_C_G0389_v1.md#regular-trace-joint-error-gate) | I checked the regularity hypothesis of the Salem comparison only. |
| [Finding](#finding) | [C901 v32 (1) and (4)](../../claims/Yin_C_G0901_v32.md#statement) | I checked the measure threshold and finite discriminant conclusion used for comparison. |
| [Finding](#finding) | [C901 v32 (6)](../../claims/Yin_C_G0901_v32.md#generation) | I checked the degree multiplier after the norm and twist. |
| [Finding](#finding) | [C901 v32 inversion](../../claims/Yin_C_G0901_v32.md#involution) | I checked the compatibility condition and its small-measure consequence. |
| [Finding](#finding) | [C901 v32 basis](../../claims/Yin_C_G0901_v32.md#basis) | I checked the unit discriminant including the dyadic places. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used Haar probability and the natural logarithm from arXiv v1, pages 1–2. |
| [Finding](#finding) | [Den09 U001 deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the root sum after removing the monomial. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the centered formula (1.2) and the boundary-zero qualification on printed pages 3–4. |
| [Finding](#finding) | [JR17 U001](../literature/JR17/Yin_U001.md#jr17-u001) | I used the permutation identities and direct sums in sections 2.2, 2.4 and 2.5, including (2.3). |
| [Finding](#finding) | [KW22 U001](../literature/KW22/Yin_U001.md#kw22-u001) | I used the first display on page 1 of arXiv v2 for one fixed splitting field over the rationals. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the descent and twist comparisons. |
| [Finding](#finding) | [AV12 U001](../literature/AV12/Yin_U001.md#av12-u001) | I checked Theorem 1.1 at ambient dimension two for the cited plane curve. |
| [Finding](#finding) | [AV12 degree](../literature/AV12/Yin_U001.md#degree-of-definition) | I checked that a defining hypersurface gives the needed upper bound on the degree parameter. |
| [Finding](#finding) | [Paper I, section 8.4](../literature/Ope26af/readme.md#zeros) | I compared the retained account of Lemmas 8.10 and 8.12 and (8.5)–(8.6) with the explicit assumptions. |
| [Finding](#finding) | [Paper I, Theorem 2.2](../literature/Ope26af/readme.md#price) | I checked the common tensor power requirement at statement level. |
| [Finding](#finding) | [Paper I, Theorem 3.1](../literature/Ope26af/readme.md#local) | I checked the average over local laws at statement level. |
| [Finding](#finding) | [Paper VII.A, Theorem 1.1](../literature/Ope26ag/readme.md#sections) | I checked the prescribed words and normalized ranks at statement level. |
| [Finding](#finding) | [Paper VII.B, Theorem 1.1](../literature/Ope26ah/readme.md#specialization) | I checked the split-prime and diagram requirements at statement level. |
| [Finding](#finding) | [R592](Yin_R_G0592_v1.md#current-matching-euler-scalar-finding) | I compared the prior self-review for C387 v2 with the representation and Euler identities. |
| [Finding](#finding) | [R562 v73](Yin_R_G0562_v73.md#endpoint-height-review) | I checked the coverage of the relative discriminant argument. |
| [Finding](#finding) | [R593 on C388](Yin_R_G0593_v1.md#current-joint-matching-separation-finding) | I checked the scope of the earlier trace computation and choice of lifts. |
| [Finding](#finding) | [R588](Yin_R_G0588_v1.md#current-matching-average-kernel-union-finding) | I checked the earlier valuation scope at two and at primes dividing the index. |
| [Finding](#finding) | [R1255](Yin_R_G1255_v1.md#finding) | I used the recorded check of Dub01, section 3, printed page 283, for attribution. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the coverage of the descent in C933 v35. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | I checked the scope of the label definition and independence of distinct labels. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I checked the input boundary for the natural alternating groups and their independent action. |
| [Finding](#finding) | [R562 v1210](Yin_R_G0562_v1210.md#finding) | I checked the coverage of the two-root estimate for arbitrary blocks. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I compared the identification of the original inverse pairs and the block parameter. |
| [Finding](#finding) | [R593 on C389](Yin_R_G0593_v1.md#current-explicit-regular-prime-finding) | I checked the restricted domain of the regular trace estimate. |
| [Finding](#finding) | [R562 v1089](Yin_R_G0562_v1089.md#finding) | I checked the scope of the norm-one family and its relative integral basis. |
