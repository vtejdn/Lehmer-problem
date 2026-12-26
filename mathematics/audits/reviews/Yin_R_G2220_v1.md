---
author: Yin
---

# Independent review of the dual determinant and its applications in C904 v283

## Finding

At 2026-12-26T19:25 UTC I found no mathematical gap in the [fixed working candidate](../../claims/Yin_C_G0904_v283.md#statement), including (1)–(15) and the examples, within its stated hypotheses.
The SHA-256 of the entire file is `EF9B1E15FB68BA846FD8D96467B5223F58B49CD979D0CA863A40416F17CCECF7`.
I reviewed it for Sheng Yin as a separate Codex agent in a fresh context with no part in developing or repairing the proof.
I formed my initial findings from the candidate and the mathematical inputs without prior assessments or review conclusions.
I then checked the relevant source evidence at the cited interfaces.
I kept the prescribed cutoff before assessment histories throughout and relied on no earlier project verdict or author defense.
This finding covers the intermediate argument only.
It makes no Claim adoption or Task decision.

### Recovery and the determinant

A common complex zero would give a common irreducible rational factor.
Joint primitivity concerns the coefficients, whereas the polynomial gcd ensures a nonzero value vector and, since \(a>0\), at least two nonzero polynomials.
The map to \(K^k/K\boldsymbol y\) has rational rank at most \((k-1)d\).
Under (1) its kernel has dimension \(M\), so \((k-1)(d-n)\ge la>0\).
Thus \(n<d\), \(x\ne0\), and every nonzero member has nonzero value since \(a<n\).
A zero member forces its solution coordinate to vanish by injectivity below \(n\), and adjoining or deleting such members preserves (1).
If \(n+la\le d\), the cross products have degrees at most \(n-1+la<d\).
Their vanishing gives a common multiplier whose reduced denominator divides the gcd of the powers, and a member of degree \(a\) forces the multiplier to have degree below \(M\).
For a pair (3) recovers this width condition.

The antidiagonal of the coefficient pairing consists of ones with zeros preceding it.
The degree cut and dimensions give \(V_n^\perp=V_{d-n}\).
The coefficient of \(x^{d-1}\) in \(R\) is one, and for \(1\le j<d\) the expansion of \((Z^j-x^j)R\) as \(P(Z)\sum_{b=0}^{j-1}Z^{j-1-b}x^b\) has \(x\)-degree at most \(d-2\).
This verifies (4) for all representatives of degree below \(d\).
For \(u_i=\rho y_i\), the conditions \(vu_i\in V_n\) are precisely orthogonality to the generators of \(W\).
Their unique degree-restricted representatives satisfy (1), and comparison at one nonzero entry gives \(\rho v=Q(x)\).
Conversely every \(Q\) of degree below \(M\) works, proving (5) without a larger independent box.

The coordinate functionals of \(\pi\) correspond to a basis of \(W^\perp\), so \(\pi\) induces an isomorphism \(K/W\to\mathbb Q^M\).
Fixed lifts leave an identity block over the first \(d-M\) columns and a zero block below it.
In the last block the scaling cancels, and \(s+la\le M-1+la=n-1\) permits (4) directly.
Thus the determinant is the fixed nonzero change of basis determinant \(C\) times the Vandermonde with sign \(\prod_{p<q}(Z_q-Z_p)\) and the indicated product of powers.
This holds for repetitions, a zero column and \(M=1\).

### Lattices, heights and sharpness

For \(\rho=1\) all column coefficients lie in the same full lattice \(I\).
The trace dual bounds \(\mathcal O_K\) between two rank \(d\) lattices, and \(I\) contains a nonzero principal ideal.
The single matrix expressing a basis of \(I\) in an integral basis of \(\mathcal O_K\) has absolute determinant \(J\), hence \(D_{\boldsymbol i}/J\) is integral coefficientwise.
If a prime divided the reduced denominator of \(C/J\), choose at that prime a nonzero reduction of one member and repeat its index in every slot.
After dividing (6) by \(J\), clearing that denominator and reducing modulo the prime would force the product of the Vandermonde and these powers to vanish in a polynomial ring over a field, which is impossible.
This proves (7) for the same \(C\) used in all later maximizations.

The minimum integer order of the nonzero \(y_i\) gives the exponent of each prime in \(I\).
Its weight is \(f_{\mathfrak p}\log p\), with no extra ramification factor.
Counting both complex embeddings gives \(\sum_r\log Y_r=dlH+\log J\).
The product formula cancels a common scaling in the projective height.
When the powered vector is proportional to the specified powers, subtracting the minimum exponent leaves integral powers including one, even for negative initial exponents and nonunit \(x\).
In this representative the finite term vanishes, and \(\sum_r\log Y_r=l(\max t_i-\min t_i)\mu\).
The columns now lie in the power order, so the same primitivity argument works there with \(J=1\).
The ordinary transpose gives the trace matrix \(E^{\mathsf T}E\), hence the absolute embedding determinant is \(\sqrt{\mathcal D_K}\) in an integral basis and \(\sqrt{\mathcal D_P}=[\mathcal O_K:\mathbb Z[x]]\sqrt{\mathcal D_K}\) in the power basis.
In the general case division by the ideal norm controls the determinant in the integral basis only.

For the quartic the values modulo three at \(0,1,-1\) are \(2,1,2\).
A quadratic splitting would force \(c+e-b^2=0\) and thus \(b=0\), contrary to the linear coefficient.
I get \(3^4 P(-8/3)/2=(4096-216+162)/2=2021=43\cdot47\), so the index is one.
Here \(n+a=4\), \(I=(x)\) and \(J=2\).
The initial block has determinant \(2\) and the final two rows of the appended columns are \((2Z_j,2)^{\mathsf T}\), giving \(8(Z_1-Z_2)\).
Division by \(4(Z_2-Z_1)\) gives \(C=-2\), so \(J\mid C\) but \(J^M\nmid C\).

### Integration

Chord distance below \(2u\) from a fixed point cuts out angular distance below \(\pi u\), giving exceptional probability at most \(u\) for each root.
The truncated reciprocal square has mean at most \(1+2(u^{-1}-1)\).
With \(u=(dt)^{-1}\), the union costs \(1/t\), and Markov's inequality for the truncated sum costs \(2d^2t/(dt)^2=2/t\).
The positive logarithmic tail integrates to at most \(\log 3+1\), and a single summand bounds the negative part for fixed \(P\).
Circle roots cause only integrable logarithmic singularities.

After the row factors are removed, the initial columns have entries bounded by one even at \(n=d-1\).
The appended column norm is bounded by \(|P(z_j)|A(z_j)\) because the embeddings act on coefficients.
The row product contributes exactly \(J\exp(dlH+(d-n-1)\mu)\), leaving \(|C|/J\ge1\) on the left.
At the rotated grid the geometric sums give orthogonal Vandermonde columns of norm \(\sqrt M\).
The maximum is continuous and positive, so choosing indices separately requires no integration of a choice function.
Outside finitely many rotations every logarithm in (10) is defined after maximization.
The \(M\) copies of the means add \(M\mu+M(\log d+C_0)\) as an upper bound.
Subtracting the grid and embedding contributions leaves the logarithmic terms \(d\log d/2-\log\mathcal D/2+(M/2)\log(d/M)\) in (2).

### Degree and height ranges

The power basis row bound gives \(B_{\mathcal D}\ge2C_0+2\mu/d\).
With \(2la<d\), \(n=d-la\) gives recovery and \(M=d-2la\).
The derivative of \(s\log(1/s)+2C_0s\) is at least \(2C_0-1>0\) on \(0<s\le1\), giving (11).
For \(\delta=U-H>0\), a positive \(l=\lfloor\delta d/(4Ua)\rfloor\) gives \(2la/d\le1/2\) and \(H\ge U-\delta/2-B_{\mathcal D}/(2l)\).
Thus \(l\le B_{\mathcal D}/\delta\), also true for the zero floor without invoking (11).
The strict inequality \(\delta d/(4Ua)<l+1\) gives precisely (12).
For \(T>0\), (13) follows at \(l=1\) or directly from \(2a\ge d\).
These choices need no preassigned recovery width.
Using the polynomial discriminant at varying \(l\) is justified here by proportionality of the original values to powers.

The threshold in v276 applies separately to each list after removing zero entries.
The selected pair loses only a common factor of nonnegative logarithmic measure.
For its reduced entries \(F,G\), Jensen in a new variable gives \(T\ge T(F,G)=m(F+YG)\).
Specialization is applied to this fixed polynomial, with distinct support and pair sums preserved eventually and the logarithmic tails controlled for that support.
In the reciprocal case \(G=\pm X^vF(X^{-1})\) forces \(F\) nonreciprocal up to units unless the quotient is excluded.
Thus Smyth's bound gives \(T\ge c\) in both cases without uniform support restrictions.

At a nontorsion input an equality with a signed monomial forces the positive sign and the original exponent.
A different constant has rational height at least \(\log2>c\), and for a primitive constant pair \(T=H\).
For \(a>0\) and \(H\le c-\epsilon\), (12) gives the claimed linear lower bound under the two upper bounds.
With bounded \(H\) and \(T\to\infty\), (13) instead yields the stated lower limit \(1/2\).
For \(X^d-X-1\), a circle root would be a primitive cube root whose sum with one has order six.
The signed trinomial result therefore gives irreducibility for \(d\ge3\).
The pair \((X+1,1)\) has \(H=\mu\le\log3\) and degree one.
The identity \(\alpha P'(\alpha)=d+(d-1)\alpha\) gives the displayed discriminant, whose ratio to \(d^d\) differs from one by at most \(1/d\).

For (14) only divergence of \(L_*=\log(d/\mathcal D_P^{1/d})\) is needed from C219 v10.
I checked the bounded-parameter part through v2.
Nonunits cost at least \(\log2\).
For a unit the absolute product of differences over ordered pairs in distinct power fibres divides the absolute powered discriminant raised to the fibre size, and within the fibres the Vandermonde bound gives \(D_{\alpha^p}\le D_\alpha\) for \(D_\alpha=\deg(\alpha)/|\operatorname{disc}P_\alpha|^{1/\deg(\alpha)}\).
Full drops preserve measure and decrease degree.
After these, a partial drop has degree preservation at the next power by the affine orbit argument of C904 v205.
Indeed a transitive reduction modulo the odd prime would lift a translation whose \(p\)-th iterate forces a full fibre, while two partial indices would give a fixed orbit mean and a multiplier group of order prime to \(p\) injecting under reduction.
For \(B=\max(1,D_\alpha)\), the prime \(4B<p<8B\) of v2 then gives the single-prime estimate at the remaining unit or its \(p\)-th power.
Indeed Mat96 with \(k=S=1\) gives at least \(\log 2/(2(p+1))\) there, and undoing a partial drop costs a factor at most \(p\).
This suffices for divergence as \(\mu\to0^+\).
Now \(L_* /(B_{\mathcal D_P}+c-H)\to1\), and multiplying (12) by the eventually positive \(L_*\) gives \(c/4\) in the limit inferior when \(H\to0\).
The stronger asymptotics and twist estimates of v10 are unnecessary.

### Half degree and strict records

Below half of even degree the unknown count is at most the available number of equations, so the count alone cannot guarantee a nonzero solution.
In a simultaneous projective representation of powers, two entries with quotient outside the signed monomials give a nontrivial representation of the power with exponent equal to the difference of their exponents.
Reduction cannot raise its degree.
At \(a\ge d/2\), (3) and \(n>la\) force \(l=1\) and at least three remaining coordinates after zero deletion.
The embedded system has rank \(kn-M\) by (1) and invertibility of the embedding matrix.
The first \(n\) powers give \(n\) independent evaluation rows, hence \(n(k-1)\) independent hyperplane rows, leaving \(n-M\) further rows.
Complementary minors identify the two space heights.
For the shift matrix of v279, multiplication by a member surviving reduction is injective at each prime, and Jensen applied to the monic shift differences gives the archimedean lower bound independently of the evaluation box.
Each full hyperplane costs one copy of \(H+\tfrac12\log k\) and \(k-1\) copies of \((n-1)\mu/d+\tfrac12\log n\), while each additional row costs at most one copy of each.
This gives \(n+(n-M)=2n-M\) and \(n(k-1)+(n-M)=kn-M\) as the two coefficients of \(R_0\).
Restoring zero entries increases this cost while leaving \(M,H,T\) unchanged.

Since \(kn-M\ge3a+2M\), the log term alone is at least \((3d/4+M)\log(d/2)\).
For bounded heights this gives the claimed comparison with (2).
For arbitrary heights \(2n-M\ge d\) and \((kn-M)(n-1)/d\ge3d/4\ge d-a-1\).
Thus (2) gives \(R_0-MT\ge(d/4)\log d-(C_0+\tfrac34\log2)d\), independent of \(k,n,\mu,H\).
This excludes a contradiction from that cost alone.
For the trinomial list the last exponent is \(d+a-1\), the maximum is greater than one on an open arc and \(H<2\log3\).
The last-coordinate subtraction preserves both sides of (1) at \(l=1\).
The successive differences for the monomial list have degree at most \(n<d\), forcing a common multiplier of degree below \(n-a\) throughout \(\lceil d/2\rceil\le a\le d-2\), \(a<n<d\).

Under failure of the gap, finiteness at each degree, strict descent, factorization and Smyth's theorem give the stated irreducible reciprocal unit records of degree \(2g\).
The split has \(F(0)=-1\), monic \(G\) of degree \(g\) and no common factor since each has degree below \(2g\).
It defines the claimed point with \(H=(g+s)\mu/d<\mu\) and unchanged torus integral for every shift range.
A bounded subsequence would have \(h(P,G)\le T(F,G)+\log2\) and \(P\nmid G\).
I checked the needed implication of C147 v199.
The first nonzero integer coefficient gives separation \(e^{-H_0}\) at a uniform pair bound \(H_0\).
For digit bound \(M_0\) and shift set \(S\), the main sumset has at most \(3|S|/2\) positions with entropy at most \(\log M_0+O_{H_0}(1)\) each.
Outside it the retained squared weight sums to at most \(\epsilon |S|\), so choosing \(M_0\) large and then \(\epsilon\) small gives entropy below \(2|S|\log(2M_0+1)\).
The collision error is at most \(e^{-H_0}/4+e^{-H_0}/2\) after restoring tails.
The resulting short presentation of \(P/G\) has reduced numerator \(P\).
The common-factor descent reduces dimension at each common nontorsion zero by a bounded relation, leaving only cyclotomic common factors up to units and content.
A bounded-length cyclotomic multiple then contradicts \(\mu\to0^+\) by the fixed-support gap.
Thus \(T(F,G)\to\infty\).

At degree at most \(g+s-1\), consecutive differences have degree at most \(g+s<2g\) and vanish identically.
The remaining pair has degrees at most \(g-1\), so the disjoint exponent ranges in \(X^gA_0-B_0=0\) force zero.
This includes \(s=0\) and \(s=g-1\).
At degree \(g+s\) the monomial vector has first entry one and cannot be a multiple of the split vector with first entry \(G\).
It defeats recovery for every indicated width at \(l=1\), so (15) is never applied to this example.

### Source completeness and limits

I found adequate provenance for the inputs used here in the cited local source inspections and exact passages listed below.
I accept the external statements at those scopes, including Sutherland's Fall 2021 lectures for finite separable number fields, the nonreciprocal and trinomial theorems, the bounded relation theorem and the fixed-support gap.
I checked the local deductions and hypothesis matches without a new inspection of original publications or an independent audit of their full proofs.
The project comparisons do not supply a solution of either alternative of the unrestricted problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v283 statement](../../claims/Yin_C_G0904_v283.md#statement) | Primitive rational list, exact recovery, both versions of (2) and the height formulas. |
| [Finding](#finding) | [C904 v283 origin](../../claims/Yin_C_G0904_v283.md#origin) | Mathematical comparisons to the earlier determinant and coefficient pairing only. |
| [Finding](#finding) | [C904 v283 dimension](../../claims/Yin_C_G0904_v283.md#dimension) | Dimension, zero entries, sufficient width, coefficient identity and scalar space in (3)–(5). |
| [Finding](#finding) | [C904 v283 determinant](../../claims/Yin_C_G0904_v283.md#determinant) | Quotient map, fixed lifts, common constant and one ideal index in (6)–(7). |
| [Finding](#finding) | [C904 v283 powers](../../claims/Yin_C_G0904_v283.md#powers) | Finite orders, projective scaling, both lattice choices and discriminants in (8). |
| [Finding](#finding) | [C904 v283 ideal-example](../../claims/Yin_C_G0904_v283.md#ideal-example) | Irreducibility, squarefree discriminant, ideal norm and signed determinant. |
| [Finding](#finding) | [C904 v283 tail](../../claims/Yin_C_G0904_v283.md#tail) | Uniform truncation, exceptional arcs and the full logarithmic mean in (9). |
| [Finding](#finding) | [C904 v283 estimate](../../claims/Yin_C_G0904_v283.md#estimate) | Row scaling, column bounds, maximization and integration of (10) to obtain (2). |
| [Finding](#finding) | [C904 v283 degree](../../claims/Yin_C_G0904_v283.md#degree) | All ranges of (11)–(14), the torus threshold and the degree-one example. |
| [Finding](#finding) | [C904 v283 cost](../../claims/Yin_C_G0904_v283.md#cost) | Extension of the row calculation, uniform excess in (15) and recovery beyond the box. |
| [Finding](#finding) | [C904 v283 example](../../claims/Yin_C_G0904_v283.md#example) | Conditional records, split, divergence, minimum degree and failure of recovery. |
| [Finding](#finding) | [Smy08 smy08-height-normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Smyth, arXiv:math/0701397v2, §§1–4, total measure, conjugate weights and absolute height. |
| [Finding](#finding) | [BGH21 normalization](../literature/BGH21/Yin_U001.md#normalization) | Bilu, Gun and Hong, arXiv:2108.09857v5, §2, p. 4, integer orders and absolute prime norms. |
| [Finding](#finding) | [C904 v279 statement](../../claims/Yin_C_G0904_v279.md#statement) | Absolute projective normalization, integral of a primitive list and the expression in (3). |
| [Finding](#finding) | [C904 v279 linear](../../claims/Yin_C_G0904_v279.md#linear) | Pivot equations (7), solution space (8) and passage to the row space (9). |
| [Finding](#finding) | [C904 v279 volume](../../claims/Yin_C_G0904_v279.md#volume) | Complementary minors, full rank modulo each prime and archimedean lower bound (11). |
| [Finding](#finding) | [C904 v279 rows](../../claims/Yin_C_G0904_v279.md#rows) | Costs of complete hyperplanes and additional rows under the recovered kernel. |
| [Finding](#finding) | [C904 v279 one](../../claims/Yin_C_G0904_v279.md#one) | Earlier rational-pair bound (5) for comparison in the shrinking regime. |
| [Finding](#finding) | [C904 v275 layers](../../claims/Yin_C_G0904_v275.md#layers) | Product formula and valuation weights in (16) for scalar invariance. |
| [Finding](#finding) | [Kni14 edition](../literature/Kni14/readme.md#edition) | Knill, arXiv:1306.0062v3, (1) and p. 16, Gram minors with conjugation in v279. |
| [Finding](#finding) | [Hay59 hay59-u001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, §1.2, centered formula (1.2), circle zeros and monic shifts. |
| [Finding](#finding) | [C345 v929 determinant](../../claims/Yin_C_G0345_v929.md#determinant) | Comparison with the completed rectangular determinant (7) only. |
| [Finding](#finding) | [C933 v64 characters](../../claims/Yin_C_G0933_v64.md#characters) | Coefficient pairing and evaluation immediately after (14), without the character estimates. |
| [Finding](#finding) | [C917 v80 determinant](../../claims/Yin_C_G0917_v80.md#determinant) | Square Vandermonde sign and polynomial identity, including the attribution to Kra99, (2.1). |
| [Finding](#finding) | [C933 v67 sources](../../claims/Yin_C_G0933_v67.md#sources) | Sutherland, Lectures 3 and 5, Corollaries 3.13 and 5.27, and Lecture 6, 6.7, 6.10 and 6.12–13, for ideal factorization, norms and lattice index. |
| [Finding](#finding) | [C904 v276 statement](../../claims/Yin_C_G0904_v276.md#statement) | Laurent gcd and the probability torus integral, separate from the moving height theorem. |
| [Finding](#finding) | [C904 v276 threshold](../../claims/Yin_C_G0904_v276.md#threshold) | Fixed-list torus argument through (8) and the reciprocal pencil case. |
| [Finding](#finding) | [C904 v276 sublevel](../../claims/Yin_C_G0904_v276.md#sublevel) | Tail estimate (5) for each fixed polynomial used in specialization. |
| [Finding](#finding) | [C904 v276 moving](../../claims/Yin_C_G0904_v276.md#moving) | Character convergence and truncation in the final torus integral step. |
| [Finding](#finding) | [Smy71 smy71-statement-and-conventions](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published theorem, p. 169, algebraic integer exclusions, reciprocal conclusion and cubic threshold. |
| [Finding](#finding) | [C345 v191 algebraic](../../claims/Yin_C_G0345_v191.md#algebraic) | No unit-circle root, irreducibility, unit and positive real root of the trinomial. |
| [Finding](#finding) | [Lju60 lju60-u001](../literature/Lju60/Yin_U001.md#lju60-u001) | Ljunggren, printed p. 65, signed trinomial corollary with middle exponent one. |
| [Finding](#finding) | [C345 v200 examples](../../claims/Yin_C_G0345_v200.md#examples) | Comparison with the power representation on the same trinomials only. |
| [Finding](#finding) | [C219 v10 bound](../../claims/Yin_C_G0219_v10.md#bound) | Divergence of the logarithmic polynomial discriminant deficit as positive total measure shrinks. |
| [Finding](#finding) | [C219 v10 overshoot](../../claims/Yin_C_G0219_v10.md#overshoot) | Reduction of the bounded-parameter case to v2 only. |
| [Finding](#finding) | [C219 v2 gap](../../claims/Yin_C_G0219_v2.md#gap) | Uniform lower bound at bounded normalized polynomial discriminant. |
| [Finding](#finding) | [C219 v2 fibres](../../claims/Yin_C_G0219_v2.md#fibres) | Within-fibre and between-fibre products giving monotonicity for units. |
| [Finding](#finding) | [C219 v2 partial](../../claims/Yin_C_G0219_v2.md#partial) | Full drops, partial drop and the degree-preserving prime estimate in (5). |
| [Finding](#finding) | [C219 v1 statement](../../claims/Yin_C_G0219_v1.md#statement) | Part A at a degree-preserving prime, only the weaker constant required in v2. |
| [Finding](#finding) | [C904 v205 layers](../../claims/Yin_C_G0904_v205.md#layers) | Affine orbit proof of degree preservation following a partial drop at an odd prime. |
| [Finding](#finding) | [Erd32 erd32-u001](../literature/Erd32/Yin_U001.md#erd32-u001) | Journal pp. 197–198, open prime interval at the integer floor used in v2. |
| [Finding](#finding) | [Mat96 mat96-finite-multiprime-formula](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | Matveev, printed p. 417, (5)–(7) with one degree-preserving prime and multiplicity one. |
| [Finding](#finding) | [Mat96 mat96-torsion-guards](../literature/Mat96/Yin_U001.md#mat96-torsion-guards) | Nontorsion hypothesis for disjoint exponent blocks. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Attainment, descent, reciprocal units and even degree in (9), without further power-degree properties. |
| [Finding](#finding) | [C147 v199 criterion](../../claims/Yin_C_G0147_v199.md#criterion) | First condition to bounded cyclotomic completion and a positive gap for the pair with second member G. |
| [Finding](#finding) | [C147 v199 height](../../claims/Yin_C_G0147_v199.md#height) | Definition (1) and bounded-length conclusion (2) for the quotient. |
| [Finding](#finding) | [C147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | Analytic denominator, square summability and integer separation (3). |
| [Finding](#finding) | [C147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Rounding estimates (4) and order of choices in (5). |
| [Finding](#finding) | [C147 v199 supports](../../claims/Yin_C_G0147_v199.md#supports) | Small sumset, weight band and threshold in (6)–(7). |
| [Finding](#finding) | [C147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | Strict entropy loss, restored tail and exact short presentation. |
| [Finding](#finding) | [C147 v154 descent](../../claims/Yin_C_G0147_v154.md#descent) | Removal of common nontorsion factors with a uniform length bound for the monic reduced numerator. |
| [Finding](#finding) | [C345 v236 source](../../claims/Yin_C_G0345_v236.md#source) | Bombieri, Masser and Zannier, Theorem 4.1, §4, pp. 20–21, untwisted codimension at least two. |
| [Finding](#finding) | [DS17 ds17-u001](../literature/DS17/Yin_U001.md#ds17-u001) | Dobrowolski and Smyth, arXiv:1606.04376v2, Theorem 2, p. 2, positive gap at bounded support. |
