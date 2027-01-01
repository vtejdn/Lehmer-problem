---
author: Yin
---

# Algebraically integral products through nearly the degree with a nonintegral coefficient

<a id="origin"></a>
## An exact test in addition to the size inequalities

I developed this construction for Sheng Yin on 1 January 2027 UTC in [S103](../strategies/Yin_S_G0103.md#arithmetic) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
[C1038 v3](Yin_C_G1038_v3.md#statement) achieves the size inequalities with a growing integral prefix, but even the product at one fails the integral test.
The [ramification construction of C910 v22](Yin_C_G0910_v22.md#ramification) keeps primitive readings integral without controlling the orbit at infinity.
Here one can impose exact integrality of products for monomials of every support while preserving all the size inequalities on a single orbit at one real embedding.
We allow a varying base field.
The distinction between algebraic integers there and rational integers is essential.

<a id="statement"></a>
## One orbit at a specified embedding

Use [natural logarithms and the one variable measure](Yin_C_G1036_v9.md#statement)
\[
                 m\left(c\prod_i(X-z_i)\right)
                   =\log|c|+\sum_i\log\max(1,|z_i|),\qquad c\ne0
\]
with multiplicities at the embedding under consideration.
Fix \(0<\mu<1/10\) and \(0<\xi<1/4\).
For every sufficiently large even \(d=2s\) put
\[
           L=\lfloor d^{1/2-\xi}\rfloor,\qquad
           H=\lfloor d(1-40/\log d)\rfloor .
\]
Choose any integer \(Z\ge2H\).

There is a number field \(K\subset\mathbb R\) and a monic reciprocal polynomial
\[
                   P=X^s F(X+X^{-1})\in K[X],\qquad\deg P=d
\]
with the following simultaneous properties.

1. The first \(L\) coefficients after the leading coefficient and their reciprocal partners are rational integers.
   Some coefficient is nonintegral at the unique place of \(K\) above two, with no denominator elsewhere.
   The ramification index at that place can be taken arbitrarily large.
2. The roots are \(s\) distinct inverse pairs with one exterior root \(e^\nu\), \(|\nu-\mu|<1/d\), and all other pairs on the unit circle.
   The Galois group \(G\) of the splitting field over \(K\) acts by all signed permutations of the pairs.
   Thus \(P\) is irreducible over \(K\), powers with nonzero integer exponent preserve the degree of each root over \(K\), and no nontrivial monomial on representatives \(x_1,\ldots,x_s\) is torsion.
3. For any \(0\ne a\in\mathbb Z^s\), put \(A=\|a\|_\infty\), \(Y=\prod_i x_i^{a_i}\).
   For \(j\ge1\) write \(j_o\) for its odd part and use the [cyclotomic conventions of C1038 v1](Yin_C_G1038_v1.md#statement).
   The relative products satisfy
   \[
     \boxed{\quad
       \prod_{\sigma\in G}\Phi_j(\sigma Y)\in\mathcal O_K
              \quad\text{if}\quad j_o A\le H,\quad jA\le Z .
          \quad}                                                     \tag{1}
   \]
   Each such product has strictly positive valuation above two.
   Replacing the list by distinct conjugates of \(Y\) over \(K\) gives the same conclusions.
4. At the specified embedding of \(K\), for **all** \(j\ge1\) and nonzero \(a\), without an upper bound on the exponents,
   \[
          \mathbb E_{\sigma\in G}\log|\Phi_j(\sigma Y)|
                 \ \ge\ \frac{\nu\varphi(j)}{64d}\sum_i|a_i| .        \tag{2}
   \]
   For the full set of roots \(\Omega\), with \(u,w\ge1\) integers and \(M=\max(u,w)\), write
   \[
     W_j(u)=\sum_{x\in\Omega}\log|\Phi_j(x^u)|,\qquad
     B_j(u,w)=\frac1d
       \sum_{\substack{x,y\in\Omega\\ y\notin\{x,x^{-1}\}}}
                                      \log|\Phi_j(x^u,y^w)|.
   \]
   Then for all \(j,u,w\ge1\),
   \[
    W_j(u)\ge\mu u\varphi(j)/8,\qquad B_j(u,w)\ge\mu M\varphi(j)/8,
    \qquad B_1(u,w)\ge\log M+\mu M/32\quad(u\ne w).                  \tag{3}
   \]
   In particular the numerical discriminant and mixed resultant comparisons in [C1038 v1, (1) through (3)](Yin_C_G1038_v1.md#statement) hold.

In (1), taking \(Z=2H\) already includes \(\Phi_j\) and \(\Phi_{2j}\) whenever \(j A\le H\).
In particular both complete binomial readings at each \(1\le j\le H\) are algebraic integers.
For individual roots alone, the [primitive tests in C910 v22, (4)](Yin_C_G0910_v22.md#statement) force integral coefficients at length \(2(s-L)-1\) even for a single sign.
Thus the leading asymptotic constant in the length \(H\) cannot increase.
We make no claim of an optimal error term.

<a id="labels"></a>
## Preparing the residues of the unit roots

Put \(r\) equal to the smallest power of two greater than \(L\), so \(r\ge4\) for large \(d\) and \(r=O(L)\).
There will be \(r\) pairs with nonzero valuations above two, and \(s-r\) pairs of units.
First choose the target residues for the units in an algebraic closure of \(\mathbb F_2\).
A label denotes one unordered pair, with a choice of one representative.
For an odd order \(t\), a primitive element of that order exists by the [finite field facts of Mil22](../audits/literature/Mil22/readme.md#finite-fields), since \(2^f\equiv1\bmod t\) for some \(f\).
Let
\[
                     Q=\lfloor H/\log^6 H\rfloor .
\]

Start with one label of each odd order \(t\le H\), including one.
Make the following choices and additions.

* For each prime \(p>Q\) through \(H\), group the labels for \(t=pu\), \(u\) odd.
  Here \(p^2>H\), \(u\le H/Q<Q\) and different groups are disjoint.
  Choose the same primitive \(p\)-th root as the \(p\)-part of all these representatives, multiplying it by an element of order \(u\).
  Add one or two further copies of the pure order \(p\) label to make the group size even with at least two pure labels.
* For every odd \(t\le H\) divisible by a prime power \(p^b>Q\), \(b\ge2\), add a second label with the same representative of order \(t\).
  These orders are outside the preceding groups since \(Q^2>H\) and the large primes have no square through \(H\).
  Count each \(t\) here just once.
* For each odd prime \(p\le Q\) take the largest \(q=p^b\le Q\), fix a primitive \(\eta_q\) of order \(q\), and add the labels
  \[
               \eta_q^{2^i},\qquad 0\le i<\lceil\log_2 q\rceil .
  \]
  They will allow changes to the component of order dividing \(q\) without changing the others.

The first addition costs at most \(8H/\log H\) labels for large \(H\).
Indeed the [elementary prime bounds in C910 v18](Yin_C_G0910_v18.md#small) give
\(\sum_{p\le H}\log p\le2H\log2+O(\log^2(2H))\).
Counting those above \(\sqrt H\) with weight at least \(\tfrac12\log H\) gives at most \(4H/\log H\) primes in total for large \(H\).
Moreover the **total size** of all groups with \(p>Q\), including initial labels, is \(o(H)\).
On each successive interval \((V,2V]\) from \(Q\) to \(H\), the sum of \(1/p\) is \(O(1/\log Q)\) by the same prime bound.
There are \(O(\log\log H)\) intervals, and each prime has at most \(H/p\) initial labels.
The second addition costs \(O(\sqrt H\log H\cdot H/Q)=o(H/\log H)\), counting all possible bases and powers.
The third costs \(O(Q\log H)=o(H/\log H)\).

Reserve \(7L\) more labels for the leading coefficients.
Fill every remaining position among the \(s-r\) with a representative equal to one, and call their number \(D\).
Since
\[
      s-\lceil H/2\rceil=(20+o(1))H/\log H,\qquad
      L+r=o(H/\log H),
\]
we have \(D\ge10H/\log H\) eventually.

<a id="prefix"></a>
## Seven labels for each coefficient to be adjusted

Take a finite field \(\mathbb F_{2^f}\) containing all the elements chosen so far, with \(f\ge2\).
A representative \(z\) gives the trace label \(z+z^{-1}\).
We arrange that the monic polynomial \(\bar H_0\) on the \(s-r\) trace labels has its first \(L\) coefficients after the leading one equal to zero.

For a monic polynomial \(U\) of degree \(L\) over this field let \(U^{[2]}\) be the polynomial obtained by squaring its coefficients.
Use the factor
\[
                            U^6 U^{[2]}
\]
for the reserved positions in \(\bar H_0\).
Indeed if \(U=Y^L+\sum_{j=1}^L b_jY^{L-j}\), the coefficient at distance \(j\le L\) from the top of the combined product is \(b_j^2\) plus an expression in earlier \(b_i\) and the already fixed coefficients.
The term linear in \(b_j\) from \(U^6\) has multiplier six, hence vanishes.
The square map is bijective, so these equations have a solution.
For each trace root \(z+z^{-1}\) of \(U\), counted with multiplicity over the algebraic closure, use six copies of \(z\) and one of \(z^2\).
Their trace polynomial is the indicated factor, including at the trace zero.

<a id="balance"></a>
## Assignments with a prescribed odd order

Here is the finite assignment needed for (1).
Start with the \(s\) exponents \(|a_i|\) in \([0,A]\), \(1\le A\le H\), and suppose \(j_o A\le H\).
We assign them in some order with independent signs to the labels.
On the \(r\) nonunit labels the signed sum will be zero.
On the \(s-r\) unit labels the product in the residue field will have order exactly \(j_o\).
We will keep track of the relations used, since their precision in characteristic zero matters.

**Producing the required order.**
For \(j_o=1\) set aside no entries.
For \(j_o>1\), we have \(A\le H/3<s\).
Take a repeated positive entry \(b\) if there is one, otherwise take any positive entry \(b\), in which case a zero is available.
Use the initial label of odd order \(t=j_o b_o\le H\), where \(b_o\) is the odd part of \(b\).
Raising its representative to \(b\) gives exact order \(j_o\).
If this label is outside both the groups for \(p>Q\) and the duplicated orders involving higher prime powers, use just this entry.
For a duplicated order use its two copies with \(b,b\) or \(b,0\), with positive signs.
Doubling the exponent leaves the odd order unchanged.
In a group with \(t=pu\), use this label and a distinct pure \(p\) label with \(b,b\) or \(b,0\), with positive signs.
The order of the \(p\)-component is unchanged, and the component of order dividing \(u\) is unchanged as well.
In every case the chosen contribution has order \(j_o\), and each group and each duplicated order still to be filled has even size.

**Equal differences.**
On the \(r\) nonunit labels use blocks of four exponents with signs giving sum zero.
For each of the \(L\) blocks of seven prescribe a relation
\[
                       a'+b'-2e'-c'+d'-f'+g'=0,                    \tag{4}
\]
placing \(e'\) at the squared representative and the six other entries at the common representative.
This makes each unit block contribute one.
Here primes on letters simply name the chosen entries.
All these choices can be made successively since at each step there are \(s-o(s)\) entries left.
If a value occurs at least seven times it supplies either relation.
Otherwise there are \(\gg s\) distinct values.
Among the ordered pairs of distinct values call a difference frequent if it occurs at least twenty times.
All but \(O(H)\) pairs give frequent differences as there are at most \(2H+1\) differences.
A frequent difference has two disjoint representations, giving a block of four.
For (4) choose distinct \(a',b',e'\) so that both \(a'-e'\) and \(b'-e'\) are frequent.
Such an \(e'\) exists by counting the \(\gg s^2\) frequent pairs.
Choose further representations \(c'-d'=a'-e'\) and \(f'-g'=b'-e'\) with all seven values distinct.
Each forbidden value discards at most two ordered pairs for a fixed difference.
This proves (4).

**The duplicated orders.**
For every remaining duplicated order involving \(p^b>Q\), \(b\ge2\), assign two entries equal up to sign modulo \(t\), choosing signs so that the sum is zero modulo \(t\).
There are at most \((t+1)/2\) classes up to sign.
The number of entries used through this step is \(o(H/\log H)\), whereas \(s-H/2=(20+o(1))H/\log H\).
Hence there are always two such entries.

<a id="corrections"></a>
## Choosing the signs for each residual prime

The remaining labels include those added for small prime powers and the \(D\) labels reserved at one.
Put \(\tau=\lfloor H/\log^3 H\rfloor\).
On the remaining entries perform the following removal, keeping their original values for the final assignment.
If there is a nonzero entry, let \(g\) be the greatest common divisor of the current list and divide all entries temporarily by \(g\).
If some odd prime \(p\le Q\) has fewer than \(\tau\) resulting entries prime to \(p\), place those original entries at unused labels reserved at one and repeat.
Each step either leaves all entries zero or increases the greatest common divisor by a factor at least two, since every retained original entry is divisible by \(pg\).
Thus at most \(1+\log_2 H\) steps occur, using \(O(\tau\log H)=o(H/\log H)\) labels.
If all remaining entries are zero we are done, since all contributions after the initial choice should have product one.
Otherwise fix the last \(g\) and call the entries divided by \(g\) the normalized entries.
It suffices to realize product one for these normalized entries, as we can raise the result to \(g\).

For every odd prime \(p\le Q\) and its largest power \(q\le Q\), select \(\lceil\log_2 q\rceil\) unused normalized entries prime to \(p\) that are all equal modulo \(q\).
Assign them to the added labels \(\eta_q^{2^i}\), postponing their signs.
At least \(\tau\) entries were available for each prime after removal, and \(O(Q\log H)=o(\tau)\) selections in total are needed.
Since \(\tau/(2q)\gg\log^3 H\), the choice is possible by the pigeonhole principle.

Now take the groups for \(p>Q\) in descending order of \(p\), ignoring the two positions already filled if an initial choice used the group.
Within each remaining group form pairs of unused normalized entries equal up to sign modulo \(p\), choosing signs to kill the \(p\)-component.
For \(p>H/3\), only two pure positions occur per group, so even after all groups in this range at most \(8H/\log H+o(H/\log H)\) entries have been used.
There are still more than \((p+1)/2\) available at each choice.
For \(Q<p\le H/3\) the total number used remains \(o(H)\) throughout this step, which also suffices.

Fill the remaining unassigned positions arbitrarily and with arbitrary signs.
Excluding the initial choice and the completed blocks before removal, every residual component of the normalized product now has order dividing the corresponding \(q\) for some odd prime \(p\le Q\).
Indeed the large primes were canceled, the other factors \(u\) in their groups are at most \(Q\), and every higher prime power above \(Q\) was treated by duplication.
For a fixed \(q\) the entries with postponed signs give any desired power of \(\eta_q\).
If their common residue is \(b\), invertible modulo \(q\), their possible signed sums with the label weights are
\[
             b\big(2i-(2^l-1)\big),\qquad 0\le i<2^l,\quad
                               l=\lceil\log_2 q\rceil .
\]
They cover every residue since \(q\) is odd.
The components for distinct primes can be treated separately, using the decomposition of a root of unity into factors of relatively prime orders by the Chinese remainder theorem.
Choose these signs to give normalized product one, and then restore \(g\).
This completes the assignment.

<a id="field"></a>
## A number field with one place above two and four specified residue fields

Use [C1038 v3](Yin_C_G1038_v3.md#statement) with its \(p=3,m_0=2\), the same \(d,\xi,\mu\), and reduction \(X^s(X+X^{-1})^s\) modulo two.
Call the resulting rational polynomial \(P_*=X^s F_*(X+X^{-1})\).
Use the [four auxiliary primes](Yin_C_G1038_v3.md#local) \(q_1,\ldots,q_4\) and squarefree reductions in that construction.
The first \(L\) coefficients after the leading one of \(F_*\) are even rational integers by the triangular change of coordinates.
We shall keep these coefficients and the four reductions exactly, and approximate all free coefficients at one real embedding.

Write \(v(2)=1\) at any place above two, with \(v(0)=+\infty\).
Use the [local degree sum in C1036 v7](Yin_C_G1036_v7.md#places) and [extension of finite places](../audits/literature/The26b/Yin_U002.md#the26b-u002).
As in [C910 v22](Yin_C_G0910_v22.md#ramification) let \(K_0=\mathbb Q(\theta)\subset\mathbb R\) be obtained by lifting a monic irreducible of degree \(f\) over \(\mathbb F_2\) to a monic integer polynomial with negative constant coefficient.
Also require the lift to agree with \(X^f+X\) modulo every \(q_i\).
This is possible by simultaneous congruences and subtracting a sufficiently large multiple of \(2\prod_i q_i\) from the constant term.
Use the real root given by the sign change on the positive axis.
The field has degree \(f\) with one place above two, of residue degree \(f\).

Put
\[
             c_*=\min\{1/r,\,1/(2fs^2),\,1/Z\},
       \qquad e>\max\{2,\,2^s s!\,Z/c_*\}
\]
with \(e\) an integer.
Choose nonnegative even integers \(c,b\) with \(c+b>1\) and
\[
                         c\equiv-e,\quad b\equiv e+1\pmod{q_i}
                                 \quad(1\le i\le4).
\]
Take \(0<\varpi<1\) a real zero of \(X^e+cX^2+bX-2\), which exists by the signs at zero and one.
The [ramification argument of C910 v22](Yin_C_G0910_v22.md#ramification) gives \(K=K_0(\varpi)\) of degree \(ef\), with one place above two, of ramification index \(e\) and residue degree \(f\), and \(v(\varpi)=1/e\).
The element \(\varpi\) is a unit at every other finite place.
For every \(q_i\), the two defining polynomials have simple roots at zero and one respectively modulo \(q_i\), since the derivative of the second polynomial at one is \(e+2c+b\equiv1\).
The [successive digit argument in C910 v18](Yin_C_G0910_v18.md#local) lifts these roots into \(\mathbb Q_{q_i}\), each correction being unique modulo \(q_i\) because the first derivative is a unit.
The full degrees in the two steps of the tower give embeddings of \(K\) into those local fields by these choices of roots.
Use the resulting places with residue fields \(\mathbb F_{q_i}\).

<a id="approximation"></a>
## The free coefficients and the signed action

Lift \(\bar H_0\) to a monic \(H_0\in\mathcal O_{K_0}[Y]\) of degree \(s-r\) with the first \(L\) coefficients after the leading one equal to those of \(F_*\).
This is possible by the [zero coefficients modulo two](#prefix).
Use
\[
           F(Y)=(Y^r-\varpi^{-1})H_0(Y)+2V(Y),
              \qquad V\in\mathcal O_K[Y],\quad \deg V<s-L .        \tag{5}
\]
The prefix is fixed since \(r>L\), and \(\varpi F\) reduces to \(-\bar H_0\) above two, so there is a denominator.
The change between \(F\) and \(P\) preserves the prefix condition and nonintegrality by [triangularity](Yin_C_G1038_v3.md#local).
There are no other denominator primes.

Choose an integer polynomial \(V_0\) of degree less than \(s-L\) by simultaneous congruences so that (5) agrees with \(F_*\) at the specified places over the \(q_i\) after reduction.
This is possible since the prefix already agrees, two is invertible there, and the residue fields are the prime fields.
Now take
\[
              V=V_0+\left(\prod_i q_i\right)\varpi^T N_T
\]
for a positive integer \(T\to\infty\), with \(N_T\in\mathbb Z[Y]\) of degree less than \(s-L\).
Choose each free coefficient of \(N_T\) by nearest integer approximation to the value making the corresponding coefficient of \(F\) equal to that of \(F_*\).
All parameters except \(T\) are now fixed.
The error is \(O(\varpi^T)\) per coefficient at the chosen real embedding, and \(\log(2+\max_i |[Y^i]N_T|)=O(T)\).

The roots of \(F_*\) are simple, real and different from \(\pm2\).
Consequently the roots of \(F\) are real with changes \(O(\varpi^T)\) for large \(T\).
Indeed the original polynomial has opposite signs and magnitude exceeding the error on the two sides of each root at distance \(C\varpi^T\) for sufficiently large fixed \(C\), by the nonzero derivative.
Inversion of the trace map gives the same order of change in the circle angles and exterior logarithm, preserving the root pattern and \(|\nu-\mu|<1/d\).
The group over \(K\) has the [full signed action by the four reductions](Yin_C_G1038_v3.md#mesh).
Specifically the [residue automorphism lift](../audits/literature/The26b/Yin_U001.md#the26b-u001) applies to the splitting field over \(K\) at each selected place.
The simple reduced roots determine the permutations, with Frobenius raising residues to \(q_i\) since the base residue field has degree one.
The first three primes give transitivity, a cycle on all but one pair, and a power acting as a single transposition on pairs.
These give double transitivity and then all transpositions.
The fourth gives an independent inversion by the odd power specified in that construction.
Conjugation supplies all individual inversions.
This applies also to the rational center over \(\mathbb Q\).
A torsion monomial divided by its image under one inversion at a nonzero exponent would force a representative to be torsion, impossible by transitivity and the exterior root.
Two distinct roots cannot have equal powers with the same nonzero exponent, giving the asserted degrees.
This proves the first two properties.

<a id="valuations"></a>
## Precision at the nonunit and unit labels

Extend the place above two to the splitting field and to any further algebraic numbers used in the comparison.
For a root \(y\) of \(F\) with \(v(y)<0\), monicity and integrality of \(H_0\) give \(v(H_0(y))=(s-r)v(y)\).
Thus (5) gives
\[
           v(y^r-\varpi^{-1})\ge1+(r-L-1)v(y).
\]
If \(rv(y)\ne-1/e\), the left side equals \(\min(rv(y),-1/e)\), strictly smaller than the right side.
Hence
\[
             v(y)=-1/(er),\qquad v(\varpi y^r-1)\ge1 .                \tag{6}
\]
To count such roots replace every factor \(Y-y\) for them by \(1-Y/y\).
This gives a scalar multiple of \(F\) with minimum coefficient valuation zero.
It reduces to the monic product on the integral trace roots.
The reduction of \(\varpi F\) in (5) must be a nonzero scalar multiple of that product.
Consequently exactly \(r\) roots have negative valuation, and the reductions of the integral trace roots, with multiplicity, are the roots of \(\bar H_0\).

For each negative trace choose the representative \(x\) of negative valuation in the pair.
It has \(v(x)=v(y)\).
For two such traces \(y,y'\), (6) gives \(v((y/y')^r-1)\ge1\).
Their ratio reduces to one since \(r\) is a power of two.
If \(0<v(y/y'-1)<1/r\), the highest term of the binomial expansion around one has valuation less than one while all other nonconstant terms have valuation at least one.
Thus \(v(y/y'-1)\ge1/r\).
The identity
\[
              y-y'=(x-x')(1-1/(xx'))
\]
gives \(v(x/x'-1)\ge1/r\).
The zero signed sum on these labels therefore makes their product differ from one by an element of valuation at least \(1/r\), by dividing all representatives by the same one before exponentiation.

For an integral trace \(y\), \(v(H_0(y))\ge1+1/e\) by (5), and both members of the inverse pair are units.
Choose representatives to match the assigned residues \(z\), possible even at the repeated trace zero where both reduce to one.
Let \(\zeta_z\) be the unique root of unity of odd order reducing to \(z\).
Existence and uniqueness follow from the [separable reduction for odd orders](Yin_C_G0910_v22.md#nodes), using a common odd multiple for uniqueness.
In particular \(z\mapsto\zeta_z\) is multiplicative.

We claim
\[
                       v(x/\zeta_z-1)\ge1/(2fs^2).                 \tag{7}
\]
Indeed \(z\) has degree at most \(2s\) over the residue field of \(K_0\), since its trace satisfies \(\bar H_0\).
Lift its monic minimal polynomial to \(\mathcal O_{K_0}\) and choose a root \(w\) reducing to \(z\), possible by reducing the linear factorization.
For \(z=1\) take \(w=1\).
The field \(K_0(w)\) has degree at most \(2fs\) over the rationals, so every strictly positive valuation there is at least \(1/(2fs)\).
Applying this to \(w^t-1\) for \(t\) the odd order of \(z\) gives \(v(w-\zeta_z)\ge1/(2fs)\), since all other factors are units.

Put \(u=w+w^{-1}\) and let \(m\) be the multiplicity of \(\bar u\) in \(\bar H_0\).
In the expansion of \(H_0\) around \(u\) the coefficient at index \(m\) is a unit, those below have valuation at least \(1/(2fs)\) and the higher ones are integral at this place.
If \(0<v(y-u)<1/(2fs^2)\), the term of index \(m\) has unique least valuation, less than one.
This contradicts \(v(H_0(y))\ge1+1/e\).
For \(z\ne1\) we get (7) by \(y-u=(x-w)(1-1/(xw))\) since \(z^2\ne1\).
At \(z=1\) use \(u=2\) in \(K_0\), where strictly positive valuations are at least one.
The same expansion gives \(v(y-2)\ge1/s\), so \(y-2=(x-1)^2/x\) proves (7) here as well.

<a id="products"></a>
## The relative product

Conditions (6) and (7) apply simultaneously at the fixed place.
If \(v(u-1)\ge c>0\), then the same holds for any integer power of \(u\), using the finite geometric sum and inversion of a unit.
Thus [the assignment](#balance) with its [prime corrections](#corrections) and the full signed action give some \(\sigma\in G\) for which \(\sigma Y\) differs from a primitive \(j_o\)-th root by an element of valuation at least \(c_*\).
Multiplying that root by a primitive root of order \(j/j_o\) gives a primitive \(j\)-th root still within that precision.
Indeed for \(j/j_o=2^k>1\) the distance from that last multiplier to one has valuation \(1/2^{k-1}\ge1/Z\) by the [binomial calculation of C910 v18](Yin_C_G0910_v18.md#unbounded).
Hence \(v(\Phi_j(\sigma Y))\ge c_*\), all other linear factors at this unit having nonnegative valuation.

At every other assignment \(v(\sigma Y)\ge-A/e\) by the number and order of the nonunit labels.
Therefore \(v(\Phi_j(\sigma Y))\ge-\varphi(j)A/e\ge-Z/e\) for every factor of (1).
The product has valuation at least \(c_*-2^s s! Z/e>0\) and belongs to \(K\) by invariance under the [splitting field group](../audits/literature/Mil22/readme.md#finite-splitting-field).
At finite places away from two every root is a unit by monicity and the constant term.
There is just one place above two in \(K\), proving (1).
All distinct images of \(Y\) have the same repetition count by the cosets of the stabilizer, so the same integrality and positive valuation hold on removing repetitions.

For one nonzero entry the product runs through each root with the same multiplicity.
For two entries it runs through every ordered pair from distinct inverse pairs with the same multiplicity.
In the latter case the factor removed from \(\Phi_j(x^u,y^w)\) to form \(\Phi_j(x^u/y^w)\) is \(y^{w\varphi(j)}\), with total product one by inversion.
Thus both the single and paired products underlying \(W_j,B_j\) are integral under the respective bounds of (1).
The complete binomial readings follow by multiplying the [primitive factors for the two signs](Yin_C_G0910_v22.md#complete).

<a id="transfer"></a>
## Uniform control at the chosen real embedding

For \(T\to\infty\) keep \(d,K,\mu,\xi,Z\) and all preceding choices fixed.
All implied constants in this section may depend on them.
The [absolute logarithmic heights](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) of the roots of \(P\) are \(O(T)\).
In fact at every embedding of \(K\) the coefficients have absolute values at most \(\exp(O(T))\) by (5) and the bound on \(N_T\).
For a root of modulus greater than one the monic equation bounds its modulus by the sum of absolute values of the lower coefficients.
At finite places (6) and integrality away from two give a bounded contribution by the [height normalization](Yin_C_G1036_v7.md#places).
The degrees in a common splitting field are bounded by \([K:\mathbb Q]d!\).

We compare every signed assignment with the corresponding assignment at \(P_*\).
Write \(Y'\) for the value of the monomial in one assignment on the varying polynomial, and put \(R=jA\).
For \(l\mid j\), if the exterior pair has nonzero exponent in this assignment, then
\[
             \log|1-(Y')^l|= l\log^+|Y'|+O_\mu(1)
\]
by factoring out the larger modulus and using \(\nu>\mu/2\).
Here \(\log^+ t=\max(0,\log t)\).
In the other case \(|Y'|=1\) and
\[
                \left|\log|1-(Y')^l|\right|
                                  \ll T^{s+1}\log(2R).             \tag{8}
\]
To see this take the sum of the principal logarithms of the circle representatives with their signed integer exponents multiplied by \(l\).
Subtract \(2k\log(-1)\), with \(\log(-1)=i\pi\), so the imaginary part lies in \([-\pi,\pi]\).
The form is nonzero by the absence of torsion, and the coefficients are \(O_d(R)\).
Apply the [Baker–Wüstholz bound](../audits/literature/Wus02/Yin_U001.md#logarithmic-form) at the inspected statement and normalization scope, with at most \(s+1\) logarithms of numbers different from zero and one, bounded degrees, modified heights \(O(T)\) and modified coefficient height \(O(\log(2R))\).
The distance of the exponential from one is at least \(2/\pi\) times the absolute value of this form.
The upper bound two for that distance completes (8).
The same argument at the fixed center gives (8) with \(T=1\).

By the [primitive divisor expansion](Yin_C_G1038_v1.md#inversion), obtained by inverting the factorization of \(X^j-1\), we have uniformly
\[
       \log|\Phi_j(Y')|
          =\varphi(j)\log^+|Y'|
               +O\big(\tau(j)T^{s+1}\log(2R)\big),                 \tag{9}
\]
where \(\tau(j)\) here denotes the divisor count.
Indeed the leading coefficient of \(\log^+|Y'|\) is \(\sum_{l\mid j}\mu_{\rm M}(j/l)l=\varphi(j)\) by counting residues coprime to \(j\), with \(\mu_{\rm M}\) the Möbius function.
For \(R>T^{4(s+3)}\), the error is \(o(A\varphi(j))\) uniformly as \(T\to\infty\).
Use \(\varphi(j)\ge j/\tau(j)\) from the product formulas and \(\tau(j)\ll j^{1/100}\).
For the latter bound, \(b+1\le p^{b/100}\) for all \(b\ge1\) at primes \(p\ge2^{100}\), and at each of the finitely many remaining primes the ratio is bounded in \(b\).
The relative error is therefore \(O(T^{s+1}\log(2R)/R^{98/100})\).

Averaging \(\log^+|Y'|\) over all assignments gives exactly \((\nu/d)\sum_i|a_i|\), since the exterior label receives a uniform coordinate and either orientation.
This gives (2) for the large range.
The single and paired cases give
\[
        W_j(u)=(\nu+o(1))u\varphi(j),\qquad
        B_j(u,w)=\big((1-1/s)\nu+o(1)\big)(u+w)\varphi(j)
\]
on \(ju>T^{4(s+3)}\) and \(jM>T^{4(s+3)}\) respectively.
Indeed the means are multiplied by \(d\) and \(d-2\), respectively, with the homogeneous factor having zero mean logarithm.
This proves (3) there, using \(\log M=o(M)\) for \(j=1\) as \(M\to\infty\).

For \(R\le T^{4(s+3)}\) the change in the logarithm on the left of (9) from the fixed center is \(o(1)\) uniformly.
For a circle value use the divisor expansion, (8) at the center giving a lower bound \((2R)^{-C}\) on each distance for a fixed \(C\).
The change of the argument of the exponential is \(O(R\varpi^T)\).
Thus the change in each logarithm of a distance is \(O(R(2R)^C\varpi^T)\).
For a nonzero exterior exponent first remove the leading modulus.
The change in its logarithm is \(O(R\varpi^T)\), and the residual distance is bounded below by \(1-e^{-\mu/2}\) with change \(O(R\varpi^T)\).
The at most \(j\le R\) terms still give \(o(1)\).
The original [C1038 v3 bounds (2) and (3)](Yin_C_G1038_v3.md#statement) have a fixed margin for the desired inequalities at fixed \(d,\mu\), since the exponent sum is at least one, \(\varphi(j)\ge1\) and \(\nu\) tends to the positive exterior logarithm of the center.
The mean there equals the signed permutation mean by the full action and equal repetition counts.
This proves (2) and (3) simultaneously for all remaining choices when \(T\) is sufficiently large.
The claimed numerical consequences use the same addition of the equal and inverse pairs as in [C1038 v1](Yin_C_G1038_v1.md#inversion).

<a id="limits"></a>
## Which conditions are still missing?

The norm in (1) is relative to \(K\).
The estimates in (2) and (3) concern the orbit above just one real embedding.
They do not control the corresponding sizes at other embeddings, give rational integers as the values in (1), or bound the cost of clearing denominators in a primitive integer polynomial.
At this embedding \(m(P)=\nu\), which can tend to zero by choosing \(\mu\) first and then sufficiently large even degrees.
The nonintegral coefficient and varying field prevent these examples from settling the question for integer polynomials.

## Assessment history

### Decision relative-products-at-nearly-full-length

| Field | Value |
| --- | --- |
| date | 2027-01-01T20:57 |
| status | proved |
| reason | I accept (1) through (3) and their joint quantifiers after R3454 and R3455. Isolating the large prime components and reserving binary powers at the small ones leaves room for the prefix equations, even after removing rare exponents. The signed sum relation for seven entries permits a triangular adjustment without altering the finite product. The common precision at the unique place above two dominates the sum of all possible losses once the ramification index is chosen. The four degree-one places give the full group over the base field. The short and long ranges in the logarithmic comparison meet because the degree is fixed before the final approximation parameter grows. The statement retains the recorded logarithm theorem scope. The products are relative and the size bounds concern a single real embedding of a varying field. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1038 v4](#statement) | Relative integrality for every monomial support through nearly the degree alongside unbounded numerical comparisons and a growing prefix of rational integers. |
| argument | [Orders](#labels) | Label count and the three types of additions. |
| argument | [Leading block](#prefix) | Triangular correction in characteristic two. |
| argument | [Exponents](#balance) | Prescribed odd order and equal differences. |
| argument | [Prime powers](#corrections) | Removal, signs and correction of residual components. |
| argument | [Places](#field) | Ramification and auxiliary residue fields. |
| argument | [Real embedding](#approximation) | Signed group, sharp prefix and roots. |
| argument | [Precision](#valuations) | Uniform distances in the local field. |
| argument | [Integral norms](#products) | Positive valuation of one factor pays the total losses. |
| argument | [Size bounds](#transfer) | Simultaneous estimates on every support and order. |
| argument | [Scope](#limits) | Remaining arithmetic conditions. |
| dependency | [C1038 v3](Yin_C_G1038_v3.md#statement) | Rational center and logarithmic margins. |
| dependency | [C910 v22](Yin_C_G0910_v22.md#ramification) | A single ramified denominator. |
| dependency | [C1036 v9](Yin_C_G1036_v9.md#statement) | One-variable normalization. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#statement) | Cyclotomic products and numerical consequences. |
| dependency | [C910 v22](Yin_C_G0910_v22.md#statement) | Leading constant in the single-root comparison. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-fields) | Finite field groups. |
| dependency | [C910 v18](Yin_C_G0910_v18.md#small) | Upper bound for primes. |
| dependency | [C1038 v3](Yin_C_G1038_v3.md#local) | Four auxiliary reductions. |
| dependency | [C1036 v7](Yin_C_G1036_v7.md#places) | Local degrees and height sums. |
| dependency | [The26b U2](../audits/literature/The26b/Yin_U002.md#the26b-u002) | Extension of primes. |
| dependency | [C910 v18](Yin_C_G0910_v18.md#local) | Lifting simple roots. |
| dependency | [C1038 v3](Yin_C_G1038_v3.md#mesh) | Residue permutations. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Frobenius lift. |
| dependency | [C910 v22](Yin_C_G0910_v22.md#nodes) | Unique odd order lift. |
| dependency | [C910 v18](Yin_C_G0910_v18.md#unbounded) | Precision at binary orders. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Invariance under the splitting field group. |
| dependency | [C910 v22](Yin_C_G0910_v22.md#complete) | The two binomial readings. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic heights. |
| dependency | [Wus02](../audits/literature/Wus02/Yin_U001.md#logarithmic-form) | Complex logarithm inequality at statement scope. |
| dependency | [C1038 v1](Yin_C_G1038_v1.md#inversion) | Divisor inversion and the equal and inverse pairs. |
| support | [C910 v23](Yin_C_G0910_v23.md#statement) | Necessary improvement over the single-root cutoff for all supports. |
| review | [R3454](../audits/reviews/Yin_R_G3454_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3455](../audits/reviews/Yin_R_G3455_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-relative-products-at-nearly-full-length)
