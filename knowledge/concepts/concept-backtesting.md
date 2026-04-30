---
id: concept-backtesting
title: 回测 (Backtesting)
type: concept
created_at: 2026-04-14
updated_at: 2026-04-14
aliases:
  - 历史回测
  - 策略测试
related:
  - concept-forward-testing
  - concept-overfitting
sources:
  - 2026-04-14-quant-trading-terms-001
---

## Definition

回测是使用历史数据测试交易策略表现的过程，通过模拟策略在过去市场环境中的表现，评估其潜在的盈利能力和风险特征。

## Why It Matters

回测是量化交易策略开发的核心环节，它允许策略开发者在实盘交易前评估策略的历史表现，发现潜在问题并进行优化。有效的回测能够帮助投资者避免在实盘中使用表现不佳的策略。

## Where It Appears

- 策略开发：评估新策略的历史表现
- 策略优化：通过参数调整提高策略性能
- 风险管理：评估策略的最大回撤、波动率等风险指标
- 策略比较：比较不同策略的历史表现

## Notes

- 回测中常见的偏差包括过拟合、前视偏差、幸存者偏差等
- 步进分析 (Walk-Forward Analysis) 是一种更稳健的回测方法
- 回测结果不等于实盘表现，应结合前向测试进行验证