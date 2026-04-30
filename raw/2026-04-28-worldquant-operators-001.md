---
id: 2026-04-28-worldquant-operators-001
title: WorldQuant Brain 运算符参考手册
source_type: article
source_url: internal
author: WorldQuant Brain
published_at: 2026-04-28
captured_at: 2026-04-28
content_type: reference
status: complete
tags:
  - worldquant-brain
  - operators
  - alpha-factor
  - quantitative-research
---

## Raw Content

### WorldQuant Brain 运算符参考手册

以下是 WorldQuant Brain 平台中可用的运算符列表，按功能分类：

#### 基础数学运算符

| Operator 运算符 | Description 描述 |
| --- | --- |
| abs(x) 绝对值(x) | Returns the absolute value of a number, removing any negative sign. 返回一个数字的绝对值，移除任何负号。 |
| add(x, y, filter = false), x + y | Adds two or more inputs element wise. Set filter=true to treat NaNs as 0 before summing. 将两个或多个输入按元素相加。设置 filter=true 可在求和前将 NaN 视为 0。 |
| densify(x) | Converts a grouping field of many buckets into lesser number of only available buckets so as to make working with grouping fields computationally efficient 将分组字段从多个桶转换为仅包含可用桶的较少数量，以提高分组字段的计算效率 |
| divide(x, y), x / y | x / y |
| inverse(x) | 1 / x |
| log(x) | Calculates the natural logarithm of the input value. Commonly used to transform data that has positive values. 计算输入值的自然对数。常用于转换具有正数值的数据。 |
| max(x, y, ..) | Maximum value of all inputs. At least 2 inputs are required 所有输入中的最大值。至少需要 2 个输入。 |
| min(x, y ..) | Minimum value of all inputs. At least 2 inputs are required 所有输入值中的最小值。至少需要 2 个输入 |
| multiply(x ,y, ... , filter=false), x * y | Multiplies two or more inputs element wise. Set filter=true to treat NaNs as 0 before multiplication 对两个或更多输入进行逐元素相乘。设置 filter=true 可在乘法前将 NaN 视为 0 |
| power(x, y) | x ^ y |
| reverse(x) | - x |
| sign(x) | Returns the sign of a number: +1 for positive, -1 for negative, and 0 for zero. If the input is NaN, returns NaN. Input: Value of 7 instruments at day t: (2, -3, 5, 6, 3, NaN, -10) Output: (1, -1, 1, 1, 1, NaN, -1) 返回数字的符号：正数为+1，负数为-1，零为 0。如果输入为 NaN，则返回 NaN。输入：第 t 天 7 个工具的值：(2, -3, 5, 6, 3, NaN, -10) 输出：(1, -1, 1, 1, 1, NaN, -1) |
| signed_power(x, y) | x raised to the power of y such that final result preserves sign of x x 的 y 次幂，最终结果保留 x 的符号 |
| sqrt(x) | Returns the non negative square root of x. Equivalent to power(x, 0.5); for signed roots use signed_power(x, 0.5). 返回 x 的非负平方根。等价于 power(x, 0.5)；如需有符号的根，请使用 signed_power(x, 0.5)。 |
| subtract(x, y, filter=false), x - y | Subtracts inputs left to right: x - y - … Supports two or more inputs. Set filter=true to treat NaNs as 0 before subtraction. 从左到右依次减去输入：x - y - … 支持两个或更多输入。设置 filter=true 可在减法前将 NaN 视为 0。 |

#### 逻辑运算符

| Operator 运算符 | Description 描述 |
| --- | --- |
| and(input1, input2) 与运算(输入 1, 输入 2) | Returns 1 ('true') if both inputs are 1 ('true'). Otherwise, returns 0 ('false'). 如果两个输入均为 1（'真'），则返回 1（'真'）。否则，返回 0（'假'）。 |
| if_else(input1, input2, input 3) 条件判断(输入 1, 输入 2, 输入 3) | The if_else operator returns one of two values based on a condition. If the condition is true, it returns the first value; if false, it returns the second value. if_else 运算符根据条件返回两个值中的一个。如果条件为真，则返回第一个值；如果为假，则返回第二个值。 |
| input1 < input2 | Returns 1 ('true') if input1 is a smaller than input2. Otherwise, returns 0 ('false'). 如果 input1 小于 input2，则返回 1（'true'）。否则，返回 0（'false'）。 |
| input1 <= input2 | Returns 1 ('true') if input1 is a smaller or the same as input2. Otherwise, returns 0 ('false'). 如果输入 1 小于或等于输入 2，则返回 1（"真"）。否则，返回 0（"假"）。 |
| input1 == input2 输入 1 == 输入 2 | Returns 1 ('true') if input1 and input2 are the same. Otherwise, returns 0 ('false'). 如果输入 1 和输入 2 相同，则返回 1（"真"）。否则，返回 0（"假"）。 |
| input1 > input2 输入 1 > 输入 2 | Returns 1 ('true') if input1 is a larger than input2. Otherwise, returns 0 ('false'). 如果 input1 大于 input2，则返回 1（'true'）。否则，返回 0（'false'）。 |
| input1 >= input2 | Returns 1 ('true') if input1 is a larger or the same as input2. Otherwise, returns 0 ('false'). 如果 input1 大于或等于 input2，则返回 1（'true'）。否则，返回 0（'false'）。 |
| input1!= input2 input1 != input2 | Returns 1 ('true') if input1 and input2 are different numbers. Otherwise, returns 0 ('false'). 如果输入 1 和输入 2 是不同的数字，则返回 1（'真'）。否则，返回 0（'假'）。 |
| is_nan(input) | If (input == NaN) return 1 else return 0 如果（输入 == NaN）返回 1，否则返回 0 |
| not(x) | Returns the logical negation of x. Returns 0 when x is 1 ('true') and 1 when x is 0 ('false'). 返回 x 的逻辑非值。当 x 为 1（"真"）时返回 0，当 x 为 0（"假"）时返回 1。 |
| or(input1, input2) 或(input1, input2) | Returns 1 if either input is true (either input1 or input2 has a value of 1), otherwise it returns 0. 如果任一输入为真（input1 或 input2 的值为 1），则返回 1，否则返回 0。 |

#### 时间序列运算符

| Operator 运算符 | Description 描述 |
| --- | --- |
| days_from_last_change(x) | Calculates the number of days since the last change in the value of a given variable. 计算给定变量值自上次变动以来的天数。 |
| hump(x, hump = 0.01) | Limits amount and magnitude of changes in input (thus reducing turnover) 限制输入变化的幅度和频率（从而降低换手率） |
| kth_element(x, d, k, ignore="NaN") | Returns the K-th value from a time series by looking back over a specified number of ('d') days, with the option to ignore certain values. Commonly used for backfilling missing data. 通过回顾指定天数（'d'）的时间序列，返回第 K 个值，可选择忽略某些值。常用于回填缺失数据。 |
| last_diff_value(x, d) | Returns the most recent value of x from the past d days that is different from the current value of x. 返回过去 d 天中与当前 x 值不同的最近一个 x 值。 |
| ts_arg_max(x, d) | Returns the number of days since the maximum value occurred in the last d days of a time series. If today's value is the maximum, returns 0; if it was yesterday, returns 1, and so on. 返回时间序列在过去 d 天内最大值出现至今的天数。若今日值为最大值，则返回 0；若为昨日，则返回 1，依此类推。 |
| ts_arg_min(x, d) | Returns the number of days since the minimum value occurred in a time series over the past d days. If today's value is the minimum, returns 0; if it was yesterday, returns 1, and so on. 返回过去 d 天内时间序列中最小值出现至今的天数。若今日值为最小值，则返回 0；若为昨日，则返回 1，依此类推。 |
| ts_av_diff(x, d) | Calculates the difference between a value and its mean over a specified period, ignoring NaN values in the mean calculation. In short, it returns x - ts_mean(x, d) with NaNs ignored. 计算指定周期内数值与其均值的差值，在均值计算中忽略 NaN 值。简而言之，返回 x - ts_mean(x, d)，忽略 NaN。 |
| ts_backfill(x,lookback = d, k=1) | Replaces missing (NaN) values in a time series with the most recent valid value from a specified lookback window, improving data coverage and reducing risk from missing data. 用指定回溯窗口内最近的有效值替换时间序列中的缺失值（NaN），提高数据覆盖率并降低因数据缺失带来的风险。 |
| ts_corr(x, y, d) | Calculates the Pearson correlation between two variables, x and y, over the past d days, showing how closely they move together. 计算两个变量 x 和 y 在过去 d 天内的皮尔逊相关系数，显示它们之间的运动紧密程度。 |
| ts_count_nans(x ,d) | Counts the number of missing (NaN) values in a data series over a specified number of days. 统计指定天数内数据序列中缺失值（NaN）的数量。 |
| ts_covariance(y, x, d) | Calculates the covariance between two time-series variables, y and x, over the past d days. Useful for measuring how two variables move together within a specified historical window. 计算两个时间序列变量 y 和 x 在过去 d 天内的协方差。适用于衡量两个变量在指定历史窗口内的协同变动程度。 |
| ts_decay_linear(x, d, dense = false) | Applies a linear decay to time-series data over a set number of days, smoothing the data by averaging recent values and reducing the impact of older or missing data. 对时间序列数据在指定天数内应用线性衰减，通过平均近期值来平滑数据，并降低较旧或缺失数据的影响。 |
| ts_delay(x, d) | Returns the value of a variable x from d days ago. Use this operator to access historical data points by specifying the desired time lag in days. 返回变量 x 在 d 天前的值。通过指定所需的时间滞后天数，使用此运算符可访问历史数据点。 |
| ts_delta(x, d) | Calculates the difference between a value and its delayed version over a specified period. Useful for measuring changes or momentum in time-series data. 计算指定时间段内数值与其延迟版本之间的差值。适用于衡量时间序列数据的变化或动量。 |
| ts_mean(x, d) | Calculates the simple average (mean) value of a variable x over the past d days. 计算变量 x 在过去 d 天内的简单平均值（均值）。 |
| ts_product(x, d) | Returns the product of the values of x over the past d days. Useful for calculating geometric means and compounding returns or growth rates. 返回 x 在过去 d 天内的数值乘积。适用于计算几何平均值以及复合回报或增长率。 |
| ts_quantile(x,d, driver="gaussian" ) | Calculates the ts_rank of the input and transforms it using the inverse cumulative distribution function (quantile function) of a specified probability distribution (default: Gaussian/normal). This helps to normalize or reshape the distribution of your data over a rolling window. 计算输入的 ts_rank，并使用指定概率分布（默认：高斯/正态分布）的逆累积分布函数（分位数函数）进行转换。这有助于在滚动窗口内对数据的分布进行归一化或重塑。 |
| ts_rank(x, d, constant = 0) | Ranks the value of a variable for each instrument over a specified number of past days, returning the rank of the current value (optionally adjusted by a constant). Useful for normalizing time-series data and highlighting relative performance over time. 在指定的过去天数内，对每个工具的变量值进行排序，返回当前值的排名（可选择通过常数进行调整）。适用于时间序列数据的归一化，并突出显示随时间变化的相对表现。 |
| ts_regression(y, x, d, lag = 0, rettype = 0) | Returns various parameters related to regression function 返回与回归函数相关的各种参数 |
| ts_scale(x, d, constant = 0) | Scales a time series to a 0-1 range based on its minimum and maximum values over a specified period, with an optional constant shift. 基于指定时间段内的最小值和最大值，将时间序列缩放到 0-1 范围，并可选择进行常数偏移。 |
| ts_std_dev(x, d) | Calculates the standard deviation of a data series x over the past d days, measuring how much the values deviate from their mean during that period. 计算数据序列 x 在过去 d 天内的标准差，衡量该期间数值与其均值的偏离程度。 |
| ts_step(1) | Returns a counter of days, incrementing by one each day. 返回一个天数计数器，每日递增一。 |
| ts_sum(x, d) | Sum values of x for the past d days. 计算过去 d 天内 x 值的总和。 |
| ts_zscore(x, d) | Calculates the Z-score of a time series, showing how far today's value is from the recent average, measured in standard deviations. Useful for standardizing and comparing values over time. 计算时间序列的 Z 分数，显示当前值与近期平均值的偏离程度，以标准差为单位衡量。适用于标准化和比较不同时间点的数值。 |

#### 横截面运算符

| Operator 运算符 | Description 描述 |
| --- | --- |
| normalize(x, useStd = false, limit = 0.0) | Centers a daily cross section by subtracting the market mean; optionally divide by the cross sectional standard deviation and clamp the result to [-limit, +limit]. NaNs are ignored in mean/std. 对每日横截面数据进行中心化处理，即减去市场均值；可选择除以横截面标准差，并将结果限制在[-limit, +limit]范围内。计算均值/标准差时忽略 NaN 值。 |
| quantile(x, driver = gaussian, sigma = 1.0) | Ranks and shifts a vector of Alpha values, then applies a chosen statistical distribution (gaussian, cauchy, or uniform) to reduce outliers. The sigma parameter controls the scale of the output. 对 Alpha 值向量进行排序和偏移，然后应用选定的统计分布（高斯分布、柯西分布或均匀分布）以减少异常值。sigma 参数控制输出结果的尺度。 |
| rank(x, rate=2) 排名(x, 比率=2) | Ranks the values of the input x among all instruments, returning numbers evenly spaced between 0.0 and 1.0. Useful for normalizing data and reducing the impact of outliers. 对输入值 x 在所有工具中进行排序，返回均匀分布在 0.0 到 1.0 之间的数值。适用于数据标准化和减少异常值影响。 |
| scale(x, scale=1, longscale=1, shortscale=1) | Scales the input so that the sum of absolute values across all instruments equals a specified book size. Allows separate scaling for long and short positions using optional parameters. 对输入进行缩放，使所有工具的绝对值之和等于指定的账面规模。可通过可选参数对多头和空头头寸分别进行缩放。 |
| winsorize(x, std=4) | Winsorize limits values in a data to within a specified number of standard deviations from the mean, reducing the impact of extreme outliers. Winsorize 将数据中的值限制在距离均值指定标准差范围内，以减少极端异常值的影响。 |
| zscore(x) | Z-score is a numerical measurement that describes a value's relationship to the mean of a group of values. Z-score is measured in terms of standard deviations from the mean Z 分数是一种数值度量，用于描述某个值与一组值均值之间的关系。Z 分数以距离均值的标准差为单位进行衡量。 |

#### 向量运算符

| Operator 运算符 | Description 描述 |
| --- | --- |
| vec_avg(x) | Calculates the mean (average) of all elements in a vector field for each instrument and date, converting vector data to a single matrix value. 计算每个工具和日期下向量场中所有元素的均值（平均值），将向量数据转换为单个矩阵值。 |
| vec_sum(x) | Calculates the sum of all values in a vector field. 计算向量场中所有值的总和。 |

#### 分组运算符

| Operator 运算符 | Description 描述 |
| --- | --- |
| bucket(rank(x), range="0, 1, 0.1", skipBoth=False, NaNGroup=False) | The bucket operator creates custom groups by dividing data into buckets (ranges) based on ranked values of any data field. These buckets can then be used with group operators like group_neutralize, group_rank, group_zscore etc. bucket 运算符通过将数据根据任意数据字段的排名值划分为多个桶（范围）来创建自定义分组。这些分组随后可与 group_neutralize、group_rank、group_zscore 等分组运算符结合使用。 |
| trade_when(x, y, z) | The trade_when operator changes Alpha values only when a specific condition is met, keeps previous values otherwise, and can close positions by assigning NaN under an exit condition. It is useful for reducing turnover and controlling when trades are executed. trade_when 运算符仅在满足特定条件时更改 Alpha 值，否则保持先前数值，并可在退出条件下通过分配 NaN 来平仓。该运算符适用于降低换手率并控制交易执行时机。 |
| group_backfill(x, group, d, std = 4.0) | Fills missing (NaN) values for instruments within the same group by calculating a winsorized mean of all non-NaN values over the past d days. The winsorized mean is computed by trimming extreme values based on a specified standard deviation multiplier (std, default 4.0). 通过计算过去 d 天内所有非 NaN 值的缩尾均值，填充同一组内各工具的缺失（NaN）值。缩尾均值是通过基于指定的标准差倍数（std，默认值为 4.0）剔除极端值来计算的。 |
| group_mean(x, weight, group) | Calculates the harmonic mean of a data field within each specified group. 计算每个指定分组内数据字段的调和平均数。 |
| group_neutralize(x, group) | Neutralizes Alpha values within each specified group by subtracting the group mean from each value. Groups can be industry, sector, country, or any custom grouping. 通过从每个数值中减去组内均值，对每个指定分组内的 Alpha 值进行中性化处理。分组可以是行业、板块、国家或任何自定义分组。 |
| group_rank(x, group) | Ranks each element within its group based on the input field, assigning a value between 0.0 and 1.0. This helps compare items within the same group, such as stocks in the same industry. 根据输入字段对每个元素在其所属组内进行排名，分配一个介于 0.0 到 1.0 之间的值。这有助于比较同一组内的项目，例如同一行业内的股票。 |
| group_scale(x, group) | Normalizes values within each group to a range between 0 and 1, making data comparable across different groups. 将每个组内的值归一化到 0 到 1 的范围内，使不同组之间的数据具有可比性。 |
| group_zscore(x, group) | Calculates the Z-score of each value within its group, showing how far each value is from the group mean in terms of standard deviations. Useful for comparing values relative to their group. 计算每个值在其所属组内的 Z 分数，显示每个值相对于组均值的标准差距离。适用于比较相对于其所属组的值。 |

## Capture Notes

- 文件内容完整，包含68个运算符的详细说明
- 按功能分为6个类别：基础数学运算符、逻辑运算符、时间序列运算符、横截面运算符、向量运算符和分组运算符
- 每个运算符包含中英文名称和详细描述
- 来源为内部文件，无外部URL链接