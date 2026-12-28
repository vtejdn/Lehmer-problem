---
author: Yin
---

# Projection onto a Salem orbit and the sharp error for a fixed number

<a id="finding"></a>
## Independent finding

At 2026-12-28T09:29 UTC I completed an independent review for Sheng Yin of the full [statement and argument](../../claims/Yin_C_G0959_v8.md#statement) before assessment, with SHA-256 `05CC9CE253E6EC63C715EC96B44A2883F70A4D5C1C7E6CB2FD28C68288EDFBC5`.
I worked in isolation and took no part in developing the proof.
I formed and reported my initial findings from the fixed text and its mathematical inputs before consulting prior assessments, reviews and source checks.
I saw no development discussion or author defense.

The proof establishes (3) and (4) for all the indicated presentations and clearing divisors, (5) with both extra hypotheses, and (6) for each fixed Salem number of degree at least four.
The bound (13) applies to the specified glued lattice with an arbitrary integral timelike vector before splitting.
I found no mathematical gap or unresolved source requirement within this scope.

### Positive weights and the exact index

I checked the skew block expansion of \(R\), including the possible pole at \(-2\).
Every zero except \(L\) lies strictly between poles, so neither endpoint survives as a pole of \(1/R\).
Dividing both reciprocal polynomials by \(z+1\) in odd degree and centering preserve integrality after the comparison is scaled by \(q/d\).
The denominator before cancellation is monic, so its monic common factor with the numerator divides both over the integers.
The simple pole at \(L\) retains the full irreducible factor \(S\).
The reciprocal of the exterior root must belong to its own irreducible factor by the product of moduli, and the quadratic case has \(L\ge3\).
Every remaining factor is monic integral with nonzero constant term and all roots on the circle, as required by Kronecker's theorem.

The coefficient of \(X^{-1}\) at infinity is \(q\ell/d\), and evaluation at two gives \(-q-q/(kd)\) for the sum of fractions.
Subtracting the resulting expression for \(\gamma_L\) gives (7), with at least one further positive weight since \(g\ge2\).
The estimates for the product use only \(\gamma_L\le (L+2)q\) and a sum at most \(\eta_q\) over the other \(g-1\) Salem weights.
The factor \((g/(g-1))^{g-1}\) is at most \(\mathrm e\), also for \(g=2\).

Interpolation computes the top coefficient of the remainder modulo \(S\), making the trace pairing integral with determinant \(\pm1\) in the power basis.
This works for the order itself without a maximality hypothesis.
The condition \(ta\in\mathcal O\) is equivalent to \(tF(\beta)\in C(\beta)\mathcal O\).
Thus the image in (8) has the specified size even for the zero ideal.
Comparing the covolumes of \(\mathcal O\) and \(a\mathcal O\) inside their sum gives the factor \(J|\operatorname{Norm}(a)|\), with \(a\ne0\).
Taking the product of the residues proves the discriminant lower bound.
The resultant bound is uniform for a fixed finite set of possible extra factors because each reduced denominator is squarefree.

### Powers and uniformity

All conjugate fibers over a powered root have the same size, and the exterior fiber has size one.
Inverse pairing therefore gives \(g\) distinct powered traces for every positive exponent, none equal to \(\pm2\).
In particular \(\mathbb Q(\beta_p)=\mathbb Q(\beta)\).
Restricting the first argument of (8) takes a subgroup of its image, and restricting the second takes a homomorphic image of that subgroup.
The transported representer \(S_p'(\beta_p)a/S'(\beta)\) reproduces the original weights, proving (10) with one factor \(J\).
The four distances between two inverse pairs multiply to the squared trace difference, and the distances within pairs give the endpoint factor in (11).

The normalized derivative determinant uses the transpose of the columns in C230, so no factorial remains.
Distinct exterior roots separate the irreducible blocks.
Frobenius gives a multiple of \(p\) at each of the \(2g\) base roots with nonzero integral resultant after division by \(p\).
The base multiplicity raises this factor to power \(h\).
The row exponents sum to \(2g(\sum_{j<h}(j+1/2)+r/2)=g(h^2+r)\), and only exterior rows contribute \(N(h+b_r)\mu\) to the logarithmic height bound.
These counts give (12).

The prime sums use modulus one with no exclusions.
After division by \(r^{3/2}\log r\), subtracting the height cost leaves \(2\sqrt2-1/\sqrt2\) in the limit.
Dividing by \(3\) and using \(\sqrt r\log r\sim (2/3)2^{-1/6}T\) gives \(c_*=2^{1/3}/3\).
The discarded \(\log(2(h+r))\) is \(o(T)\), and \(\log(\mathrm e\,g(L+2))/(gT)\to0\) uniformly in \(g\).
For (5) the Salem minimum has one exterior root and circle mass \(2g-2\), so the discrepancy bound gives \(g\gg\mu^{-1/2}\).
Here \(\eta_q\le1\) and \(\log J=o(gT)\) allow the second inequality in (4) to bound \(\log q\) alone.

### Gluing and sharpness

The projection of \(e\) onto the Salem space is \(2x\), cancelling the cofactor denominator four at \(k=1\).
Adding the resolvent expressions at \(\alpha\) and \(\alpha^{-1}\) gives \((2-\beta)(z+1)^2/(z^2-\beta z+1)\).
Averaging cancels the factor two from symmetrization because \(D\) is self-adjoint for both forms.
The nonconstant part then has numerator \(4-\beta^2\), proving (14).
Integrality against the original Salem ideal puts \(x\) in its common dual.
On scalar lines \(D=-2\) even in characteristic two, so \(4-D^2\) annihilates them.
On the optional line the trace of the residue belongs to the field of order \(p^f\).
If \(l\) vanishes at that trace, then \((4I-D^2)l(D)x\) belongs to the ideal, which is stable under every integral polynomial in \(D\).
This proves (13), including the case with no optional line.

The Salem space contains a full lattice and its negative cone is open.
For \(x_*\) in their intersection the real eigenplane component has negative square.
The box count in (15) is at most \(n^g<(n+1)^g\), and the degree bound makes the norm of the difference polynomial a nonzero integer.
Hence its exterior value has size comparable to \(n\), while the positive component of \(x_n\) has norm \(O(n^{-1/(g-1)})\).
The lattice is stable under \(M_0^{\pm1}\), so evenness gives integral \(m_n\asymp n^2\) eventually.
Four added lines split off the negative vector integrally and keep the polynomial fixed.
The optional space receives zero projection and the \(-I\) resolvent pole cancels, leaving \(C=1\) and \(J=1\).

The cofactor formulas give the positive leading coefficient \(-(1+\cosh\mu)G_0(h_*,h_*)\) for \(b_n(L)^2\) in \(d_n\).
Both displacement operators kill the added lines, leaving \(\eta_n\le2(1+\delta)\|u_n\|^2\).
At \(q=d_n\), (3) gives \(\eta_n\gg d_n^{-1/(g-1)}\) for any fixed Salem number with bounded \(J\).
The split complement has fixed rank and Gram determinant, so basis reduction and integrality give a constant \(H\) on a subsequence.
Finally \(q_n S/R=q_n S+F\) is integral, and evaluation at two gives \(d_n/q_n\mid |S(2)|\).

### Sources and limits

I checked the cited mathematical inputs at the interfaces below and used prior reviews only for the scopes indicated.
I used the existing source inspections for Kronecker's theorem, the prime number theorem, the determinant method and the lattice inputs, including the two Fukshansky statements checked in R2468.
I accepted these established inputs at their recorded scope without reopening the original editions or repeating the proofs of the external theorems or the earlier discrepancy theorem.
The path estimate requires its path form, and the integral comparison retains both the degree ratio and the weighted logarithm of the extra polynomial.
These are comparisons only.
The choices of vector, constants and threshold in (6) can vary with the Salem number.
The proof gives neither a uniform estimate for the first useful presentation nor a positive measure gap.
This review covers the intermediate Claim only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0959_v8.md#origin) | Scope of the path and integral comparisons and proposed projection. |
| [Finding](#finding) | [Estimates](../../claims/Yin_C_G0959_v8.md#statement) | All admissible clearing divisors, (1)–(6), varying inputs and fixed-number optimality. |
| [Finding](#finding) | [Positive residues](../../claims/Yin_C_G0959_v8.md#residues) | Trace cancellation, endpoint signs, total weight, (7) and the upper bounds in (3). |
| [Finding](#finding) | [Index](../../claims/Yin_C_G0959_v8.md#index) | Image and kernel, both indices in (9), integral moments and transport in (10). |
| [Finding](#finding) | [Prime determinant](../../claims/Yin_C_G0959_v8.md#powers) | All powers, (11)–(12), the leading constant and uniform implications. |
| [Finding](#finding) | [Optional prime](../../claims/Yin_C_G0959_v8.md#gluing) | Cofactor normalization, (13)–(14), scalar and inert residue actions. |
| [Finding](#finding) | [Sharp error](../../claims/Yin_C_G0959_v8.md#sharp) | Construction (15), lattice stability, splitting, fixed factors and both error bounds. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0959_v8.md#limits) | Input-dependent choices and limits of the uniform conclusions. |
| [Finding](#finding) | [Border](../../claims/Yin_C_G0959_v1.md#construction) | Positive symmetric part, congruence, determinant and root count. |
| [Finding](#finding) | [Interlacing](../../claims/Yin_C_G0959_v1.md#poles) | Schur identity, positions, simple zeros and mass bound. |
| [Finding](#finding) | [Trace expansion](../../claims/Yin_C_G0959_v1.md#costs) | Odd and even degrees, monic denominator and inverse expansion. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0959_v3.md#statement) | Every fixed Salem number and the permitted extra factors. |
| [Finding](#finding) | [Negative line](../../claims/Yin_C_G0959_v3.md#splitting) | Four squares, even pairings and integral splitting at quotient one. |
| [Finding](#finding) | [Cofactor](../../claims/Yin_C_G0959_v3.md#cost) | Coordinate factors, displacement identities and reduced positive bases. |
| [Finding](#finding) | [Salem ideal](../../claims/Yin_C_G0959_v3.md#ideal) | Signature, rational action, equal duals and ramified scalar factors. |
| [Finding](#finding) | [Prime selection](../../claims/Yin_C_G0959_v3.md#norm) | Squarefree discriminant ideal with at most one optional inert prime. |
| [Finding](#finding) | [Common residue field](../../claims/Yin_C_G0959_v3.md#prime) | Matched order and inversion, fixed field of size \(p^f\). |
| [Finding](#finding) | [Glued lattice](../../claims/Yin_C_G0959_v3.md#gluing) | Original ideal inside the integral overlattice and residue line decomposition. |
| [Finding](#finding) | [Scalar factors](../../claims/Yin_C_G0959_v3.md#minus) | Action on added positive summands, including residue characteristic two. |
| [Finding](#finding) | [Shrinking sequences](../../claims/Yin_C_G0959_v3.md#limits) | Unit product and exclusion of quadratic exterior factors. |
| [Finding](#finding) | [Path comparison](../../claims/Yin_C_G0960_v1.md#pencil) | Estimate (15) under its path hypothesis only. |
| [Finding](#finding) | [Unitary comparison](../../claims/Yin_C_G0933_v198.md#comparison) | Degree ratio and extra polynomial in (8) only. |
| [Finding](#finding) | [Integral costs](../../claims/Yin_C_G0933_v198.md#density) | Appearance of both terms in the comparison. |
| [Finding](#finding) | [Earlier determinant](../../claims/Yin_C_G0917_v234.md#powers) | Power degree, prime divisibility and orbit separation. |
| [Finding](#finding) | [Earlier asymptotics](../../claims/Yin_C_G0917_v234.md#finite) | Prime sums without exclusions and (18) for the empty product. |
| [Finding](#finding) | [Divided derivatives](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | Taylor coefficient proof for distinct nodes and arbitrary positive multiplicities. |
| [Finding](#finding) | [Circle discrepancy](../../claims/Yin_C_G0904_v181.md#statement) | Equation (1) for the Salem minimum with exterior count one. |
| [Finding](#finding) | [Signed discrepancy](../../claims/Yin_C_G0883_v37.md#signed) | Empty cyclotomic products in the alternative degree bound. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Section 3 at revision 25cfec7 for monic integral factors without zero roots. |
| [Finding](#finding) | [Prime counts](../literature/Ked07/Yin_U001.md#ked07-u001) | Theorem 4, printed page 3 at modulus one with a fixed exponent greater than one. |
| [Finding](#finding) | [Finite determinant](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | Attribution of (5)–(7) on page 417 for a nontorsion orbit of preserved degree. |
| [Finding](#finding) | [Hadamard](Yin_R_G1613_v1.md#finding) | LS20, section 1, (1) on the positive definite row Gram matrix. |
| [Finding](#finding) | [Border review](Yin_R_G2464_v1.md#finding) | Earlier coverage of the Schur complement and trace expansion. |
| [Finding](#finding) | [Lattice review](Yin_R_G2468_v1.md#finding) | Earlier proof and source checks for the ideal construction, splitting and fixed positive form. |
| [Finding](#finding) | [Prime estimate review](Yin_R_G2022_v1.md#finding) | Earlier power and discrepancy interfaces, Kronecker and original prime count statement. |
| [Finding](#finding) | [Discrepancy review](Yin_R_G0562_v1876.md#finding) | Independent coverage of the earlier circle bound at one exterior root. |
