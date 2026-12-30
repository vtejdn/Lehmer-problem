---
author: Yin
---

# What the spread hypothesis gives after conditional sampling

<a id="mnsz25-u001"></a>
## The statement and the resampled set

On 30 December 2026 UTC I read and visually checked pages 1–6 of the [second arXiv version](readme.md#posterior).
For a probability law \(\pi\) on subsets of a finite set \(X\), [Definition 1.1 on p. 1](../../../literature/pdf/MNSZ25--arxiv-v2.pdf#page=1) requires
\[
             \Pr_{A\sim\pi}(S\subseteq A)\le R^{-|S|}
                              \qquad(S\subseteq X)
\]
for the law to be \(R\)-spread, where \(R>1\).
In [Theorem 1.2 on p. 2](../../../literature/pdf/MNSZ25--arxiv-v2.pdf#page=2), the support lies in a given family of sets of size at most \(k\), with \(k\ge2\).
A random subset formed by independent choices with probability \(p\ge C(\log k)/R\), for an absolute \(C\), contains a member of that family with probability at least \(0.9\).
This concerns existence of a member.
It gives no specified lower bound on the \(\pi\)-mass of all members contained in the sample.

In Sections 2.1–2.2 plant \(A\sim\pi\) in an independent random set \(V\) of law \(Q_p\) given by those independent choices, with \(0<p<1\).
Conditional on \(A\), the union \(Y=A\cup V\) has density \(\mathbf1_{\{A\subseteq Y\}}p^{-|A|}\) relative to \(Q_p\), by conditioning \(Q_p\) on containing \(A\).
Averaging this density gives \(Z_Y\) in [p. 3, (5) and (7)](../../../literature/pdf/MNSZ25--arxiv-v2.pdf#page=3).
Consequently the probability in the planted law that \(Z_Y\le\varepsilon\) is at most \(\varepsilon\).
The conditional law of \(A\) given \(Y\) is obtained by weighting its prior by that density and dividing by \(Z_Y\).
A new draw \(A'\) from this law has original marginal \(\pi\), and \(A'\setminus V\subseteq A\) since \(A'\subseteq Y\).

<a id="iteration"></a>
## The tail bound and the powers in the iteration

For an independent \(A_0\sim\pi\), requiring \(A_0\subseteq Y\) given the two sets \(A_0,A\) costs \(p^{|A_0\setminus A|}\).
Multiplication by \(p^{-|A_0|}\) leaves \(p^{-|A_0\cap A|}\) in [Lemma 2.4 on p. 4](../../../literature/pdf/MNSZ25--arxiv-v2.pdf#page=4).
Immediately before the last display of the proof of that lemma, the preprint has \(p^{|A\setminus A_0|}\).
The missing elements to be supplied by \(V\) are those in \(A_0\setminus A\).
For \(A=\varnothing\) and \(A_0\) a singleton, the conditional probability is \(p\), whereas the printed expression gives one.
The displayed intersection formula uses the correct difference, as does the calculation here.
The normalized count in Section 3.2 on [p. 6](../../../literature/pdf/MNSZ25--arxiv-v2.pdf#page=6) is the same likelihood ratio for the law assigning equal mass to each member of a uniform family.
Its second moment weights two independent sets by \(p^{-|A_0\cap A|}\).
For intersection size \(\ell\), the union bound conditional on \(A\) gives probability at most \(\binom{|A|}\ell R^{-\ell}\).
With \(\delta=(pR)^{-1/3}\le1/7\) and \(\ell>\delta|A|\), the weighted probability is at most \((e\delta^2)^\ell\).
The sum over these positive integers is less than \(6\delta^2\).
Discarding \(Z_Y\le\sqrt6\delta\) and dividing by this threshold on the remaining event bounds the posterior probability of the tail, averaged over \(A,V\), by \(2\sqrt6\delta\).
Hence the expected ratio \(|A'\setminus V|/|A|\), set to zero for empty \(A\), is at most \(7\delta\) as in Theorem 2.1, (2).
For larger \(\delta\) the bound follows from the inclusion in \(A\).

The first display after (11) in [Section 2.4 on p. 5](../../../literature/pdf/MNSZ25--arxiv-v2.pdf#page=5) uses exponent \(1/4\) on \(qR\), while (2) and the later Hölder bound on the same page use \(1/3\).
For \(qR=700^3\) the displayed \(1/4\) estimate is weaker and true.
To get the stated \(1/100\) use (2) itself with \(p=q\).
At each step the inclusion in the preceding set, independent of the fresh sample given past samples, preserves the spread property conditionally.
The conditional bound \(1/100\) applies to each ratio.
Hölder's inequality on their product to the power \(1/m\) bounds the expected \(m\)-th root of the remaining size after \(m\) steps by \(k^{1/m}/100\).
For \(m\ge\log k\) this is below \(0.1\).
Tracing a surviving empty remainder back through the supports yields a member covered by the union of the samples.
The proof on [p. 6](../../../literature/pdf/MNSZ25--arxiv-v2.pdf#page=6) then uses independence to compute the inclusion probability of that union.

The two exponents do not leave a gap in this implication.
This inspection covers the indicated preprint argument, without checking its historical comparisons or results cited from other papers.
