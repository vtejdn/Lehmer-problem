---
author: Yin
---

# Independent review of clearing cyclotomic poles at a prescribed denominator

<a id="finding"></a>
## Finding on C147 v313

At 2026-12-29T02:30 UTC I found the full [statement and argument](../../claims/Yin_C_G0147_v313.md#statement) valid at SHA-256 `EDE40BC0DC4B1BA1EF234504C58FAE261665B77873735187F8A93A35826CB5A3`.
I worked as an isolated Codex reviewer for Sheng Yin outside proof development.
I formed and reported my initial findings from the unassessed candidate and the necessary mathematical passages of its inputs before consulting their assessments, prior reviews, source evidence or project context.
I received no draft, development discussion or author defense.

### Reduction and the simultaneous coefficient estimate

Primitivity excludes a common integer content, and irreducibility with \(P\nmid G\) excludes a common root of \(P\) and \(G\).
The common monic divisor therefore has measure zero and factors out of either maximum even after the complex change of rows.
The reduced denominator contains \(P\) with simple roots, so \(N\ge1\) and the quotient is nonconstant.
The real reduction costs at most \(\log\sqrt2\), and v310 keeps the same digit bounds and one common multiplier for the unimodular basis in v293.
In particular \(H\ge0\), \(m(A_i)\le K\le2H+O(1)\), and \(\log(2s)\ll e^{8H}\).

Take \(b_2\ne0\) and remove the common initial monomial.
If \(A_1(0)=0\), then \(F(0)=b_2A_2(0)\ne0\) gives \(|b_2|\le e^u\).
If \(F(0)=0\) and \(A_1(0)\ne0\), the nonzero integral bracket \(A_1(0)A_2-A_2(0)A_1\) has nonnegative measure and equals \(A_1(0)F/b_2\).
When both constants are nonzero, the first nonzero coefficient of that bracket gives the indicated lower bound for the first discrepancy of the normalized rows.
The estimate in C345 v903 permits unequal degrees and any real center since the coefficient integral uses only positive Fourier indices.
For \(Y=F/F(0)\) and \(X=A_1/A_1(0)\), subtracting \(\log|J A_1(0)/F(0)|\) from \(\log|Y/X|\) leaves \(\log|F/(J A_1)|\).
Its absolute integral equals \(2h(F/J,A_1)+\Delta-m(A_1)\le2K+\Delta\), since \(m(F/J)=-\Delta\).
The two normalizing factors cancel against those in \(e^{m(X)+m(Y)}\).
The resulting bound on \(|b_2|\) also holds when \(b_2=0\).
After exchanging indices and adding, taking logarithms for \(\Delta>0\) absorbs \(\log(1+2\Delta)\le\Delta/2+O(1)\), giving \(\Delta_+\ll1+K\).
The coefficient bound \(2|b_1|Q_2+2|b_2|Q_1\) pairs the factors so that \(Q_i e^{m(A_i)}\ll e^{2H}\) for each \(i\).
This gives (4) simultaneously for every nonzero integral combination, with the length bound following by multiplication by \(s\).

### A short multiple and a power avoiding every root of \(P\)

At least one basis row \(A=aG+bPD\) has \(a\ne0\), and for the identity matrix the coordinate basis permits \(A=G\).
The estimates (5) use \(m(A)\le K\) and \(m(PD)=\mu\) separately.
Exponents in different components give disjoint output intervals because both input degrees are at most \(N\).
Consequently either row vanishing in a component would force the other to vanish there.
Shifting a component to start at zero gives diameter at most \((s-1)N\) without increasing either length.
Since \(\gcd(A,PD)=1\) over \(\mathbb Q\), the identity \(UPD=VA\) forces \(PD\mid V\) there.
Gauss's lemma makes the quotient integral by primitivity of \(PD\), giving the lower endpoint in (6).

For each Euler derivative below the multiplicity at \(\zeta\), the nonzero terms form a rational relation with at most \(s\) terms.
In each minimal block the normalized roots have orders dividing the product of primes at most \(s\), even with coincident roots.
Thus \(q>s\) prime acts by a single automorphism on those ratios, regardless of the order of the root used for normalization.
Restoring its \(q\)-th power shows vanishing at \(\zeta^q\) separately for each derivative.
At nonzero points the Euler derivatives are triangular in ordinary derivatives with nonzero diagonal, and \(z\mapsto z^q\) is unramified there.
This proves divisibility with multiplicities even if \(q\) divides the order of \(\zeta\).

For \(d=\deg P\) the absolute height of \(\alpha^q\) is \(q\mu/d\), including the finite places for nonmonic \(P\).
It strictly increases with positive integral \(q\), whereas \([\mathbb Q(\alpha):\mathbb Q(\alpha^q)]\le q\).
Each bad power therefore accounts for a distinct primitive irreducible factor of \(V\) of measure at least \(\mu\).
Testing one root of \(P\) suffices by irreducibility.
For \(\mu\le1\) the simple nontorsion pole class is \(P\) up to sign, so v310 gives \(\mu\gg(1+H)^3e^{-24H}\).
Thus (6) bounds the number of bad powers by \(O(e^{32H})\) in this range and \(O(e^{8H})\) for \(\mu>1\).
At modulus one the prime count with error \(O(x/\log^2 x)\) gives more than \(T\) primes by \(CT^2\), enlarging the absolute constant for bounded \(T\).
Excluding the bad powers and the primes at most \(s\) leaves (7) since \(\log T\ll e^{8H}\).

### Clearing and the two infima

The polynomial \(A V(z^q)/D\) is integral and nonzero at every root of \(P\), and its degree is at most \(N(1+q(s-1))\).
This controls the logarithmic degree term by \(O(e^{8H})\).
The identity \(W/P=U V(z^q)/V\) bounds \(h(W,P)-\mu=\int\log^+|W/P|\) by \(\log\ell(U)+\log\ell(V)-m(V)\).
Indeed the second ratio contributes at most \(\log\ell(V)-\log|V|\) almost everywhere, with integrable logarithmic singularities even at circle zeros.
The lower bound \(m(V)\ge\mu\) cancels the full \(\mu\) in (5), which is essential for uniformity in (2).
The identity matrix gives the ordinary clearing statement, and continuity of the exponential permits taking the infimum over all pairs and matrices in the upper bound without attainment.
The lower comparisons in (1) use the ordinary height, domination of \(\log|PD|\) and the empty product.

### Multiples and multiplicities

For each \(V=BD\) the progression fixing the roots of \(D\) contains infinitely many positive integers \(q\) with distinct values of \(\alpha^q\).
Choose one with \(V(\alpha^q)\ne0\).
The substitution is unramified at each fixed root of \(D\), so \(D\mid V(z^q)\) with the required multiplicities and \(W\) is admissible.
The extra height is at most \(h(V,1)\) by invariance of arclength and \(m(D)=0\).
Inclusion of the sets of multiples gives the middle inequality in (8).
Where \(BG\ne0\), adding \(\log^-|BG|\) to the log maximum for \(BG,BPD\) gives at least \(\log^+|BPD|\).
Integration cancels \(m(B)\), so taking the infimum over \(B\) proves the last inequality.
For \(G=1\) we have \(\tau(G)-m(G)=0\).
For an integral scalar times a monomial times a squarefree cyclotomic product, completing the product to \(1-z^L\) costs at most \(\log 2\) beyond \(m(G)\).

If \(D=1\) the reduced numerator already suffices.
For \(k\ge1\) the logarithm of the number of moment vectors is at most \(k\log 2+k(k+1)\log(n)/2<n\log 2\) for one sufficiently large absolute \(C\).
The difference polynomial is nonzero and the moments from zero through \(k-1\) give the full required vanishing at one.
For any positive common multiple \(L\) of the orders, substitution of \(z^L\) preserves the logarithmic integral and transports the vanishing to each root of \(D\).
Finite Fourier orthogonality gives \(\int |B|^2\le n\), so concavity gives (3), including \(k=1\).
The same substitution for every multiple of \((z-1)^k\) proves the asserted maximum of \(\tau\).
Conversely, for any \(D\) of highest multiplicity \(k\ge1\) and every nonzero multiple \(V\) of \(D\), the quotient \(1/V\) is nonconstant.
Its new denominator is an integral multiple of \(V\) since its new numerator is the multiplier itself.
The Vandermonde matrix on distinct support exponents then forces at least \(k+1\) terms, giving the double logarithmic lower bound after taking the infimum.

### The large orders and the scope of the comparison

Every zero of \(1+z^{(2j-1)L}\) has order divisible by \(2L\) because \(L\) is a power of two.
Its degree is at least \(\varphi(2L)=L>N\), excluding all intersections with either old row.
Each primitive \(2L\)-th root is simple in every new factor, so its order as a pole is exactly \(k\).
The added degree is \(Lk^2\le2Nk^2\).
The log maximum is Lipschitz with constant one in its second logarithm.
The single progression with period \(2L\), first exponent \(L\) and sign \(-1\) gives the uniform \(O(\log^2(2k))\) cost by C345 v926, also for bounded \(k\) by arclength invariance.
This defeats every fixed polynomial bound for the indicated fixed-\(P\) example.
For \(t\to\infty\) the enlarged height lies between \(t\) and \(t+1+O(t^{2/3})\), while the new order is at least \(\exp(t^{1/3})\).
The pole bound precludes bounded \(t\) on any subsequence with \(\mu\to0\).
The example excludes neither an exponential bound in the height nor a different choice of nearly minimizing pairs with smaller orders.
The estimates leave open a linear comparison of the infima and an upper bound for the torsion cost on shrinking records.

### Sources and limits

I found no unresolved source premise or attribution at the inspected scope.
I used the source records below for the height conventions, Gauss's lemma, cyclotomic irreducibility and the prime count at statement and applicability scope.
I checked the local rational relation argument in C345 v204, whose attribution to Mann is recorded through Evertse.
The subset comparison in C963 concerns odd moments only, and the proof here supplies its own count for consecutive moments.
I used the earlier independent findings below only for the unchanged inputs at the specified passages.
I did not re-audit all upstream proofs or original publications, verify development history or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v313.md#origin) | Fixed nontorsion poles, removal of torsion poles and freedom to change residues. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v313.md#statement) | All admissible primitive irreducibles, numerators, cyclotomic products and complex determinant-one matrices in (1)–(3), with reduction, infima and all stated consequences. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0147_v313.md#recovery) | Simultaneous (4), constant-term cases, centering, absorption and paired digit bounds. |
| [Finding](#finding) | [Short multiple](../../claims/Yin_C_G0147_v313.md#short) | Choice of row, component restriction, degree, integrality and both measure bounds in (5)–(6). |
| [Finding](#finding) | [Power](../../claims/Yin_C_G0147_v313.md#power) | All derivative orders, preservation for every prime above the support bound, excluded powers and existence in (7). |
| [Finding](#finding) | [Clearing](../../claims/Yin_C_G0147_v313.md#clearing) | The same numerator for the height and degree bounds, and the identity case. |
| [Finding](#finding) | [Multiples](../../claims/Yin_C_G0147_v313.md#multiple) | All of (8), unrestricted degrees, constant and squarefree cases. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G0147_v313.md#multiplicity) | All positive highest orders, consecutive moments, maximum of the cost and converse bound. |
| [Finding](#finding) | [Large orders](../../claims/Yin_C_G0147_v313.md#large) | Arbitrary reduced pairs, fixed denominator example and every sequence of divergent infima, including the conditional small-measure consequence. |
| [Finding](#finding) | [C147 v304](../../claims/Yin_C_G0147_v304.md#models) | Nontorsion order classes and the scope of the earlier model. |
| [Finding](#finding) | [C147 v310 presentation](../../claims/Yin_C_G0147_v310.md#rounding) | Common integral products, unchanged digit bounds and (8) for the reduced quotient and for \(1/V\). |
| [Finding](#finding) | [C147 v310 poles](../../claims/Yin_C_G0147_v310.md#poles) | Lower bound for a single nonconstant simple class when the denominator measure is at most one. |
| [Finding](#finding) | [C147 v293 height](../../claims/Yin_C_G0147_v293.md#upper) | Nonnegativity and reduction from complex to real rows. |
| [Finding](#finding) | [C147 v293 digits](../../claims/Yin_C_G0147_v293.md#digits) | Unimodularity, identity basis, row measures and digit scales. |
| [Finding](#finding) | [C147 v293 rows](../../claims/Yin_C_G0147_v293.md#rows) | Coefficient bounds from opposite digit differences for the same multiplier. |
| [Finding](#finding) | [C147 v293 recovery](../../claims/Yin_C_G0147_v293.md#recover) | Comparison with (5), zero constants and the discrepancy calculation in (9). |
| [Finding](#finding) | [C345 v903](../../claims/Yin_C_G0345_v903.md#wronskian) | First discrepancy of constant-one polynomials of arbitrary degrees with a free real center. |
| [Finding](#finding) | [C345 v204 ratios](../../claims/Yin_C_G0345_v204.md#orders) | Local proof of Mann's bound for minimal rational vanishing blocks. |
| [Finding](#finding) | [C345 v204 multiplicity](../../claims/Yin_C_G0345_v204.md#multiplicity) | Euler derivative Vandermonde bound at nonzero points. |
| [Finding](#finding) | [C963 v1](../../claims/Yin_C_G0963_v1.md#torsion) | Comparison with the equal odd moment construction only. |
| [Finding](#finding) | [C345 v926 statement](../../claims/Yin_C_G0345_v926.md#statement) | Uniformity for one progression with varying period and the plus factor. |
| [Finding](#finding) | [C345 v926 estimate](../../claims/Yin_C_G0345_v926.md#fourier) | Fourier truncation and the uniform upper estimate only. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, boundary singularities, primitive minimal polynomials and absolute height under powers. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 on primitive products and the integral quotient consequence. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Factorization, irreducibility, degrees and conjugacy of primitive roots on pages 3 and 6–7. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one with \(A=2\), without an effective threshold. |
| [Finding](#finding) | [R2547](Yin_R_G2547_v1.md#finding) | Previous independent coverage of the v304 model and order classes. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | Previous independent coverage of v310 rounding and the improved pole bound. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | Previous independent coverage of v293 real reduction, digits, collision and recovery. |
| [Finding](#finding) | [R1494](Yin_R_G1494_v1.md#finding) | Previous independent coverage of unequal degrees and centering. |
| [Finding](#finding) | [R562 v204](Yin_R_G0562_v204.md#cyclotomic-resultants) | Previous independent coverage of rational relations, attribution and multiplicities. |
| [Finding](#finding) | [R2533](Yin_R_G2533_v1.md#finding) | Previous independent coverage of the subset comparison. |
| [Finding](#finding) | [R1802](Yin_R_G1802_v1.md#finding) | Previous independent coverage of the uniform Fourier upper bound. |
| [Finding](#finding) | [S48](../../strategies/Yin_S_G0048.md#transfer) | Identification of the comparison question only. |
| [Finding](#finding) | [G0001](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identification of the individual continuation only. |
| [Finding](#finding) | [G0002](../../tasks/Yin_T_G0002_v1.md#contract) | Identification of the larger Lehmer question only. |
