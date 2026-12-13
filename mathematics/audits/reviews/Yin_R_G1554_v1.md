---
author: Yin
---

# Independent review of integral divisors and heights on the doubling covers

<a id="finding"></a>
## Whole proof of C0858 v18

At 2026-12-12T22:59 UTC I reached this finding for Yin, the human record author, on the [fixed candidate](../../claims/Yin_C_G0858_v18.md#statement), lines 1–376, SHA-256 `678C31C947D7FA8701888FC88705C467D5EC2C845697BC09C4E5BC7E8D791D89`.
I was the Codex reviewer in a separate context and took no part in development or repair.
I received the fixed input and requested checks without proposer discussion, defense or a prior verdict on v18.
I formed my findings from the statements, proofs, dependency arguments and source passages before opening the project reviews of those inputs, including the review cited for Sil24.

**I recommend a proved assessment of the whole candidate at its stated scopes.**
I found no blocking mathematical defect or unresolved proof input.
The source locator at line 150 admits a more precise tag, given below.
This finding makes no adoption.

### Curves, maps and dimensions

By [Smy08, (1)–(5), pp. 322–323](../literature/Smy08/Yin_U001.md#smy08-height-normalization), the measure here is the sum of the positive logarithms over the full orbit, with no division by degree.
Odd degree would force the factor \(x+1\), excluded by irreducibility and positive measure.
Thus \(d\ge2\) is even and the product of the roots is one.
Inversion permutes the roots, so the reversed product is monic with roots \(\alpha^j\).
The full degree supplies \(d\) distinct conjugates of an algebraic integer, hence the integral minimum of measure \(j\mu\).
An intersection of two such orbits forces equality of the measures.
Raising a torsion quotient to its order would either collapse one full orbit or identify two different indices after the same multiplication.
This excludes every overlap with a reflected orbit, including within a single level since no root is zero.

Orders at separate simple zeros detect each of the four square classes over \(\overline{\mathbb Q}(x)\).
At each adjunction a putative square root of the next radicand in the preceding extension would transform under every sign by a scalar in \(\{\pm1\}\).
Its expansion would use just one character monomial, contradicting the order test.
This gives degree sixteen, with degree four for the two independent pair products and degree two for each nonempty subset product.
All these fields remain fields over the algebraic closure of the constants.
The even degrees and nonzero leading coefficients give unramified covers of the \(x\)-line at infinity, and the constant terms give split unramified fibres at zero.

Multiplying the two factors for each \(\alpha\) gives \(1-\alpha^{4e}x^2\) at level \(2e\) and \(1-\alpha^{8e}x^2\) at level \(4e\).
Thus the product \(yz\) has exactly the required square.
Simultaneous negation fixes \(x,yz\), and the other sign quotients give the two copies of \(X_e\), using \(-x\) on the second.
On \(Y_0\) the functions \(x^2,w\) and \(x^2,xw\) are fixed by the indicated distinct involutions.
In each case adjoining \(x\) recovers the field, so the two indices are two.
This verifies every degree including \(\deg\rho=4\).
The nonconstant rational maps extend uniquely and are finite on the smooth proper models by [The26b, §53.2, Theorem 53.2.6 and Lemmas 53.2.3–4, 53.2.8](../../literature/pdf/The26b/0BXX--20261105.html).
The field is perfect, the sources proper and the targets separated and normal.
I checked the general statements behind [U006](../literature/The26b/Yin_U006.md#the26b-u006) for this characteristic-zero use.

Over each of the \(4d\) geometric branch values of \(Y\) precisely one radical branches and the other gives two points.
[The26b, §53.12](https://stacks.math.columbia.edu/tag/0C1B) gives \(2g(Y)-2=-8+8d\).
The double covers \(Y_0,X_e,X_{2e},Y_1\) have respectively \(4d,2d,2d,2d+2\) branch values, including zero and infinity for the odd polynomial \(T S_{2e}(T)\).
Their genera are \(2d-1,d-1,d-1,d\).
The two dimension sums are \(2(d-1)+(2d-1)=4d-3\) and \(d-1+d=2d-1\).
Over \(\mathbb C\) both source genera exceed one, the subgroups commute, and the joint quotient of any two distinct indicated subgroups is the line with coordinate \(x\) or \(T\), respectively.
This matches [RR19, arXiv:1702.00484v2, Theorem C, p. 1](https://arxiv.org/pdf/1702.00484#page=1) for the Kani–Rosen attribution.
The actual homomorphisms are justified independently below.

### One theta divisor and adjunction

I checked [Mil86, June 2021 revision, Theorem 6.6 and Summary 6.11, pp. 21, 24](../literature/Mil86/Yin_U001.md#polarization) and [Mil86b, January 2022 revision, Theorem 8.2, Proposition 9.2 and §§9–10, pp. 13–17](https://www.jmilne.org/math/xnotes/AVs.pdf#page=13), including the normalized Poincaré family and pullback description of the dual.
Geometric base points suffice.
For positive genus the effective theta locus gives the canonical principal polarization.
By [Mil86b, pp. 22, 24, including Remark 12.13](https://www.jmilne.org/math/xnotes/AVs.pdf#page=22), inversion preserves the Néron–Severi class and the polarization determines that class.
If \(M^2\simeq[-1]^*L\otimes L^{-1}\) in \(\operatorname{Pic}^0\), then \([-1]^*(L\otimes M)\simeq L\otimes M\) since inversion inverts \(M\).
Such \(M\) exists by the isogeny \([2]\) on the dual, and twisting amounts to translation since the polarization is principal.
Two symmetric choices differ by a two-torsion bundle and have identical canonical heights.
A genus-zero factor contributes zero.

All varieties, bundles, homomorphisms and points in any one comparison can be taken over a common number field.
I checked [Cha13, author PDF, §§3.1–3.2, p. 4](https://webusers.imj-prg.fr/~antoine.chambert-loir/publications/pdf/barbados.pdf#page=4) and [Sil24, AWS 2024, §§4–5, pp. 13–15, 23, 25–26](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=13).
The absolute projective height divides the local-degree weighted sum by the field degree, which cancels the multiplicity on extension by Sil24, Propositions 4.3 and 4.6.
Theorem 4.8 gives functoriality and additivity modulo bounded terms.
Theorems 5.2 and 5.4 give the \(4^{-n}\) limit under \([2^n]\), quadraticity and, for the ample symmetric bundles here, nonnegativity with zero set precisely torsion.
This applies pointwise over \(\overline{\mathbb Q}\).
The pairing in v18 is \((\widehat h(u+v)-\widehat h(u)-\widehat h(v))/2\).

For (3) both tensor differences are trivial on the zero section in the first variable.
On each fibre over \(v\) the factors constant in \(u\) drop out and the two translation differences represent \(\phi^\vee\Lambda_2(v)=\Lambda_1(\phi^\dagger v)\).
These are in \(\operatorname{Pic}^0(J_1)\), and the classifying maps agree because the parameter variety is reduced and the dual separated.
The normalized families are therefore isomorphic.
Pulling all terms along duplication and passing to the limit compares exactly \(2\langle\phi u,v\rangle_2\) and \(2\langle u,\phi^\dagger v\rangle_1\).
This needs no ampleness of the differences and also works for the zero homomorphism.

At line 150, [02RS](https://stacks.math.columbia.edu/tag/02RS) identifies the containing section, with [02RT](https://stacks.math.columbia.edu/tag/02RT) the individual tag for The26b, Lemma 42.18.1.
The linked section contains the correct statement for the dominant proper map of integral curves of equal dimension over a field.
It gives pushforward of principal divisors by field norm.
I checked [Smi11b, published §2, p. 181](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/EC0DB304E22434C0C7FBE267891EB602/S1461157010000410a.pdf/families-of-explicitly-isogenous-jacobians-of-variable-separated-curves.pdf#page=3) for the two directions of the correspondence.
On the graph the projections are the identity and \(f\), so pushforward after pullback gives \(f_*\) and transposition gives \(f^*\) with the indicated principal polarizations.
Over a geometric point the pullback counts ramification indices and the pushforward counts each point once.
The sum of indices is the degree, giving \(f_*f^*=[\deg f]\), hence (4) and invariance under automorphisms.

### Whole Jacobians and the four marked points

On each double cover of a line, adding a point to its conjugate gives a fibre divisor, with a double point at ramification.
Subtracting fibres proves negation on degree-zero classes.
The \(z\)-flip fixes \(\pi_1\) and negates the class on the target of \(\rho\), so \(\rho_*\pi_1^*\) has image in two-torsion.
The image of the connected Jacobian in this finite étale group is connected and contains zero, hence is trivial.
The \(y\)-flip works for \(\pi_2\), and transposing gives both reverse maps in (1).

On the entire source Jacobians the three pullbacks for \(\pi_1,\pi_2,p\) have the distinct characters \(s,t,st\).
An involution distinguishing two characters negates their cross pairing while preserving it, and the same two-torsion argument kills each cross composition.
Applying each norm to a relation in the kernel of the sum of pullbacks shows that twice the corresponding coordinate is zero.
Thus the kernel is finite and the dimension sum proves surjectivity.
On \(Y_0\) the involution fixing \(w\) and negating \(x\) fixes \(r^*\) and negates \((r')^*\), giving the second orthogonal isogeny by the same norm and dimension tests.
There is no assertion of an integral direct product decomposition.

At zero both radical values are units and \(x\) is a parameter.
The two projections use \(x,-x\), and \(p\) uses \(x\), all unramified.
At \(R_{st}\) the coefficients in \(\pi_1^*Z_e,\pi_2^*Z_e,p^*Z_0\) are therefore \(-s,-t,-st\), giving \(U,V,W\) respectively.
At either point of \(X_{2e}\) above zero, \(T\) is a parameter and \(r^*T=x^2\).
Consequently \(\rho^*Z_{2e}=2W\) while \(r_*Z_0=Z_{2e}\) and \(r^*Z_{2e}=2Z_0\), with the negative point first throughout.
The image under \(r'p\) is always \((0,0)\), killing the entire degree-zero group in question.
From (4), \(4\widehat h_{Y_0}(Z_0)=2h_{2e}\).
Pulling back once more by \(p\) gives \(\widehat h_Y(W)=h_{2e}\), and the other two diagonal entries in (5) are both \(2h_e\).

The coefficient of the negative point in each pushforward is the sum over the corresponding negative signs.
For example \(\sum_{t=\pm1}n_{-1,t}=-\tfrac12\sum_{s,t}s n_{st}\) by degree zero.
The respective pushforwards are therefore \(aZ_e,bZ_e,cZ_{2e}\).
Inverting the four sign rows of squared norm four yields
\[
  2(n_{++},n_{+-},n_{-+},n_{--})
   =(-a-b-c,-a+b+c,a-b+c,a+b-c).
\]
Thus the single even-sum condition is necessary and sufficient on divisors.
This proves (6) integrally and gives
\[
  \widehat h_Y([D])=\frac{2h_e(a^2+b^2)+h_{2e}c^2}{4}
\]
by dividing the height of \(2D\) by four.
For every even \(c\) the first two coordinates can vanish and for every odd \(c\) their squared sum has minimum one, attained at \((1,0)\).
The displayed point difference at \(c=1\) has exactly \((a,b,c)=(1,0,1)\).
A zero diagonal entry leaves the formula valid even when distinct divisors give the same class.
A norm class \(Z_{2e}\) forces \(c=1\) for a nontorsion target and only \(c\equiv1\pmod{\operatorname{ord}(Z_{2e})}\) for a torsion target.

For a further finite map \(q\) of degree \(m\), the operator \(q^*q_*/m\) is self-adjoint and idempotent on rationalized classes.
Its value on \(u\) has height \(\widehat h_Y(q_*u)/m\), and the residual class is orthogonal with nonnegative height by clearing denominators.
Pushforward of an integral degree-zero divisor above the four points is still integral of degree zero with the prescribed support, so (2) applies with its actual coefficient.
For \(\rho\) this gives \(h_{2e}/4\) as a lower bound at the prescribed norm.
Choosing a geometric fourth part of \(Z_{2e}\) and pulling back gives the exact norm even before tensoring with \(\mathbb Q\), with height \(4h_{2e}/16\).
This also covers torsion and requires neither rational divisibility nor support at zero.

### The sixteen-point minimum

For a nonempty subset of size \(j\) the product double cover has genus \(jd/2-1\).
In particular a singleton at \(d=2\) contributes zero without affecting any divisor identity.
Each nontrivial character map has degree eight with eight unramified points over each sign at zero.
Writing \(U_\chi=q_\chi^*Z_\chi\) gives coefficient \(-\chi(g)\) at \(R_g\), while pushforward gives \(m_\chi\) at the negative point.
The sum of \(\chi(g)\chi(g')\) over all characters is \(16\) for \(g=g'\) and zero otherwise.
The trivial term disappears by degree zero, giving \(\sum m_\chi U_\chi=8D\).
The action of a sign \(g\) multiplies \(U_\chi\) by \(\chi(g)\), so distinct characters again give orthogonal classes.
Each pullback has height \(8h_\chi\), and division by \(64\) gives (7).

The characters \(\chi_{12},\chi_{34}\) give the two copies of \(h_e\), since reflection preserves the signs at zero.
The full product has height \(h_{2e}/2\) on \(Y_0\), and composition with \(r_*\) preserves the signed coefficient.
For \(v=\sum n_g g\) modulo two,
\(\chi(v)=\prod_g\chi(g)^{n_g}=(-1)^{m_\chi}\).
With \(m_{\chi_*}=1\), evaluation at \(v\) is nontrivial on the dual group, so eight coefficients must be odd.
For each eligible \(v\), \(R_v-R_0\) realizes one at every forced odd coordinate and zero elsewhere.
This proves simultaneous attainment without assuming that parity alone describes the full integral lattice.
Since \(\chi_{12}(v)\chi_{34}(v)=-1\), exactly one of those two characters is negative at \(v\).
Together with the full character it contributes at least \((h_e+h_{2e}/2)/8=\lambda_e/4\).
The map to \(Y\) has kernel of order four on signs and pushes these divisors to coefficient \(c=m_{\chi_*}\), confirming the lower estimate in (8) by projection.
The exact minimum in (8) fixes the integer coefficient, with the same torsion caveat as in (2).

### Affine models at two

In [C0858 v4](../../claims/Yin_C_G0858_v4.md#construction) take input \(P_e\) and levels \(1,2,3\).
For \(F(x)F(-x)\) the coefficient at \(x^{2i}\) is \((-1)^i F_i^2\) plus twice an integral polynomial in the coefficients \(F_j\).
This fixes integer coefficients modulo two and takes congruence modulo \(2^s\) to congruence modulo \(2^{s+1}\) for \(s\ge1\).
Thus \(B-A\) is divisible by four and \(P_{8e}-B\) by eight, as in [C0911 v1, (3)](../../claims/Yin_C_G0911_v1.md#digits).
The required congruences modulo four also follow by reversal from [Dim19 v1, Lemma 2.1, pp. 3–4](../../literature/pdf/Dim19.pdf#page=3) on \(P_e\) and \(P_{2e}\).

Both maps are finite by the equation for \(x\) over \(T\) followed by the two monic quadratics.
The target rings embed into the respective generic fields by monicity over \(\mathbb Z[T]\) and the simple zeros of \(S_{2e}\).
After inverting two the changed equations and map recover the original ones.
In particular \(yz=B(x^2)+2(A(-x)u+A(x)v+2uv)\).
The changed source is free with basis \(1,u,v,uv\) over \(\mathbb Z[x]\), so cancelling the factor four to obtain the target equation loses no relation.
Both targets are connected and Noetherian, so finite flatness would give constant rank four by [The26b, §29.49, Definition 29.49.1 and Lemmas 29.49.2, 29.49.5](https://stacks.math.columbia.edu/tag/02K9).

At the selected root, \(\bar B(x_0^2)=\bar A(x_0)^2=0\), and the equation for \(x\) gives exactly \(\tau^2=0\).
On the ordinary model \(\bar S(\pm x)=\bar A(x)^2=0\), so \(y^2=z^2=yz=0\) leaves three basis terms over the length-two ring.
On the changed model put \(a=\eta\tau\), \(b=\bar D_0(x_0)\).
In characteristic two \(\bar A(\pm x)=a\) modulo \(\tau^2\), so \(a\bar D_0(\pm x)=ab\).
Both equations have right side \(ab\), and the fibre coordinate gives \(as=0\).
Adding the equations then gives \(s^2=0\).
Conversely the equation \(u^2+au=ab\) and these relations imply the equation for \(v=s+u\).
The coefficient ring has basis \(1,\tau,s\) with the additional term \(\tau s\) exactly when \(\eta=0\).
Monicity in \(u\) doubles the dimension independently of \(b\).
I obtain six on the first model and six or eight on the second, proving both failures of flatness.

Both derivative cases occur already at \(e=1\) for \(P=x^2-lx+1\) with \(l=3,4\).
The discriminants are \(5,12\) and the two positive reciprocal roots remain distinct under every power.
Here \(A=x^2-(l^2-2)x+1\), so \(\eta=1,0\), respectively.
No conclusion about other models follows.

### Determinant and height interfaces

For each \(P_j\) the next two powers in [C0858 v9](../../claims/Yin_C_G0858_v9.md#statement) are \(P_{2j},P_{4j}\), with exactly \([Q_--Q_+]=Z_j\).
The bundle \(\mathcal O(D_B-H)\) there has degree \(g-1\) and square the canonical class by \(2D_B\sim dH\).
Its effective translate is symmetric by duality.
The direct image calculation gives no section at zero.
The simple zero tested at a moving point of \(D_B-P_0\) gives multiplicity one, also when \(g=1\).
Thus the determinant counts one theta divisor.
I checked [dJM14, arXiv:1306.4030v1, §§3–4, pp. 4–6](../../literature/pdf/dJM14--arxiv-v1.pdf#page=4) against the normalization and approximation units.
Normalizing the common duplication function to one at the origin makes the local heights there zero.
At good primes the connected special fibre and avoidance at zero remove the intersection constant.
The fixed and growing restriction maps give the same reduced kernel images at each lifting depth, hence the same valuation by summing Smith counts.
Over \(\mathbb Q\) the real weight is one and \(v_p(p)=1\) has weight \(\log p\).
Over a number field the sum in Proposition 3.3 divides by the field degree.
No factor of two or genus occurs.

Write \(C_j\) for the minimum log capacity of an admissible cut and \(L_j\) for the infimum with the closed unit disk adjoined, in the reciprocal coordinate.
For [C0858 v11, (2)](../../claims/Yin_C_G0858_v11.md#statement), use the common nonzero determinant indices for each fixed input.
The local approximation argument uses dJM14 Theorem 4.1 on multiples off theta, with a separate bounded torsion case.
It does not require the initial point off theta.
The good part contributes \(h_j\) and the remaining finite set contributes the individual quadratic rates with weights \(\log p\).
Substituting \(2d\) for the branch count and \(j\mu\) for the measure yields
\[
 0\le C_j-h_j\le\frac{\log(2d)+12j\mu}{d}.
\]
The reversed squarefree branch product has measure \(6j\mu\), so [C0855 v8, (1)–(3)](../../claims/Yin_C_G0855_v8.md#statement) adds at most
\((\log(64d)+26\log(2d)+324j\mu+3/4)/(2d)\).
This recovers the coefficients \(28,348\) in \(E_d(j\mu)\) and bounds \(L_j-h_j\) from above with \(h_j\le C_j\le L_j\).
Only these explicit bounds pass to varying inputs.

### Shrinking Salem inputs and two-sided transfer

A collision after powering could be moved to the unique largest Salem conjugate, which is impossible.
With \(t=e\mu\) the exterior points are \(\exp(2t),\exp(4t)\) on the same ray.
The equality for that ray identifies \(L_e\) with the log capacity of the disk together with the detached segment in [C0858 v12](../../claims/Yin_C_G0858_v12.md#statement).
For the [C0855 v7 expansion](../../claims/Yin_C_G0855_v7.md#expansion), the gap substitution \(v=4\sin^2 u\) gives the weight proportional to \((1-\sin^2 u/4)^{-1/2}\).
Thus the modulus is \(1/2\), the gap mean is \(q=16(1-\mathbf E/\mathbf K)\in(2,4)\), and the outer weight of mass \(\pi\) and mean ten gives \((10-q)/2=\kappa\) and \(-(10-q)^2/24=-\kappa^2/6\).
The uniform divided differences there justify the integrated remainder.
In particular \(3<\kappa<4\).

As \(t\to0\), \(\mu\le t\) and bounded degree would give only finitely many polynomials by the coefficient bounds.
For the original nonzero nontorsion algebraic integer, [Dob79, Theorem 1 and the first sentence of p. 392](../../literature/pdf/Dob79--published.pdf#page=1) and [Smy08, (11), p. 326](../../literature/pdf/Smy08.pdf#page=5) give the factor \(1/1200\) for \(M(P)-1\).
Taking the logarithm gives the lower bound with \(1/2400\) in v7 (15) for \(d\ge55\).
Hence \(E_d(2t)/t^6\ll(\log d)^{19}/d=o(1)\) for \(t\le1\), uniformly even when \(e\) grows.
This uses no resultant assertion from the survey.

Using v12 (3) at the two scales gives
\[
  h_{2e}=4\kappa t^2-\tfrac83\kappa^2t^4+O(t^6),\qquad
  4h_e-h_{2e}=2\kappa^2t^4+O(t^6).
\]
Both heights are eventually positive.
Dividing by \(h_e\sim\kappa t^2\) gives the deficit \(4-h_{2e}/h_e=2\kappa t^2+O(t^4)\).
Dividing the second equality by four instead gives (9), since \(h_e^2=\kappa^2t^4+O(t^6)\) and \(t^6=O(h_e^3)\).
Thus \(\lambda_e/h_e\to3/2\), and nontorsion makes \(\lambda_e\) the minimum at the required norm on the four-point support.
This minimum eventually exceeds \(h_e\).

For the two congruences modulo torsion, (3) gives \(mh_{2e}=nh_e\) because both torsion pairings vanish.
Eventually \(n/m<4\), so the nonzero integer \(4m-n\) has absolute value at least one.
Dividing by \(2\kappa t^2+O(t^4)>0\) gives \(|m|\ge((2\kappa)^{-1}+o(1))t^{-2}\) regardless of the signs or variation of the multipliers.
This argument needs both congruences and gives no one-sided obstruction.

### Genuine inputs and the scope of the comparison

I checked [C0858 v17](../../claims/Yin_C_G0858_v17.md#statement) with \(n\equiv1\bmod8\) tending to infinity and \(d=2m\) for the power of three \(n^4\le m<3n^4\).
The order of two modulo \(3m\) is \(2m\), giving irreducibility modulo two.
The trace sign test uses \(8>7\) and \(16>15\).
The two small disks around the roots of \(z^2+az+b\) isolate the remaining exterior roots, since the perturbation there has leading term \(2z^{2-n}\) and the terms involving \(m\) are exponentially smaller.
The displacement in v17 (8) separates the real moduli and gives the exterior root \(\alpha\) near \(2+2i\) the angle \(\pi/4+\sqrt2\,r^{-n}+O(nr^{-2n})\), where \(r=\sqrt8\).
If \(\alpha/\bar\alpha\) had order \(q\), then \(\sqrt{q/2}\le\varphi(q)\le d^2\) would give \(q\le2d^4\).
Since the ratio differs from \(i\), its angular separation in turns would be at least \(1/(4q)\), giving chord distance at least \(1/q\).
This contradicts the nonzero exponentially small displacement.
Transitivity now excludes any power collision in either family, and the two exterior moduli yield limits \(\log4,\log8\) for the total measures.

Set \(H=\log r\) with \(r=2\) in the real family and \(r=\sqrt8\) in the complex family.
For the real family and the even complex indices, the two close pairs have lengths comparable to \(\exp(jeH)e r^{-n}\), \(j=2,4\), for \(e\le Bn\) and fixed \(B>0\).
The Green kernel on different pieces gives \(2eH+O_B(1)\).
Within each piece the segment diameter and the radial probability lift give opposite bounds with main term \((n+je)H\) and error \(O_B(\log(2e))\).
The matrix in v17 is bounded below by \(nH I\), so the optimizing masses are \(O_B(e/n)\).
Inverting it gives the factor \((20+16s)/(1+6s+4s^2)\) for \(s=e/n\), with error \(O_B(\log(2e)/n)\) inside the parentheses in (16).
The height transfer costs \(O((\log(2n)+e)/n^4)\), negligible here.
In particular \(h_e\sim20He^2/n\) at each permitted fixed exponent.
Applying this at \(e\) and \(2e\) gives \(h_{2e}/h_e\to4\) and \(\lambda_e/h_e\to3/2\) in the real family, with both classes eventually nontorsion.

For odd \(1\le e\le n\) in the complex family the second-power pair is separated by \((2+o(1))R\) with \(R=|\alpha|^{2e}\), and the nearest other branch is at distance at least \(R-1\).
The branch bound in v16 (13) gives the lower estimate \(\log((R-1)/4)\) up to the stated transfer error.
The radius-\(R\) disk and the outer segment give the upper estimate \(\log R+O(e^2/n)\) by maximizing \(O(e)u-(nH/2)u^2\) after rescaling.
Thus \(\liminf h_1\ge\log(7/4)>0\), while \(h_2\sim80H/n\).
This gives \(h_2/h_1\to0\), \(\lambda_1/h_1\to1/2\) and \(\lambda_1/h_2\to\infty\).
For odd \(e\to\infty\) with \(e=o(\sqrt n)\), \(h_e/e\to2H\) and (16) at the even index gives \(h_{2e}\sim80He^2/n\to0\).
The target remains nontorsion and \(\lambda_e\sim He\to\infty\) on the same inputs.
The powered measures are bounded at fixed indices and diverge in this last test.

The diagonal form (5) permits arbitrary positive weights on the separate characters.
This is a statement about the projection identities alone.
The two bounded-measure examples preclude a uniform positive lower ratio and any universal bound \(4-\epsilon\) with fixed \(\epsilon>0\).
They establish no universal exact upper ratio and do not test arbitrarily small original measures.
In [C0855 v9](../../claims/Yin_C_G0855_v9.md#statement) the maximum logarithmic radius \(4e\rho\) suffices for (3), whereas uniform upper decay in (10) uses a common bound for the sum \(6e\mu\).
[C0858 v16, (4)](../../claims/Yin_C_G0858_v16.md#statement) applies the increasing function \(4x/(1+A_2(4e\rho)x)\) to \(x=h_e+E_d(e\mu)\).
On the hypothetical Salem sequence \(A_2(4t)=\log(\cosh(4t))/(4t)^2\to1/2\), consistent with (9).
A discrepancy as envisaged at line 370 must separate the limiting coefficient from \(1/2\).
A strict inequality at each input with a difference of order \(h_e^3\) could still satisfy (9).
No such separating estimate or shrinking sequence is supplied.

### Evidence and limits

After the direct checks I compared the fixed decisions and independent findings for the following inputs.

* [R1497](Yin_R_G1497_v1.md#finding) covers the dyadic contraction, and [R1524](Yin_R_G1524_v1.md#finding) covers the single translate, simple determinant and good-prime normalization.
  I used the actual calculations in v4 and v9, including the direct Čech reference in v9.
  [R1528](Yin_R_G1528_v1.md#finding) confirms the determinant identity and cites Sil24 Theorem 5.4 at the passage checked above.
  The separate strictness example is unnecessary.
* [R1530](Yin_R_G1530_v1.md#finding) covers the elliptic expansion and degree estimate.
  Its title binding includes the statement subsequently given a distinct heading.
  [R1533](Yin_R_G1533_v1.md#finding) covers the disk error and one-ray equality with the measure-dependent loss, and [R1534](Yin_R_G1534_v1.md#finding) covers the uniform Salem transfer.
* [R1540](Yin_R_G1540_v1.md#finding) covers the variational and power comparisons.
  Its qualification on the lower pairing estimate is respected by the upper-decay wording in v18.
  [R1541](Yin_R_G1541_v1.md#finding) covers the height error and branch bound, and [R1542](Yin_R_G1542_v1.md#finding) covers the two actual constructions and the parity ranges.

For C0858 v11, v12, v16 and v17 the proof texts before their appended assessments, ending with one LF, reproduce the respective review hashes.
For C0855 v7 restoring the former statement heading in memory reproduces the reviewed hash.
For the other predecessors I rely on the inspected mathematical interfaces and their applicable findings, without claiming byte identity of the entire files or a new full audit of those predecessors.
The sign calculation [D19, (CZ1)–(CZ5)](../../drafts/Yin_D_G0019.md#characteristic-zero-power-interface) agrees after reciprocal change of coordinate and reversal of the marked difference.
It and [C0858 v7](../../claims/Yin_C_G0858_v7.md#cover) give context only.
The isogenies, integral minima and nonflat fibres do not depend on the determinant asymptotics or on either family of tests.

I accept the established external inputs at the statements, conventions and applications checked above.
RR19 is a secondary attribution for the decomposition.
I found no missing source premise and did not independently audit the original external proofs, verify the development history, assess priority or perform proof-assistant verification.
This review covers neither later revisions nor completion of [G0001](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth) or the [unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0858_v18.md#statement) | All hypotheses, normalizations, (1)–(2), minimum at fixed coefficient and norm, extensions and conditional limit. |
| [Finding](#finding) | [Origin and scope](../../claims/Yin_C_G0858_v18.md#origin) | Mathematical relationship to the earlier signs and character construction only. |
| [Finding](#finding) | [Covers](../../claims/Yin_C_G0858_v18.md#covers) | Full powers, disjoint branch sets, square classes, field maps and extensions, degrees, ramification, complementary quotient, genera and attribution. |
| [Finding](#finding) | [Pairings](../../claims/Yin_C_G0858_v18.md#heights) | Theta representatives, absolute normalization, Poincaré comparison, (3)–(4), graph transpose, norms and source statements. |
| [Finding](#finding) | [Whole Jacobians](../../claims/Yin_C_G0858_v18.md#orthogonality) | Both directions of (1), every cross composition, orthogonality, kernels and both isogenies. |
| [Finding](#finding) | [Four points](../../claims/Yin_C_G0858_v18.md#lattice) | Exact pullbacks, (5)–(6), integral inversion, all minima in (2), torsion, further covers and unrestricted geometric minimum. |
| [Finding](#finding) | [Sixteen points](../../claims/Yin_C_G0858_v18.md#individual) | Every character, degree-eight pullbacks, (7)–(8), simultaneous parity attainment, product norm and projection bound. |
| [Finding](#finding) | [Models](../../claims/Yin_C_G0858_v18.md#models) | Finiteness, integrality, generic rank, changed equations, both fibre algebras and lengths, flatness criterion and limits. |
| [Finding](#finding) | [Salem powers](../../claims/Yin_C_G0858_v18.md#salem) | Uniform small-parameter expansion, (9), eventual nontorsion, support restriction and signed two-sided multipliers modulo torsion. |
| [Finding](#finding) | [Actual controls](../../claims/Yin_C_G0858_v18.md#controls) | Both families, parity and growth ranges, measures, ratios, comparison errors, missing arithmetic input and source scope. |
| [Finding](#finding) | [Dyadic levels](../../claims/Yin_C_G0858_v4.md#construction) | First three levels on the full powered minimum and the two congruences modulo four. |
| [Finding](#finding) | [Single theta](../../claims/Yin_C_G0858_v9.md#statement) | Powered curve, oriented difference, one divisor, good-part height and common indices. |
| [Finding](#finding) | [Translate](../../claims/Yin_C_G0858_v9.md#translate) | Theta characteristic, symmetry, principal polarization and nonvanishing at zero. |
| [Finding](#finding) | [Determinant identity](../../claims/Yin_C_G0858_v11.md#statement) | Fixed-input (2), height normalization and finite-prime loss only. |
| [Finding](#finding) | [Powered heights](../../claims/Yin_C_G0858_v12.md#statement) | Salem hypotheses, (1)–(3) at both required small scales and positivity. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_G0858_v12.md#uniform) | Degree error through order six, including variable exponents. |
| [Finding](#finding) | [Elliptic convention](../../claims/Yin_C_G0855_v7.md#statement) | Modulus, range and constants in (4). |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_G0855_v7.md#expansion) | Divided differences, gap law, outer mean and fourth-order coefficient. |
| [Finding](#finding) | [Disk comparison](../../claims/Yin_C_G0855_v8.md#statement) | Error with degree twice the input degree, total powered measure and one-ray equality. |
| [Finding](#finding) | [Exterior powers](../../claims/Yin_C_G0855_v9.md#statement) | Radius in (3), variational convention and budget for upper decay in (10). |
| [Finding](#finding) | [Height comparison](../../claims/Yin_C_G0858_v16.md#statement) | Powered heights and (4) including the additive error. |
| [Finding](#finding) | [Transfer bounds](../../claims/Yin_C_G0858_v16.md#interfaces) | (12)–(13) at the measures and branches used by the controls. |
| [Finding](#finding) | [Two families](../../claims/Yin_C_G0858_v17.md#statement) | (7)–(9), full power degrees, exterior roots, measures, simultaneous (16) and eventual positivity at the required indices. |
| [Finding](#finding) | [Uniform quadratic estimate](../../claims/Yin_C_G0858_v17.md#energy) | Pair scales, variational bounds, inverse matrix, error and the fixed and varying even indices. |
| [Finding](#finding) | [Odd powers](../../claims/Yin_C_G0858_v17.md#doubling) | Lower bound at one, odd slope and simultaneous vanishing at the doubled index. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithm versus absolute height and the powered orbit convention. |
| [Finding](#finding) | [Curve models](../literature/The26b/Yin_U006.md#the26b-u006) | Function fields, nonconstant morphisms and smooth projective models over perfect fields. |
| [Finding](#finding) | [Principal polarization](../literature/Mil86/Yin_U001.md#polarization) | Effective translate and canonical identification with the dual. |
| [Finding](#finding) | [Local and global weights](../literature/dJM14/Yin_U001.md#normalization) | Duplication function, one theta, valuation scale, place weights and field degree. |
| [Finding](#finding) | [Quadratic height](../literature/dJM14/Yin_U001.md#approximation) | Quadraticity, positivity and fixed-place scope, with Sil24 checked separately. |
