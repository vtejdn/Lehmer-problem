# J. Arias de Reyna on the Kuzmin–Landau lemma

<a id="overview"></a>
## Unaudited discovery overview

This note compares geometric and arithmetic proofs for exponential sums with monotone phase increments.
The first statement on [p. 1](../../../literature/pdf/Ari20.pdf#page=1) is followed by a geometric proof.
The [arithmetic proof on p. 3](../../../literature/pdf/Ari20.pdf#page=3) and [the sharper form on p. 4](../../../literature/pdf/Ari20.pdf#page=4) place it in historical context.
This overview uses the opening discussion and the statements and proof headings.
I retained the six-page [arXiv:2002.05982v1](https://arxiv.org/abs/2002.05982v1) dated 14 February 2020.

<a id="increments"></a>
## Monotone differences

On 31 December 2026 UTC I checked the statement of [Lemma 1 and (1), p. 1](../../../literature/pdf/Ari20.pdf#page=1), including the inequalities on the rendered page.
If \(a_1<\cdots<a_n\) have nondecreasing first differences in \([\theta,1-\theta]\), with \(0<\theta\le1/2\), the modulus of \(\sum_k\exp(2\pi i a_k)\) is at most \(2/\sin(\pi\theta)\le1/\theta\).
For a real phase with monotone derivative of constant sign and absolute value in \([\theta,1/2]\), first take the negative of the phase if needed.
If its positive increments are nonincreasing, replace the list by the negatives in reverse order.
These operations preserve the modulus of the exponential sum and put the increments in the preceding range by the mean value theorem.
This supplies attribution for the corresponding first derivative bound, also proved directly in the polynomial argument.
I did not recheck the full historical proofs or the optimal constant in Lemma 2.
The retained file has 277191 bytes and SHA-256 `218d69095af731e6883bf55ab007db75d8cab3f55dd24a689622d2de752d9150`.
