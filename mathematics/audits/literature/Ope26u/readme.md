# Sharp higher abc over varying base fields

<a id="edition"></a>
## Family 383, relative Theorem B

[OpenAI, scope of family 383](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/383.md), release of 12 December 2026, revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
The [statement](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/SharpHigherABC.lean#L9-L64) and [theorem with its proof term](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Unbounded/SharpHigherAbc.lean#L11-L25) are separate objects.
The retained [statement](../../../literature/pdf/Ope26u/SharpHigherABC-statement.lean) and [solution entry](../../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) preserve that distinction.
The [toolchain](../../../literature/pdf/Ope26u/lean-toolchain) and [manifest](../../../literature/pdf/Ope26u/lake-manifest.json) specify Lean v4.34.1 and the [pinned Mathlib height conventions](../The26c/readme.md#edition).

[The equal-field inequality](Yin_U001.md#equal-field) allows the absolute degree to vary.
[Ope26l](../Ope26l/readme.md) gives a separate written version with absolute degree dependence.
The [bounded relative extension form for triples](Yin_U001.md#bounded-extension) retains the separate ramification term.
The [inspection limits and outside verification](Yin_U001.md#evidence) concern the stated revision only.

The [equal-field Jacobian estimate](Yin_U001.md#jacobian) is a direct proof input to Theorem B.
See the [declaration](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Unbounded/RelativeJacobian.lean#L10-L12), the [statement](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Unbounded/Transfer/JacobianInequalities.lean#L42-L65), the [place and height conventions](Yin_U001.md#jacobian-conventions) and the [separate assessment of its use](Yin_U001.md#jacobian-evidence).
