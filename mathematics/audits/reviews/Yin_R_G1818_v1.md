---
author: Yin
---

# Common ideal divisors of twisted powers of conjugate units

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T07:20 UTC I found [C933 v4](../../claims/Yin_C_G0933_v4.md#statement) supported in full, including the [local degree estimates](../../claims/Yin_C_G0933_v4.md#application), with Ope26u accepted at the external mathematical scope below.
For each fixed \(\kappa>0\) the limits in (1), (3) and (4) are uniform as \(N\to\infty\) for the stated degree-preserving nontorsion units with \(0<dh\le1\), \(N\ge d^{1+\kappa}\), \(q\mid N\) and \(q\le N^{\rho/8}\).
With \(\rho=\kappa/(1+\kappa)\) and \(k=N/q\), the two twists in (1) can be arbitrary \(q\)-th roots of unity.
The norm estimate \(L(1-X)\sim kh\) holds for the single unit, and \(G(X,Y)=o_\kappa(kh)\) holds for distinct conjugates with \(\alpha\beta\notin\mu_\infty\).
The proportions for large residue degrees also require \(d\to\infty\).
The counterexample rules out excluding just \(\alpha\) and \(\alpha^{-1}\) in the proposed uniform gcd bound.
It has total log measure bounded away from zero and leaves both alternatives in the Lehmer contract open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, development summaries or author defense.
I verified SHA-256 `C17973ED4C6727DC6D8072FBE86AE4D47B8CC5C8C1BF470AF4A2B082B1384C69` before opening the working file.
This finding covers its 496 lines before any decision append.
The assignment identified the accepted literature input and pointed to R1812 for triples.
I read the applicable rules and Task context, examined the candidate, the allocation, the v2 argument and the mathematical formulation of the source, and formed my first findings before reading the earlier assessments and review conclusions.
I then compared the applicable findings and checked the cited sources, including the original four-term formulation and published verification evidence.
I found no local `mathematics/erratum.md`.
This review makes no Claim or Task decision.

### Relative Theorem B and its evidence

I accept (5) for both \(r=2\) and \(r=3\) from [Ope26u](../literature/Ope26u/Yin_U001.md#equal-field), family 383 at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
The inspected U has SHA-256 `273A40FB407A29E938EF204F02D458D6818EEF7EC8E797C49192236B3CFB7E99`.
In the challenge, solution declaration and definition of `SharpHigherAbc`, set \(n=r\), fix \(\varepsilon>0\) and take \(b=1\).
The nonzero rational homogeneous polynomial precedes \(u>0\), and the constant then precedes both fields and the tuple.
The map `Fin.castSucc` selects the first \(r\) coordinates.
Only the triple case forces the polynomial to be one.
For the identity extension of the field actually containing the tuple, the field generated over the base by the ratios has relative degree one and every relative ramification index is one.
Thus the charge is zero and the cost is \(D^u(1+\log|\operatorname{disc}E|/D)\), with unrestricted absolute degree \(D\).
The cost is positive, so increasing the real constant is harmless.

The manifest pins Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612` and the toolchain names Lean v4.34.1.
For a nonzero finite tuple Mathlib takes the logarithm of the product of local maxima.
Infinite places occur with their multiplicities, thus counting both embeddings at a complex place.
For integral coordinates the finite product is the reciprocal of the absolute norm of their generated ideal, whose prime exponents are the minima of the orders.
Clearing a common denominator shifts the finite and infinite logarithms by opposite amounts by the product formula.
This also covers the triple with a possibly nonintegral \(c\).
The solution divides the tuple logarithm by \(D\) once.
For nonzero entries equality of the multiplicative valuations is equality of their integer orders.
The radical therefore contributes \(\log\mathrm N\mathfrak P/D\) once at each prime with unequal orders, with finite support.
These conventions give precisely the signed finite height term and the radical used in v4.

The two challenge copies have the same SHA-256 `7BE493E05E8B2224EF672CB71FCB61E55343137A2ECF2F648333ECE9FE5C5EEF`.
The challenge ends its theorem with `sorry`.
The solution supplies `HigherAbc.of_relativeJacobian relativeJacobianBound`.
I checked the immediate interfaces from the generic bound through extraction and reduction, and from the joint radical bound through the rational Jacobian bound and relative transfer.
The [MIT report](../../literature/pdf/Sut26/index.html#SharpHigherABC) dated 12 December 2026 at 21:39 UTC names this revision and solution module.
The judge configuration selects only `sharp_higher_abc` and allows `propext`, `Quot.sound` and `Classical.choice`.
Its log records acceptance by Lean paranoid, con-leche, con-ron, nanoda and the default kernel.
The standalone Comparator log records separate challenge and solution exports and successful comparison, with a placeholder warning on the challenge and package modification warnings.
The report describes the Mathlib comparison with a pristine copy, the solution import scope and the successful per-module replays.
It records the bundled lean4lean reader's inability to read that export separately.
The Comparator rejection concerns `MinimalFourTermException`, whose minimality assertion is unused here.
I found no concrete objection to (5) at this scope.
I inspected the texts and the published evidence without running Lean, replaying exports, independently verifying the build environment or auditing the transitive proof.

### The exceptional products and the counterexample

The power hypothesis is equivalent to distinct conjugates having nontorsion quotient, since powering maps the original orbit onto the orbit of the power.
A dependence up to torsion gives \(|r|h=|s|h\) with \(h>0\), hence a torsion quotient or product, and conversely either condition gives a dependence after a further power.
Two distinct product partners would have torsion quotient.
Thus \(1\le w\le2\), with the inverse as the unique partner for a reciprocal minimum, in particular when \(\mu<\log\theta\) by Smyth.
For a torsion product, \(XY=\zeta^k/(\xi\eta)\).
If this is one, \(1-Y\) is a unit multiple of \(1-X\).
Otherwise every common ideal exponent is bounded by the order of \(1-XY=(1-X)+X(1-Y)\), and every conjugate of this nonzero difference has modulus at most two.
This proves both cases of (2).

For even \(n\ge2\) direct substitution gives \(T^{2n}F_n(-1/T)=-F_n(T)\).
The four exponents are distinct even at \(n=2\), so the square integral equals four and the logarithmic mean gives \(M(F_n)\le2\).
The circle zeros are exactly \(\pm i\) by the real and imaginary parts of the root equation, and their logarithmic singularities are integrable.
At \(i\) I obtain \(2iH_n(i)=F'_n(i)=-2ni-2(-1)^{n/2}\).
Thus both zeros are simple and \(|H_n(i)|^2=n^2+1\).
Every monic irreducible factor has constant term \(\pm1\).
The map \(z\mapsto-1/z\) commutes with the Galois action, preserves multiplicities and fixes \(i\).
A pair of exchanged factors contributes the square of a Gaussian integer norm to \(|H_n(i)|^2\), raised to their common multiplicity.
Since \(n^2+1\) lies strictly between consecutive squares, at least one factor is invariant.

If a root and its inverse both satisfied the equation, this would force both sides of \(z^n-z^{-n}=z+z^{-1}\) to vanish.
This leaves only the two removed roots.
Smyth's theorem therefore gives measure at least \(\theta\) for each irreducible factor of \(H_n\).
Its roots are nonzero algebraic integers different from one.
Since \(\theta^3>2\), multiplicativity permits at most two factors counted with multiplicity, excluding an exchanged pair alongside the invariant factor.
This proves invariance for the factor of the real root \(\alpha_n>1\) supplied by the sign change.
On its modulus circle the two triangle bounds coincide, forcing \(z\) and \(z^{-1}\) to have the same argument.
Only \(z=\alpha_n\) satisfies the equation there, as the negative choice fails for even \(n\).
Galois transitivity now excludes any torsion quotient of distinct conjugates, while invariance gives \(\beta_n=-\alpha_n^{-1}\ne\alpha_n^{\pm1}\).

We have \(\log\theta\le\mu_n\le\log2<1\) and \(1<\alpha_n\le4^{1/n}\).
A bounded-degree subsequence would have finitely many possible minima by the coefficient bounds, contradicting convergence to one from above.
For even \(N\) the two differences generate the same ideal.
For each fixed \(n\) every conjugate avoids the unit circle, so each logarithm divided by \(N\) tends to the logarithm of the maximum of one and the conjugate modulus.
The finite average tends to \(h(\alpha_n)>0\).
Choosing the even indices separately for each \(n\) as in the claim gives a ratio tending to one with \(d_n\to\infty\), without interchanging limits or invoking (5).

### Uniform cost and avoidance of fixed curves

In a field extension both orders in a minimum acquire the same relative ramification factor and the log norm acquires the relative residue degree.
Summing their product over the primes above a given prime and dividing by the new degree preserves \(L\) and \(G\).
The radical alone need not be invariant.
Voutier's Corollary 2 applies since a nontorsion unit has degree at least two.
With \(k\ge N^{1-\rho/8}\) and \(d\le N^{1-\rho}\) this gives \(H=kh\ge 2N^{7\rho/8}/\log^3(3d)\).
Torsion twists have modulus one everywhere and preserve the power heights.

The stated products of integral elements span the compositum by the individual polynomial relations.
The selected rational basis spans a sublattice of \(\mathcal O_E\) over \(\mathbb Z\).
The absolute discriminant of this sublattice is the absolute field discriminant times the square of the index.
Hadamard's inequality on the embedding rows gives \(\log D+2\log C_F+4(d-1)h\) after squaring and averaging, since each conjugate extends equally often.
The same upper bound works with one generator omitted.
For every fixed \(F\), \(D\le [F:\mathbb Q]d^2q\), \(dh\le1\) and \((2+\rho/8)\rho/8<7\rho/8\) make (8) uniform.
The triple \((X,-1,1-X)\) has nonzero entries, height at least \(H\) and radical at most \(L(1-X)\) because the first two entries are units.
The archimedean triangle bound gives \(L(1-X)\le H+\log2\).
First taking \(N\to\infty\) for fixed \(\varepsilon\) in (5), then letting \(\varepsilon\downarrow0\), gives the first estimate in (1).
In particular the bounded alternative in (2) is negligible at \(q=1\).

For an independent pair, suppose \(X^rY^s=c\) with the fixed nontrivial exponent pair and fixed \(c\ne0\) in (9).
Raising to \(q\) kills both twists, giving \(\gamma^N=c^q\) for the nontorsion unit \(\gamma=\alpha^r\beta^s\).
If \(s\ne0\), the field of \(\beta^{sN}=c^q\alpha^{-rN}\) is the field of \(\beta\), also for negative \(s\) by inversion.
Thus \(\gamma\in\mathbb Q(\alpha,c)\), which also holds for \(s=0\).
Applying Voutier at the actual degree, at most \(d[\mathbb Q(c):\mathbb Q]\), forces \(h(c)=kh(\gamma)\gg_c k/(d\log^3(3d))\to\infty\).
This contradiction is uniform for each fixed equation.
The degree improvement uses the assumed equality and requires no uniform height bound for arbitrary monomial values.

The collinear factors reduce to finitely many such equations.
For a two-dimensional factor the unimodular edge basis has inverse Laurent monomials.
After translation \(f_0\) has at least two terms and a nonzero root \(c\).
The specialization \(f(c,V)\) cannot vanish identically by irreducibility and positive \(V\)-width.
Equation (9) excludes \(x=c\) and every nonzero root of \(f_s\) for large \(N\).
At places with \(|y|>1\) the root bound has factor \(s\) at infinity and one elsewhere.
The coefficient maximum divided by the leading modulus is always at least one, and the product formula cancels the leading coefficient.
Evaluation at \(x\) therefore gives \(h(y)\le m h(x)+O_f(1)\).
The inverse monomials give \(2H\ll_f h(x)+1\).

In the fiber quotient the factor \(V\) in \(f(c,V)\) is invertible, leaving dimension at most \(s-1\), including dimension zero for a monomial specialization.
Multiplication by \((U-c)^i\) surjects from this quotient onto layer \(i\) modulo layer \(i+1\).
This proves (11) also for multiple roots and \(s=1\).
The excess of monomials over the dimension bound is \(b+s-(s-1)a>0\), and \(a>(s-1)m\) gives \(\nu<1\).
Positive width prevents the Laurent prime \(f\) from dividing a nonzero polynomial in \(U\) alone.
Localization preserves this prime, and \(f_0\ne0\) excludes a factor \(V\) in the ordinary polynomial ring over \(F(U)\).
The nonzero \(R\) of smaller \(V\)-degree is consequently coprime to \(f\) there.
Clearing a Bézout identity gives a fixed nonzero polynomial in \(U\), whose nonzero roots are again excluded by (9).
This justifies applying the positive valuation bound to \(R(x,y)\ne0\).

Primes above the fixed exceptional set for \(c\) and the coefficients of \(R_2\) cost \(O_f(1)\) since the sum of relative residue degrees is at most the extension degree.
Elsewhere \(x,y\) are units, so (12) gives valuation at least \(l\) in \(R(x,y)\) at every prime counted by the triple radical.
The finite part of the height of the inverse bounds the normalized positive valuation sum.
The bidegree bound and (10) thus give radical at most \(\nu h(x)+O_f(1)\).
The triple height is at least \(h(x/c)\ge h(x)-h(c)\).
Choosing \((1+\varepsilon')\nu<1\) after fixing the factor contradicts (5), (8) and the lower growth of \(h(x)\) from (10).
The coefficient field \(F\) and auxiliary polynomials are fixed per factor while \(E=F(\alpha,\beta,\zeta_q)\) varies.
The finite maximum of the resulting thresholds excludes each prescribed Laurent curve uniformly after twisting.

### The four-term bound

The four entries are nonzero by nontorsion, and the two pair sums are opposite.
On \(a_1a_2a_3a_4(a_1+a_2)\ne0\) with \(a_4=-a_1-a_2-a_3\), substituting \(-a_1/a_2,-a_3/a_4\) recovers the quadruple with common scalar \((a_1+a_2)/(a_2a_4)\).
Homogeneity and density ensure a nonzero polynomial pullback on the first three entries.
For fixed \(\varepsilon\) the curve argument applies to that polynomial, with no bound needed on its degree as \(\varepsilon\) varies.

At each finite prime the orders \(t,t,s,s\) subtract \(\min(s,t)\) in the height and give radical indicator at most \(s+t-2\min(s,t)\) by integrality.
At infinity the maximum of the last pair is \(|1-\sigma X|\max(1,|\sigma Y|)\).
Even negative values of the logarithm of the first factor enter the norm exactly, so the lower height bound is \(L_X+H-G\).
Combining this with the radical upper bound \(L_X+L_Y-2G\) leaves
\[
 (1+2\varepsilon)G
 \le \varepsilon L_X+(1+\varepsilon)L_Y-H+o_{\varepsilon,\kappa}(H)
 \le 2\varepsilon H+(1+2\varepsilon)\log2+o_{\varepsilon,\kappa}(H).
\]
The uniform upper limit of \(G/H\) is at most \(2\varepsilon/(1+2\varepsilon)\) for every fixed \(\varepsilon>0\).
Nonnegativity gives (1) without a rate or an assumption of positivity at the embeddings.

### All prime divisors and the primitive part

In the Galois extension \(L/\mathbb Q\) of the claim and in \(L/K\), transitivity above a prime follows from the indicated norm contradiction using simultaneous residues zero and one on different orbits.
Applying the degree formula over \(\mathbb Q\) and over \(K\), the stabilizer ratio is
\[
 \frac{e(\mathfrak P/p)f(\mathfrak P/p)}
      {e(\mathfrak P/\mathfrak p)f(\mathfrak P/\mathfrak p)}
 =e_{\mathfrak p}f_{\mathfrak p}.
\]
It counts conjugates, including those with coincident reductions.
The decomposition group preserves the valuation, giving (13) with the full relative ramification factor.
At least \((e_{\mathfrak p}f_{\mathfrak p}-w)_+\) independent members contribute this minimum.
Summing at all primes above \(\mathfrak p\) gives the weight \(a_{\mathfrak p}\log\mathrm N\mathfrak p/d\) per copy by extension invariance.
The upper bound uses at most \(d-w\) uniform gcd estimates at \(q=1\), evaluated in the small fields, proving (3) even when the independent set is empty.
There is no application of (5) in the normal closure.
For \(f_{\mathfrak p}\ge\lambda d\), division by \(\lambda d-2\) for large \(d\) yields \(o_{\kappa,\lambda}(Nh)\) out of the total \(\sim Nh\).

At exact order \(N\) one has \(N\mid p^{f_{\mathfrak p}}-1\).
Thus \(p\nmid N\), and \(\alpha^k\) has residue order \(q\) even if \(q\) and \(k\) share factors.
All \(q\)-th roots reduce distinctly, so exactly one primitive twist carries the entire valuation in (13).
The map from the decomposition orbit to the residues of the \(k\)-th powers is equivariant.
The residue map is surjective also at ramified primes, giving exactly the Frobenius orbit of size \(r_q(p)\), including size one at \(q=1\).
Transitivity makes each fiber have \(e_{\mathfrak p}f_{\mathfrak p}/r_q(p)\) members.
In the fiber of \(\alpha^k\) each member uses that same twist with the same full valuation.
Removing at most \(w\) dependent members and summing over primes gives (4) from at most \((d-w)\varphi(q)\) applications of (1).
The twist may depend on the prime above \(\mathfrak p\), which is allowed because the upper bound sums over all primitive twists.

The first 192 lines of [C933 v2](../../claims/Yin_C_G0933_v2.md#statement) with LF endings and a final newline match the digest in [R1812](Yin_R_G1812_v1.md#finding).
I checked the argument and used that independent coverage for the unchanged triple-based result in the same \(N,d,\kappa\) range.
Its degree and height hypotheses allow all the units here.
The divisor error is \(N^{o(1)}\) against \(\varphi(N)h\ge N^{\rho-o(1)}\), and the summed triple cost is \(O_{\varepsilon,\kappa}(N^{3\rho/8}(1+\log N+\mu))\).
The small prime product satisfies \(\log q_*\le4(\rho/32)\log N\).
The unmatched Euler factors have log sum at most \(2\log N/(y\log y)=o_\kappa(1)\) with \(y=(\rho/32)\log N\).
Hence \(q_*\) is admissible and \((N/q_*)\varphi(q_*)\sim\varphi(N)\).
The twist argument removes the other cyclotomic factors at this negligible relative cost.
The valuation-one estimate uses \(2-v\le\mathbf1_{v=1}\) for positive orders and discards at most \(\log N\) of radical weight above primes dividing \(N\).

At exact order \(N\) every proper divisor factor is a unit, so \(a_{\mathfrak p}=v_{\mathfrak p}(\Phi_N(\alpha))\).
The full primitive weight is therefore between \(S_N(\alpha)\) and \(L_K(\Phi_N(\alpha))\), proving (14) with multiplicity.
Bounded \(N/\varphi(N)\) makes (3) sufficient for the primitive proportion.
For arbitrary admissible indices, \(f_{\mathfrak p}\ge\lambda d\) and \(r_{q_*}(p)\le B\) give a lower bound \(\lambda d/B-2\) for the positive part in (4).
Dividing by this bound for large \(d\) gives \(o(\varphi(N)h)\) on that subset.
Allowing both twists independently gives \((d-w)\varphi(q_*)^2\) terms, leaving an extra factor \(\varphi(q_*)\) relative to (14) after division by \(d\).
The qualitative bound in (1) supplies no compensating rate.
The unrestricted primitive proportion remains open in this argument.

### Source completeness and scope

I found the source identifications and applicability sufficient for the uses listed below.
I checked the indicated norm, height and determinant passages directly and used the cited source inspections for the other classical statements without a fresh audit of their original proofs.
The endpoint qualification in the Smy71 inspection does not affect its main theorem.
CZ05 fixes the field and the set of places.
C917 v186 and R1814 concern a conditional grid argument and identify the method only.
I checked the new degree bound on a binomial, the varying fields, the exceptional polynomial and the signed norm calculation independently.
The multiplicative labels agree with C345 v264 when each torsion-quotient class is a singleton.
The argument uses the full minimum, its conjugates and the ideals in the rings of integers, beyond the deficient rational linear observations of C910 v16.
No conclusion about reconstruction from a scalar or completion of G0001 follows.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v4.md#statement) | Degree and height hypotheses, both free twists, uniform (1), the torsion alternatives (2) and the literal exclusion tested. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0933_v4.md#application) | Definition of the dependent count and all ideal weights, (3)–(4), large residue degrees, exact order and both qualifications. |
| [Finding](#finding) | [Proof inputs](../../claims/Yin_C_G0933_v4.md#inputs) | Origin of the method, changed hypotheses and limits of the fixed-field comparison. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0933_v4.md#weights) | Field extension, norms, positive valuations, projective conventions and (5) for triples and quadruples. |
| [Finding](#finding) | [Counterexample](../../claims/Yin_C_G0933_v4.md#counterexample) | All factor, degree, power, measure and diagonal limit checks for even indices. |
| [Finding](#finding) | [Field cost](../../claims/Yin_C_G0933_v4.md#cost) | Uniform growth, basis and discriminant estimates (6)–(8), unit triple, order of limits and (2). |
| [Finding](#finding) | [Binomials](../../claims/Yin_C_G0933_v4.md#binomials) | Dependence up to torsion, number of partners, reciprocal case and the conditional degree estimate excluding (9). |
| [Finding](#finding) | [Curves](../../claims/Yin_C_G0933_v4.md#curves) | Fixed Laurent factors, unimodular coordinates, edge root and both estimates in (10). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0933_v4.md#fiber) | Dimension (11), relation (12), actual nonvanishing, omitted primes and the triple contradiction. |
| [Finding](#finding) | [Four terms](../../claims/Yin_C_G0933_v4.md#four-terms) | Dominance, avoidance, exact signed norm, unequal orders and uniform gcd limit. |
| [Finding](#finding) | [Decomposition orbits](../../claims/Yin_C_G0933_v4.md#orbits) | Stabilizers, ramification, (13), summation over all primes and (3). |
| [Finding](#finding) | [Equal twists](../../claims/Yin_C_G0933_v4.md#diagonal) | Exact order, Frobenius fibers, full valuations, (4), squeeze (14) and the two large-degree consequences. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v4.md#limits) | Loss for two independent twists, arithmetic inputs and the scope of the negative result. |
| [Finding](#finding) | [Ope26u-U001](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Relative Theorem B at the inspected revision for triples and quadruples only. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Formula (1) with relative bound one, exceptional equation, quantifier order and uniform cost. |
| [Finding](#finding) | [Normalization](../literature/Ope26u/Yin_U001.md#normalization) | Formula (2), fractions, all embeddings, finite minima, radical and unit specialization. |
| [Finding](#finding) | [Evidence](../literature/Ope26u/Yin_U001.md#evidence) | Immediate dependencies, challenge and solution distinction, external comparison and scope of acceptance. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383 revision and distinct statement and solution locators. |
| [Finding](#finding) | [Challenge](../../literature/pdf/Ope26u/SharpHigherABC-statement.lean) | Lines 9–64, definitions and theorem specification with placeholder. |
| [Finding](#finding) | [Solution](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 3–25, imports, full assertion and supplied proof term. |
| [Finding](#finding) | [Height inequality](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Lines 11–30, field of ratios, first coordinates and all quantifiers. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, base cost and relative charge. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, normalized logarithmic discriminant. |
| [Finding](#finding) | [Tuple and radical](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, division by absolute degree and valuation test. |
| [Finding](#finding) | [Implication](../../literature/pdf/Ope26u/HigherAbc-JacobianBound.lean) | Lines 18–30, generic bound, extraction and reduction interface. |
| [Finding](#finding) | [Relative bound](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 10–12, transfer from the rational Jacobian and joint radical input. |
| [Finding](#finding) | [Transfer](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 8–33, roles of the rate and the two degrees in the relative formulation. |
| [Finding](#finding) | [Toolchain](../../literature/pdf/Ope26u/lean-toolchain) | Declared Lean version only. |
| [Finding](#finding) | [Manifest](../../literature/pdf/Ope26u/lake-manifest.json) | Lines 4–13, Mathlib revision. |
| [Finding](#finding) | [The26c edition](../literature/The26c/readme.md#edition) | Pinned Mathlib files and revision. |
| [Finding](#finding) | [Basic](../../literature/pdf/The26c/Basic.lean) | Lines 231–240 and 271–274, local maxima and logarithm. |
| [Finding](#finding) | [NumberField](../../literature/pdf/The26c/NumberField.lean) | Lines 50–70, 126–133 and 150–209, multiplicities and the integral tuple ideal norm. |
| [Finding](#finding) | [Sut26 edition](../literature/Sut26/readme.md#edition) | Dated verification report and its selected evidence. |
| [Finding](#finding) | [MIT report](../../literature/pdf/Sut26/index.html#SharpHigherABC) | Lines 54–55, 66–75 and 311–405, reported checks, theorem identity, separate rejection and reader limitation. |
| [Finding](#finding) | [Checked challenge](../../literature/pdf/Sut26/SharpHigherABC.lean) | Digest comparison with the retained specification. |
| [Finding](#finding) | [Configuration](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Module pair, selected theorem, permitted axioms and external kernels. |
| [Finding](#finding) | [Judge log](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Reported individual kernel results and successful exit on exports. |
| [Finding](#finding) | [Standalone log](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Warnings, distinct exports of the same target, solution acceptance and exit status. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Circle formula with integrable zeros, multiplicativity, coefficient bound and absolute height. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Integer orders, absolute prime norms and residue weights. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Scope of the 1971 proof inspection and the endpoint qualification. |
| [Finding](#finding) | [Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, hypotheses, contrapositive and threshold for nonreciprocal minima. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Applicability of the main result despite the separate coefficient lemma endpoint. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 with the respective degrees of the starting unit and the monomial unit in (9). |
| [Finding](#finding) | [Stacks Project](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09E8, 09EC and 09ED for the degree sum, decomposition group and surjectivity on finite residue fields. |
| [Finding](#finding) | [Sut21c edition](../literature/Sut21c/readme.md) | Lecture 6 and pagination. |
| [Finding](#finding) | [Ideal norms](../../literature/pdf/Sut21c.pdf#page=4) | Pages 4–5, Propositions 6.6–6.7, Theorem 6.10 and Corollary 6.11 for principal ideals, products, primes and extension. |
| [Finding](#finding) | [PM26b edition](../literature/PM26b/readme.md#edition) | Hexagon 2612.01833v1 and pagination. |
| [Finding](#finding) | [Height formulas](../../literature/pdf/PM26b.pdf#page=8) | Lemma 2.1, pp. 8–9, orders, projective pairs, inversion, products and powers. |
| [Finding](#finding) | [Mah64 edition](../literature/Mah64/readme.md) | 2019 facsimile and original pagination. |
| [Finding](#finding) | [Determinant bound](../../literature/pdf/Mah64--reprint.pdf#page=2) | Lemma 1 and (3), pp. 257–258, transposed Hadamard bound and method. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Definition, monicity, degree, integrality and divisor factorization for the v2 application. |
| [Finding](#finding) | [CZ05](../literature/CZ05/Yin_U001.md#s-unit-gcd) | Proposition 2, p. 7, fixed field and places, finite-place convention and comparison only. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identities of the cited works and revisions used here. |
| [Finding](#finding) | [C933 v2](../../claims/Yin_C_G0933_v2.md#statement) | Uniform (1) for simple primitive weight and cyclotomic log norm, with their normalizations. |
| [Finding](#finding) | [Triple input](../../claims/Yin_C_G0933_v2.md#inputs) | Formula (3) and the external dependence of the primitive estimate. |
| [Finding](#finding) | [Size estimates](../../claims/Yin_C_G0933_v2.md#size) | Uniform lower scale and total coefficient error in (4)–(5). |
| [Finding](#finding) | [Small twists](../../claims/Yin_C_G0933_v2.md#twists) | Product and comparison (6) for the precise cutoff, discriminant (7) and radical descent (8). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0933_v2.md#transfer) | Summed field error and removal of the complementary factors. |
| [Finding](#finding) | [Exact order](../../claims/Yin_C_G0933_v2.md#simple) | Simple valuation estimate, separability away from the index and equality of valuations at exact order. |
| [Finding](#finding) | [Range](../../claims/Yin_C_G0933_v2.md#limits) | Uniformity range and limitations of the signed estimate. |
| [Finding](#finding) | [Selected v2 decision](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Exact argument and independent coverage adopted for the reused result. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent v2 proof and triple coverage at the matching text, used for (6) of v2 and (14) of v4. |
| [Finding](#finding) | [Grid assumptions](../../claims/Yin_C_G0917_v186.md#hypothesis) | Numerical hypotheses of the prior conditional argument, for comparison. |
| [Finding](#finding) | [C917 v186](../../claims/Yin_C_G0917_v186.md#statement) | Scope of the earlier real grid construction only. |
| [Finding](#finding) | [Grid curves](../../claims/Yin_C_G0917_v186.md#curves) | Original fixed-curve quantifiers and height scale. |
| [Finding](#finding) | [Grid coordinates](../../claims/Yin_C_G0917_v186.md#coordinates) | Provenance of the edge basis and root height bound. |
| [Finding](#finding) | [Grid interpolation](../../claims/Yin_C_G0917_v186.md#interpolation) | Provenance of the dimension and nonvanishing steps. |
| [Finding](#finding) | [Grid triple](../../claims/Yin_C_G0917_v186.md#triple) | Provenance of the radical saving with different field costs. |
| [Finding](#finding) | [Grid quadruple](../../claims/Yin_C_G0917_v186.md#intersection) | Original parametrization and changed signs. |
| [Finding](#finding) | [Grid local comparison](../../claims/Yin_C_G0917_v186.md#local) | Role of positivity at infinity in the earlier bound. |
| [Finding](#finding) | [R1814](Yin_R_G1814_v1.md#finding) | Earlier conditional curve and four-term checks only. |
| [Finding](#finding) | [C345 v264](../../claims/Yin_C_G0345_v264.md#labels) | Torsion labels and dependence for singleton quotient classes. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Earlier verification of the label argument only. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal calibration domain only. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Rank defect on the reciprocal perturbation space. |
| [Finding](#finding) | [Postprocessing](../../claims/Yin_C_G0910_v16.md#filters) | Limits of functions of those observations. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Earlier coverage of the measurement limitation for comparison. |
| [Finding](#finding) | [Task selection](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the selected individual decision. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total log measure, unrestricted objective and completion boundary. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial alternatives for scope comparison only. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 requirement to retain the full arithmetic observations, for context only. |
