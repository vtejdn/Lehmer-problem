---
author: Yin
---

# Independent review of prediction and recovery for three overlapping colored sums

## Finding

At 2026-12-20T19:30 UTC I found the full [C933 v96 proposition](../../claims/Yin_C_G0933_v96.md#statement) and its argument through (21) mathematically supported under the stated sequence and sampling hypotheses.
This includes the joint congruence cost, all three list rates uniform in \(L\), the separate assertion with one observed determinant and the conditional recovery result.
The rates average over the observations under the specified conditional law.
Only the auxiliary modulus is shown to have full split weight on the scale \(a\).
The hypothetical sequence is neither constructed nor excluded, so neither alternative of the unrestricted Lehmer problem follows here.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context outside proof development and repair.
I verified the 44,551 working bytes of v96 through line 685 before any decision append, with SHA-256 `4B27BAA15F39AEDAB0A1EC5DB56356DE91C0B8BA0B6A82896458AC45D81A4263`.
I first examined the fixed candidate, applicable rules, Task requirements and necessary mathematical inputs, withholding earlier review conclusions until I had formed my findings.
I then compared the selected decisions, earlier findings, relationships, bindings and source evidence with the uses below.
The strategy history, proposer dialogue and defenses were outside the review.
This is an independent key-step review with no adoption or Task completion decision.

### Orders, scale and residue fields

Monicity and reciprocity give \(\alpha,\alpha^{-1}\in O\), and irreducibility and positive measure exclude torsion.
Reciprocity gives inversion as an automorphism moving \(\alpha\) and fixing \(\theta\).
The quadratic equation gives degree two over \(\mathbb Q(\theta)\), and reduction of powers gives \(O=A\oplus\alpha A\) with \(A=\mathbb Z[\theta]\) by taking fixed elements.
Thus \(4\mid n\), and neither modulus vanishes since \(x\) is a nontorsion unit and cannot be \(2\) or \(1/2\).
Expansion gives the stated norm form and the determinant with the sign \(x_1y_0-x_0y_1\).
The direct sum gives \(A\cap sO=sA\), and multiplication by \(s\) on the two full lattices gives log indices \(t\) and \(2t\).
The five congruence coordinates have ambient rational rank \(5D\) and log index \(5t\), without an independence assertion.

Voutier's bound on the total measure gives \(d^{3/2}\log d/a=O(\log^4(3d)/\sqrt d)\to0\).
The squared absolute value of the embedding determinant of the power basis is \(\lvert\operatorname{disc} K\rvert[\mathcal O_K:O]^2\).
The matrix row norms are at most \(\sqrt d\max(1,|\sigma\alpha|)^{d-1}\), giving the stated field and order costs.
The height of \(x\) in \(K\) is \(H=a/(2d)\) even if \(x\) generates a proper subfield.
It diverges, ensures escape from each fixed finite root set and dominates \(d^{1/2}(1+d^{-1}\log|\operatorname{disc}K|)\).
The two Laurent targets have simple nonzero roots \(\{1,-1\}\) and \(\{2,1/2\}\).
Their extreme monomials have projective height \(2H\) by the unit product formula.
Thus multiplying the normalized estimates of v54 by \(d\) gives log norm \(a+o(a)\) and excess \(o(a)\) for either target.
Multiplication by \(\delta\) adds at most its log absolute norm to the excess, bounded by \(d\log 2+2\mu\) since the sum of absolute logarithms of the conjugate moduli of \(\alpha\) is \(2\mu\).
This gives (4) and \(t=a/2+o(a)\).

Reduction of \(\mathcal O_K\) at all distinct prime factors has image of log size \(2t+o(a)\) by (4) and the Chinese remainder theorem.
Passing to \(O\) loses at most \(\log[\mathcal O_K:O]\) by the surjection of additive quotients.
The kernel on \(O/sO\) and its restriction to \(B\) therefore have log size \(o(a)\).
The counts below and above the rational cutoff \(\sqrt d\) are bounded by \(d\sqrt d\) and \(4t/\log d\), respectively.
Each coordinate image of \(A\) is a finite field, and distinct maximal kernels are comaximal, so retaining one per kernel preserves the image size and gives a full product of the image fields.
The chosen primes of \(\mathcal O_K\) contract to distinct primes of \(\mathcal R\) since further contraction to \(A\) distinguishes them.
In the comparison with \(t=\sum_{\mathfrak p}v_{\mathfrak p}(s)\log\mathrm N\mathfrak p\), omitted primes cost their full weight and a proper subfield or a repeated prime costs at least half the corresponding weight.
All these losses together are \(o(a)\).
The additional exclusion costs at most \(\log|N_{F/\mathbb Q}(6\delta^2)|=o(a)\).
This proves (5), including the split weight \(b+o(a)\) and \(0\le b\le t\).

The remaining quadratic algebras are separable since \(\theta^2-4=\delta^2\).
The field case has anisotropic norm, while the split case has exactly two isotropic lines, each with a generator \((1,\kappa)\).
For \(s_*\) the field case would make \(x\) a scalar \(2\) or \(1/2\) fixed by inversion, forcing \(4=1\) in characteristic greater than three.
This proves \(b(s_*)=t+o(a)\) without a corresponding inference for \(s_n\).

### Boxes and the sampling law

The two extensions of each \(\tau\) have reciprocal values on \(\alpha\), so their positive logarithms sum to \(u_\tau\) and \(\sum_\tau u_\tau=\mu\).
The word radii have log product \(a+d\log n\).
The two products in each numerator are bounded separately by \(n^2 e^{nu_\tau}\).
Switching extensions negates \(\delta\), so the determinant denominator contributes half its log absolute norm in \(K\).
Both quotient boxes thus have log product \(t+o(a)\) and conjugate-symmetric radii, even at very small denominator values.

For (6) put \(r_0=\max(1,(\prod L'_\sigma/M_0)^{1/m})\).
A real interval has length at most \(L'_\sigma/(2r_0)\), and the complex diagonal is still strictly shorter than \(L'_\sigma/r_0\).
A nonzero same-cell difference would violate the norm bound, and the \(m\) real directions give at most \((5r_0)^m\) cells.
A residue modulo \(sO\) has at most \(e^{o(a)}\) lifts in the word box because a nonzero difference has absolute norm at least \(e^{2t}\).
Passing to the two coordinates of (5) multiplies the bound by at most \(|I|^2\).

For ideals of log norm \(O(a)\) the small primes contribute \(O(d^{3/2}\log d)\) to the log divisor count, and larger primes have exponent sum \(O(a/\log d)\).
Both costs are \(o(a)\).
Integrality bounds the sum of the floor indices of a nonzero generator by \(O(a)\), giving \(\exp(O(d\log(2+a)))\) bins.
In each bin the radii product is at most \(e^m\) times the ideal norm, so (6) controls every unit multiple.
For \(Q(y)\ne0\) the ideal of \(y\) divides that of \(Q(y)\) in \(\mathcal O_K\), whose log norm is twice that of \(y\).
The zero fiber is a singleton.
In (7) the cross term is \(+\delta J_{12}\), and the product vanishes exactly on \(\Delta\).
Otherwise its log norm is at most \(2a+2d\log(2n)\), and fixing the divisor generator \(X_1-X_2\) fixes \(X_1+X_2\) and hence both entries.

The five equations are the binary color returns by addition and subtraction in a torsion-free group.
The four binary coordinates give sixteen labels and rank five in v88 (5), with \(d\log(8n)=o(a)\) and relative error tending to zero.
Thus \(\Pr(\mathcal E)=e^{-5a+o(a)}\).
At fixed \(W\) the singleton tests condition the four signs separately, including the empty support case.
Given \(W,\mathcal E\) and the first coloring, the other three are independent uniform valid choices with replacement, and applying the same fixed sign multiplier gives three independent copies.
This collision argument precedes the extra observations.

For (8) the starting law is instead the original one given \(\mathcal D_0\).
The occupied digits are independent fair signs and the Walsh matrix times its transpose is \(16I_{16}\).
Thus the full maximum atom is the product of the sixteen cell maxima.
A sign sum is an injective affine transform of a bit sum for each fixed cell.
These maxima cannot increase under adding sites, so v69 (12) bounds the expected product by the product of expectations with marginal retention \(1/32\).
The estimate of v68 (1) takes the maximum before averaging and uses all \(n\) original sites.
Its fixed-input replication removes the initial cutoff before the degree varies, and the relative error \(C_0e^{-c_0/(32\mu)}\) tends to zero.
This verifies the applicability of v95 (11) with the full tuple unchanged.
For each fixed \(\mathcal D_0\), counting tuples on \(\mathcal E\) fixes five coordinates at zero and leaves at most \(e^{8a+o(a)}\) joint possibilities for the eight entries in \(T_0\).
Multiplying the uniform count \(M\) by this number and the expected maximum \(e^{-16a+o(a)}\) or less, then dividing by \(\Pr(\mathcal E)\), gives the bound \(M e^{-3a+o(a)}\).
This allows separate lists for each observation within the count and requires no pointwise estimate after conditioning on those observations.

### Counting the congruence events

For three independent copies on at most \(m\) classes the sum of cubed masses is at least \(m^{-2}\).
The reduced norm has at most \(e^t\) values.
For scalar orbits, each field contributes \(q+2\) choices including zero.
The idempotent power of \(uv\) exists by eventual periodicity, and the proposed unit and inverse multiply to \(e^2(uv)^k+1-e=1\).
Every orbit above a given image orbit therefore meets one fiber of size \(|I|^2\).
There are at most \(e^{t+o(a)}\) orbits, and equality of orbits suffices for determinant vanishing.
This gives the separate lower bounds.
For the upper bounds the first column and two residuals give at most \(e^{a+2t+o(a)}\) triples by the norm fibers.
For collinearity each nonzero triple determines its line, giving \(1+(q+1)(q^3-1)\) choices per field including zero and \(e^{4t+o(a)}\) triples after lifting.
Both counts in (8) give log probability at most \(-2t+o(a)\).

At nonzero common norm the two scalar multipliers must square to one.
At zero norm collinearity forces a single isotropic line unless all columns vanish, in which case signs already suffice.
There are at most \(6^{\#\mathcal P}\) patterns.
In a fixed pattern the first column costs \(2v+w\) and each further column costs \(w\) in the logarithm up to \(o(a)\).
The resulting \(2v+3w\le2t+b+o(a)\) yields the joint upper bound.

For the converse the idempotent \(e\) lifting the split indicator separates two additive summands with log sizes \(b+o(a)\) and \(t-b+o(a)\).
On the first, multiplication by \(e+\theta\kappa+\kappa^2\) takes values in \(I\).
Its kernel has index at most \(|I|\), and the map \(z\mapsto z(e,\kappa)\) is injective there by the first coordinate.
Three independent choices of this parameter give exact zero norms and determinants in that summand.
The complementary summand uses two free coordinates repeated in the three columns.
Thus the subgroup in \(B^6\) has log size \(3b+2(t-b)+o(a)\) and additive log index \(4t-b+o(a)\).
No multiplicative orbit count is needed for this joint lower bound.

With labels fixed the two independent bit words have identical observation laws on at most \(e^{5a+4t-b+o(a)}\) values.
Their collision probability is at least the reciprocal of the support size, so the log index enters only once.
Subtraction gives all five exact returns and membership of the difference triple in the subgroup, so this bounds the actual probability of \(G\) from below.
Averaging and dividing by the return probability gives the matching conditional exponent \(-4t+b\).
Dividing by the separate norm rate gives the last line of (1).
The zero word gives positive probability to \(\mathcal E\), \(\mathcal E\cap\mathcal N\) and \(G\).
For tests contained in \(G\), (8) now gives (10) since \(-3a+4t-b=-2t-b+o(a)\).

On \(\Delta\) the second column costs at most a factor two after the first, giving log count at most \(2v+2w+o(a)\).
The all-equal event costs at most \(2a+o(a)\) given the returns by the three-copy collision on the word box.
It implies both tests and all three joint target entries vanish.
Dividing by the joint rate gives the matching exponent \(-b\) under \(G\).
Off \(\Delta\), counting \(H_{12}\), the selected residuals, their pair fibers and the last column gives at most \(L e^{t+w+o(a)}\) triples.
Using (10), \(w\le b\) and the probability cap proves (3).
Fixing \(H_{12}\) and allowing the entire residual box gives the same count with \(L\) replaced by one, proving (11).
If \(b\ge\eta a\), the complement of \(\Delta\) has conditional probability tending to one, and choosing the most probable \(L\) residuals from at most \(e^{t+o(a)}\) values proves the matching conditional rate.

### Height and the short combination

For a nonzero vector, the norm of any nonzero coordinate lies between \(e^g\) and \(e^M\) in absolute value.
Thus \(h=M-g\) is nonnegative and equals \(D\) times the absolute projective height, with zero coordinates omitted from the maxima and the ideal generators.
Deleting coordinates while retaining a nonzero vector can only decrease \(M\) and increase \(g\).
For (12) the Euler product majorizes the ideal sum since at most \(D\) primes lie over each rational prime and their norms are at least that prime.
At exponent \(1+1/d\) the added log cost is at most \(y/d+D\log(1+d)=o(a)\) uniformly for \(0\le y=O(a)\).
The floor indices have sum \(O(a)\) and \(g\le t+o(a)\), giving \(e^{o(a)}\) groups and variation \(O(D+1)\) within a group.
For a fixed content ideal the reduced radii have log product \(M+O(D)\), giving \(e^{h+o(a)}\) choices per coordinate by (6).
Summing over ideals gives \(g+2h\le t+h+o(a)\) in the log pair count.

The determinant orientation gives \(\mathbf U\times\mathbf V=-s\mathbf p\), hence both rows annihilate \(\mathbf p\).
The sign congruences put both rows in the prescribed line, while at a chosen isotropic line the rows obey the prescribed slope relation.
The elements \(1\) and \(\alpha^j+\alpha^{-j}\) for \(1\le j<D\) give a unitriangular change from the power basis of \(A\) by the quadratic recurrence.
At \(\rho=2a\) the coefficient ranges give at least \(e^{3\rho}\) vectors with the stated radii since \(\sum_\tau\log C_\tau=D\log(2D)+D\mu=o(a)\).
Fixing common dot residues costs at most \(v\) in the logarithm.
In a cross product fiber the scalar differences multiply \(\mathfrak h\) into \(\mathcal R\), so their absolute norms are at least \(e^{-g}\) when nonzero.
Using one point as origin and the largest coordinate at each embedding, (6) bounds a fiber by \(e^{\rho-M+g+o(a)}\), since \(\rho>h\) eventually.

The resulting distinct products have log count at least \(2\rho+h-v-o(a)\).
Omitting a maximal coordinate of \(\mathbf p\) in the perpendicularity equation leaves two coordinates per embedding, hence \(2D\) real directions after pairing conjugates.
The omitted difference is bounded by the sum of the two retained moduli without any positivity assumption on the bilinear form.
The radius divided by the proposed mesh is \(2\exp((2\rho+h-v-E_d)/(2D))\), tending uniformly to infinity since \(v\le t\), \(h\ge0\) and \(a/D\to\infty\).
The log cell count is at most \(2\rho+h-v-E_d+O(D)\).
The preceding errors are uniform in the vector and pattern, so \(E_d=o(a)\) can exceed them and the fixed dimensional losses.
The difference of two distinct products in a cell is nonzero and comes from a difference satisfying all sign congruences.
The factors from complex diagonals and the omitted coordinate cost \(O(D)\) in the logarithm, proving (14) with one choice for the whole fiber.

### The determinant fiber

For a nonempty fiber \(J(Y,X_i)=-s z_i\), so \(Y\ne0\) and \(\mathfrak c\) divides \((s z_i)\) for any nonzero \(z_i\).
This ideal has log norm at most \(t+Z=O(a)\), leaving \(e^{o(a)}\) choices of \(\mathfrak c\).
The rows belong to the \(\mathcal R\)-module \(\Lambda\) and the sign dot products vanish, giving \(\mathfrak c\subseteq\mathfrak r\subseteq\mathfrak v\) and \(q\ge r\ge v\).
Subtracting a multiple of \(\mathbf p\) at a largest coordinate leaves two coefficients bounded by \(Z_\tau/P_\tau\).
Both extensions contribute, giving \(C\le a+2Z-2M+o(a)\le a+v-h+o(a)\).
Integrality gives \(C\ge0\), so the bins in (15) have subexponential count and \(C\) varies by at most \(d\) within each.

At a slope prime \(\mathfrak p\), each sign congruence difference of the row \(\mathbf V-\kappa\mathbf U\) lies in \(\mathfrak p\mathfrak q\) for the corresponding distinct sign prime \(\mathfrak q\).
Multiplication by every element of \(\mathfrak p^{-1}\) therefore preserves integrality, those congruences and the zero dot product.
Thus \(\mathfrak p^{-1}(Y_1-\kappa Y_0)\subseteq\mathfrak r\), giving (16) by invertibility in the maximal order.
For a value or difference with fixed \(\mathfrak c\), put \(E=D_1-\kappa D_0\).
The relative norm of \(D_0+\alpha D_1\) is
\[
 (1+\theta\kappa+\kappa^2)D_0^2+(\theta+2\kappa)D_0E+E^2 .
\]
When \(\mathfrak c\) and \(\mathfrak r\) both have order \(m\) at \(\mathfrak p\), the first coefficient has order at least one and \(E\) has order at least \(m+1\).
This gives order at least \(2m+1\), in addition to the general divisibility by \(\mathfrak c^2\) at all primes.
The weight lost at strict inequalities is at most \(q-r\) by \(\mathfrak c\mathfrak r^{-1}\).
Taking the absolute norm of the relative norm yields the lower log bound \(q+w+r\) in \(K\) for each nonzero value or difference.
It applies to \(Y\) itself, so (6) in a nonempty bin gives (17) without losing a positive part.

At fixed \(Y\) the two independent linear constraints given by \(\mathbf p,\boldsymbol\ell\) force every difference of triples into the line spanned by \(\mathbf z\).
The equality of the determinants with \(Y\) forces the multiplier on that line to belong to \(FY\) since the alternating form on the two-dimensional \(F\)-space is nondegenerate.
This proves (18) also when one coordinate of \(Y\) vanishes.
The two difference rows \(cY_j\mathbf z\) belong to \(\Lambda\).
For each \(\mathbf u\in\Lambda\) the product \(\mathbf u\times(cY_j\mathbf z)=-cY_j(\boldsymbol\ell\cdot\mathbf u)\mathbf p\) vanishes modulo every sign prime.
Taking all entries and both rows gives \(c\mathfrak c\mathfrak r\mathfrak h\subseteq\mathfrak v\), also for differences of scalars.
The scalar norm threshold is therefore \(e^{v-q-r-g}\).
Taking the geometric mean of the two extension bounds at each \(\tau\) yields the log radius product \((a-C)/2-Z+o(a)\) in \(F\), which proves (19).

Multiplication of (17) and (19) leaves the larger of \(C-q-w-r\) and \((a+C)/2-Z-v-w+g\) up to \(o(a)\).
The first is at most \(a-h-v-w+o(a)\) by \(q,r\ge v\) and the second bound of (15).
The second is at most \(a-M-v-w+g+o(a)\) by the first bound of (15).
Both reduce to \(t-h+o(a)\).
The variation within bins and the sums over bins and ideals cost \(o(a)\) in the logarithm.
This proves (13) for every nonzero vector, counting all triples in the word box with the pattern even without requiring word realizability.

### Third determinant, recovery and joint prediction

At a sign prime the alternating expansion has signs \(H_{23}+\varepsilon_3H_{12}-\varepsilon_2H_{13}\).
The two differences each vanish in both coordinates, so the numerator belongs to \(\mathfrak p^2\).
Exactly one power is lost on dividing by \(s\).
Thus the third entry lies in a fixed coset modulo \(\mathfrak v\) per pattern, giving at most \(e^{t-v+o(a)}=e^{w+o(a)}\) choices and at most \(e^{b+o(a)}\) overall for each observed pair.
Selecting the most probable values gives the lower rate for \(H_{23}\).

For a nonzero pair, (12) and (13) give cancelling height terms since every completion has height at least \(h_2\).
At fixed \(\mathcal D_0,T_0\) the pair determines its own list, so the count over groups and patterns is at most \(L e^{2t+o(a)}\).
The zero pair lies in \(\Delta\) or the event in (11) at zero, with total conditional probability at most \(e^{-b+o(a)}\) since \(b\le t\).
Together with (10) and the probability cap this gives the upper rate for every \(L\ge1\).

In (20) the possible products \(\mathfrak q\) of sign primes number at most \(2^{\#\mathcal P}\).
Dividing the content ideal by that product gives the log count \(g-c+o(a)\), and \(\mathfrak v\mathfrak q^{-1}\) is coprime to \(\mathfrak h\).
The difference ideal for third entries therefore has log norm at least \(g+v-c\), giving the positive part of \(h-v+c\) in the reduced box.
Including the two entries and (13) gives \(t+M+\max(-c,h-v)+o(a)\).
For \(h\le t-z\) this is at most \(2t+\max(0,b-z)+o(a)\).
Equation (10) and the zero-pair estimate give (20) uniformly through both endpoints.
When \(b\ge\eta a\), one can take a diverging \(z=o(a)\) dominating the uniform error.
The exceptional conditional probability then tends to zero, and (13) summed over patterns gives subexponentially many triples for the entire observed vector.
This conclusion concerns list size and gives no uniqueness.

For the residual bound, remove \(\Delta\) and the zero pair at combined cost at most \(e^{-b+o(a)}\) in probability.
Fix \(\mathcal D_0,T_0\), a pattern and a nonzero observed pair \(H=(H_{12},H_{13})\).
Then \(X_1\ne0\), and (7) gives at most \(L e^{o(a)}\) choices of \(X_1,X_2\) off \(\Delta\) for the residual list selected by these data.
Use a single reference completion for each such choice admitting one.
The third-column difference has the form \(c'X_1\), and the bottom row in (21) equals \(c'sH\), determining the difference even if one entry of \(H\) is zero.
The bottom row vanishes in the product of fields by the fixed signs or the common line.
This permits \(|I|\) residue classes modulo \(sA\) for each entry.
The doubled numerator radii have log product \(a+o(a)\), and the norm threshold within one class is \(e^t\), giving at most \(e^{t+o(a)}\) possibilities per entry uniformly over the references.

For nonzero diagonal product the diagonal costs at most \(2t+o(a)\) in the logarithm and the opposite entries factor a fixed element of log absolute norm \(O(a)\).
The ideal divisor and generator bounds in \(F\) give subexponentially many factorizations.
For zero product each diagonal has a zero and at most two entries remain free.
Thus the bound of \(e^{2t+o(a)}\) matrices already includes the observed pair, and each matrix allows at most \(L e^{o(a)}\) triples by the fixed reference and the first two columns.
Applying (10) and projecting a joint list onto \(R_{12}\) gives both remaining upper bounds.

For a positive lower bound on \(b/a\), keeping only the high vectors from (20) in the third-entry support and using (13) gives at most \(e^{b+o(a)}\) joint values per observation with averaged success tending to one.
Keeping the best \(L\) in each such list preserves at least the fraction \(\min(1,L e^{-b-o(a)})\) of its mass.
Projection gives the same lower rate for \(R_{12}\).
When \(b=o(a)\) the single all-zero guess achieves the required logarithmic precision for every \(L\).
Since \(0\le b/a\le1/2+o(1)\), any failure of uniformity by a fixed fraction of \(a\) along varying list sizes would persist on a subsequence covered by one of these two cases.
This proves (2) for the actual joint law.
In particular the auxiliary determinant test costs a further \(t+o(a)\) given the norms and returns, and the stated shorter lists lose at least \(\varepsilon a+o(a)\) in negative log probability.
For \(s_n\) the comparison is with \(b(s_n)\), and (20) supplies no general typical recovery assertion at negligible split weight.

### Source completeness and limits

I found adequate identification and support for the inputs at the scopes bound below.
I checked the cited statements of Voutier, Hungerford and Sutherland against the retained passages.
Both rings in the Chinese remainder applications have identities, and distinct maximal ideals are pairwise comaximal.
All fractional ideal calculations take place in the Dedekind maximal orders.
Factoring the ideal of a rational prime and taking norms confirms the degree sum with ramification, avoiding the issue of arbitrary scalar lifts on higher prime-power quotients in Sut21e.

I accept the relative Jacobian inequality (J) at statement and applicability depth for Ope26u revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
I checked the retained declaration, definitions and invocation in the solution for relative Theorem B.
In the one-variable use of v54 both fields equal \(K\), the relative charge is zero and the fixed rate \(1/2\) works for every fixed source function of the rate.
Escape and the height inequalities give the eventual evaluation laws and the required \(O(H)\) bound for each fixed rational expression.
In the basis \(d\log T\) the coordinate has determinant one and zero charge, and replacing it by a function \(f\) gives \(Tf'/f\).
The finite weight times one step is \(\log\mathrm N\mathfrak P/d\), and the archimedean step vanishes.
The fixed finite list precedes the eventual bound for every place choice, allowing the local maxima and the exclusion of a violating subsequence as in v54 (6).
The distinct exponents allow recovery of the monomials from successive applications of \(T\,d/dT\) by Vandermonde inversion, controlling archimedean loss.
Squarefreeness gives coprimality with \(Tf'\) in the Laurent ring, so clearing the one-variable Bézout identity bounds their common normalized weight by a constant.
Together with v54 (7) this controls excess for both fixed targets.
The reported external comparison concerns the final theorem invoking (J) and gives no separate challenge comparison for (J).
I performed no Lean replay, transitive formal proof audit or independent audit of entire external proofs.

I matched the reviewed prefixes of v54, v69, v81, v88, v89, v92 and v95 to their respective review digests.
For v67 and v68 I reproduced the corresponding digests after excluding in memory the later attribution at line 605 of v67 and the two citations at lines 277–278 of v68.
Those insertions change no input used here.
I used the earlier independent findings only at the indicated unchanged scopes, including the underlying Gaussian and Gram estimates for thinning.
The disjoint-pair independence and conditional prediction rates of v95 supply no premise for the overlapping triple.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v96 proposition](../../claims/Yin_C_G0933_v96.md#statement) | Both predetermined moduli, sequence, total measure, experiment, data, (1)–(3), uniformity, support and recovery quantifiers. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v96.md#origin) | Opening interpretation, mathematical comparison with v95 and scope of the hypothetical sequence, excluding strategy history. |
| [Finding](#finding) | [Orders and scale](../../claims/Yin_C_G0933_v96.md#proof) | Quadratic coordinates, determinant signs, lattice ranks and indices, heights, norm and excess in (4). |
| [Finding](#finding) | [Residue fields](../../claims/Yin_C_G0933_v96.md#fields) | Contractions, kernel and lost weights in (5), both quadratic algebras and full splitting for the auxiliary modulus. |
| [Finding](#finding) | [Boxes and conditional law](../../claims/Yin_C_G0933_v96.md#boxes) | Radii, grid (6), lifts, generators, (7), three conditional copies and the averaged maximum giving (8). |
| [Finding](#finding) | [Finite conditions](../../claims/Yin_C_G0933_v96.md#congruences) | Separate collisions, unit lifting, patterns (9), exact additive subgroup, two-word collision, (1) and (10). |
| [Finding](#finding) | [Equalities](../../claims/Yin_C_G0933_v96.md#exceptional) | All-equal lower bound, exceptional count, one-determinant observation, sharpness range and (11). |
| [Finding](#finding) | [Height counts](../../claims/Yin_C_G0933_v96.md#height) | Normalization, coordinate deletion, uniform ideal count, reduced radii and (12). |
| [Finding](#finding) | [Short combination](../../claims/Yin_C_G0933_v96.md#projection) | Orientation, basis size, dot residues, cross product fibers, real dimension and mesh in (14) for the target (13). |
| [Finding](#finding) | [Prescribed vector](../../claims/Yin_C_G0933_v96.md#fiber) | Nonzero fibers, (15)–(19), fractional ideals, norm separation for values and differences, and both bounds proving (13). |
| [Finding](#finding) | [Third determinant](../../claims/Yin_C_G0933_v96.md#third) | Sign-prime expansion, fixed-pair support, adaptive lists and zero-pair contribution to (2). |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0933_v96.md#recovery) | Common ideal factors, reduced box, (20) for every threshold and conditional recovery over the entire box. |
| [Finding](#finding) | [Residual and joint target](../../claims/Yin_C_G0933_v96.md#residual) | Reference columns, matrices (21) including zero products, use of the kernel, joint upper and lower bounds and uniform subsequence argument. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0933_v96.md#scope) | Auxiliary costs, shorter lists, original split weight and limits of recovery. |
| [Finding](#finding) | [Proof inputs](../../claims/Yin_C_G0933_v96.md#inputs) | Selected arithmetic and probabilistic uses, source depth and limits on reuse of v95. |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted gap or arbitrarily small positive total measures and the distinct key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the colored return question under the active individual contract. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Leading coefficient, multiplicities, unrestricted domain, both alternatives and the completion boundary only. |
| [Finding](#finding) | [v95 experiment](../../claims/Yin_C_G0933_v95.md#statement) | Same four independent sign rows and word, with two disjoint products in the earlier statement. |
| [Finding](#finding) | [v95 coordinates](../../claims/Yin_C_G0933_v95.md#proof) | Order decomposition, alternating form and product identity (4) specialized to the common modulus. |
| [Finding](#finding) | [v95 directions](../../claims/Yin_C_G0933_v95.md#directions) | Distinct maximal kernels, idempotent powers and lifting scalar units including the zero orbit. |
| [Finding](#finding) | [v95 product fibers](../../claims/Yin_C_G0933_v95.md#boxes) | Doubled box, ideals and generators for a prescribed nonzero product only. |
| [Finding](#finding) | [v95 full tuple](../../claims/Yin_C_G0933_v95.md#observations) | Equation (11) before constraints, using labels and support only for the conditioning. |
| [Finding](#finding) | [v95 selection](../../claims/Yin_C_G0933_v95.md#decision-two-period-determinant) | Adopted coordinate, orbit, fiber and atom arguments without the two-period rates. |
| [Finding](#finding) | [R2053](Yin_R_G2053_v1.md#finding) | Independent coverage of those unchanged inputs, including the order of maximization and averaging. |
| [Finding](#finding) | [v92 period](../../claims/Yin_C_G0933_v92.md#statement) | Original modulus and word box in the same reciprocal sequence. |
| [Finding](#finding) | [v92 orders](../../claims/Yin_C_G0933_v92.md#proof) | Fixed order, degree, Voutier normalization and paired embedding conventions. |
| [Finding](#finding) | [v92 fibers](../../claims/Yin_C_G0933_v92.md#fibers) | Grid (6), prime cutoff, ideal divisors and generators for either maximal order. |
| [Finding](#finding) | [v92 conditioning](../../claims/Yin_C_G0933_v92.md#conditioning) | Return exponent and conditional sampling of four colorings only. |
| [Finding](#finding) | [v92 selection](../../claims/Yin_C_G0933_v92.md#decision-relative-norm-residual-rates) | Adopted order, box and common-word arguments. |
| [Finding](#finding) | [R2044](Yin_R_G2044_v1.md#finding) | Independent coverage of the embedding and norm counts and the return law. |
| [Finding](#finding) | [v89 sign products](../../claims/Yin_C_G0933_v89.md#products) | Validity on the occupied sites and definition (5). |
| [Finding](#finding) | [v89 common word](../../claims/Yin_C_G0933_v89.md#test) | Conditional law of uniform valid choices with replacement given the word and returns. |
| [Finding](#finding) | [v89 selection](../../claims/Yin_C_G0933_v89.md#decision-rank-of-the-observations) | Selection of the conditional sign experiment only. |
| [Finding](#finding) | [R2038](Yin_R_G2038_v1.md#finding) | Independent coverage of the word weighting and the separated validity tests. |
| [Finding](#finding) | [v88 experiment](../../claims/Yin_C_G0933_v88.md#statement) | Binary differences, uniform labels and the finite constants in (2). |
| [Finding](#finding) | [v88 returns](../../claims/Yin_C_G0933_v88.md#color) | Equation (5) with four binary coordinates, rank five and sixteen labels. |
| [Finding](#finding) | [v88 collisions](../../claims/Yin_C_G0933_v88.md#cells) | Support and squared-mass lower bound at fixed labels and pivot maximum estimate. |
| [Finding](#finding) | [v88 rank](../../claims/Yin_C_G0933_v88.md#margins) | Constant row and four independent indicator rows for (5). |
| [Finding](#finding) | [v88 selection](../../claims/Yin_C_G0933_v88.md#decision-parameter-count-and-joint-colorings) | Adopted finite cell estimates and return probability. |
| [Finding](#finding) | [R2035](Yin_R_G2035_v1.md#finding) | Independent coverage of the collision and rank estimates and joint sampling law. |
| [Finding](#finding) | [v69 exclusive assignments](../../claims/Yin_C_G0933_v69.md#colors) | Equation (12) for nonnegative decreasing cell maxima at full and half retention. |
| [Finding](#finding) | [v69 selection](../../claims/Yin_C_G0933_v69.md#decision-first-digit-cubic-error) | Selection of the one-site comparison only. |
| [Finding](#finding) | [R2013](Yin_R_G2013_v1.md#finding) | Independent coverage of (12) and the zero-prefactor case. |
| [Finding](#finding) | [v68 thinning](../../claims/Yin_C_G0933_v68.md#statement) | Theorem 1 (1) at retention 1/16 and 1/32 in the monic quotient, normalized by the entire interval length. |
| [Finding](#finding) | [v68 majorant](../../claims/Yin_C_G0933_v68.md#proof) | Gaussian estimate (8) behind the expected maximum, using existing Gaussian proof coverage. |
| [Finding](#finding) | [v68 iteration](../../claims/Yin_C_G0933_v68.md#integrals) | Fixed-polynomial limit, omitted sites and uniform exponential error in (9)–(11). |
| [Finding](#finding) | [v68 random digits](../../claims/Yin_C_G0933_v68.md#random) | Binary amplitude, maximum before expectation and replication before varying the polynomial. |
| [Finding](#finding) | [v68 selection](../../claims/Yin_C_G0933_v68.md#decision-random-retention-and-prescribed-omissions) | Adopted finite expected maximum bound for retained bits. |
| [Finding](#finding) | [R2010](Yin_R_G2010_v1.md#finding) | Independent coverage of the underlying Gaussian and Gram estimates, masks and fixed-input replication. |
| [Finding](#finding) | [v81 reduction](../../claims/Yin_C_G0933_v81.md#reduction) | Additive index and distinct maximal kernels in (12), applied here to the nonzero principal generator s. |
| [Finding](#finding) | [v81 field cost](../../claims/Yin_C_G0933_v81.md#cost) | One-generator power basis determinant and the absolute discriminant and order-index bounds. |
| [Finding](#finding) | [v81 selection](../../claims/Yin_C_G0933_v81.md#decision-products-on-a-cube) | Selected reduction and determinant argument, excluding the cube estimates. |
| [Finding](#finding) | [R2027](Yin_R_G2027_v1.md#finding) | Independent coverage of the order-index and field estimates and the Chinese remainder hypotheses. |
| [Finding](#finding) | [v54 unit estimate](../../claims/Yin_C_G0933_v54.md#statement) | Equations (1) and (3) for one escaping unit and two fixed squarefree Laurent targets. |
| [Finding](#finding) | [v54 Jacobians](../../claims/Yin_C_G0933_v54.md#proof) | Evaluation, fixed lists, weighted local maxima and ordinary sequence limit in (6). |
| [Finding](#finding) | [v54 derivatives](../../claims/Yin_C_G0933_v54.md#single) | Single logarithmic derivative and the two local losses (7)–(8). |
| [Finding](#finding) | [v54 coprime values](../../claims/Yin_C_G0933_v54.md#gcd) | Only the one-variable cleared Bézout identity for the common prime weight. |
| [Finding](#finding) | [v54 heights and radical](../../claims/Yin_C_G0933_v54.md#multiplicities) | Recovery of the extreme monomials, absolute loss and excess for squarefree targets. |
| [Finding](#finding) | [v54 determinant](../../claims/Yin_C_G0933_v54.md#field) | Integral basis index and row bound for one generator underlying v81. |
| [Finding](#finding) | [v54 selection](../../claims/Yin_C_G0933_v54.md#decision-fixed-laurent-targets-at-units) | Selected unit estimates and field calculation at the original degree. |
| [Finding](#finding) | [R1993](Yin_R_G1993_v1.md#finding) | Independent coverage of these fixed-target estimates and the scope of the Jacobian input. |
| [Finding](#finding) | [v67 ideal inputs](../../claims/Yin_C_G0933_v67.md#sources) | Dedekind property, prime counts, ideal and field norms over the rational base. |
| [Finding](#finding) | [v67 selection](../../claims/Yin_C_G0933_v67.md#decision-primes-on-joint-returns-at-powers) | Selected source statements for maximal orders only. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Independent checks of the lecture statements and qualification on higher prime-power quotients. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for a nonzero nontorsion root of degree at least two at statement scope. |
| [Finding](#finding) | [Vou96 p. 4](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Strict lower bound for total logarithmic measure, including the factor two. |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=157) | III.2.25 for pairwise comaximal ideals in the unital maximal order and coordinate image. |
| [Finding](#finding) | [Sut21d edition](../literature/Sut21d/readme.md#edition) | Lecture 3 and the scope of its fractional ideal statement. |
| [Finding](#finding) | [Sut21d p. 4](../../literature/pdf/Sut21d.pdf#page=4) | Corollary 3.13 and the rules following Remark 3.14 for inverses, intersections, products and inclusion. |
| [Finding](#finding) | [Sut21e edition](../literature/Sut21e/readme.md#edition) | Lecture 5 statements for maximal orders and prime degrees. |
| [Finding](#finding) | [Sut21e qualification](../literature/Sut21e/readme.md#quotient) | Exclusion of the arbitrary-lift scalar argument for higher powers. |
| [Finding](#finding) | [Sut21e p. 7](../../literature/pdf/Sut21e.pdf#page=7) | Corollary 5.27 on the Dedekind property of rings of integers. |
| [Finding](#finding) | [Sut21e pp. 10–11](../../literature/pdf/Sut21e.pdf#page=10) | Theorem 5.35 for the number of primes above a rational prime, including ramification. |
| [Finding](#finding) | [Sut21c p. 4](../../literature/pdf/Sut21c.pdf#page=4) | Proposition 6.7 on multiplicativity of ideal norms. |
| [Finding](#finding) | [Sut21c p. 5](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 on prime norms and residue degrees. |
| [Finding](#finding) | [Sut21c p. 7](../../literature/pdf/Sut21c.pdf#page=7) | Proposition 6.12 on ideal indices. |
| [Finding](#finding) | [Sut21c p. 8](../../literature/pdf/Sut21c.pdf#page=8) | Remark 6.13 on positive absolute norms of fractional and principal ideals. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Fixed source revision, declaration, defining proposition and invocation by relative Theorem B. |
| [Finding](#finding) | [Height normalization](../literature/Ope26u/Yin_U001.md#normalization) | Projective height from the generated ideal and embedding maxima with one degree division. |
| [Finding](#finding) | [Relative Jacobian estimate](../literature/Ope26u/Yin_U001.md#jacobian) | Equal-field specialization of (J), height and field assumptions, finite list and simultaneous place choices. |
| [Finding](#finding) | [Jacobian conventions](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | Evaluation laws, rate, differential basis, relative charge, finite step and place weights. |
| [Finding](#finding) | [Jacobian evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | Statement and applicability only, with the separate challenge and transitive proof limits. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | Recorded reach of the external checks on the final theorem invoking (J), without local replay. |
