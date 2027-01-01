---
author: Yin
---

# Simultaneous additive images and binary residues for the Salem family

## Finding

At 2027-01-01T06:15 UTC I independently reviewed the entire working version of [C931 v12](../../claims/Yin_C_G0931_v12.md#statement) for Sheng Yin.
The SHA-256 of the file was `AB704BF05451878F8614C86D4C77EF82F3E6AD31059A8AD5F01257005554A76E`.
I was the delegated agent in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical arguments with assessments withheld.
I then checked the relevant input decisions, source evidence and the indicated portions of R387 v4, R515 v1 and R1890 v1.
I received no development dialogue or author defense.

I find no gap in (1)–(5) or in the stated scope of the examples.
This finding covers the intermediate claim only.

### The common input

The constant term of the minimal polynomial is \(\pm1\), so \(\alpha^{-1}\in A\).
Evaluation at the distinct conjugates diagonalizes the multiplication matrix over \(\mathbb C\) with entries \(1+x^{Nj}\).
A zero entry would imply \(x^{2Nj}=1\), contradicting nontorsion.
Thus the absolute determinant gives the finite additive index even when that index is one.

Full power degree gives a rank \(d\) power basis of \(A_b\).
Since \(I_b\) kills \(A/A_b\) and \(\alpha^r A=A\), the subgroup \(\alpha^r A_b\) contains \(I_b A\) for every integer \(r\).
For a fixed \(b\), take \(s\) at least the largest dyadic valuation of the orders of \(\alpha\bmod pA\) over odd primes dividing \(I_b\), with zero sufficient for the empty list.
Every \(g=\alpha^{Nj}\bmod pA\) then has odd order \(u\), and \((1+g)\sum_{i=0}^{u-1}(-g)^i=2\) gives an inverse after division by two even in a ring with nilpotents.
Such a prime divides no coordinate determinant, hence cannot divide the order of the subgroup \(C\).
Multiplication by \(I_b\) is therefore bijective on \(C_{\rm odd}\), so the image of \(I_b A\) already fills that quotient for every finite \(E\).

For fixed \(t,K\) apply this threshold to \(H=2^tK\).
Since \(\alpha^{Nj}=-1\) in \(Q_j\), the period \(M=2N\operatorname{lcm}_{j\in E}j\) works in every coordinate, and its odd part divides \(K\).
Together with \(v_2(b)\le t\) this gives \(\gcd(b,M)\mid H\).
One nonnegative solution of \(b l\equiv H\bmod M\) therefore substitutes \((\alpha^b)^l\) for \(\alpha^H\) throughout any one polynomial representative, simultaneously in every coordinate.
Thus \(\pi(\alpha^r A_H)\subseteq\pi(\alpha^r A_b)\), which proves the odd image assertion of (1).
The solution may depend on \(b,N,E\), while the threshold is independent of \(b,r,E\) in this range.

The finite unit group modulo \(4A\) gives a threshold depending only on \(\alpha\) for \(\alpha^N\) to have odd order.
The same sum gives \(2Q_j=4Q_j\), hence \(2P_j=2^kP_j\) for every \(k\ge1\) on the dyadic subgroup \(P_j\) of \(Q_j\).
Finiteness gives \(2^kP_j=0\) for large \(k\).
The inclusion in the product gives \(2C_2=0\).
Projection from \(A\) onto this primary summand factors through the single group \(A/2A\) of order \(2^d\), independently of the number of coordinates.

### The family and its torsion

Both degree choices in C162 v3 are multiples of \(24\) since the least common multiple includes \(2^3\) and \(3\).
They grow without bound since it also includes \(2^{6T^2+12}-1\).
The positive coefficients occur at the multiples of six and the negative ones in the two disjoint classes \(1,5\bmod 6\) between the endpoints.
The cubic \(f=z^3-z-1\) has one real root \(\theta>1\) and a conjugate pair of modulus \(\theta^{-1/2}\).
For its reciprocal \(g\) we have \(|g|=|f|>0\) on the circle, so Rouché’s theorem gives \(d+3\) interior zeros and one exterior zero of \(z^{d+1}f-\lambda g\) for \(0<\lambda<1\).
Continuity gives at most one exterior zero at \(\lambda=1\), and the signs at each fixed point of \((1,\theta)\) and at \(\theta\) give the real exterior zero tending to \(\theta\) from below.

For a torsion zero of the numerator of order \(m\), the exponents \(2,m/2+2,m/2+1\) are coprime to \(m\) in the respective cases of odd \(m\), \(m\equiv2\pmod4\) and \(4\mid m\).
With \(G=g/f\), the three identities \(G(\xi z^h)=\xi G(z)^h\) at that zero use odd \(d+1\) and \((\xi,h)=(1,2),(-1,2),(-1,1)\), respectively.
The denominators are nonzero there, and clearing them gives degree at most \(6h\le12\).
Since \(G(z)=-1+z+O(z^2)\), the constant terms differ in the first and third cases and the linear terms differ in the second.
Modulo two, \(2^j-1\mid d\) for \(1\le j\le12\) and \(8\mid d\) give multiplicity at least eight in \(z^d-1\) at every nonzero element of those degrees.
The denominator of degree four in C162 v3 thus leaves \(S=1\) there, and \(S(0)=1\).
This excludes a monic torsion factor of degree at most twelve by reduction.
Reciprocity and the unit constant terms force the inverse root into the exterior root's factor, and Kronecker's theorem excludes all remaining factors.
Transport of either member of a hypothetical power collision to the unique exterior root contradicts equality of the powered moduli.
This proves the required degree condition for every positive exponent, and the exterior root alone gives \(M(S)\).

### The two determinant evaluations

For each root \(r\), the inverse of \(W(r)\) is \(r^5+r-r^6\), so its absolute norm is one.
Since \(\zeta^6=1\), the sum \(W\) is unchanged and \(\zeta^5=\zeta^{-1}\), giving (4) by subtraction.
For each of \(b=2,3,6\) the product runs over all nonidentity \(b\)-th roots, including the roots of proper nontrivial order for \(b=6\).
Evaluating \((z^b-1)/(z-1)\) at one gives \(\prod_{\zeta\ne1}|1-\zeta|=b\).
The diagonal terms therefore give \(b^d\) because \(\prod_r|r|=1\).
For distinct \(r,x\) the factor is \(\left|(r^b-x^b)/(r-x)\right|\).
Evaluating the powered basis in all embeddings gives the Vandermonde quotient of C231 v1, whose absolute value is \(I_b\) by full degree.
Each unordered pair occurs twice, yielding \(b^d I_b^2\).

Evaluating the same quotient at \(r^4\) gives \(\prod_{\zeta\ne1}|r^4/\zeta-1|=|F(r)|\).
The product on the other side of (4) is therefore \(b^d\prod_r|F(r)|\) since \(r,W(r)\) have absolute norm one.
Nontorsion excludes \(r^4=1\).
Both polynomials are monic, so exchanging their roots in the product of absolute differences gives (5).
Since \(4b\mid d\), the roots of \(F\) have \(x^d=1\) and \(x^4\ne1\).
Those with \(x^6\ne1\) give \(W(x)=0\).
The remaining orders three and six occur exactly when \(3\mid b\), giving \(x^5+x=-1\) and \(1\), respectively.
Here \(W(x)=d/6\), so each primitive sixth root gives one and the two primitive cube roots give \(L\) each.
Positive indices give (2), including \(A_6=A_3\) by containment.

### The binary representatives

For \(b=2\) both groups in the intersection equal \(A\), so the zero sum fills the trivial quotient.
For \(b=3,6\) the target of \(\rho\) has basis \(1,T\) over \(\mathbb Z/L\mathbb Z\) by monic division, including for composite \(L\).
The relations \(T^3=1\) and \(T^5+T=-1\) give \(S(T)=1+d/3=0\) in the target.
Since \(S\) is the monic minimal polynomial, evaluation at \(T\) defines the surjection.
The preimage of the constants contains \(A_b\) since \(T^b=1\), and equality follows from the common index \(L\) in \(A\).
Invertibility of \(\alpha\) identifies \(\alpha A_b\) with the full preimage of the \(T\)-axis.
The two axes intersect trivially, so their preimages intersect in \(\ker\rho\).
Thus \(V_b\) identifies with the constants, and \(T^{bi}=1\) makes the sum of any \(k\) of the \(d\) distinct positions represent \(k\).
All residues occur since \(0\le L-1=d/3\le d\), proving (3) for the binary sets themselves.

### Source evidence and scope

For a strict record below \(\log 2\), removing a zero root would preserve measure in lower degree, and both endpoint coefficients have modulus at most \(M<2\).
Thus both have modulus one, and additivity rules out a proper factorization.
If \(D=\mathbb Q(\alpha^n)\) were a proper subfield, the equal moduli above each embedding of \(D\) would give \(m(\alpha)=[D:\mathbb Q(\gamma)]m(\gamma)\) for \(\gamma=\mathrm N_{\mathbb Q(\alpha)/D}\alpha\).
The norm is a unit of lower degree with positive measure at most \(m(\alpha)\), contradicting strict minimality even at equality.
This calculation uses the total natural logarithm with the leading coefficient retained.

I found the recorded source evidence sufficient for the uses below.
I checked the local source units at their stated editions and used the cited classical results at statement and applicability depth without a new inspection of the original proofs.
The readings of C931 v11 and the different rotation example of C345 v371 supply context only.
The sizes \(1,L,L\) along unbounded degrees exclude a positive exponential rate for each indicated \(b\) under the stated family conditions.
The odd image permits unrestricted coefficients, and the binary quotient leaves the other subgroup unrestricted.
The examples have measures tending to \(\theta>1\) and carry no record hypothesis.
These conclusions give no estimate for the readings of shrinking records and no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v12 statement](../../claims/Yin_C_G0931_v12.md#statement) | I checked all hypotheses, the uniform and fixed exponent thresholds, the quotient sizes and the limits of the counterexamples. |
| [Finding](#finding) | [Simultaneous residues](../../claims/Yin_C_G0931_v12.md#image) | I checked the common representative, the shift by any integer power and the two primary components in (1). |
| [Finding](#finding) | [Indices](../../claims/Yin_C_G0931_v12.md#indices) | I checked (4) and (5), the ordered pairs, every contributing torsion order and the subgroup equality in (2). |
| [Finding](#finding) | [Binary sums](../../claims/Yin_C_G0931_v12.md#binary) | I checked the full preimages and the enumeration of actual binary representatives in (3). |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0931_v12.md#origin) | I distinguished the stated motivation and the comparison example from the mathematical inputs. |
| [Finding](#finding) | [C162 v3 family](../../claims/Yin_C_G0162_v3.md#statement) | I checked the ternary Salem family, its exterior root, its limiting measure and all positive power degrees. |
| [Finding](#finding) | [Choice of degree](../../claims/Yin_C_G0162_v3.md#choice) | I used formula (3), the divisibility by 24 and the absence of small residue degrees at two. |
| [Finding](#finding) | [Choice between the two multiples](../../claims/Yin_C_G0162_v3.md#adaptive-return) | I checked that both choices preserve the needed divisibility and unboundedness. |
| [Finding](#finding) | [Salem polynomial](../../claims/Yin_C_G0162_v3.md#salem) | I checked the root count, torsion exclusion, irreducibility and preservation of degree. |
| [Finding](#finding) | [C231 v1 statement](../../claims/Yin_C_G0231_v1.md#statement) | I checked the degree hypothesis of part A and the norm identity of part D. |
| [Finding](#finding) | [C231 v1 argument](../../claims/Yin_C_G0231_v1.md#argument) | I inspected the determinant and norm passages specified below within the selected proof. |
| [Finding](#finding) | [Powered order](../../claims/Yin_C_G0231_v1.md#powered-order-index) | I checked (1)–(3) for the full power basis and the index between the two monogenic orders. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding multiplicities and total measure in (17)–(19) as used for strict records. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the implications of (9) for irreducibility, units and arbitrary positive powers. |
| [Finding](#finding) | [C931 v11 readings](../../claims/Yin_C_G0931_v11.md#statement) | I compared the simultaneous list and its parameters with the grid in v12. |
| [Finding](#finding) | [Actual determinants](../../claims/Yin_C_G0931_v11.md#equivalence) | I checked the identification of the coordinate orders with the absolute root products for a fixed input. |
| [Finding](#finding) | [C345 v371 rotation](../../claims/Yin_C_G0345_v371.md#salem) | I compared the diagonal and paired factors only, keeping the other polynomial and its index separate. |
| [Finding](#finding) | [Hir06 U001](../literature/Hir06/Yin_U001.md#hir06-u001) | I checked the recorded Salem–Boyd attribution and exterior root comparison for the 2006 edition, Section 3.1, pp. 505–506. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the recorded total measure convention and the irreducible unit case of Kronecker’s theorem for arXiv:math/0701397v2, p. 322. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic product convention with multiplicities recorded for arXiv:2610.33631v1, Section 2. |
| [Finding](#finding) | [R387 v4](Yin_R_G0387_v4.md#salem-local-review) | I compared the independent finding on the family, torsion and power degrees after my own checks. |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I compared the self-review of the index and norm identities after my own checks. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I compared the independent finding on the strict record argument after my own checks. |
| [Finding](#finding) | [G0002 scope](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the measure normalization and the unrestricted quantifiers solely to delimit this intermediate result. |
