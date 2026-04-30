---
id: concept-factor-model
title: 因子模型 (Factor Model)
type: concept
created_at: 2026-04-14
updated_at: 2026-04-14
aliases:
  - 因子投资模型
  - 多因子模型
related:
  - concept-market-factor
  - concept-size-factor
  - concept-value-factor
sources:
  - 2026-04-14-quant-trading-terms-001
---

## Definition

因子模型是解释资产收益来源的模型，核心公式为：

```
收益 = α + (因子1暴露 * 因子1收益) + (因子2暴露 * 因子2收益) + ... + ε (残差)
```

其中，因子是解释资产收益共同变动的系统性风险来源。

## Why It Matters

因子模型帮助投资者理解资产收益的驱动因素，是现代投资组合理论的核心工具。通过因子暴露分析，投资者可以构建更有效的投资组合，获取特定因子的风险溢价，同时控制整体风险。

## Where It Appears

- Fama-French三因子模型：市场因子、规模因子、价值因子
- Fama-French五因子模型：增加了盈利因子和投资因子
- 量化投资策略：基于因子暴露构建投资组合
- 风险归因：分析投资组合收益的来源

## Notes

- 因子的有效性可能随时间和市场环境变化
- 多因子模型通常比单因子模型能更好地解释收益
- 因子暴露的计算方法可能影响模型的表现