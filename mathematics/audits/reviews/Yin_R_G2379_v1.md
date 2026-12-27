---
author: Yin
---

# Independent review of the five-term factor gap and its extension to Laurent divisors

## Finding

I found no mathematical gap in (1), its sequential equivalence or (2) of [C901 v625](../../claims/Yin_C_G0901_v625.md#statement) at the source scope below.
The final inequality in (7) would require an error of at least \(L/6\), even when the central coefficient determines \(L\).
The conclusion in (2) uses one constant for all positive dimensions.

I completed this intermediate review for Sheng Yin (Yin) at 2026-12-27T20:35 UTC as a delegated Codex reviewer in a fresh isolated context with no role in proof development.
I checked the entire 11,722-byte working file `mathematics/claims/Yin_C_G0901_v625.md` at SHA-256 `8FF6873B74ED87993BA8ADF01AB73A48A4D9A6C7FB6EB668ABA254F2B13051B7`.
I received the fixed input, original question, review instructions and startup information.
I formed my initial findings from the candidate and the mathematical bodies of its inputs with assessment histories and selectors withheld.
These bodies include their own source qualifications.
I then compared the fixed decisions, review findings, bindings and local evidence for the inputs used here.
I used no development dialogue or author defense.
This finding makes no Claim assessment or Task decision.

### From the original relation to the field of the derivative

For a nonzero nontorsion algebraic number, Kronecker's theorem gives \(m(P_\alpha)>0\), including the leading coefficient in the primitive minimum.
Failure of (1) would therefore give one input with \(0<\mu<1/j\) for each positive integer \(j\).
Once \(\exp\mu<2\), both extreme coefficients of the primitive minimum have absolute value one, so \(\alpha\) and its powers are units.
A Laurent relation can be shifted by its least exponent and scaled to a primitive integer vector since \(\alpha\ne0\).
C901 v620 applies to every proposed shorter list at the same index once \(\mu<\kappa_4\).
Thus the five terms are all present, their rank over \(\mathbb Q\) is four and there is no proper vanishing subsum.

I checked the compression of v622 with \(\mathcal A=\mathbb Q^{\rm ab}\), \(D=\min_{n\ge1}[\mathcal A(\alpha^n):\mathcal A]\), \(l=[\mathcal A(\alpha):\mathcal A]/D\) and \(e=[\mathbb Q(\alpha)\cap\mathcal A:\mathbb Q]\).
At a minimizing power the conjugate ratios over the field of that power and \(\mathcal A\) form a cyclic group of order \(l\).
Its invariants contain \(z=\alpha^l\), which recovers the minimizing power by exponentiation.
The rational degree loss is at least \(l\) by base extension and at most \(l\) by the power equation.
Hence the original degree is \(leD\), the degree of \(z\) is \(eD\), and \(eD h(z)=leD h(\alpha)=\mu\).
Every nonzero power of \(z\) retains degree \(D\) over \(\mathcal A\) by minimality and inclusion.
The abelian height estimate gives \(D\to\infty\), \(e\ll(\log D)^4\) and \(h(z)\gg1/(D\log^4 D)\) on the tail.

Independence of the first \(l\) powers over \(\mathbb Q(z)\) forces a single residue class.
For span \(W\) after division by \(l\), C944 v7 and v6 apply at \(\alpha\) with the original span \(lW\), fixed term count five and ratio degree one.
They give \(Wh(z)=o(D^\epsilon)\) for every fixed \(\epsilon>0\) and \(L\gg\log D\).
Since the polynomial at \(z\) has degree \(W\ge eD\), the lower bound on \(h(z)\) and this span estimate give \(W=D^{1+o(1)}\).
The maximal minors of four independent evaluation rows cost at most \(4Wh(z)+\log(4!)\) in projective height, and the product formula for the four nonzero partial sums gives \(Wh(z)\le4(L+\log5)\).
Thus \(L\asymp Wh(z)\).

I checked the passage to the centered support in v622.
The coordinate reduction preserves the exponents and gives an annihilator minimum at least \(D^\rho\) on a further subsequence with fixed \(\rho>0\).
A factor through the point has full rank by the lattice coset argument.
Conjugacy of \(z\) and \(z^{-1}\) follows from the small multiplicative measure and Smyth's theorem.
If the factor and its inverse are nonassociate, descent excludes common geometric components.
The two initial equations and successive proper cuts then leave at least one unused basis vector on each branch.
The product of basis lengths is \(O(D^{1+o(1)})\), so the weighted section count gives at most \(D^{1-\rho+o(1)}\) points against at least \(D\) conjugates.
Rank one would give a polynomial of degree \(D^{o(1)}\) vanishing at a power of degree at least \(D\).
In rank \(r\) a full dimensional centrally symmetric summand has at least \(2r\) vertices, all giving distinct vertices of the sum.
The parent has at most five vertices, forcing rank two and a parallelogram summand.
In edge coordinates the pentagon would give \(m=2i,\ n=2j,\ (\xi^i)^2=2(c_4/c_1)^2\) with \(\xi^i=-c_3/c_4\) rational and nonzero.
For the rectangle, subtracting the scaled reflection cancels two corners.
A nonzero remainder would specialize injectively on its support because the row differences have size \(D^{o(1)}\).
The four-term gap applies at \(z\) since \(m(P_z)=\mu\).
The unique fifth point is therefore fixed and forces reflection scalar one.
A subsequence of failures would contradict this argument on its own further subsequence.

Now \(W=2gv\), \(\beta=z^g\), \(\gcd(v,u)=\gcd(w,u)=1\) and \(h(\beta)=g\mu/(eD)\).
A prime dividing \(a,b\) would divide \(c\) by integrality of the unit powers, contradicting primitivity.
Vanishing of the logarithmic derivative would give a rational relation on the four nonconstant powers.
For every \(n\ge1\) at each index we have
\[
 D\le[\mathbb Q(z^{gn}):\mathbb Q]\le d=[K:\mathbb Q]\le eD,\qquad d\le 2v\le W .
\]
These bounds and \(vh(\beta)=vg h(z)\) imply \(v=d^{1+o(1)}\), \(\log v\sim\log d\sim\log D=O(L)\) and \(vh(\beta)=Wh(z)/2\asymp L\).
The house bound at \(z\) gives \(\log|\sigma\beta|\ge g\log2/(4eD)\) at one embedding.
Dominance of the extreme term gives \(w\log|\sigma\beta|\le L+\log4\), hence \(w/v=O(\mu)\), \(u/v\to1\) and \(wh(\beta)=o(L)\).
By the tower formula and Hadamard on the integral power basis of the order generated by \(z\),
\[
 \delta_K\le\delta_{\mathbb Q(z)}\le\log(eD)+2(eD-1)h(z)\le\log(eD)+2\mu=\log v+o(L).
\]
Here \(\log(eD/d)\le\log e=o(L)\).
The proof allows \(m(P_\beta)=dg\mu/(eD)\) to differ from \(\mu\).

### The quartic and the two discriminant contributions

With \(x=\beta^w,\ y=\beta^u\) we have \(xy=\beta^v\).
The inverse powers account for the minus sign in \(R=P(x)y-P^*(x)/y\).
Writing \(t=X+X^{-1}\) and \(d_i=v^ia^2+u^ib^2\), I obtain \(PB+P^*A=2d_1+(u+v)ab t\) and \(PP^*=d_2+uvab t\).
For \(Q=q_2t^2+q_1t+q_0\) the middle coefficient of \(X^2Q\) is \(q_0+2q_2\), so its content is \(\gcd(q_0,q_1,q_2)\).
Both ends equal \((u+v)^2a^2b^2\), which gives \(\log C_Q=O(L)\).

Put \(N=\|X^2Q\|_\infty\) and \(A_0=e^T\).
The identity \(d_2 q_1/(ab)-uvq_0=4d_1d_3\) and \(|q_0|\le3N\) yield \(N\ge v^2|ab|A_0^2/20\) for \(u\ge v/2\).
This gives the first line of (4) with loss \(\log320\) when \(|c|\le16A_0\).
Above that threshold \(4d_1^2\le d_2c^2/4\) gives \(N\ge v^2A_0^2c^2/16\), sufficient because \(A_0|c|\ge|ab|\).

For \(p\mid a\) write \(\alpha_p=v_p(a), m=v_p(u), s=v_p(2)\).
When \(\alpha_p\le2m\), \(u+v\) is a unit and \(v_p(q_2)=2\alpha_p\).
Otherwise \(v_p(d_i)=im\) for \(1\le i\le3\), so the elimination identity gives \(v_p(C_Q)\le\alpha_p+2m+2s\).
Exchanging the pairs \((a,v),(b,u)\) gives the bound at \(p\mid b\).
The sum of \(\min(\alpha_p,2m)\log p\) is bounded by both \(Z_0\) and \(2G_0\), since \(\min(\alpha_p,2m)\le2\min(\alpha_p,m)\).
Coprimality allows at most one extra \(2\log2\).

For \(p\mid C_Q,\ p\nmid ab\), put \(k=\lceil v_p(C_Q)/2\rceil\).
The outer coefficient gives \(v_p(u+v)\ge k\), so \(u,v\) are units there.
If \(v_p(d_1)<k-s\), the formula for \(q_1\) gives \(2v_p(c)>2s+2v_p(d_1)\), making \(v_p(q_0)<2k-1\).
Thus \(v_p(d_1)\ge k-s\), whence \(v_p(c)\ge k\) and \(v_p(C_Q)=2k\).
Factoring \(a^2-b^2\) gives a sign with \(v_p(a-\sigma b)\ge k-2s\).
In the equation multiplied by \(xy\), the product \(a(x+\sigma)(xy^2+\sigma)\) then has order at least \(k-2s\).
Multiplication by the opposite factors gives order at least \(k-2s-v_p(x^2-1)\) for \(\beta^{2(u+v)}-1\) at each embedding.
The weighted mean loss is at most \(3\log2+2wh(\beta)=o(L)\).
The remaining contribution to \(\log C_Q\) is exactly \(2M_0\), giving the second line of (4).
The product of these \(p^k\) divides \(u+v\) and \((u+v)h(\beta)=O(L)\).
C901 v618 (2) therefore gives \(M_0-o(L)\) on these primes.

For the other contribution I checked the ordered pairs in v623.
A common multiple of the torsion orders of products and quotients may vary with the index.
The degree bound at that very power excludes at most \(2d/D\) partners per conjugate.
At a prime of \(\gcd(|a|,u)\) the surviving coefficient is \(b\) and the exponent is \(u\), with \(a,v\) surviving at a prime of \(\gcd(|b|,v)\).
Subtracting cancels \(c\), and \((Y-Z)(YZ-1)/(YZ)\) gives a sum of the two orders at least the gcd order \(m\).
For \(m\ge2\) one sign permits level \(\lfloor m/2\rfloor\ge m/3\) in v618 (1).
For \(m=1\) the residue of the smaller power is one, so its order of difference from one is at least the reciprocal ramification index and the different supplies the balance.
Trace duality bounds the normalized different of the compositum by the sum of the two individual ones without a disjointness assumption.

Both signs are summed over the entire Galois-invariant set of retained pairs.
This makes each product for a fixed sign a nonzero rational integer even though the favorable sign can vary.
With \(Y=L/\sqrt{\log L}\), small prime powers cost \(O(Y)\).
The larger levels telescope to at most twice the first remaining valuation per sign, so the integer products cost \(O((1+L/Y)L/\log L)=o(L)\) after normalization by \(d^2\).
At a place of index \(e_p\), residue degree \(f_p\) and different exponent \(t_p\), the \(e_pf_p\) embeddings contribute \(f_pt_p\).
The two coordinates therefore give \((1-2/D)G_0/3\le2\delta_{\mathcal G}(K)+o(L)\), where \(\mathcal G\) consists of the gcd primes.
Since \(G_0\le 2L\), this yields \(G_0/6-o(L)\).
These primes divide \(ab\) and the first set avoids \(ab\), so the two contributions add in \(\delta_{\mathcal B}(K)\), including when either set is empty.

### The upper bound with a prescribed numerator divisor

I used v624 in \(K=\mathbb Q(\beta)\) with the same unit, simple root, primitive triple, coprime exponents and growth conditions.
Prescribe \(J_0=|ab|C_Q\) before selecting either scale.
The bounded list of nonzero entries in v624 includes the actual fibre leading coefficients, all nonzero derivative values at the candidate pairs, all nonzero transverse derivatives and the first nonzero fibre coefficients.
Its entries have bounded degree and height \(O(L)\).
The quartic and the fibre of degree one or two give at most eight critical points, with sum of orbit degrees at most eight.
The basis of products of powers of the two coordinates gives normalized logarithmic discriminant \(O(L)\) in each critical field.
With \(\ell_4=(u+v)^2a^2b^2\), the integer \(J_*=6J_0|abc|\ell_4\prod_r|\operatorname{Disc}M_r|\prod_\theta N_\theta\) has \(\log J_*=O(L)\) with the orbit and list conventions in v624.
Take \(M\ge\max(10,v,\exp L)\) bounding all complex images of the list and their reciprocals, with \(\log M=O(L)\) by the degree and height bounds.
The choices
\[
 J=J_*^{32},\qquad q=JM^{1024}+1
\]
give \(J_0\mid J\), \(\gcd(J,q)=1\) and \(\log(Jq)=O(L)\).

The unit property makes \(R\) integral.
At \(p\mid q\) coprimality leaves the full \(v_p(q)+v_p(R_\gamma)\) in the local height.
After subtracting \(\log q\) the finite summand per embedding is \((v_p(R_\gamma)-v_p(J))_+\log p\), and the complex one is \(\log^-(q|R_\gamma|/J)\).
Both use weight \(1/d\) per embedding, counting conjugate complex embeddings separately.

On the curve, multiplication gives \(Q=\mathcal R(PB^2/Y-P^*A^2Y)\) without division by \(A\) or \(B\).
For \(s_\gamma=v_p(R_\gamma)>32k\) with \(k=v_p(J_*)\), factoring the quartic and then the actual fibre shows that both coordinate differences have valuation at least \((s_\gamma-5k)/8>k\).
This forces criticality and gives the same bound on the character differences \(\gamma/T_r-1,S_r-1\).
The primitive direction \((w,u)\) extends to a unimodular basis and the binomial Vandermonde on \(-v,-u,0,u,v\) gives \(2\le j_r\le4\).
The value \(S_r=1\) would give a nonzero displacement of valuation greater than \(k\) after removing the zero of order \(j_r\), impossible since the remaining constant has valuation at most \(k\).
The value \(-1\) is excluded by \(v_p(2)\le k\).
A zero transverse derivative would force both \(\xi\psi\) and \(\psi\) to be signs, hence one of the excluded values of \(S_r\).
The transverse linear term therefore dominates, giving \(v_p(T_r^vf(T_r))=v_p(D_r)+v_p(S_r-1)\).

An ideal order of one for \(S_r-1\) forces \(k=0\), hence \(p\nmid J\), \(p>3\) and an unramified critical completion.
The lifted factor at zero is Eisenstein of degree \(j_r\), giving displacement valuation \(1/j_r\).
Unramified base change preserves this ramification index in the completion generated by \(\gamma\).
The leading derivative term has valuation \((j_r-1)/j_r\), and the unit factors preserve it.
Each embedding is assigned once, so the tame charge is at most \(d(\delta_K-\delta_{p\mid J}(K))\).
For higher orders the translated polynomial has Gauss norm one.
The sum of positive displacement valuations over distinct assigned roots is bounded by the constant term valuation.
Together with \(v_p(D_r)\le k<v_p(S_r-1)\) this gives at most \(16v_p(S_r-1)\) per group.
An ideal order \(b'\ge2\) costs at most \(32(b'-1)\log\mathrm N\mathfrak p\) after the embedding count.

At infinity a contribution requires \(0<\varepsilon=|R_\gamma|<M^{-1024}\).
The identity \(P-vA=-wb\) and inversion bound both coordinates and inverses by \(M^3\), since eventually \(w\le u\).
The two factorizations give errors at most \(M^7\varepsilon^{1/4}\) and \(M^8\varepsilon^{1/8}\), forcing criticality by the nonzero list bound.
The character estimate gives \(|\gamma/T_r-1|\le M^{14}\varepsilon^{1/8}\).
Thus eight times the Jensen weight on radius \(v^{-2}\) is at least \(\log(1/\varepsilon)-128\log M\), sufficient since \(\log(q/J)>1024\log M\).
For \(S_r=1\) removal of the order \(j_r\) leaves a nonzero center of modulus at least \(1/(2M^3)\), including at singular points.
Otherwise the linear expansion gives a center of modulus at least \(|S_r-1|/(8M^3)\).
The boundary maximum is at most \(100M^{13}\).
Simplicity and the nonzero center bounds exclude zero displacements, and \(\beta\) generates \(K\), so Jensen counts distinct displacements once per group.

For \(S_r\ne1\) the normalized excess in v624 (7) includes both higher orders and complex proximity.
Only \(h(S_r)\) costs \(O(vL)\), since the nonunit primes come from the two coordinates and their normalized sum is \(O(L)\).
With \(U=\lceil(1+v/d)\log d\rceil\) we have \(U\ge4\) eventually, \(v/U\le d/\log d\) and \(U^{32^{18}}=d^{o(1)}\).
The ND26 bound, including the discriminant inside the last term, thus gives total excess \(O(dL/\log d)+d^{o(1)}O(1+L)=o(dL)\).
The remaining \(O(\log M)\) is also \(o(dL)\).
Division by \(d\) yields (5), since the primes of \(J\) include \(\mathcal B\) and subtracting more nonnegative discriminant terms lowers the upper bound.

### The lower bound at those same scales and the contradiction

C944 v8 (3) allows every such sequence of coprime integers.
Its \(J_0\) is now the selected \(J\).
Its base field is \(\mathbb Q\), and \([\mathbb Q(x):\mathbb Q]\ge D\) by the power bound at \(n=w>0\).
Thus \(A(x)B(x)\ne0\) eventually.
The discriminant \(c^2-4AB\) has a simple pole at zero, and the two derivative values differ by \((Y_1-Y_2)(PB+P^*A)/B\ne0\) generically.
Their sum times \(AB\) is \(-cwab(X-X^{-1})\) and their product times \(AB\) is \(Q\).
Consequently the equation at \(\zeta=J/(qR)\) has polynomial
\[
 X^2\big(q^2QZ^2+Jq\,cwab(X-X^{-1})Z+J^2AB\big).
\]
The two generic conjugates of the reciprocal are distinct and nonzero.
A common factor in \(X\) cannot vanish at zero by the quartic end coefficient, and a common nonzero root would be a sign with \(AB=0\), where \(Q=-c^2w^2b^2\ne0\).
This gives irreducibility over \(\mathbb Q[X,Z]\).
The content of \(X^2AB\) is one, so primes dividing \(q\) contribute nothing to the content and the remaining orders are bounded by those of \(C_Q\).

The four terms give \(h(R)\le4(\log v+L+vh(\beta))+\log4=O(L)\), hence \(h(\zeta)=O(L)\), while \(h(x)=o(L)\).
I checked the height estimate in v8 for this bidegree \((4,2)\).
For each fixed box of degrees \(M\ge4,N\ge2\) a nonmultiple vanishing at the point would give a nonzero resultant of degree at most \(2M+4N\) vanishing at \(x\).
The adjugate identity remains valid under a drop of specialized degree.
Thus the polynomial shifts eventually span the kernel.
The lists of complementary maximal minors have the same global logarithmic norm by the product formula.
Reduction of the normalized shifts at finite places preserves rank, and lexicographic orthogonalization at infinity leaves a monic multiplier of nonnegative logarithmic measure.
This gives the lower volume bound for the shifts, while the independent evaluation rows give the upper bound.
The coefficient extraction loss is at most \(6\log2\).
Here \(s/k=(M+1)(N+1)/((M-3)(N-1))-1\) in the box estimate.
For each fixed box the base term and fixed costs vanish on division by \(L\) and passage to the upper limit.
Letting \(M\) tend to infinity sends \(Ns/k\) to \(2N/(N-1)\), which tends to two as \(N\to\infty\).
The bound \(h(\zeta)/L=O(1)\) controls the resulting excess.
In particular the projective height lies between \(2\log q+\log\|X^2Q\|_\infty-\log C_Q\) and \(2h(\zeta)+o(L)\).
This proves (6) without any interchange of a growing box with the degree condition.

Using \(S+2T-Z_0=T\), I obtain
\[
 \log v-M_0+\tfrac12\big(T+L-\min(Z_0,2G_0)\big)-o(L)
 \le h(\zeta)-\log q
 \le \log v-M_0-G_0/6+o(L).
\]
In particular \(M_0\) cancels exactly and doubling gives the negative term \(-G_0/3\).
For \(2G_0\le Z_0\) the resulting right side before errors is \(5G_0/3\le5Z_0/6\).
For \(2G_0\ge Z_0\) it is \(Z_0-G_0/3\le5Z_0/6\).
Since \(Z_0\le T+L\) and \(T+L\ge L\), this forces \(L/6\le o(L)\).
All estimates apply along the same hypothetical sequence.
This proves the absolute gap, and any dependent list of distinct powers gives a nonzero Laurent relation after removing zero coefficients.
Conversely a sequence of counterexamples to a positive gap would violate eventual independence by those very lists.
The bound is uniform over the list at each index.

### Divisors in arbitrary dimension

In one variable a Laurent shift leaves the measure unchanged and gives an integral polynomial with nonzero constant term.
Content greater than one already gives at least \(\log2\) by additivity and nonnegativity of the remaining integer factors.
This includes a constant times a monomial.
Otherwise positive measure requires a primitive irreducible factor of positive measure.
Its root is nonzero and nontorsion, and the complex Laurent divisibility forces the parent to vanish at that root.
A single monomial cannot vanish there.
The rational case uses (1) and the phase case uses C901 v621 (1), which permits two through four distinct exponents, unbounded orders, individual phases and proper vanishing subsums.
There is no bound on the support of the integer factor.

For the last two variables, taking \(H\) larger than both \(Y\)-widths forces \(H(i-i')=j'-j\) to have only identical pairs in a collision.
Terms with different exponents in any other variable stay distinct.
Specialization is a ring homomorphism, so divisibility persists, both polynomials remain nonzero and each parent coefficient retains its allowed form.
For fixed \(G\), logarithmic integrability gives Fubini for the full and specialized integrals.
Outside a null set all the nonzero coefficient polynomials of the two-variable fibre stay nonzero.
In positive width \(R\), C345 v161 (1) applies with \(N=1,\ \phi=0,\ H>R\) and \(k\le|\operatorname{supp}G|\).
I checked the conditional product over the \(H\) preimages and the reverse estimate.
For \(k\ge3\) the derivative bound on the segment to a nearby root and Parseval give a sublevel bound with exponent \(1/(k-1)\) by the measurable-set Turán–Nazarov inequality.
With \(\epsilon=H^{-(k-1)}/(C_0R\sqrt{k})\) the integrated regularization cost is \(O(Rk/H)\) and the folded product costs \(O(Rk\log(2H)/H)\).
Both bounds are independent of coefficient sizes.
For a binomial the nonconstant character gives equality, and for width zero the power map preserves Haar probability after removing a unit-modulus monomial.
Integration therefore gives \(m(G_H)\to m(G)\).
If \(m(G)>0\) then \(m(G_H)>0\) eventually, so induction and passage to the limit preserve \(\min(\log2,\kappa_5,\kappa_4')\).
Only the threshold for \(H\) needs to depend on the input.

### Earlier coverage and external inputs

For C901 v620 through v624 and C944 v8 I matched the mathematical files through their final newline before the blank separator and assessment history to the SHA-256 values in R2366, R2370, R2375, R2376, R2377 and R2374 respectively.
I checked the selected decisions and the independent reviews with their binding rows for the statements, arguments and declared dependencies.
For C345 v161 I compared (1), the fibre argument and the small-value estimate with the reviewed decision and R0562 v161 at the named finding.
I use only its analytic comparison.
I checked the assembly above independently and use the earlier findings for unchanged supporting arguments at their recorded scopes.

In particular v620 transfers the derivative calculation through (29) of v619 to the field of the chosen power and replaces the final discriminant estimate.
Its application here requires no strict record.
For v621 the phase ratios of a minimal vanishing sublist give a cyclotomic field of degree \(e'\ll e\) by the rank-zero bound on nondegenerate solutions.
The orbit degree \(d'\) over this field lies between \(D\) and \(eD\), with \(e'd'\) embeddings in the sums.
The logarithm of twice the phase order is \(O(\log\log D)\), so rounding the local orders and removing the prime parts of the phases cost \(o(L)\) on that proof's coefficient scale.
Keeping the base embedding in each critical label ensures distinct roots within a group.
The strict exponent choice \(0<\eta<32^{-18}\) absorbs the fixed powers of the auxiliary parameter and the logarithmic degree factors.
I used R2366 and R2370 for these two full four-term arguments.

I checked the corresponding prefix hashes and independent bindings for C944 v1, v2 and v4 through v7, C940 v1, C901 v618 and v619 and C933 v53.
R2359 covers the synthesis in C944 v6 given its separate inputs.
Under the contrary assumption in that proof, the simple minimal relation at primitive width \(N\) has relative degree \(D\gg N/\log^5 N\) and coefficient height \(h_1(c)=o(\log N)\).
The field generated over the abelian intersection is unchanged on taking the primitive power.
Thus the relative estimate of v5 applies to this field and its discriminant lower bound transfers to the minimum at the original width.
The geometry of v4 gives one plane for all required covers and preserves the sparse coefficients.
The varying-field estimate of v2 applies on that plane.
I rely on R2358, R2356 and R2353 for these results, with R2355 and R2336 for the earlier ramification steps and the direct closed-disc bound.
The fixed-polynomial factorization theorem alone would leave these varying inputs unchecked.

In the upper bound of C944 v7, a violating subsequence with \(H\gg D^\epsilon\) and a minimal list of size \(r\) gives fields of degree at most \(D^{2r}\) and normalized log discriminant \(O(\log D)\).
Thus \(u_0=\epsilon/(4r)>0\) gives the negligible field cost in C933 v53 (2).
For minimal signed unit sums the finite terms vanish, so the estimate bounds the quotient heights by \(o(H)\).
I used R2365 and R1994 for the unchanged span and fixed-sum proofs.
I accept the equal-field Jacobian inequality at statement and applicability depth for Ope26u revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
The relative charge vanishes, and the fixed finite list precedes the eventual choice at every place.
The external comparison of the final higher \(abc\) result supplies no separate challenge comparison for this intermediate declaration.

I accept Nguyen-Dang, Hexagon 2612.05226v1, Theorem 2.1 on p. 6 with the exponent on p. 10 at the scope of ND26 U001 and R2337.
The two Witt tests use the same point and valuation sets fixed before the tests, with width \(27\le32\).
The sufficient covering bound in that inspection avoids reliance on the sharper unchecked attribution.
The hashes of ND26 U001, Ser26 U001 and R2334 agree with those in R2337, and Ope26u U001 matches R1994.
I used R2334 for the transcription and selected export comparisons at Ser26 revision `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`.
The two intermediate declarations lie outside the direct challenge targets.
This relies on the reported build, fidelity and correspondence of the export to the release, external kernel checks and their trusted foundations.
J218 checks references and supplies no type check.
I used local inspection evidence for the other cited theorems and did not reopen originals, repeat the external verifications or re-audit all transitive proofs.

The proof supplies no general construction of a parent with either allowed support and coefficient pattern for an arbitrary integer polynomial.
The case of five separate phases also lies outside (1) and (2).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_G0901_v625.md#origin) | I checked the roles of the shape, quartic and two height estimates. |
| [Finding](#finding) | [Both conclusions](../../claims/Yin_C_G0901_v625.md#statement) | I checked the normalization, uniform quantifiers, sequential equivalence and both parent classes. |
| [Finding](#finding) | [Original height](../../claims/Yin_C_G0901_v625.md#field) | I checked minimality, the power degrees, the short coordinate and the field discriminant in (3). |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G0901_v625.md#quartic) | I checked the signs, content, growth and disjoint contributions in (4). |
| [Finding](#finding) | [Chosen integers](../../claims/Yin_C_G0901_v625.md#scales) | I checked the order of choice, the identical height and the direction of prime inclusion in (5) and (6). |
| [Finding](#finding) | [Contradiction](../../claims/Yin_C_G0901_v625.md#comparison) | I checked both branches of (7), the cancellation and the positive margin on the scale of L. |
| [Finding](#finding) | [Laurent divisors](../../claims/Yin_C_G0901_v625.md#variables) | I checked the univariate factor, collision bound, integration and induction with a single constant. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0901_v625.md#scope) | I checked the stated external verification limits and the remaining support restrictions. |
| [Finding](#finding) | [C901 v622](../../claims/Yin_C_G0901_v622.md#statement) | I checked (1) through (4) for any given relation at the original number. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0901_v622.md#compression) | I checked preservation of total measure, residue classes, coefficient heights and the bounds on the span. |
| [Finding](#finding) | [Component](../../claims/Yin_C_G0901_v622.md#coordinates) | I checked the reduction to a full rank factor and the lower bound on its orbit. |
| [Finding](#finding) | [Lattice](../../claims/Yin_C_G0901_v622.md#basis) | I checked the product bound and the complete equations of the one-dimensional torus. |
| [Finding](#finding) | [Intersections](../../claims/Yin_C_G0901_v622.md#cuts) | I checked the proper cuts, descent and saving from an unused index. |
| [Finding](#finding) | [Polygon](../../claims/Yin_C_G0901_v622.md#polygon) | I checked the rank, the integral change of coordinates and the possible extra edge. |
| [Finding](#finding) | [Pentagon](../../claims/Yin_C_G0901_v622.md#pentagon) | I checked both orders and the rational square obstruction. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_G0901_v622.md#rectangle) | I checked the cancellation and injectivity of the reflected support after specialization. |
| [Finding](#finding) | [Center](../../claims/Yin_C_G0901_v622.md#center) | I checked both coprimalities, the derivative and the degrees for varying powers. |
| [Finding](#finding) | [Short difference](../../claims/Yin_C_G0901_v622.md#slope) | I checked the factor of the common dilation in the house estimate. |
| [Finding](#finding) | [Power field](../../claims/Yin_C_G0901_v622.md#field) | I checked the tower and determinant with the original total measure. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G0901_v622.md#notation) | I checked the substitutions and the quartic end coefficients. |
| [Finding](#finding) | [Scope of v622](../../claims/Yin_C_G0901_v622.md#limits) | I checked the distinction between the two powers and the external assumptions. |
| [Finding](#finding) | [C901 v623](../../claims/Yin_C_G0901_v623.md#statement) | I checked the hypotheses for (11) through (15) and the precise normalized prime sums. |
| [Finding](#finding) | [Size](../../claims/Yin_C_G0901_v623.md#size) | I checked elimination and both ranges of the central coefficient. |
| [Finding](#finding) | [Content](../../claims/Yin_C_G0901_v623.md#content) | I checked the valuation cases, the parity away from the outer coefficients and the loss at two. |
| [Finding](#finding) | [Single unit](../../claims/Yin_C_G0901_v623.md#unit) | I checked the congruence, norm loss and exponent for the first prime set. |
| [Finding](#finding) | [Compositum](../../claims/Yin_C_G0901_v623.md#local) | I checked the trace dual computation for fields with arbitrary intersection. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G0901_v623.md#pairs) | I checked the two excluded fibres, the signs and the case of gcd order one. |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_G0901_v623.md#powers) | I checked the prime cutoff, telescoping and products over all retained pairs. |
| [Finding](#finding) | [Second contribution](../../claims/Yin_C_G0901_v623.md#total) | I checked the embedding weights, the factor of two and disjoint addition. |
| [Finding](#finding) | [C901 v624](../../claims/Yin_C_G0901_v624.md#statement) | I checked (1) for the actual unit and the prescribed product of the outer coefficients and content. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0901_v624.md#sums) | I checked the subtraction of the denominator and both local sums. |
| [Finding](#finding) | [Critical pairs](../../claims/Yin_C_G0901_v624.md#quartic) | I checked the identity on the curve, degree drops and the bound of eight. |
| [Finding](#finding) | [Characters](../../claims/Yin_C_G0901_v624.md#characters) | I checked the primitive direction, inverse characters, contact orders and singular points. |
| [Finding](#finding) | [Fields](../../claims/Yin_C_G0901_v624.md#fields) | I checked the degree, coordinate height and discriminant bounds. |
| [Finding](#finding) | [Critical values](../../claims/Yin_C_G0901_v624.md#excess) | I checked (7) and (8) including the actual auxiliary parameter and fixed exponent. |
| [Finding](#finding) | [Scales](../../claims/Yin_C_G0901_v624.md#cutoffs) | I checked the bounded list, divisibility, coprimality and logarithmic sizes in (9) and (10). |
| [Finding](#finding) | [Finite localization](../../claims/Yin_C_G0901_v624.md#finite) | I checked both distance losses and exclusion of the two signs. |
| [Finding](#finding) | [First orders](../../claims/Yin_C_G0901_v624.md#tame) | I checked the lifted factor, base change and single tame charge outside the numerator primes. |
| [Finding](#finding) | [Higher orders](../../claims/Yin_C_G0901_v624.md#groups) | I checked the Gauss norm, multiplicities and conversion to excess orders. |
| [Finding](#finding) | [Complex localization](../../claims/Yin_C_G0901_v624.md#complex) | I checked the coordinate bounds, small derivative threshold and character displacements. |
| [Finding](#finding) | [Complex groups](../../claims/Yin_C_G0901_v624.md#jensen) | I checked both center values, the radius, the weight and the total in (20). |
| [Finding](#finding) | [Scope of v624](../../claims/Yin_C_G0901_v624.md#scope) | I checked dependence on the two scales and the role of the generated field. |
| [Finding](#finding) | [C944 v8](../../claims/Yin_C_G0944_v8.md#statement) | I checked (3) at the integers chosen by v624 and its use of (1) and (2). |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G0944_v8.md#evaluation) | I checked the conjugate kernel, complementary minors and weighted row bounds. |
| [Finding](#finding) | [Shift volumes](../../claims/Yin_C_G0944_v8.md#volume) | I checked finite reduction, orthogonalization at infinity and coefficient extraction. |
| [Finding](#finding) | [Degree condition](../../claims/Yin_C_G0944_v8.md#kernel) | I checked the resultant and order of limits over the rational base. |
| [Finding](#finding) | [Reciprocal equation](../../claims/Yin_C_G0944_v8.md#quadratic) | I checked the two generic conjugates, the positive middle sign and irreducibility. |
| [Finding](#finding) | [Integer content](../../claims/Yin_C_G0944_v8.md#scales) | I checked the content at primes dividing the denominator and the bound on the reciprocal height. |
| [Finding](#finding) | [C901 v620](../../claims/Yin_C_G0901_v620.md#statement) | I checked the uniform exclusion of shorter rational lists at both the original and the compressed number. |
| [Finding](#finding) | [Four-term degrees](../../claims/Yin_C_G0901_v620.md#compression) | I checked the field comparison with degree loss under powers. |
| [Finding](#finding) | [Four-term transfer](../../claims/Yin_C_G0901_v620.md#transfer) | I checked the extent of the derivative argument used before replacing the discriminant estimate. |
| [Finding](#finding) | [C901 v621](../../claims/Yin_C_G0901_v621.md#statement) | I checked (1) with independent phases, arbitrary orders and possibly vanishing proper subsums. |
| [Finding](#finding) | [Phase field](../../claims/Yin_C_G0901_v621.md#fields) | I checked normalization of the minimal sublist and the relative and absolute degree bounds. |
| [Finding](#finding) | [Twisted powers](../../claims/Yin_C_G0901_v621.md#recovery) | I checked the cost of rounding and removing the prime parts of the phases. |
| [Finding](#finding) | [Critical labels](../../claims/Yin_C_G0901_v621.md#critical) | I checked that the base embedding is retained and the fixed exponent permits the required saving. |
| [Finding](#finding) | [Phased gap](../../claims/Yin_C_G0901_v621.md#conclusion) | I checked the comparison giving the absolute bound for the original minimum. |
| [Finding](#finding) | [C345 v161](../../claims/Yin_C_G0345_v161.md#statement) | I checked only (1) with second exponent one, zero phase and strictly smaller positive width. |
| [Finding](#finding) | [Fibre average](../../claims/Yin_C_G0345_v161.md#norm) | I checked noncollision, exceptional fibres, binomials and averaging over preimages. |
| [Finding](#finding) | [Uniform error](../../claims/Yin_C_G0345_v161.md#layers) | I checked the derivative and sublevel estimates and the regularization scale. |
| [Finding](#finding) | [Shape decision](../../claims/Yin_C_G0901_v622.md#decision-shape-on-five-powers) | I matched the selected arguments and source limits to R2375. |
| [Finding](#finding) | [Content decision](../../claims/Yin_C_G0901_v623.md#decision-content-at-two-prime-sets) | I matched both prime sets and the size estimate to R2376. |
| [Finding](#finding) | [Upper bound decision](../../claims/Yin_C_G0901_v624.md#decision-upper-bound-at-the-chosen-scales) | I matched the prescribed divisor and outside-prime estimate to R2377. |
| [Finding](#finding) | [Lower bound decision](../../claims/Yin_C_G0944_v8.md#decision-height-at-a-dependent-coordinate) | I matched the specialization and integer scales to R2374. |
| [Finding](#finding) | [Rational gap decision](../../claims/Yin_C_G0901_v620.md#decision-four-term-factor-gap) | I checked the unrestricted dilation and degree scope adopted with R2366. |
| [Finding](#finding) | [Phase gap decision](../../claims/Yin_C_G0901_v621.md#decision-four-powers-with-separate-phases) | I checked the phase and coefficient scope adopted with R2370. |
| [Finding](#finding) | [Specialization decision](../../claims/Yin_C_G0345_v161.md#decision-residue-progression-measure-reviewed) | I checked the reviewed analytic comparison used in the induction. |
| [Finding](#finding) | [C944 v6](../../claims/Yin_C_G0944_v6.md#statement) | I checked the coefficient lower bound at fixed term count and ratio degree one. |
| [Finding](#finding) | [Least power degree](../../claims/Yin_C_G0944_v6.md#compression) | I checked the abelian intersection and the degree of every remaining power. |
| [Finding](#finding) | [Two widths](../../claims/Yin_C_G0944_v6.md#plane) | I matched the field and the minimum at the original width to the estimates at primitive width. |
| [Finding](#finding) | [C944 v7](../../claims/Yin_C_G0944_v7.md#statement) | I checked the upper span bound on the actual nondegenerate list for each fixed positive exponent. |
| [Finding](#finding) | [Signed products](../../claims/Yin_C_G0944_v7.md#units) | I checked the rational compositum degree, discriminant, rate and vanishing of the finite terms. |
| [Finding](#finding) | [C933 v53](../../claims/Yin_C_G0933_v53.md#statement) | I checked (2) for the minimal signed sums of units. |
| [Finding](#finding) | [Place choices](../../claims/Yin_C_G0933_v53.md#jacobian) | I checked the fixed finite list before the maximizing choices and the zero relative charge. |
| [Finding](#finding) | [Relative ramification](../../claims/Yin_C_G0944_v5.md#statement) | I checked the varying base, primitive exponents and relative degree condition for v6. |
| [Finding](#finding) | [Width](../../claims/Yin_C_G0944_v4.md#statement) | I used the uniform geometric width estimate at the point. |
| [Finding](#finding) | [Integral coordinates](../../claims/Yin_C_G0944_v4.md#coordinates) | I checked the annihilator bound on a further subsequence. |
| [Finding](#finding) | [Cosets](../../claims/Yin_C_G0944_v4.md#component) | I checked full rank from the absence of proper vanishing subsums. |
| [Finding](#finding) | [Common plane](../../claims/Yin_C_G0944_v4.md#plane) | I checked the simultaneous covers and preservation of the coefficients. |
| [Finding](#finding) | [Varying fields](../../claims/Yin_C_G0944_v2.md#statement) | I checked the cover range and squarefree divisor criterion applied in v6. |
| [Finding](#finding) | [Basis determinant](../../claims/Yin_C_G0944_v1.md#fields) | I checked the fractional ideal contribution in (3) for the critical fields. |
| [Finding](#finding) | [Closed discs](../../claims/Yin_C_G0940_v1.md#statement) | I distinguished the local hypotheses and multiplicity bound from the cited lecture arguments. |
| [Finding](#finding) | [C901 v618](../../claims/Yin_C_G0901_v618.md#statement) | I checked the local estimate for pairs and the global one for the exponent sum. |
| [Finding](#finding) | [Different](../../claims/Yin_C_G0901_v618.md#basis) | I checked the normalized lower bound used at level one. |
| [Finding](#finding) | [Smaller powers](../../claims/Yin_C_G0901_v618.md#sum) | I checked the global weights and the cutoff for the norm estimates. |
| [Finding](#finding) | [C901 v619](../../claims/Yin_C_G0901_v619.md#conclusion) | I checked the endpoint (29) of the transfer in v620. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used Section 1 of 0905.0604v1 for Haar probability, logarithmic integrability and Laurent shifts. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimum, leading coefficient, local weights and Kronecker convention in math/0701397v2. |
| [Finding](#finding) | [House](../literature/Smy08/Yin_U001.md#smy08-house) | I used the recorded 2019 v1 statement of Dimitrov's Theorem 1 at the degree of the compressed unit. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the multiplicative threshold on page 169 for the original unit. |
| [Finding](#finding) | [Abelian height](../literature/AD07/Yin_U001.md#rational-base) | I checked the fixed quadratic base and the degree comparison in the relative estimate. |
| [Finding](#finding) | [Phase ratios](../literature/ESS02/Yin_U001.md#ess-exact-counting-bound) | I checked the nondegenerate rank zero application of Theorem 1.1. |
| [Finding](#finding) | [Sublevel bound](../literature/BS13/Yin_U001.md#bs13-u001) | I used Theorem 2.1 on page 556 for imaginary frequencies on a period. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with multiplicity and possible boundary zeros. |
| [Finding](#finding) | [Different and norm](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the trace dual, prime weights and tame exponent. |
| [Finding](#finding) | [ND26 U002 local degrees](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the lifting hypotheses and preservation of ramification under unramified base change. |
| [Finding](#finding) | [ND26 U002 different](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the primewise lower bound and the tame equality through the recorded Conrad argument. |
| [Finding](#finding) | [ND26 U003 comparison](../literature/ND26/Yin_U003.md#nd26-u003-local) | I checked (4.4) for the minimum over the abelian intersection. |
| [Finding](#finding) | [ND26 U003 tower](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the direction and normalization in both discriminant towers. |
| [Finding](#finding) | [ND26 U004 plane](../literature/ND26/Yin_U004.md#nd26-u004-plane) | I checked the varying fields and the uniform choice of one plane in Theorem 6.1. |
| [Finding](#finding) | [Ope26u U001](../literature/Ope26u/Yin_U001.md#jacobian) | I checked the hypotheses and place assignment of the relative Jacobian inequality in equal fields. |
| [Finding](#finding) | [Local penalties](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | I checked the weights and the single penalty for each chosen tuple. |
| [Finding](#finding) | [Jacobian evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the statement and applicability scope of the intermediate declaration. |
| [Finding](#finding) | [ND26 inspections](../literature/ND26/readme.md#independent) | I distinguished the Section 2 estimate and the later inspections from the fixed-polynomial assembly. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#nd26-u001) | I checked Theorem 2.1 of Hexagon 2612.05226v1 with the absolute height, radical and field term. |
| [Finding](#finding) | [Witt steps](../literature/ND26/Yin_U001.md#witt) | I checked the two successive tests and the width of the atlas. |
| [Finding](#finding) | [Range of Theorem 2.1](../literature/ND26/Yin_U001.md#conclusion) | I checked the bounded and large parameter ranges and the uniform power of the auxiliary parameter. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#parameters) | I checked the stated number field range and the exponent with depth and rounds both two. |
| [Finding](#finding) | [Chain](../literature/Ser26/Yin_U001.md#chain) | I checked the common point, the order of the tests and the decay and projection conclusions. |
| [Finding](#finding) | [Witt evidence](../literature/Ser26/Yin_U001.md#verification) | I checked the recorded release, solution traversal and limits of the reported kernel evidence. |
| [Finding](#finding) | [R2375](Yin_R_G2375_v1.md#finding) | I matched the reviewed v622 body and the field and geometry checks through (4). |
| [Finding](#finding) | [R2376](Yin_R_G2376_v1.md#finding) | I matched the reviewed v623 body and the independent coverage of (11) through (15). |
| [Finding](#finding) | [R2377](Yin_R_G2377_v1.md#finding) | I matched the reviewed v624 body and both local sums for the prescribed divisor. |
| [Finding](#finding) | [R2374](Yin_R_G2374_v1.md#finding) | I matched the reviewed C944 v8 body and the estimate for all allowed pairs of scales. |
| [Finding](#finding) | [R2366](Yin_R_G2366_v1.md#finding) | I used the independent proof review of the unchanged rational four-term gap. |
| [Finding](#finding) | [R2370](Yin_R_G2370_v1.md#finding) | I used the independent proof review of the unchanged gap with separate phases. |
| [Finding](#finding) | [R0562 v161](Yin_R_G0562_v161.md#residue-progression-measure) | I matched the two analytic errors and their uniformity in the complex coefficients. |
| [Finding](#finding) | [R2361](Yin_R_G2361_v1.md#finding) | I matched the two estimates on smaller powers used in the discriminant contributions. |
| [Finding](#finding) | [R2364](Yin_R_G2364_v1.md#finding) | I matched the derivative comparison up to (29) at its original scope. |
| [Finding](#finding) | [R2359](Yin_R_G2359_v1.md#finding) | I checked which inputs the coefficient estimate takes from separate proofs. |
| [Finding](#finding) | [R2358](Yin_R_G2358_v1.md#finding) | I used the extension to moving fields and coefficients with the indicated earlier steps. |
| [Finding](#finding) | [R2355](Yin_R_G2355_v1.md#finding) | I matched the independent coverage of the earlier ramification argument and the basis estimate. |
| [Finding](#finding) | [R2336](Yin_R_G2336_v1.md#finding) | I used the independent check of the direct local zero count at the stated hypotheses. |
| [Finding](#finding) | [R2356](Yin_R_G2356_v1.md#finding) | I used the width and plane construction independently of the arithmetic application. |
| [Finding](#finding) | [R2353](Yin_R_G2353_v1.md#finding) | I used the degree estimate over varying fields with all prescribed covers. |
| [Finding](#finding) | [R2365](Yin_R_G2365_v1.md#finding) | I checked the reviewed span bounds and the independence of the upper estimate from the coefficient lower bound. |
| [Finding](#finding) | [R1994](Yin_R_G1994_v1.md#finding) | I used the independent coverage of the fixed-sum theorem and the equal-field specialization. |
| [Finding](#finding) | [R1994 source scope](Yin_R_G1994_v1.md#sources-and-limits) | I matched the Jacobian unit hash, rate, local normalization and verification limits. |
| [Finding](#finding) | [R2334](Yin_R_G2334_v1.md#finding) | I matched the independent transcription of the two steps at the specified release. |
| [Finding](#finding) | [R2334 verification](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the reported build and the scope of the selected export comparisons. |
| [Finding](#finding) | [R2337](Yin_R_G2337_v1.md#finding) | I matched the source unit and review hashes and the independent coverage of Section 2. |
| [Finding](#finding) | [R2337 uniformity](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked the parameter ranges, covering substitution and reliance on R2334. |
| [Finding](#finding) | [R2340](Yin_R_G2340_v1.md#finding) | I matched the ND26 U002 evidence for the local formulas and the separate closed-disc argument. |
| [Finding](#finding) | [R2338](Yin_R_G2338_v1.md#finding) | I matched the ND26 U003 evidence for (4.4) and the relative discriminant. |
| [Finding](#finding) | [R2339](Yin_R_G2339_v1.md#finding) | I matched the ND26 U004 evidence for the simultaneous geometric construction. |
| [Finding](#finding) | [R2341](Yin_R_G2341_v1.md#finding) | I checked the fixed-polynomial scope of the Section 7 assembly for context only. |
