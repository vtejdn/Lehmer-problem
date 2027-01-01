---
author: Yin
---
# Independent review of discriminants and ratios of nonzero critical values

## Finding

At 2027-01-01T07:50 UTC I found no mathematical gap in the full statement and argument of [C1022 v8](../../claims/Yin_C_G1022_v8.md#statement), including (1) through (16), the examples and the conditional comparison at the end.
The SHA-256 of the entire working file I reviewed was `F9BF2105FF4A87CD198AA4181EF7A0319F6E10AB8A3EA84DF21418950D33958A`.
Sheng Yin is the human record author.
I worked as an isolated Codex reviewer with no role in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical texts of its fixed inputs, excluding assessments and earlier reviews.
I then checked the applicable input decisions, the cited source evidence and the independent review of the discriminant estimate used in (16).
I received no proof development discussion or author defense.
This finding covers the intermediate Claim alone.

### Integral factors and multiplicity

The primitive product lemma over the integers forces both positive leading coefficients in a primitive rescaling of a monic factorization to equal one.
Differentiating the factorization of \(B\) and dividing by \(bG\) gives a monic \(U\) of degree \(\ell-1\) with \(U(r)=m_r S'(r)/b\).
Every factor in the signed unit product of the differences \(r-c\) has an integral inverse, even when either root is repeated.
Consequently \(S'(r)/U(r)=b/m_r\) is a rational algebraic integer.
Taking the product over the distinct \(r\) uses \(\lvert\operatorname{Res}(S,U)\rvert=1\), and \(\sum m_r=b\) gives the lower bound in (1).
For one distinct root the products give \(S\) linear, \(U=Q=1\) and \(\tau=0\), including \(b=1\).

The unit resultant excludes every common root of \(U\) and \(G\).
Thus the vanishing order of \(B-B(c)\) at \(c\) is \(h+1\).
For a fixed factor \(F\), each embedding of \(K\) has exactly \(k\) extensions to \(\mathbb Q(c)\), and each image of \(c\) has multiplicity \(h\) in \(U\).
This gives \(P^{hk}\) in the monic resultant and adds the exponents of all factors with the same \(P\).
This count uses only the separable fiber argument in C426 v1 (14).
The hypotheses on reciprocal trace polynomials in that Claim are unnecessary for the direct count here.
All the \(P_i\) are monic integral unit polynomials, so additivity with multiplicity gives \(t\,m(P)\le\tau\).

For \(A=B^2+1\), the degree difference is \(b\), \(A\) is one at the zeros of \(B\), and \(W=b(B^2-1)U\) has content \(b\).
Its primitive part has unit resultant with \(B\), so the positive leading coefficient in the elimination of C1022 v3 equals one.
The roots of \(B-1\) give \(b\) copies of the value two and those of \(B+1\) give \(b\) copies of minus two, lifting to \(2b\) copies of each sign.
The factors from \(U\) remain present at common zeros with \(B^2-1\).
Their reciprocal pairs contribute the sum of the absolute logarithms of the value moduli, which equals \(2\tau\) because the signed sum vanishes.

### Differences between fibers

The stabilizer of the block of \(c\) fixes precisely the value field \(K\) in the splitting field of \(F\).
Its orbit of \(c\) is the whole block, so \(H_1\) is the degree \(k\) minimal polynomial over \(K\).
In the product basis of \(\mathcal O_K[c]\), removing the Vandermonde matrix in each block leaves \(k\) copies of the embedding matrix of an integral basis of \(K\).
Squaring absolute determinants and passing to \(\mathbb Z[c]\) gives \(\Delta(F)=I^2D_K^k\lvert N_{K/\mathbb Q}(\operatorname{disc}H_1)\rvert\).
The norm accounts for exactly the ordered differences within blocks.

Monic division removes the entire factor \(H_i^{h+1}\) from \(B-\beta_i\) over the ring of integers of the splitting field.
For each ordered pair of different blocks, each of the \(k\) choices of \(y\) in the second block contributes one difference \(\beta_j-\beta_i\), with all \(k\) first-block points already included in \(H_i(y)\).
Both ordered products are rational integers, so their integral quotient is rational and hence an integer, giving \((D_K^k I^2)^{h+1}\mid\Delta(P)^k\).
Prime by prime one can discard \(I^2\) and cancel the common exponent \(k\) to obtain the second divisibility.
For \(d=1\) the product is empty and \(\mathcal O_K[c]=\mathbb Z[c]\).
For \(k=1\) every block discriminant is one.

In (6) subtracting \(wV'(y)\) from twice the value difference removes the quadratic term since \(V'(x)=0\).
When \(b\) is even, \(B'=bGU\) has even coefficients also after integral translation.
For odd \(j\), divisibility of \(ja_j\) by two implies divisibility of \(a_j\) by two.
For even \(j\) the factor \(2-j\) is even.
After cancellation of two, the cube of each point difference divides the corresponding value difference.
Multiplication gives the asserted cubic bound for \(\Delta(F)\) when \(k=1\).

### Local presentation and descent

The powers \(\mathfrak p_w^{je_w}\) are cofinal among the powers of each prime above \(p\), so taking inverse limits of the Chinese remainder decompositions gives (7) for the full integer ring.
The degree sum uses all places above \(p\) in the separable field \(L\).
In each completion, the simple residue root lifts by coprime factor lifting over a complete discrete valuation ring.
Two lifts with that residue coincide since their polynomial difference quotient reduces to the nonzero derivative.
The residue degree gives a lower bound of \(f\) on the degree of the lift, and the lifted polynomial gives the same upper bound.
Successive reduction then gives the integral basis of \(R\), whose trace pairing reduces to the nondegenerate pairing of the separable residue field.

With \(v(p)=1\), the \(e\) different fractional parts of the valuations of the powers of \(\pi\) give linear independence over \(M_0\).
If a linear combination over \(M_0\) is integral, every coefficient has nonnegative valuation since a nonzero sum has a unique term of least valuation and the coefficient valuations are integers.
Thus \(\mathcal O_M=R[\pi]\).
The valuations of the conjugates force the minimal polynomial \(a\) to be Eisenstein.
Interpolation followed by reduction modulo \(a\) gives a triangular trace pairing with diagonal one against the reversed powers divided by \(a'(\pi)\).
Testing absolute traces against all \(R\)-multiples identifies the same dual because \(R\) is self-dual.
In \(\operatorname{ord}_M=e v\) the derivative terms have distinct residues modulo \(e\), the leading term has order \(e-1+e v_p(e)\), and the other terms have order at least \(e\).
This proves the two bounds in (8).
Each step of the local dual lattice has index \(p^f\), giving the factor \(f\) in the discriminant exponent.

For \(\gamma\in\mathcal R\) the extension to \(N\) contains the integral critical points in a polynomial expression for \(\gamma\).
The uniqueness of the residue lift puts \(M_0\) inside \(N_0\).
The power basis over \(R'\) therefore represents \(\pi\) and all these points simultaneously.
The chain rule gives \(A'(\rho)=0\) for the substituted expression, and division by the monic minimal polynomial \(g\) gives \(g'(\rho)\mid q'(\pi)J'(\rho)\).
For \(e>1\), the order \(s\) of \(J(\rho)\) is strictly below \(se\).
The term of order \(s\) must have degree \(s\) and unit coefficient, since all coefficient orders are multiples of \(se\) and the degrees are below \(se\).
Thus \(\bar J\) has order exactly \(s\) at zero, even if \(p\mid s\).
In the reduction of \(a(J)=gW\) this gives \(\bar J^e=T^{se}\bar W\) with \(\bar W(0)\ne0\).
Consequently \(a'(\pi)J'(\rho)=g'(\rho)W(\rho)\ne0\) with \(W(\rho)\) a unit.
Cancellation gives \(q'(\pi)/a'(\pi)\in\mathcal O_N\cap M=\mathcal O_M\) without any restriction on the extra ramification or residue degree.

The representative congruence in (9) is for polynomials over \(R\), as required by the power basis and monic division by \(a\).
Representing the quotient in \(R[\pi]\) and subtracting \(aD\) gives (10) in the value completion itself.
For \(e=1\) the constant representative suffices and the different has exponent zero.

### Odd and dyadic valuations

For each embedding of \(M_0\), the same polynomial in (10) works at all \(e\) conjugates of \(\pi\).
The resulting images of \(\gamma\) are distinct since the embeddings restrict to distinct embeddings of \(L=\mathbb Q(\gamma)\) by (7).
At an odd prime two is a unit in (6).
Summing the valuations of the point differences from a fixed point gives \(\delta_w/e\) by the derivative product.
Summing over the \(e\) first points and \(f_w\) residue embeddings gives \(f_w\delta_w\) before the cubic factor.
Every omitted difference of values is integral, proving (11).

At two, composition preserves the zero derivative for every element of the projected order.
After reduction modulo \(a\), the orders \(e(v_2(i)+v(a_i))+i-1\) are distinct modulo \(e\), so no cancellation can conceal a term below \(\delta_w\).
This gives exactly (12).
For \(\delta_w=eu+r\), the first \(r\) ceilings equal \(u+1\) and the remaining \(e-1-r\) equal \(u\).
Their sum is \(\delta_w-u\), and (8) gives \(u\le v_2(e)\).
Subtracting \(v_2((e-1)!)\) therefore loses at most \(v_2(e!)\) in total, bounded by \(e-1\) from the geometric series of the dyadic floors.
This includes the empty sum for \(e=1\).

Each restricted coefficient costs \(f_w b_i\) in the base-two logarithm of the lattice index.
Containment in the product of the \(A_w\) suffices for the lower bound on the index even when different projections are coupled.
The degree sum gives \(v_2(J_\gamma)\ge v_2(D_L)-n+\sum_{w\mid 2}f_w\ge v_2(D_L)-(n-1)\).
The trace determinant changes by \(J_\gamma^2\), so \(v_2(\Delta(V_\gamma))\ge3v_2(D_L)-2(n-1)\).
Together with (11) this proves (15), also for rational \(\gamma\).
Applying it to \(\beta\) retains the factor \(4^{d-1}\) independently of the size of the fiber.

### Torsion and small positive measure

Every root of unity of order greater than two has a power of odd prime order or of order four.
For either shifted polynomial in the torsion argument the reduction is \(T^m\) and the constant term has valuation one.
The intermediate terms at \(\xi-1\) have valuation greater than one, forcing \(v(\xi-1)=1/m\).
The degree bound then gives \(e=m>1\) and \(f=1\).
The representative \(1+T\) has unit derivative in contradiction to (9).
Since each value has a monic equation with unit constant term, its inverse belongs to the same ring.
This proves the product assertion and bounds the conjugates over the power field by the possible signs, with only the positive sign for odd powers.

At zero measure the roots of \(Q\) all have modulus one by their absolute product.
The integral polynomials on their powers have fixed degree and binomial coefficient bounds, hence finitely many possible roots.
Repeated powers of each nonzero root force torsion, and the two surviving signs give (3) in both directions, including the empty product.

For positive \(m(P)\), C933 v233 (1) applies to the monic irreducible unit \(P\) at \(0<m(P)\le\tau/t\le\tau_0<1\).
I checked the scope of its induction and the independent coverage in R2817.
The mathematical text before the assessment history, with LF endings and one final newline, matches the SHA-256 recorded there.
I used this established estimate at its stated scope without a fresh recursive audit of its earlier remainder estimates.
Both positive factors of \(x^{-1/3}\log(1/x)\) decrease on this interval.
Taking logarithms of (2) and dividing by \(d\) for the cubic bound and by \(kd\) for the order bound gives (4), with a loss of at most \(\log 4\) in the former.
The common subtraction grows uniformly since \(t\ge1\).
Together with \(\Delta(P)\ge1\) this forces \(d\) to diverge and both quantities in the final maximum to be \(o(d)\).
The same \(t\) applies to every factor above \(P\).
A linear lower bound for that maximum would exclude such a sequence in this family.
The argument supplies neither that comparison nor a representation of general small positive measures.

### Examples and source scope

For the displayed \(D\), expansion and differentiation give \(D'=4(X+1)(X^2-X-1)\).
The quadratic factor of \(D\) has discriminant eight and value two at \(-1\), giving \(\Delta(S_D)=32\).
At \(\xi^2=\xi+1\), the value is \(-\xi^5=-5\xi-3\).
Its conjugates have sum \(-11\) and product \(-1\), verifying the unit resultant and \(Q_D=T^2+11T-1\).
The linear expression recovers \(\xi\) from the value, and the squarefree discriminant five of \(U_D\) forces the integer basis index to be one.
Thus \(h=k=t=1\) and \(\Delta(Q_D)=125=5^3\).
The values \(-\varphi^5,\varphi^{-5}\) give \(5\log\varphi\) and the lift gives \(10\log\varphi\).

The relation \(\beta^{-1}=\beta+11\) gives both trace roots of \(Y^2-125\), whose discriminant is \(500\).
For \(H=(D^2-1)U_D\), the leading coefficient of \(\operatorname{Res}_X(H,D^2+1-YD)\) is \(\operatorname{Res}(H,-D)=-1\).
Choosing the positive leading sign gives \((Y-2)^4(Y+2)^4(Y^2-125)\).
Lifting the last factor gives \(z^4-123z^2+1\) and the first two give multiplicity eight at each sign.

For \(D(X^2)\), both \(D(0)\) and \(U_D(0)\) equal \(-1\).
Each old root has two distinct preimages, and differentiation gives \(G=X^2+1\) and \(U=X(X^4-X^2-1)\).
The extra simple critical point contributes \(T+1\), while \(Q_D^2\) accounts for the two preimages of each old critical point.
The unit constant term again verifies the resultant condition.
The norm \(-1\) precludes a square in \(K\), giving irreducibility of the quartic factor and \(h=1,\ k=t=2\).
The two block resultants each equal five, and the absolute product of the block discriminants is sixteen.
Thus \(\Delta(F)=25\cdot16=400\), \(I=1\) and \(25^2\mid125^2\).
The stronger divisibility using the full discriminant fails since \(400^2\nmid125\).

I found the cited source evidence sufficient for the uses below.
I used the recorded editions and passages at statement and convention depth without independently auditing the original source proofs.
The probability integral uses natural logarithms, and removing zeros at the origin before applying centered Jensen preserves the leading term \(\log|a|\) and allows zeros on the circle.
The product convention for Kronecker's theorem retains multiplicities.
The calculations with powers on the exterior branch provide context only.
This review excludes strategy history, authorization and Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1022 v8 origin](../../claims/Yin_C_G1022_v8.md#origin) | I checked the exceptional lift and the distinction between critical points and distinct values. |
| [Finding](#finding) | [C1022 v8 statement](../../claims/Yin_C_G1022_v8.md#statement) | I checked the hypotheses, degrees, indices, equations (1) through (4), the entire ring of values and the power degree assertions. |
| [Finding](#finding) | [Units](../../claims/Yin_C_G1022_v8.md#units) | I checked integrality, the unit differences, the multiplicity formula across factors and the full lift. |
| [Finding](#finding) | [Fibers](../../claims/Yin_C_G1022_v8.md#fibers) | I checked the ordered product, the exponent at arbitrary relative degree and the even degree argument in (5) and (6). |
| [Finding](#finding) | [Local basis](../../claims/Yin_C_G1022_v8.md#local) | I checked the completion, integral bases, inverse trace dual and both bounds on the different in (7) and (8). |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G1022_v8.md#descent) | I checked the coefficient rings, the unit quotient, cancellation in the extension and the derivative representative in (9) and (10). |
| [Finding](#finding) | [Odd primes](../../claims/Yin_C_G1022_v8.md#odd) | I checked the distinct images and the ordered sum over each residue embedding in (11). |
| [Finding](#finding) | [Dyadic index](../../claims/Yin_C_G1022_v8.md#dyadic) | I checked the coefficient restrictions, factorial loss, product containment and squared global index in (12) through (15). |
| [Finding](#finding) | [Torsion](../../claims/Yin_C_G1022_v8.md#torsion) | I checked both cyclotomic cases, negative exponents, the possible ratios, power degrees and both directions of (3). |
| [Finding](#finding) | [Small measure](../../claims/Yin_C_G1022_v8.md#small) | I checked (16), both normalizations in (4) and uniformity over every factor with positive measure. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G1022_v8.md#example) | I checked the quartic, the trace and lift, the substituted polynomial, irreducibility, both unit resultants and the collision discriminants. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1022_v8.md#scope) | I checked the sufficient lower bound against the two uniform upper estimates and the remaining limitations. |
| [Finding](#finding) | [C1022 v3 statement](../../claims/Yin_C_G1022_v3.md#statement) | I checked the degree, content and leading coefficient conventions for the rational function. |
| [Finding](#finding) | [C1022 v3 elimination](../../claims/Yin_C_G1022_v3.md#elimination) | I checked the primitive resultant and complete finite critical multiplicities for the specified numerator. |
| [Finding](#finding) | [C1022 v3 exception](../../claims/Yin_C_G1022_v3.md#exception) | I checked the reciprocal pairs, coincident signs and their use in the quartic trace example. |
| [Finding](#finding) | [C1022 v5 statement](../../claims/Yin_C_G1022_v5.md#statement) | I checked the exceptional hypotheses and the converse in (3). |
| [Finding](#finding) | [C1022 v5 exception](../../claims/Yin_C_G1022_v5.md#exception) | I checked the leading coefficient one and the factor of two in the total measure. |
| [Finding](#finding) | [C1022 v6 statement](../../claims/Yin_C_G1022_v6.md#statement) | I checked the extra hypotheses of the single power comparison as context. |
| [Finding](#finding) | [C1022 v7 statement](../../claims/Yin_C_G1022_v7.md#statement) | I checked the context of the several power comparison and its arithmetic assumptions. |
| [Finding](#finding) | [C1022 v7 centers](../../claims/Yin_C_G1022_v7.md#centers) | I checked (8) at center zero and the added critical point. |
| [Finding](#finding) | [C1022 v7 quartic](../../claims/Yin_C_G1022_v7.md#quartic) | I checked the derivative factors, value polynomial, unit resultant and measure of the original quartic. |
| [Finding](#finding) | [C1022 v7 scope](../../claims/Yin_C_G1022_v7.md#scope) | I checked the unresolved uniformity of the preceding comparison as context. |
| [Finding](#finding) | [C426 v1](../../claims/Yin_C_G0426_v1.md#critical-factor-and-value-account) | I compared the separable count in (14) with the direct multiplicity calculation in v8. |
| [Finding](#finding) | [C904 v296](../../claims/Yin_C_G0904_v296.md#cross) | I checked the invariant partition, block field, product basis and index squared in (4), including both extreme partitions. |
| [Finding](#finding) | [C901 v618 basis](../../claims/Yin_C_G0901_v618.md#basis) | I checked the unramified basis, relative trace dual and derivative congruence with the local valuation normalization. |
| [Finding](#finding) | [C901 v618 prime powers](../../claims/Yin_C_G0901_v618.md#derivative) | I checked the shifted cyclotomic calculation for odd prime order and order four. |
| [Finding](#finding) | [C933 v233 statement](../../claims/Yin_C_G0933_v233.md#statement) | I checked the absolute constants, unrestricted power degrees and exact deficit in (1). |
| [Finding](#finding) | [C933 v233 weights](../../claims/Yin_C_G0933_v233.md#weights) | I checked the uniform parameter range of (8) used in the induction. |
| [Finding](#finding) | [C933 v233 induction](../../claims/Yin_C_G0933_v233.md#induction) | I checked the degree cases and the common threshold in the derivation of (1). |
| [Finding](#finding) | [R2817 v1](Yin_R_G2817_v1.md#finding) | I verified the independent coverage of C933 v233 (1) and the match of its mathematical text to the recorded hash. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the §2 resultant convention in arXiv v1 with multiplicities and leading coefficients. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability in arXiv v1, §1, pages 1–2. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the one-variable formula with the leading coefficient and all zero locations. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula (1.2) and the boundary zero convention in Part I, §1.2, pages 3–4. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the §9 convention in the retained preprint for the monic squared difference product. |
| [Finding](#finding) | [Smy08 torsion](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the attribution on page 322 with the multiplicity qualification for Kronecker's theorem. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 on pages 162–163 for primitive products over the integers. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tag 09E8 for the sum over all places of a finite separable number field. |
| [Finding](#finding) | [ND26 local sources](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the recorded Stacks Tags 09E8, 09E9, 04GM and 04GG for local degrees and simple residue lifting. |
| [Finding](#finding) | [Con26g](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked Theorem 4.8 on page 11 and (4.12) on page 18 for the trace determinant, local orders and norm exponents. |
