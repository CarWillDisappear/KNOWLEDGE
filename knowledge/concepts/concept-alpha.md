---
id: concept-alpha
title: Alpha (α) - 超额收益
type: concept
created_at: 2026-04-14
updated_at: 2026-04-14
aliases:
  - 阿尔法
  - 超额收益
related:
  - concept-beta
  - concept-sharpe-ratio
sources:
  - 2026-04-14-quant-trading-terms-001
---

## Definition

Alpha (α) 是指投资组合超越市场基准（如指数）的收益部分，体现了投资组合的主动管理能力。量化交易的核心目标之一是追求正Alpha。

## Why It Matters

Alpha是衡量投资经理或交易策略价值的关键指标，它代表了通过主动管理创造的超额收益，而非仅仅是承担市场风险所获得的回报。正Alpha意味着策略能够在相同风险水平下获得高于市场的收益。

## Where It Appears

- 因子模型中作为残差项：收益 = α + (因子暴露 * 因子收益) + ε
- 詹森阿尔法 (Jensen's Alpha)：基于CAPM模型计算的实际收益与理论预期收益的差额
- 信息比率：衡量每单位主动风险获得的超额收益

## Notes

- Alpha的持续性是衡量策略质量的重要指标
- 过高的Alpha可能意味着策略存在过拟合或其他偏差
- 在有效市场假说下，长期获得正Alpha被认为是困难的