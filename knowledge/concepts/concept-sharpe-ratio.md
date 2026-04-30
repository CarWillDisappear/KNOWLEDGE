---
id: concept-sharpe-ratio
title: 夏普比率 (Sharpe Ratio)
type: concept
created_at: 2026-04-14
updated_at: 2026-04-14
aliases:
  - 夏普指数
  - 风险调整收益
related:
  - concept-sortino-ratio
  - concept-information-ratio
sources:
  - 2026-04-14-quant-trading-terms-001
---

## Definition

夏普比率是风险调整后收益的核心指标，计算公式为：

```
夏普比率 = (组合收益率 - 无风险利率) / 组合收益率标准差（波动率）
```

它衡量每承担一单位总风险获得的超额收益补偿。

## Why It Matters

夏普比率是评估投资策略风险收益特征的重要指标，能够帮助投资者比较不同策略的风险调整后表现。较高的夏普比率通常意味着策略在相同风险水平下提供更好的收益，或在相同收益水平下承担更低的风险。

## Where It Appears

- 投资组合绩效评估：作为衡量策略整体表现的关键指标
- 策略比较：用于不同策略之间的风险调整后收益对比
- 投资决策：帮助投资者在风险和收益之间做出权衡

## Notes

- 夏普比率假设收益率服从正态分布，可能无法充分反映极端尾部风险
- 对于不同时间周期的策略，应使用年化夏普比率进行比较
- 夏普比率高的策略不一定在所有市场环境下都表现良好