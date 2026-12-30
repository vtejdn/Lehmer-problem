---
author: Yin
---

# Finiteness of pencils formed from rational powers of the conjugates of one record

<a id="origin"></a>
## Which substitutions can give different pencils?

I developed this argument for Sheng Yin on 30 December 2026 UTC as the research delegate for [the surviving factors in S68](../strategies/Yin_S_G0068.md#surviving-factors) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher asked whether the actual roots could satisfy exceptional additive identities after common division.
I proposed varying the substitution exponents and the roots of unity in the products while keeping the record roots fixed.
A calculation with independent variables in place of the conjugates would leave open every identity special to their algebraic values.

The [relative cost estimate of C995 v1](Yin_C_G0995_v1.md#statement), with [its adopted scope](Yin_C_G0995_v1.md#decision-relative-orbits) and [the review in R2840](../audits/reviews/Yin_R_G2840_v1.md#finding), motivates the restriction to rational powers of individual conjugates.
The argument below uses the supported permutations, the multiplicative relations and the exact cost on one line.
The proof does not invoke the [three-line gap](Yin_C_G0978_v8.md#statement).

<a id="statement"></a>
## A finite list for a fixed record

Write \(\mu_\infty\) for the roots of unity and \(E=\mathbb Q(\mu_\infty)\).
Fix integers \(D\ge1\) and \(B\ge0\) and a real \(M>0\).
Use [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization)
\[
 m\left(c\prod_j(X-x_j)\right)=\log|c|+\sum_j\log^+|x_j|,
 \qquad \log^+0=0,
\]
with natural logarithms, \(c\ne0\), \(\log^+x=\max(0,\log x)\) for \(x>0\), and roots counted with multiplicity.
Fix a monic [strict record](Yin_C_G0933_v35.md#records) \(P\in\mathbb Z[X]\) of degree \(d\).
Thus \(0<\mu=m(P)\) is the least positive measure through degree \(d\) and is strictly smaller than the minimum through degree \(d-1\).
Assume \(\mu\le1\), that \(P\) is irreducible and reciprocal, and that every positive power of each root has degree \(d\).
Take \(d\) sufficiently large in terms of \(D\) for the [actions](Yin_C_G0995_v1.md#actions) and [individual-line conclusions](Yin_C_G0995_v1.md#scale) of C995 v1, with at least five inverse pairs in each block.
Let \(R\) denote the roots of \(P\).

Allow \(E\subseteq K\subseteq\overline{\mathbb Q}\) with \([K:E]\le D\).
Call a nonzero polynomial in \(K[X]\) normalized if its coefficients are algebraic integers and its first nonzero coefficient in increasing degree is one.
For any nonzero polynomial \(F\), write \(\mathcal N(F)\) for \(F\) divided by its first nonzero coefficient.
Use \(\overline m(F)\) for the average of \(m(F^\sigma)\) over the embeddings of a number field of definition.
Enlarging that field repeats each value equally often.

Consider three normalized polynomials \(F_1,F_2,F_3\) over the same \(K\), pairwise nonproportional, with no common nonconstant factor and spanning a two-dimensional space over \(\mathbb C\).
Assume
\[
 \sum_{\ell=1}^3\overline m(F_\ell)\le M.
\]
At least two entries must have a nonzero nontorsion root.
Require every such root \(x\) of every entry to satisfy
\[
 x^q=\eta a^p,\qquad
 a\in R,\quad \eta\in\mu_\infty,\quad
 p,q\in\mathbb Z_{>0},\quad \gcd(p,q)=1.                              \tag{1}
\]
Reciprocity permits using \(a^{-1}\) for a negative exponent.

For each entry take the product \(U_\ell\) of its factors \(1-X/z\) at roots of unity \(z\), with multiplicity.
In two entries, say the first two, require expressions
\[
 U_\ell=\prod_{j=1}^{b_\ell}(1-\xi_{\ell j}X^{k_{\ell j}})^{\epsilon_{\ell j}},
 \qquad \xi_{\ell j}\in\mu_\infty,\quad k_{\ell j}\ge1,\quad
 \epsilon_{\ell j}\in\{1,-1\},\qquad b_1+b_2\le B,                   \tag{2}
\]
with integer exponents \(k_{\ell j}\).
The expressions are identities of rational functions.
An empty product is allowed.
There is no restriction on \(U_3\), on the orders of the roots of unity, on monomial shifts or on the denominators \(q\) in (1).
The pair specified in (2) may differ from the pair with nontorsion roots.

There is a finite list of normalized triples \((L_1,L_2,L_3)\), depending only on \(P,D,M,B\), such that every triple above has the form
\[
 \boxed{\qquad F_\ell(X)=\mathcal N\big(L_\ell(\rho X^N)\big)
 \quad(1\le\ell\le3),\qquad \rho\in\mu_\infty,\quad N\ge1.\qquad}      \tag{3}
\]
The integer \(N\) and the rotation \(\rho\) are common to all three entries.
The selected triple can be taken over the same \(K\), with no common nonconstant factor and with the same measures at corresponding embeddings.
The bound (2) is imposed on the input to (3).
In particular \(B=0\) covers two products without torsion roots and an arbitrary monomial times a cyclotomic product in the third entry, subject to the other hypotheses.
A [separate exclusion](#rotation) concerns a nonreal rotation and a single cyclotomic polynomial of unrestricted order greater than two.

<a id="orbits"></a>
## Finitely many polynomials before substitution

Choose a nontrivial relation \(\sum_\ell c_\ell F_\ell=0\).
It is unique up to scaling, and all \(c_\ell\) are nonzero by pairwise nonproportionality.
A root of any two entries would be a root of the third, so the entries are pairwise coprime.
Write \(s_\ell=\operatorname{ord}_0 F_\ell\).
At most one \(s_\ell\) is positive.
If an initial common divisor has to be removed, the [normalized division in C995 v1](Yin_C_G0995_v1.md#cost) preserves the field and integrality.
All hypotheses above concern the entries after this division.

For \(x\) in (1) put \(e_a=[K(a):K]\) and take \(t_a\) as in [C995 v1, (6)](Yin_C_G0995_v1.md#scale).
In particular \(t_a\) is the largest integer \(t>0\) for which \(a\) has a \(t\)-th root in \(K(a)\).
Set
\[
 g=\gcd(q,t_a),\qquad f=q/g.
\]
The [degree and fiber calculation](Yin_C_G0995_v1.md#powers) gives \(K(a)\subseteq K(x)\), \([K(x):K(a)]=f\) and \(x^f\in K(a)\).
The \(f\) roots over \(a\) are exactly \(x\mu_f\), since they have the same \(f\)-th power and are distinct.
Here \(\mu_f\) is the group of \(f\)-th roots of unity.
Their normalized factors multiply to \(1-x^{-f}X^f\).

For each \(a,g\) fix one \(\delta_{a,g}\) with \(\delta_{a,g}^g=a\).
Whenever this pair occurs, \(\delta_{a,g}\in K(a)\) since \(g\mid t_a\) and \(K\) contains \(\mu_\infty\).
Then \(x^{-f}=\theta\delta_{a,g}^{-p}\) for some \(\theta\in\mu_\infty\), by taking \(g\)-th powers.
The whole orbit over \(K\) contributes
\[
 H(\theta X^f),\qquad
 H(Y)=\prod_{\sigma:K(a)\hookrightarrow\overline{\mathbb Q},\ \sigma|_K=\mathrm{id}}
              (1-\sigma(\delta_{a,g})^{-p}Y).                          \tag{4}
\]
Each embedding in the product has \(f\) extensions to \(K(x)\), and all fix \(\theta\).
Thus (4) includes each member of the orbit once, and \(H\) has coefficients in \(K\) by invariance.

Count a repeated orbit separately for each copy.
By [C995 v1, (14) and (15)](Yin_C_G0995_v1.md#cost) each copy contributes \(e_a\mu p/(dg)\) to the sum of the averages.
That calculation includes the leading coefficient via the factors \(1-X/x\).
The same claim gives \(t_a\mid Q\) for an integer \(Q\) depending only on \(P\).
Since \(e_a\ge1\) and \(g\le Q\), it follows that
\[
              \sum_{\text{copies}} p\le MdQ/\mu .                      \tag{5}
\]
The sharper bound there is \(\sum_{\text{copies}}p\,t_a/g\ll_D M\log^4(3d)/(\log\log(5d))^3\).
For finiteness (5) suffices.
All choices of \(a,g,p\) in (4) now lie in finite sets, and each product uses at most \(d\) conjugates over \(\mathbb Q\) of the chosen radical.
Thus even as \(K\) varies the \(H\) belong to a finite list over a single number field \(L\), obtained by adjoining all these conjugates to \(\mathbb Q\).

An inverse pair in \(R\) will be called a label.
Write \([x]\) for the class of \(x\ne0\) in \(\overline{\mathbb Q}^{\,\times}/\mu_\infty\), in additive notation.
This quotient is a rational vector space since it is divisible and torsion free.
A nontorsion root in (1) has class \(p[a]/q\).
By the [relations in C995 v1](Yin_C_G0995_v1.md#classes), using the [two representations in C901 v84](Yin_C_G0901_v84.md#modules), any choice of one root from each of at most four distinct labels has independent classes over \(\mathbb Q\).
In the signed case all the representative classes are independent.
In the oriented case choose representatives from one prescribed half of each block, changing signs of classes if necessary.
The relations are generated by the sums over these halves, each supported on a whole block with more than four labels.
In particular the label of \(x\) is unique.
Each factor (4) after substitution supplies roots on at least five labels, since the supported alternating group over \(K\) moves \(a\) through all labels of its block.
Changing the torsion phase or the positive substitution exponent preserves this property.

<a id="grids"></a>
## Torsion roots of a sparse polynomial with complex coefficients

For each integer \(s\ge1\) there is a bound \(J(s)\) for the number of factors as in (2) needed to express the normalized torsion part of any nonzero complex polynomial with at most \(s\) terms.
We extend the [rational grid argument of C345 v330](Yin_C_G0345_v330.md#cosets) by eliminating the complex coefficients before applying the rational relation bound.

Write \(F(X)=\sum_{j=1}^t a_jX^{n_j}\) with \(t\le s\), distinct exponents and all \(a_j\ne0\).
A monomial has no torsion roots.
For \(t\ge2\) take the complex span of the rows
\[
                        v(z)=(z^{n_1},\ldots,z^{n_t})
\]
at all torsion zeros \(z\) of \(F\).
Its dimension \(r\) is at most \(t-1\), since the coefficient column annihilates it.
Dimension zero means the set is empty.
Otherwise choose \(r\) basis rows from these zeros and \(r\) columns with nonzero determinant on the basis.
Append the row \(v(Y)\) to the basis rows.
Take the chosen columns together with one remaining column at a time.
The resulting \(t-r\) determinants vanish simultaneously at a torsion point \(y\) exactly when \(F(y)=0\).
Indeed the chosen columns determine the unique possible coefficients of \(v(y)\) in the basis, and the determinants test agreement on every remaining column.
Membership in the span implies vanishing by the coefficient column, and every torsion zero gives a row in the span.

Each determinant is a nonzero polynomial in \(Y\), since the term at the exponent of the appended column has the nonzero basis determinant as coefficient up to sign.
Before collecting terms it is a sum of at most \(s!\) terms \(\pm\xi Y^n\) with \(\xi\) torsion.
At a torsion zero of this determinant, partition the sum into minimal nonempty vanishing subsums.
By [the rational relation bound of Mann proved in C345 v204](Yin_C_G0345_v204.md#orders), within each subsum all ratios of the unsigned terms belong to \(\mu_{P_s}\), where \(P_s\) is the product of the primes at most \(s!\).
The signs are rational coefficients, and repeated terms are allowed.

There are boundedly many partitions and choices of ratios to a base term in each block, in terms of \(s\) alone.
Keep only choices giving zero signed sums of the prescribed ratios in each block.
For each such choice the equations on \(y\) are of the form \(y^{n-n'}=\eta\) with \(\eta\) torsion.
Discard inconsistent systems.
A consistent system has at least one nonzero exponent difference, since otherwise the determinant would vanish identically.
If \(k\) is the positive gcd of those differences, all solutions form one set \(y_0\mu_k\) by Bézout's identity, with \(y_0\) torsion.
Every solution gives the prescribed vanishing sums.
This proves an exact union of boundedly many such grids for each determinant.
A nonempty intersection of grids is again a grid by the same gcd argument.
Intersecting the determinant conditions proves the assertion about the set of distinct torsion roots.

For multiplicities use the [Euler derivatives and inclusion–exclusion of C345 v330](Yin_C_G0345_v330.md#multiplicity).
A nonzero point has multiplicity at least \(u\) exactly when \((X\,d/dX)^jF\) vanishes there for \(0\le j<u\), by the triangular change from ordinary derivatives with diagonal \(X^j\).
Multiplicity \(t\) is impossible by the nonsingular Vandermonde matrix on the \(n_j\) acting on the nonzero column \((a_j y^{n_j})_j\).
Each derivative used here is nonzero and has at most \(s\) terms.
The layer of multiplicity at least \(u\) is therefore a union of boundedly many grids for each \(1\le u<t\).
Inclusion–exclusion of their indicator functions gives the layer as a signed sum of grid indicators.
The normalized product for \(y_0\mu_k\) is \(1-y_0^{-k}X^k\).
Multiplying the corresponding signed binomials over all layers gives exactly the desired rational function by multiplicities and constant term one.
The number of factors is bounded solely in terms of \(s\), proving the assertion including the empty torsion part.

<a id="clearing"></a>
## Clearing the three entries together

Write \(F_\ell=X^{s_\ell}A_\ell U_\ell\) where \(A_\ell\) is the product of the factors (4) after substitution.
Take \(U_i=N_i/D_i\) for \(i=1,2\) by placing the positive and negative binomials of (2) in the numerator and denominator respectively.
Put \(D_*=D_1D_2\).
Then
\[
 D_*F_1=X^{s_1}A_1N_1D_2,\qquad
 D_*F_2=X^{s_2}A_2N_2D_1.
\]
If \(R_0=\lfloor MdQ/\mu\rfloor\), each of these products has at most \(2^B(d+1)^{R_0}\) terms.
The full relation bounds the number of terms of \(D_*F_3\) by \(S=2^{B+1}(d+1)^{R_0}\).
Its normalized torsion part is \(D_*U_3\), even if some of these roots coincide.
By the [grid argument](#grids) write \(D_*U_3=N_3/D_3\) using at most \(J(S)\) binomials altogether.
With \(W=D_*D_3\) the torsion products in \(WF_1,WF_2,WF_3\) are respectively
\[
                 N_1D_2D_3,\qquad N_2D_1D_3,\qquad N_3.              \tag{6}
\]

Index each copy of a binomial separately, using one index in both entries for each copy from \(D_3\).
Also give each copy from (4) its own index.
We have a presentation
\[
 G_\ell(X)=W(X)F_\ell(X)
    =X^{s_\ell}\prod_{j:\,\ell\in I_j} H_j(\theta_j X^{h_j}),
 \qquad n\le R_0+B+J(S),                                              \tag{7}
\]
where \(j=1,\ldots,n\) indexes the factors, \(h_j\) are positive integers and \(\theta_j\) are roots of unity.
For (4) the set \(I_j\subseteq\{1,2,3\}\) is a singleton.
For each binomial index we have \(H_j(Y)=1-Y\) and \(I_j\) has size one or two.
The degree of every \(H_j\) is at most \(d\).
The three products have normalized gcd \(W\) by coprimality of the \(F_\ell\).

Whenever a nonempty subset of the binomial indices contributes the same product \(V\) in each of the three entries, delete that subset.
Indeed \(V\) divides \(W\), and replacing \(W\) by \(W/V\) preserves (7) with the same \(F_\ell\).
Each deletion decreases the number of indices.
Keep a presentation admitting no further deletion and relabel its indices.
The test for deletion compares entire products with their multiplicities, even when a binomial contributes to two entries.
It applies unchanged if some torsion products are constant.
The only common roots of two \(G_\ell\) are torsion roots of \(W\), and the shifts \(s_\ell\) are unchanged.
In particular, when \(U_1=U_2=1\) a denominator \(D_3\) can still put a binomial in both of the first entries.
The argument below allows this coincidence.

<a id="deformation"></a>
## A relation over a parameter forces a common rotation

In (7) replace \(\theta_j\) by \(\theta_j T^{v_j}\), with \(v_j\in\mathbb Z\).
Suppose the resulting three polynomials \(G_\ell(X,T)\) satisfy a relation over \(\mathbb C(T)\) with all three coefficients nonzero.
We show that
\[
                     v_j=\lambda h_j\quad(1\le j\le n)                \tag{8}
\]
for a single rational \(\lambda\).
The conclusion also holds for rational \(v_j\) upon clearing denominators.
Individual powers of \(T\) multiplying the three entries can be absorbed into the coefficients of the relation.

Take an index \(i\) of type (4) in one entry, denoted by \(A\), and denote the other entries by \(B',C'\).
Use a positive common multiple \(m\) of the \(h_j\), replace \(T\) by \(T^m\) and replace \(X\) by \(T^{-mv_i/h_i}X\).
The factor indexed by \(i\) is now fixed.
A nonzero root \(z\) of factor \(j\) at \(T=1\) becomes
\[
                       zT^{e_j},\qquad e_j=m(v_i/h_i-v_j/h_j).
\]
In fact the whole factor is the product of \(1-X/(zT^{e_j})\) over those roots with multiplicities.
The initial monomials have only acquired powers of \(T\).

Choose roots \(\alpha,\beta\) of factor \(i\) on different labels.
At each of these roots the term from \(A\) vanishes and the same two nonzero coefficients relate the other entries.
Eliminating these coefficients over \(\mathbb C(T)\) gives
\[
 B'(\alpha,T)C'(\beta,T)=B'(\beta,T)C'(\alpha,T).                      \tag{9}
\]
All four evaluations are nonzero at \(T=1\) by the absence of shared nontorsion roots.
Equation (9) is a Laurent polynomial identity, so it holds at every nonzero \(T\) even if some original relation coefficient has a zero or pole there.

Suppose a factor of type (4) in \(B'\) has \(e_j=e\ne0\).
Choose one of its roots \(\eta\) at \(T=1\) on a label different from those of \(\alpha,\beta\).
Choose \(T_0\ne0\) with \(\eta T_0^e=\alpha\).
Then \(T_0\) is algebraic, \([T_0]=([\alpha]-[\eta])/e\) and \(B'(\alpha,T_0)=0\).
A zero of \(B'(\beta,T_0)\) would require a root \(zT^f\) with \(zT_0^f=\beta\), hence
\[
               [z]=[\beta]-(f/e)([\alpha]-[\eta]).
\]
For \(f=0\) this would give the shared root \(z=\beta\) at \(T=1\).
For \(f\ne0\) the right side is a combination of three independent label classes with all coefficients nonzero.
It is nonzero and cannot lie on any individual line, since a proposed fourth label is independent of the three as well.
This excludes every allowed \(z\), including torsion.

A zero of \(C'(\alpha,T_0)\) would require
\[
               [z]=(1-f/e)[\alpha]+(f/e)[\eta].
\]
Independence again excludes all possibilities except \(f=0\) or \(f=e\).
The actual equality \(zT_0^f=\alpha\) then gives \(z=\alpha\) or \(z=\eta\), respectively.
Each would be a shared nontorsion root at \(T=1\).
Thus the right side of (9) is nonzero at \(T_0\), a contradiction.
The argument applies equally to \(C'\) in place of \(B'\).
Every pair of indices of type (4) in different entries therefore has equal ratios \(v_j/h_j\).
Two such indices in the same entry can be compared through any such index in a second entry, which exists by hypothesis.

<a id="torsion"></a>
## The multiplicities of the moving torsion roots

Keep the same change of variables, so all nontorsion roots are now fixed.
Take any torsion root \(z\) at \(T=1\) of a binomial index with exponent \(e=e_j\ne0\), and take \(T_0\) with \(zT_0^e=\alpha\).
Then \([T_0]=[\alpha]/e\).
A factor with root \(z'T^f\) for torsion \(z'\) could vanish at \(\beta\) only if \([\beta]=(f/e)[\alpha]\), which is impossible.
At \(\alpha\) it can contribute only if \(f=e\), and then \(z'=z\) by the actual equality.
No stationary nontorsion root of \(B'\) or \(C'\) equals either \(\alpha\) or \(\beta\).
Each occurrence of \(1-\alpha/(zT^e)\) has a simple zero at \(T_0\) because \(e\ne0\).
The powers of \(T\) and the monomial factors in \(X\) are nonzero there.

Thus the orders at \(T_0\) on the left and right of (9) count precisely the occurrences of \((z,e)\) in \(B'\) and \(C'\), respectively.
A binomial present in both contributes on both sides, and equality of the orders counts it on each side.
Repeat with two independent roots of a factor of type (4) in a second entry.
The changed variable can be kept the same since all indices of type (4) have the same ratio \(v_j/h_j\).
This compares the remaining entry and gives equality in all three entries for each \((z,e)\) with \(e\ne0\).

For fixed \(e\ne0\) take all binomial indices \(j\) with \(e_j=e\).
Each contributes its entire root multiset to the comparison for this exponent in every entry containing it.
Hence these indices contribute identical normalized products at \(T=1\) to the three entries.
Any nonempty such subset could have been deleted in (7).
This proves (8), also when there are no binomial indices.

<a id="exponents"></a>
## The integer exponents up to common dilation

Expand the original relation \(\sum_\ell c_\ell G_\ell=0\) at \(T=1\), keeping the terms before collection.
Form the positive integer vector \(u\) of the \(n\) exponents \(h_j\) and the positive shifts \(s_\ell\), omitting zero shifts.
Write \(l\) for its length.
Every term has exponent \(a\cdot u\) for a row \(a\) whose factor coordinates are between zero and \(d\) and whose shift coordinates are zero or one.
In every group with the same exponent the sum of the coefficients, including the \(c_\ell\), is zero.
Form an integer matrix with rows \(a-a'\) comparing each term with one chosen term of its group.
Its kernel contains \(u\).

Take any rational vector in the kernel and clear denominators.
Denote its integer factor coordinates by \(v_j\) and shift coordinates by \(w_\ell\), setting \(w_\ell=0\) for each omitted shift.
The factor changes of the [parameter argument](#deformation) and the row multipliers \(T^{w_\ell}\) give the identity
\[
                  \sum_\ell c_\ell T^{w_\ell}G_\ell(X,T)=0 .
\]
Indeed every term of a group has acquired exactly the same power of \(T\).
By (8) the factor coordinates are \(\lambda h_j\).
For the positive denominator \(b\) of \(\lambda\), adjoin \(T^{1/b}\), so that \(T^\lambda\) is defined.
The entries without the row multipliers are now \(T^{-\lambda s_\ell}G_\ell(T^\lambda X,1)\).
The substitution in \(X\) is invertible over this field.
The original coefficient matrix still has rank two over this field, by a nonzero minor of order two and the original relation.
Uniqueness of that relation forces all \(w_\ell-\lambda s_\ell\) to be equal.
At least one shift is zero with \(w_\ell=0\), so all these differences vanish.

The rational kernel is therefore precisely \(\mathbb Q u\) and the matrix has rank \(l-1\).
Choose \(l-1\) independent rows.
Their signed maximal minors give a nonzero integer kernel vector by determinant expansion along a repeated row.
These rows span the row space, so the vector annihilates all rows.
For \(N=\gcd(u_1,\ldots,u_l)\) the vector \(u/N\) is primitive, so every integer vector proportional to it is an integer multiple by Bézout's identity.
Each coordinate of \(u/N\) is consequently bounded by \((l-1)!\,d^{l-1}\).
There are finitely many possible primitive exponent vectors since \(l\le n+1\) and \(n\) is bounded in (7).

<a id="phases"></a>
## Finitely many phases after one rotation

Relabel the indices so that the first factor is of type (4).
Choose a root of unity \(\omega\) with \(\theta_1\omega^{h_1}=1\).
Replace each \(G_\ell\) by \(\omega^{-s_\ell}G_\ell(\omega X)\), so the new phases are \(\vartheta_j=\theta_j\omega^{h_j}\) with \(\vartheta_1=1\).
This preserves rank, the labels and the absence of shared nontorsion roots.
A deletable subset after rotation would have been deletable before rotation by the inverse substitution.
Thus (8) applies to the rotated presentation.

Keep \(\vartheta_1=1\) and use variables \(Y_2,\ldots,Y_n\) for the other phases.
Take the coefficient matrix with the three polynomial entries as columns and the powers of \(X\) as rows.
Its minors of order three are polynomials in the \(Y_j\) over the fixed number field \(L\) containing the coefficients in (4).
Each matrix entry has at most \((d+1)^n\) terms before collection.
Consequently a minor has at most \(R_1=6(d+1)^{3n}\) terms, with every phase exponent between zero and \(3d\).
These bounds are independent of \(N\) and the original shifts.

At the actual phases each minor vanishes.
In each nonzero minor collect like monomials, omit zero coefficients and partition its evaluated terms into minimal nonempty vanishing subsums.
In a block of length \(r\) the terms are nonzero coefficients in \(L\) times roots of unity.
Here \(2\le r\le R_1\) and every quotient of the roots of unity has absolute logarithmic height zero.
No nonempty proper subsum vanishes.
Thus [C904 v271, (2)](Yin_C_G0904_v271.md#statement), by its [argument over successive extensions](Yin_C_G0904_v271.md#descent) reviewed in [R2177](../audits/reviews/Yin_R_G2177_v1.md#finding), bounds the degree over \(L\) of the field of all these ratios by
\[
                        \prod_{k=3}^{r}64k^2\log(2k).
\]
The product for \(r=2\) is one.
Multiplying this bound by \([L:\mathbb Q]\) bounds their degrees over \(\mathbb Q\).
Only finitely many roots of unity have bounded degree, since all roots of their monic integral minimal polynomials have modulus one and the elementary symmetric sums are bounded by the corresponding binomial coefficients.

For every block take the differences of its phase exponent rows from one row in the block.
Stack these differences over all minors in a matrix \(J\) with \(n-1\) columns.
For each row \(a\) the value \(\prod_{j=2}^n\vartheta_j^{a_j}\) belongs to the finite set of ratios just obtained.
Suppose \(J\) had a nonzero rational kernel vector.
Clear denominators and adjoin the first coordinate \(v_1=0\).
Replacing \(\vartheta_j\) by \(\vartheta_j T^{v_j}\) preserves the vanishing of every minor of order three since every block is multiplied by one power of \(T\).
The identically zero minors stay zero as well.
Each pair of columns remains independent over \(\mathbb C(T)\), as witnessed by a minor of order two nonzero at \(T=1\).
The matrix therefore has rank two over \(\mathbb C(T)\) and its relation has all coefficients nonzero.
By (8) we have \(v_j=\lambda h_j\), and \(v_1=0\) with \(h_1>0\) forces the whole vector to be zero.

Thus \(J\) has rank \(n-1\).
Choose an invertible square submatrix of that size.
Each entry is a difference of two exponents in \([0,3d]\), so only finitely many such matrices can occur.
Taking products of the row monomials to the integer powers in its adjugate gives each phase raised to the nonzero determinant.
Each of those powers belongs to a finite set and there are only finitely many choices of the phases.

<a id="descent"></a>
## Descent of the normalized common divisor

With the common divisor \(N\) of the exponent vector define
\[
 Q_\ell(Y)=Y^{s_\ell/N}\prod_{j:\,\ell\in I_j}
                   H_j(\vartheta_j Y^{h_j/N}).
\]
By the preceding two sections and the finite choices in (7), the triples of \(Q_\ell\) lie in a finite list.
They satisfy
\[
                Q_\ell(X^N)=\omega^{-s_\ell}W(\omega X)F_\ell(\omega X).
\]
Take the gcd \(V\) of the \(Q_\ell\) with \(V(0)=1\), possible since some shift is zero, and set \(L_\ell=Q_\ell/V\).
The \(L_\ell\) have gcd one, so a polynomial Bézout identity for them remains a Bézout identity after \(Y=X^N\).
Hence \(V(X^N)\) is the normalized gcd on the left.
The normalized gcd on the right is \(W(\omega X)\).
Cancelling gives
\[
             L_\ell(X^N)=\omega^{-s_\ell}F_\ell(\omega X).
\]
Reading coefficients at multiples of \(N\) gives normalized integral \(L_\ell\) over the same \(K\), since \(\omega\in K\) is a unit.
Substitution is injective and the three scalar multipliers are nonzero, so the descended triple has rank two and its pairs are independent.
Each nonzero root of \(L_\ell\) is \(\omega^{-N}x^N\) for a root \(x\) of \(F_\ell\), so nontorsion roots still lie on the individual lines.
Putting \(\rho=\omega^{-N}\) gives (3), with normalizing multiplier \(\omega^{s_\ell}\).
At each embedding the rotation and scalar multipliers have modulus one.
For substitution by \(X^N\) the leading coefficient stays fixed and the \(N\) roots over each nonzero root have the same modulus equal to the \(N\)-th root of its modulus.
The zero roots still contribute zero.
This proves the asserted equality of total measures and completes the finiteness argument.

<a id="rotation"></a>
## Excluding a nonreal rotation with a single cyclotomic third entry

For this separate assertion let \(P\) be any monic irreducible reciprocal integer polynomial of degree \(d>0\) with nontorsion roots, each retaining degree \(d\) at every positive power.
Write \(R\) for its root set and \(P_{[p]}(Y)=\prod_{a\in R}(Y-a^p)\) for integers \(p\ge1\).
Its coefficients are rational algebraic integers by Galois invariance.
Inversion pairs its roots without fixed points, so it is reciprocal with constant term one and \(d\) is even.
Distinct \(a^p\) have nontorsion quotient since equality after any further power would contradict the degree hypothesis.
It follows that the multiset of nonzero nontorsion roots of \(P_{[p]}(\xi X^r)\), for \(\xi\) torsion and \(r\ge1\), has rotation stabilizer exactly \(\mu_r\) among roots of unity.
Indeed a stabilizing rotation has \(r\)-th power equal to a torsion quotient of two \(a^p\), and every \(r\)-th root of unity acts.

Let \(U,V\) be rational cyclotomic products, possibly constant, normalized at zero.
Take integers \(a,b,c\ge0\), \(p,q,r,s\ge1\), \(m>2\) and a nonreal root of unity \(\zeta\).
The three entries
\[
 A=X^aU(X)P_{[p]}(X^r),\qquad
 B'=X^bV(X)P_{[q]}(\zeta X^s),\qquad C'=X^c\Phi_m(X)                \tag{10}
\]
cannot span a pencil with no common nonconstant divisor.
Here \(\Phi_m\) is the monic polynomial of the primitive \(m\)-th roots of unity.
The formula for \(B'\) keeps \(V\) fixed under conjugation.

Suppose such a pencil exists.
The real entries \(A,C'\) are independent since \(A\) has a nontorsion root and every nonzero root of \(C'\) is torsion.
They span the pencil, which therefore contains the coefficientwise conjugate \(\overline{B'}\).
The nontorsion root sets of \(B'\) and \(\overline{B'}\) are disjoint, since a common root would give the quotient \(\zeta^2\ne1\) between two \(q\)-th powers of roots of \(P\).
They therefore give a basis.
Any common divisor of two independent members divides every member.
In particular \(X^bV\) divides both \(B'\) and \(\overline{B'}\), so \(b=0\) and \(V=1\).
Their span now lies in \(\mathbb C[X^s]\) and has degrees at most \(sd\).
Applied to \(A\), the stabilizer calculation gives \(s\mid r\) and the degree gives \(a+\deg U+rd\le sd\).
It follows that \(r=s\), \(a=0\) and \(U=1\).

The linear involution \(J(F)=X^{sd}F(1/X)\) sends \(B'\) to \(\zeta^d\overline{B'}\) by reciprocity and interchanges their two lines.
Its two eigenspaces in the pencil have dimension one each, and \(A\) spans the positive eigenspace.
Now \(J(C')\) shares the nonzero roots of \(C'\) since inversion preserves primitive order.
If \(J(C')\) and \(C'\) were independent, this shared root would be common to the pencil.
Thus \(J(C')\) is proportional to \(C'\), and independence from \(A\) forces \(J(C')=-C'\).
Evaluation at \(1\) would give \(C'(1)=0\), impossible for \(m>2\).

<a id="boundary"></a>
## The sign rotation and unbounded cyclotomic degree

Take the [quartic Salem example of C901 v208](Yin_C_G0901_v208.md#example)
\[
                     P_2=1-X-X^2-X^3+X^4 .
\]
Dividing by \(X^2\) gives \(y^2-y-3\) for \(y=X+X^{-1}\).
The two trace roots \((1\pm\sqrt{13})/2\) lie above two and in \((-2,2)\), respectively.
The discriminant \(y^2-4\) of \(X^2-yX+1\) is negative at the latter real place, so it is a nonsquare in the quadratic trace field.
This proves irreducibility of the quartic.
Its unique root of modulus greater than one is real and positive.
The fiber over any positive power of that root contains just that root, by equality of moduli in the fiber.
The fiber size is the extension degree over the field of the power by separability, so every positive power retains degree four, also for every conjugate.

For \(k\ge0\) put \(Z=X^{2^k}\).
The coefficient identity
\[
 \frac{P_2(Z)+P_2(-Z)}2=1-Z^2+Z^4=\Phi_{12\cdot2^k}(X)                \tag{11}
\]
holds since \(1-Z^2+Z^4=(1+Z^6)/(1+Z^2)=\Phi_{12}(Z)\).
For a root of unity of order \(h\) the condition \(h/\gcd(h,2^k)=12\) is equivalent to \(h=12\cdot2^k\), and the roots on both sides are simple.
The first two entries are coprime since their common root would give quotient \(-1\) between roots of \(P_2\).
They are distinct and normalized, and the third is coprime to both by (11).
Thus the sign rotation allows a single cyclotomic third entry of arbitrarily large degree.
Clearing \(1+Z^2\) in (11) puts this binomial in both moving entries even though their original torsion products are constant.
Taking the difference gives
\[
             \frac{P_2(-Z)-P_2(Z)}2=Z(1+Z^2).
\]
Here the third entry has initial order \(2^k\) and all three entries arise by the same power substitution.

For the [degree-ten Lehmer polynomial](Yin_C_G0226_v1.md#lehmer-joint-prime-control)
\[
 P_L=1+X-X^3-X^4-X^5-X^6-X^7+X^9+X^{10}
\]
the even part is \((1-X^4)(1-X^6)\).
The odd part is \(X(1-t-t^2-t^3+t^4)\) with \(t=X^2\).
The parenthesis is \(-1\) at \(t=1\), is \(3\) at \(t=-1\) and equals \(-t^2\) whenever \(t^3=1\).
Thus the two parts have no common root, which also proves coprimality of \(P_L(X)\) and \(P_L(-X)\).
Here \(P_L(1)=-1\) and the positive leading coefficient gives a root greater than one.

<a id="limits"></a>
## Scope of the finite list

Both examples have fixed positive input measure.
The quartic tests the rotation condition in (10), and the degree-ten example allows a product in the third entry.
The substitutions in (11) illustrate why (3) allows unbounded common powers.
The exclusion in (10) assumes the indicated forms after common division and does not address an independently rotated cofactor \(V(\zeta X)\).

Along shrinking records, the [surviving-root consequence of C995 v1](Yin_C_G0995_v1.md#polynomial) applies to normalized polynomials of bounded embedding average over the permitted fields.
Every surviving nontorsion root that is a radical of a record monomial up to torsion then eventually lies on an individual line.
The more general bound in C995 v1 for solvable extensions leaves the additional exception \((KB_0)^{\mathrm{sol}}\), where \(B_0\) denotes the field of the block action in that claim.
Even on individual lines, the weight estimate charges no measure for torsion roots and gives no bound (2) for arbitrary padding in two entries.
The proof gives a list in (3) depending on the record and supplies no uniform bound as \(d\) grows.
This leaves open the supply of a third line of small positive combined cost on shrinking records.

## Assessment history

### Decision finitely-many-templates

| Field | Value |
| --- | --- |
| date | 2026-12-30T10:17 |
| status | proved |
| reason | I adopt (1) through (3), the sparse torsion argument, the separate rotation result and examples after R2849. I checked the relation after clearing shared torsion factors, stationarity of individual roots after rotation, descent of the common substitution, and the two different pairs allowed in the hypotheses. The list depends on the fixed record and on the two signed binomial presentations. Arbitrary torsion factors in the third entry are allowed. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C995 v2](#statement) | Finiteness on a fixed record after a common rotation and substitution, with a separate nonreal rotation exclusion. |
| argument | [Individual orbits](#orbits) | Finite choices of the original polynomials before substitution. |
| argument | [Torsion roots](#grids) | Complex coefficients and multiple roots via rational minors. |
| argument | [Three products](#clearing) | Simultaneous clearing of signed binomials. |
| argument | [Moving parameters](#deformation) | Comparison at two different labels. |
| argument | [Moving torsion factors](#torsion) | Multiplicities after subtracting the common speed. |
| argument | [Exponents](#exponents) | Rank of the coincidence equations and common dilation. |
| argument | [Torsion phases](#phases) | Order bounds via vanishing subsums over a fixed field. |
| argument | [Normalization](#descent) | Descent under common substitutions and the unchanged measures. |
| argument | [Nonreal rotation](#rotation) | Involutions of a pencil with one cyclotomic member. |
| argument | [Boundary cases](#boundary) | Actual reciprocal examples. |
| argument | [Scope](#limits) | Dependence on the record and on two torsion presentations. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#statement) | Relative fields and exceptional roots. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#actions) | Supported actions. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#scale) | Divisibility and costs on the individual lines. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#powers) | Relative degrees of radicals. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#cost) | Orbit cost at the embeddings. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#classes) | Fixed classes under the supported permutations. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#polynomial) | Normalization and surviving roots. |
| dependency | [C901 v84](Yin_C_G0901_v84.md#modules) | Independence on sufficiently few labels. |
| dependency | [C345 v204](Yin_C_G0345_v204.md#orders) | Rational minimal subsums. |
| dependency | [C345 v330](Yin_C_G0345_v330.md#multiplicity) | Multiplicity bound for sparse inputs. |
| dependency | [C904 v271](Yin_C_G0904_v271.md#statement) | Bounded relative degrees for phase ratios. |
| dependency | [C904 v271](Yin_C_G0904_v271.md#descent) | Passage to the field of the ratios. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree and root restrictions. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height. |
| support | [C345 v330](Yin_C_G0345_v330.md#cosets) | Earlier torsion-grid proof. |
| support | [R2177](../audits/reviews/Yin_R_G2177_v1.md#finding) | Prior review of relative order bounds. |
| support | [C901 v208](Yin_C_G0901_v208.md#example) | Quartic example. |
| support | [C226 v1](Yin_C_G0226_v1.md#lehmer-joint-prime-control) | Degree-ten input. |
| review | [R2849](../audits/reviews/Yin_R_G2849_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-finitely-many-templates)
