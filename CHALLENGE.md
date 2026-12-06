# CHALLENGE Protocol / 人机辩论协议

A repeatable way to update a belief with AI, not a way to win an argument. / 不是为了赢辩论，而是为了让观点在检验后有所更新。

| Step | English | 中文 |
|---|---|---|
| C · Claim | Write one bounded claim and your starting confidence. | 写明一条有范围的主张和初始信心。 |
| H · Hypothesize | Name the mechanism, assumptions and a rival hypothesis. | 列出机制、假设和至少一个替代解释。 |
| A · Argue | Give both sides their strongest fair argument. | 在反驳前，先把双方观点讲到最有说服力。 |
| L · Link | Connect another field; say where the analogy breaks. | 跨领域找联系，同时标明类比在哪里失效。 |
| L · Locate | Locate weak premises, category errors and missing links. | 定位薄弱前提、概念混淆和推理断点。 |
| E · Evidence | Check original sources, dates, units and counterevidence. | 回到原始来源，核实日期、单位和反面证据。 |
| N · Negate | Specify what observation would weaken or overturn the claim. | 写清什么观测会降低信心或推翻主张。 |
| G · Generate | Rewrite the claim and identify a decision or experiment. | 重写观点，提出一个行动或下一项检验。 |
| E · Evolve | Record confidence, dissent and a trigger for reopening. | 记录信心、分歧，以及何时重新审视。 |

## Reusable prompt / 可直接复制的提示词

> Act as a rigorous, fair critic. Run CHALLENGE on this claim: [claim, scope, decision]. Separate observation, forecast and inference. Don't invent citations. Give me the strongest opposing argument, a falsifier, a revised claim, and the next observation worth collecting.

> 请做一位严谨而公平的反方，对这条主张运行 CHALLENGE：[主张、范围、决策]。把观测、预测和推论分开，不要编造引用。给出最强反驳、证伪条件、修正版观点，以及最值得收集的下一项证据。

The human checks the sources and owns the decision. “Unresolved” is an acceptable result. See the [worked example](debates/001-power-and-ai.md).
