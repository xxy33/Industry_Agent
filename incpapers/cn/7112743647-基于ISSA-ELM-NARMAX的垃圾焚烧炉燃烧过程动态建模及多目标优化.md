## Page 1

# 基于ISSA-ELM-NARMAX的垃圾焚烧炉燃烧过程动态建模及多目标优化

**赵征\(^1\)，刘赛恒\(^1\)，王金\(^1\)，魏强\(^2\)，许洪滨\(^2\)**

(1. 华北电力大学 控制与计算机工程学院, 河北保定 071003; 2. 深圳能源环保股份有限公司, 广东深圳 518048)

**摘要：** 为了实现垃圾焚烧发电机组稳定、高效、环保的有效协同，对垃圾焚烧炉燃烧过程进行了多目标优化。提出一种极限学习机(ELM)和带有外部输入的非线性自回归滑动平均模型(NARMAX)相结合的动态建模方法，并通过改进麻雀算法(ISSA)对模型参数进行优化，分别建立了垃圾焚烧炉蒸汽质量流量、锅炉效率和第一烟道温度的动态模型；并将ISSA-ELM-NARMAX模型与传统BP神经网络模型、ELM-NARMAX模型和SSA-ELM-NARMAX模型进行对比，最后基于改进非支配遗传算法(NSGA-II)对燃烧过程进行多目标优化，寻找焚烧炉最佳运行参数。结果表明：基于ISSA-ELM-NARMAX的垃圾焚烧炉燃烧过程动态模型更加精确有效，所提出的控制策略可以为焚烧炉司炉人员提供操作指导。

**关键词：** 垃圾焚烧炉；燃烧优化；动态模型；NSGA-II

**中图分类号：** TM619  
**文献标志码：** A  
**学科分类号：** 470.4047

# Dynamic Modeling and Multi-objective Optimization of Waste Incinerator Combustion Process Based on ISSA-ELM-NARMAX

**ZHAO Zheng\(^1\)，LIU Saiheng\(^1\)，WANG Jin\(^1\)，WEI Qiang\(^2\)，XU Hongbin\(^2\)**

(1. School of Control and Computer Engineering, North China Electric Power University, Baoding 071003, Hebei Province, China; 2. Shenzhen Energy Environment Engineering Co., Ltd., Shenzhen 518048, Guangdong Province, China)

**Abstract:** In order to realize stable, efficient and environmentally friendly coordination of waste incinerator power generation units, multi-objective optimization was conducted for combustion process of the incinerator. A dynamic modeling method combining extreme learning machine (ELM) and nonlinear autoregressive moving average model with exogenous inputs (NARMAX) was proposed, and the parameters of the model are optimized by improved sparrow algorithm (ISSA). The dynamic models of steam flow, boiler efficiency and first flue temperature of the incinerator were established respectively. The ISSA-ELM-NARMAX model was compared with the traditional BP neural network model, ELM-NARMAX model and SSA-ELM-NARMAX model. Finally, multi-objective optimization of the combustion process was carried out to find the optimal operating parameters of the incinerator based on the improved non-dominated sorting ge-

**收稿日期：** 2023-08-07  
**修订日期：** 2023-09-04  
**基金项目：** 深圳市科技计划资助项目(KCXFZ20201221173402007)  
**作者简介：** 赵征(1978—), 女, 河北保定人, 副教授, 博士, 研究方向为热工过程建模与控制。电话(Tel.): 15803128060; E-mail: zheng_zhao@ncepu.edu.cn。

## Page 2

netic algorithm (NSGA-II). Results show that the dynamic model of combustion process of the incinerator based on ISSA-ELM-NARMAX is more accurate and effective, and the proposed control strategy can provide operational guidance for the incinerator operators.

Key words: waste incinerator; combustion optimization; dynamic model; NSGA-II

符号说明:

\[ C_{T1} \] ——一段翻动炉排翻动次数  
\[ C_{T2} \] ——二段翻动炉排翻动次数  
\[ C_{T3} \] ——三段翻动炉排翻动次数  
\[ C_{T4} \] ——四段翻动炉排翻动次数  
\[ C_{T5} \] ——五段翻动炉排翻动次数  
\[ C_{S1} \] ——一段翻动炉排翻动次数  
\[ C_{S2} \] ——二段翻动炉排翻动次数  
\[ C_{S3} \] ——三段翻动炉排翻动次数  
\[ C_{S4} \] ——四段翻动炉排翻动次数  
\[ C_{S5} \] ——五段翻动炉排翻动次数  
\[ C_{1} \] ——一段翻动炉排速度系数  
\[ C_{2} \] ——二段翻动炉排速度系数  

\[ C_{3} \] ——三段翻动炉排速度系数  
\[ C_{4} \] ——四段翻动炉排速度系数  
\[ C_{5} \] ——五段翻动炉排速度系数  
\[ t_{T1} \] ——一段翻动炉排等待时间, s  
\[ t_{T2} \] ——二段翻动炉排等待时间, s  
\[ t_{T3} \] ——三段翻动炉排等待时间, s  
\[ t_{T4} \] ——四段翻动炉排等待时间, s  
\[ t_{T5} \] ——五段翻动炉排等待时间, s  
\[ t_{S1} \] ——一段翻动炉排等待时间, s  
\[ t_{S2} \] ——二段翻动炉排等待时间, s  
\[ t_{S3} \] ——三段翻动炉排等待时间, s  

\[ t_{S4} \] ——四段翻动炉排等待时间, s  
\[ t_{S5} \] ——五段翻动炉排等待时间, s  
\[ H_{1} \] ——一段炉排料层厚度, mm  
\[ H_{2} \] ——二段炉排料层厚度, mm  
\[ v_{GN} \] ——一次风干燥风机转速, r/min  
\[ v_{QN} \] ——一次风气化风机转速, r/min  
\[ v_{EN} \] ——二次风机转速, r/min  
\[ Q_{LHV} \] ——垃圾热值, kJ/kg  
\[ q_{m} \] ——蒸汽质量流量, t/h  
\[ \eta \] ——锅炉效率, %  
\[ T \] ——第一烟道温度, ℃  

垃圾焚烧处理具有“减量化、资源化、无害化”的独特优势, 为目前垃圾无害化处理的最佳方法[1]。但由于我国垃圾焚烧处理技术起步较晚, 目前的垃圾焚烧炉自动投入率低, 垃圾成分复杂且热值波动大, 使得锅炉效率不高, 燃烧稳定性较差。垃圾焚烧炉燃烧过程是保证垃圾发电机组稳定环保运行、提高效率的关键环节, 在不对现有机械炉排焚烧炉设备进行更新替换的前提下, 焚烧炉燃烧优化技术是一种切实可行的维持负荷稳定、提高效率的有效手段。

焚烧炉燃烧模型是燃烧优化控制的基础。建模方法主要分为机理法建模和基于数据驱动建模。Magnanelli 等[2]基于机理分析建立了关于烟气含氧量和蒸汽质量流量的动态模型, 并用于研究一次风、二次风变化时, 系统的动态响应情况。王天峰等[3]对城市生活垃圾焚烧工艺流程机理模型进行了研究, 以实现对城市固废焚烧过程的多输入多输出回路控制的精确模拟。但垃圾焚烧炉的燃烧过程涉及燃烧、流体等多学科, 所涉及的相关机理难以清晰准确地进行描述, 构建精确的机理模型十分困难。因此, 燃烧过程建模中大多运用数据驱动建模。丁海旭等[4]基于 T-S 型模糊神经网络 (FNN) 建立了输出为蒸汽质量流量、烟气含氧量和炉膛温度的多输入多输出模型, 并验证了模型的有效性。

极限学习机 (ELM) 是一种新型神经网络, 具有训练参数少、学习速度快和泛化能力强等优点, 被广泛应用于热工过程系统建模中[5-7]。ELM 是一种单隐藏层前馈神经网络算法, 与传统前馈神经网络不同, ELM 的输入层权重和隐藏层偏置随机选取。袁洪[8]在动态建模中提出将支持向量机 (SVM) 与带有外部输入的非线性自回归滑动平均模型 (NAR-MAX) 结合的建模方法, 实现了 NO\(_x\) 生成量的动态软建模, 但支持向量机计算复杂, 计算量大且运算时间长, 更适用于小样本建模。

基于此, 笔者根据 ELM 和 NARMAX 的优点构建了基于 ELM-NARMAX 的动态建模方法, 并针对 ELM 输入层权重和隐藏层偏置随机选取, 对模型稳定性造成一定影响以及 NARMAX 模型的阶次难以确定的缺点, 通过改进麻雀算法 (ISSA) 对其模型参数进行优化。

垃圾焚烧炉的稳定性、经济性和环保性对于垃圾发电厂的运行至关重要。唐洪宇[9]通过智能算法建立锅炉效率和 NO\(_x\) 浓度的模型, 确定二者之间的目标函数, 通过系数加权的方式将多目标优化问题转变为单目标优化问题, 但在系数选取过程中存在较大的主观性。陈琪[10]基于极限学习机分别建立以锅炉燃烧效率和 NO\(_x\) 排放浓度为输出的模型, 后采用 2 种不同的多目标优化方法对锅炉燃烧系统进行寻优, 一种为将多目标问题通过加权方式转化为单目标问题后利用粒子群算法进行求解, 另一种为

## Page 3

直接通过多目标粒子群算法求得锅炉运行参数的一组 Pareto 最优解，为运行人员提供了运行参数调整意见。

对于多目标优化问题，非支配排序遗传算法 (NSGA-II) 可同时引入精英策略将父代个体与子代个体合成为新种群，在产生下一代个体时扩大筛选范围。NSGA-II 具有良好的性能，并解决了计算复杂度高、非精英法和指定共享参数问题。目前，NSGA-II 已被应用到多种领域的多目标优化问题中，并被证明具有较好的灵活性和有效性[11-13]。

综上所述，笔者基于某垃圾焚烧炉历史运行数据，提出 ISSA-ELM-NARMAX 相结合的垃圾发电厂焚烧过程建模方法，并通过 Lasso 算法进行变量筛选，降低输入变量维度和模型复杂度，同时基于 \( k \)-近邻联合互信息对变量之间的延迟时间进行估计，以蒸汽质量流量、锅炉效率和第一烟道温度为输出，建立基于 ISSA-ELM-NARMAX 的垃圾焚烧炉燃烧过程动态模型。最后，在动态模型的基础上，通过 NSGA-II 优化算法对焚烧炉燃烧系统进行多目标寻优，给出操作量的最优值，以实现焚烧炉稳定高效环保运行。

# 1 垃圾焚烧炉介绍

## 1.1 垃圾焚烧炉介绍

机械炉排垃圾焚烧炉是一种将垃圾进行高温燃烧处理的设备，主要由炉排系统和风系统组成，如图 1 所示。炉排系统一般由五段炉排构成，其中前两段为干燥段，中间两段为燃烧段，最后一段为燃尽段。每段炉排都包含翻动炉排、固定炉排和滑动炉排。

图1 垃圾焚烧炉结构图  
Fig.1 Structure diagram of the incinerator

在垃圾焚烧过程中，经过发酵池中的垃圾抓斗将发酵完的垃圾送至垃圾给料斗中，然后由给料炉排推送垃圾进入焚烧炉。在干燥段，垃圾被翻动炉排翻动，与一次风充分接触，以达到干燥的效果。接下来，滑动炉排将垃圾推入燃烧段。

燃烧段是焚烧炉的核心部分，通过翻动炉排的作用，垃圾与一次风中的热空气充分接触，从而实现燃烧。在燃烧段，翻动炉排将垃圾的表层翻动，形成熔融层，使更多的垃圾与助燃空气接触，确保充分燃烧。当垃圾接近燃尽段时，滑动炉排将垃圾推入燃尽段。

燃尽段是焚烧炉的最后一段，主要负责将燃烧段未完全燃尽的垃圾进行继续燃烧，直至变成灰渣。在最后一段滑动炉排的推动下，灰渣被推入除渣机中，作进一步处理。

垃圾焚烧炉的风系统包括一次风系统和二次风系统。一次风从垃圾储槽抽取，经空气预热器加热后送入焚烧炉底部。通过炉排之间的间隙，一次风穿透垃圾床层进入焚烧炉膛内与垃圾混合燃烧。同时，一次风的进入也确保了垃圾池的负压，防止臭气外溢，实现臭味的有效治理。二次风主要用于调节氧量，以保证更好的燃烧效果。

## 1.2 变量选择

通过机理分析并结合现场经验，确定了 31 个输入变量，分别为：垃圾热值（1 个）、第一段、第二段料层厚度（2 个）、翻动炉排的翻动次数（共 5 段，5 个）、滑动炉排的滑动次数（共 5 段，5 个）、滑动炉排速度系数（共 5 段，5 个）、翻动炉排的等待时间（共 5 段，5 个）、滑动炉排的等待时间（共 5 段，5 个）、干燥风机转速（1 个）、气化风机转速（1 个）、二次风机转速（1 个）。综合考虑稳定性、经济性和环保性 3 个方面的焚烧炉控制需求，选取蒸汽质量流量、锅炉效率、第一烟道温度作为模型输出变量。

由于输入变量对 3 个输出变量的影响因素各不相同，因此除机理分析外，要通过 Lasso 算法对变量进行筛选，从而得到每个输出变量各自的输入变量。Lasso 算法通过引入惩罚函数的方式将影响较小的变量系数压缩为 0，从而将这些变量剔除，筛选结果如表 1 所示。

### 表 1 变量选择结果

Tab.1 Variable selection results

| 输出变量    | 输入变量    |
|---|---|
| 蒸汽质量流量    | \( Q_{LHV}, C_{T2}, C_{T3}, C_{T5}, C_{S2}, C_{S4}, C_{I}, C_{I3}, C_{I5}, C_{I7}, C_{I9}, C_{I11}, C_{I13}, C_{I15}, C_{I17}, C_{I19}, C_{I21}, C_{I23}, C_{I25}, C_{I27}, C_{I29}, C_{I31}, C_{I33}, C_{I35}, C_{I37}, C_{I39}, C_{I41}, C_{I43}, C_{I45}, C_{I47}, C_{I49}, C_{I51}, C_{I53}, C_{I55}, C_{I57}, C_{I59}, C_{I61}, C_{I63}, C_{I65}, C_{I67}, C_{I69}, C_{I71}, C_{I73}, C_{I75}, C_{I77}, C_{I79}, C_{I81}, C_{I83}, C_{I85}, C_{I87}, C_{I89}, C_{I91}, C_{I93}, C_{I95}, C_{I97}, C_{I99}, C_{I101}, C_{I103}, C_{I105}, C_{I107}, C_{I109}, C_{I111}, C_{I113}, C_{I115}, C_{I117}, C_{I119}, C_{I121}, C_{I123}, C_{I125}, C_{I127}, C_{I129}, C_{I131}, C_{I133}, C_{I135}, C_{I137}, C_{I139}, C_{I141}, C_{I143}, C_{I145}, C_{I147}, C_{I149}, C_{I151}, C_{I153}, C_{I155}, C_{I157}, C_{I159}, C_{I161}, C_{I163}, C_{I165}, C_{I167}, C_{I169}, C_{I171}, C_{I173}, C_{I175}, C_{I177}, C_{I179}, C_{I181}, C_{I183}, C_{I185}, C_{I187}, C_{I189}, C_{I191}, C_{I193}, C_{I195}, C_{I197}, C_{I199}, C_{I201}, C_{I203}, C_{I205}, C_{I207}, C_{I209}, C_{I211}, C_{I213}, C_{I215}, C_{I217}, C_{I219}, C_{I221}, C_{I223}, C_{I225}, C_{I227}, C_{I229}, C_{I231}, C_{I233}, C_{I235}, C_{I237}, C_{I239}, C_{I241}, C_{I243}, C_{I245}, C_{I247}, C_{I249}, C_{I251}, C_{I253}, C_{I255}, C_{I257}, C_{I259}, C_{I261}, C_{I263}, C_{I265}, C_{I267}, C_{I269}, C_{I271}, C_{I273}, C_{I275}, C_{I277}, C_{I279}, C_{I281}, C_{I283}, C_{I285}, C_{I287}, C_{I289}, C_{I291}, C_{I293}, C_{I295}, C_{I297}, C_{I299}, C_{I301}, C_{I303}, C_{I305}, C_{I307}, C_{I309}, C_{I311}, C_{I313}, C_{I315}, C_{I317}, C_{I319}, C_{I321}, C_{I323}, C_{I325}, C_{I327}, C_{I329}, C_{I331}, C_{I333}, C_{I335}, C_{I337}, C_{I339}, C_{I341}, C_{I343}, C_{I345}, C_{I347}, C_{I349}, C_{I351}, C_{I353}, C_{I355}, C_{I357}, C_{I359}, C_{I361}, C_{I363}, C_{I365}, C_{I367}, C_{I369}, C_{I371}, C_{I373}, C_{I375}, C_{I377}, C_{I379}, C_{I381}, C_{I383}, C_{I385}, C_{I387}, C_{I389}, C_{I391}, C_{I393}, C_{I395}, C_{I397}, C_{I399}, C_{I401}, C_{I403}, C_{I405}, C_{I407}, C_{I409}, C_{I411}, C_{I413}, C_{I415}, C_{I417

## Page 4

### 2 动态模型建立

为建立高精度的垃圾焚烧炉燃烧过程的动态模型，提出一种基于ISSA-ELM-NARMAX的焚烧炉动态模型。该模型包括时间延迟估计、ELM模型、NARMAX模型以及ISSA优化算法四部分，分别在2.1～2.4节进行说明，在2.5节给出动态模型建立的整体流程。

#### 2.1 基于k-近邻联合互信息延迟估计

互信息的计算方法主要分为两类：一类是以估计样本的概率密度为基础，包括直方图法和核方法，但该类方法存在计算复杂、高维互信息计算量大且准确率低的缺点，不适用于高维互信息的计算问题；另一类是根据式(1)直接对互信息的大小进行估计，如k-近邻互信息法，避免了直接对概率密度进行估计的缺点，适合高维互信息的计算，算法简单且计算量小[14]。

设空间 \( Z=(X,Y),X,Y \) 均为1列 \( N \) 个样本。k-近邻互信息的具体描述如下：

\[
I(X,Y) = \Psi(k) - 1/k - \langle \Psi(r_x) + \Psi(r_y) \rangle + \Psi(N) \tag{1}
\]

式中：\( I(X,Y) \) 为变量 \( X \) 与变量 \( Y \) 之间的互信息；\( k \) 为与样本空间 \( Z=(X,Y) \) 相邻的样本序号；\( r_x \) 为与 \( X \) 严格小于 \( \varepsilon/2 \) 的样本数，\( \varepsilon/2 \) 为 \( X \) 至其第 \( k \) 近邻的距离；\( r_y \) 同理可得；\( \Psi \) 为双 \( \Gamma \) 函数，\( \Psi(x) = \Gamma(x)^{-1}d\Gamma(x)/dx \)，满足迭代关系 \( \Psi(x+1) = \Psi(x)+1/x \)，且 \( \Psi(1) = -0.5772156 \)。

则 \( m \) 维变量 \( (X_1,X_2,\cdots,X_m) \) 之间的互信息值为

\[
I(X_1,X_2,\cdots,X_m) = \Psi(k) - (m-1)/k - \langle \Psi(r_{x_1}) + \cdots + \Psi(r_{x_m}) \rangle + (m-1)\Psi(N) \tag{2}
\]

为消除输入变量间的相关性对延迟时间估计的影响，使用输入、输出间互信息与输入变量间互信息的差值即联合互信息来分析每个输入变量对输出变量的有用信息贡献率。

\[
I(X_1,X_2,\cdots,X_m;Y) = I(X_1,X_2,\cdots,X_m,Y) - I(X_1,X_2,\cdots,X_m) \tag{3}
\]

通过互信息方法计算变量间的相关性。根据现场经验可知，延迟时间不会超过10min，因此在0～10min范围内搜寻延迟时间 \( \tau_i \)，以k-近邻联合互信息最大化作为理论基础，即根据式(4)计算不同延迟时间下每个输入变量与输出变量的互信息，当k-近邻联合互信息最大时，对应的 \( \tau_i \) 即为该输入变量的时延参数，从而得到输入变量的延迟时间。

\[
\max I(X_1(t-\tau_1),X_2(t-\tau_2),\cdots,X_m(t-\tau_m);Y(t)) \tag{4}
\]

其中，\( t \) 表示当前时刻，\( \tau_i = [\tau_1,\tau_2,\cdots,\tau_m] \) 为输入延迟时间。

表2给出了根据k-近邻联合互信息寻找到的延迟时间。

| 变量 | \( Q_{LH} \) | \( C_{T1} \) | \( C_{T2} \) | \( C_{T3} \) | \( C_{T4} \) | \( C_{T5} \) | \( C_{S1} \) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| \( q_m \) | 380 | 300 | 340 | 380 | 380 | 380 | 380 |
| \( \eta \) | 310 | 240 | 280 | 330 | 310 | 240 | 240 |
| \( T \) | 200 | 230 | 270 | 230 | 230 | 230 | 230 |
| 变量 | \( C_{S2} \) | \( C_{S3} \) | \( C_{S4} \) | \( C_{S5} \) | \( C_{S6} \) | \( C_{S7} \) | \( C_{S8} \) |
| \( q_m \) | 300 | 390 | 300 | 300 | 340 | 340 | 340 |
| \( \eta \) | 240 | 280 | 330 | 310 | 240 | 280 | 280 |
| \( T \) | 300 | 230 | 270 | 230 | 230 | 230 | 230 |
| 变量 | \( C_{S1} \) | \( C_{S2} \) | \( C_{S3} \) | \( C_{S4} \) | \( C_{S5} \) | \( C_{S6} \) | \( C_{S7} \) |
| \( q_m \) | 380 | 390 | 380 | 380 | 300 | 300 | 340 |
| \( \eta \) | 330 | 310 | 240 | 240 | 280 | 280 | 280 |
| \( T \) | 300 | 290 | 230 | 270 | 230 | 230 | 230 |
| 变量 | \( t_{S1} \) | \( t_{S2} \) | \( H_1 \) | \( H_2 \) | \( \nu_{GN} \) | \( \nu_{QN} \) | \( \nu_{EN} \) |
| \( q_m \) | 390 | 380 | 170 | 210 | 170 | 150 | 150 |
| \( \eta \) | 310 | 140 | 140 | 130 | 110 | 110 | 110 |
| \( T \) | 300 | 290 | 140 | 100 | 90 | 70 | 70 |

#### 2.2 ELM神经网络模型

ELM是一种单隐层前馈神经网络算法。与传统前馈神经网络不同的是，极限学习机的输入层权重和隐藏层偏置随机选取。对于观测样本，设输入向量为

\[
x_j = [x_{j1},x_{j2},\cdots,x_{jm}]^T \in \mathbb{R}^n, j=1,2,\cdots,N \tag{5}
\]

ELM结构示意图如图2所示，其中，网络结构的隐藏层节点数为 \( l \)，\( w \) 为输入权重，\( b \) 为偏置，\( \beta \) 为输出权重，激活函数为 \( g(\cdot) \)，输出向量为 \( y \)。

\[
\sum_{i=1}^{l} \beta_i g(w_i \cdot x_j + b_i) = y_j \tag{6}
\]

图2 ELM结构示意图

Fig.2 Schematic diagram of ELM structure

#### 2.3 NARMAX模型

为更好地体现系统的动态特性，不仅要考虑变

## Page 5

量之间存在时延，还要将输入变量和输出变量的历史信息考虑到模型输入中，即动态模型当前时刻的输出不仅与输入变量的历史信息有关，还与输出变量的历史信息有关。

因此，引入了NARMAX模型结构，将 \( y(t-1), y(t-2), \cdots, y(t-n_y), x(t), x(t-1), \cdots, x(t-n_x) \) 作为ELM的输入，将 \( y(t) \) 作为ELM的输出，其模型形式如式(7)所示，模型结构图如图3所示。

\[ y(t) = f(y(t-1), y(t-2), \cdots, y(t-n_y), x(t), x(t-1), \cdots, x(t-n_x)) \tag{7} \]

式中：\( f \) 为ELM模型函数；\( x = [x_1, x_2, \cdots, x_m]^T \)；\( m \) 为输入变量个数；\( n_y \) 为输入阶次；\( n_x \) 为输出阶次。

图3 ELM-NARMAX结构示意图  
Fig.3 Schematic diagram of ELM-NARMAX structure

### 2.4 ISSA优化算法

与传统神经网络相比，ELM虽然可以有效解决计算复杂度大和易陷入局部最优解的问题，但由于ELM的初始权重和偏置随机确定，因此模型的稳定性较差。而NARMAX虽然可以解决模型的动态特性，但缺点是模型的阶次难以确定。因此，引入ISSA优化ELM模型的初始参数和NARMAX模型的阶次，以提高模型稳定性及精度[15]。ISSA-ELM-NARMAX算法的迭代流程如图4所示。

图4 ISSA-ELM-NARMAX算法迭代流程图  
Fig.4 Iteration flow chart of ISSA-ELM-NARMAX algorithm

### 2.5 模型整体结构

为了建立垃圾焚烧炉燃烧过程的动态模型，笔者提出了一种基于ISSA-ELM-NARMAX的垃圾焚烧炉燃烧过程动态模型，模型主要分成5个部分，分别是变量初选、特征选择、延时分析、模型建立以及参数优化。建立动态模型的整体步骤如下：

步骤1，通过机理分析和专家经验，初步确定输入变量和输出变量。

步骤2，通过Lasso算法对输入变量进行进一步选择，去掉无效变量和冗余变量。

步骤3，利用互信息法确定各变量的延迟时间。

步骤4，根据所选模型的输入变量数量确定ISSA-ELM-NARMAX模型的输入层节点数，以十折交叉验证为准则确定隐含层节点数，采用Sigmoid激活函数。

步骤5，根据ISSA优化算法对ELM-NARMAX的初始权重、阈值、阶次进行寻优。

步骤6，结束寻优后，获得ELM-NARMAX模型的最优权重、阈值输入阶次和输出阶次，计算隐藏层输出。

步骤7，将建模测试数据输入最优ELM-NARMAX模型中，得到模型输出值。

### 3 建模结果与分析

#### 3.1 焚烧炉燃烧过程模型建立

为验证所构建模型的有效性，以某垃圾发电厂的焚烧炉系统为研究对象，选取10000组连续数据，采样间隔为10s，该段数据的蒸汽质量流量变化范围在22～40t/h，可涵盖该机组绝大多数工况，选择数据的前80%作为训练样本数据，其余20%作为测试样本数据。将训练样本数据按ISSA-ELM-NARMAX算法流程进行模型参数训练，并利用测试样本数据验证模型性能。ELM-NARMAX模型的输入层节点数与输入变量个数相同，分别以蒸汽质量流量、锅炉效率和第一烟道温度为输出变量建立多人单出动态模型，模型结构如图5所示。图中：\( \hat{y}_{u_m}, \hat{y}_{u_t}, \hat{y}_{u_r} \) 分别为蒸汽质量流量预测值、锅炉效率预测值和第一烟道温度预测值。

#### 3.2 模型评价指标

选取平均绝对误差（MAE，\( e_{mae} \)）、均方根误差（RMSE，\( e_{rmse} \)）作为模型评价指标，2个评价指标越小，代表模型精度越高，二者计算公式如下：

\[ e_{mae} = \frac{1}{N} \sum_{i=1}^{N} |y_i - \hat{y}_i| \tag{8} \]

## Page 6

### 图5 动态模型结构示意图

Fig. 5 Schematic diagram of dynamic model structure

\[e_{\text{rms}} = \sqrt{\frac{\sum_{i=1}^{N} (y_i - \hat{y}_i)^2}{N}} \tag{9}\]

式中：\(y_i\)为实测值；\(\hat{y}_i\)为模型输出值。

MAE反映了模型输出值与实际值之间绝对误差的大小；RMSE反映了模型输出值与实际值之间差异的样本标准差，体现了样本的离散程度。因此，二者结合更能反映模型的精度。

### 3.3 结果分析

为了验证ISSA-ELM-NARMAX模型的有效性，采用ISSA-ELM-NARMAX、SSA-ELM-NARMAX、ELM-NARMAX和BP神经网络对焚烧炉燃烧过程进行建模，并与ISSA-ELM-NARMAX模型的建模结果进行对比分析。在其他条件不变的情况下，建模结果及误差分析如图6和表3所示。

由图6和表3可以看出，在模型精度方面，以蒸汽质量流量为例，BP神经网络模型、ELM-NARMAX模型、SSA-ELM-NARMAX模型、ISSA-ELM-NARMAX模型的MAE分别为1.52、0.87、0.48和0.39，故模型精度由低到高依次为BP模型、ELM-NARMAX模型、SSA-ELM-NARMAX模型、ISSA-ELM-NARMAX模型。表明基于ISSA-ELM-NARMAX的垃圾焚烧炉燃烧过程动态模型具有较高的模型精度和良好的泛化能力，为后续实现多目标优化奠定了良好的模型基础。

### 4 焚烧炉燃烧优化的实现

#### 4.1 优化算法

焚烧炉燃烧优化的目的在于寻找焚烧炉最优运行参数以保证最佳运行工况。垃圾焚烧控制系统的主要控制目标为焚烧炉燃烧稳定、垃圾充分燃烧以及控制有害物质的生成，故最佳工况是指焚烧炉达到蒸汽质量流量稳定、高效率燃烧和减少有害物质二噁英等的生成多个目标时的运行工况。

### 表3 不同模型对建模精度的影响

Tab. 3 Influence of different models on modeling accuracy

| 模型    | \(q_m/(t \cdot h^{-1})\) | \(\eta\)/% | \(T/^\circ C\) |
|---|---|---|---|
|    | MAE    | RMSE    | MAE    | RMSE    | MAE    | RMSE    |
| BP    | 1.52    | 1.80    | 0.79    | 0.86    | 16.85    | 20.86    |
| ELM-NARMAX | 0.87    | 1.06    | 0.25    | 0.30    | 14.82    | 16.91    |
| SSA-ELM-NARMAX | 0.48    | 0.54    | 0.13    | 0.15    | 9.55    | 11.25    |
| ISSA-ELM-NARMAX | 0.39    | 0.44    | 0.10    | 0.12    | 7.40    | 9.27    |

非支配遗传算法（NSGA）是在遗传算法（GA）的基础上引入Pareto最优概念得到的。NSGA算法与GA算法的主要区别在于NSGA算法在进行选择操作前对个体进行快速非支配排序，增加优秀个体被保留的概率[16]。该算法不需要将多目标优化问题转化为单目标优化问题，而是对多个目标函

## Page 7

数同时求解。

NSGA-II的主要优点在于：NSGA-II算法使用了快速非支配排序，使算法运算的复杂度降低，大大减少了算法的计算时间；加入精英策略，为增大搜索范围，将父代个体与子代个体合并后进行非支配排序，将排序优先级较高的个体选入，非支配等级低的个体直接淘汰，若为同级，则进行拥挤度计算，提高优秀个体被保留的概率，从而生成下一代父代种群；加入拥挤度方法，剔除需指定共享半径的适应度共享策略，计算拥挤度进行排序，并以此作为标准在同级中选择优秀个体，保证优秀个体被保留，丰富种群个体多样性，有利于个体后续的选择、交叉和变异。因此，笔者选用改进非支配遗传算法作为优化算法。

### 4.2 优化问题描述

#### 4.2.1 优化目标

对于所研究的垃圾焚烧炉燃烧系统优化问题，根据现场所提供的经验，需尽可能使蒸汽质量流量稳定在 \(36 \text{ t/h}\)，锅炉效率尽可能大，同时设置第一烟道温度为约束条件控制在 \(950 \sim 1050 \text{℃}\)。由于这3个目标互相制约，因此根据式（10）～式（11）所描述的多目标优化问题，可将该多目标问题描述为

\[\min f_1(x) = |q_m - 36| \tag{10}\]

\[\min f_2(x) = -\eta \tag{11}\]

\[s.t. \quad 950 \text{℃} \leq T \leq 1050 \text{℃}\]

\[x_{i,\min} \leq x_i \leq x_{i,\max}, \quad i = 1, 2, \cdots, m \tag{12}\]

式中：\(f_1\)为蒸汽质量流量 \(q_m\) 与额定蒸汽质量流量差值的绝对值；\(f_2\)为锅炉效率的负值；\(x_{i,\min}\)为第 \(i\) 个输入变量的最小值；\(x_{i,\max}\)为第 \(i\) 个输入变量的最大值。

#### 4.2.2 约束条件

在焚烧炉实际运行过程中，输入参数可分为不可调参数和可调参数，如垃圾热值被视为不可调参数，可调参数包括翻渣次数、等待时间、风机转速等。通常，可调参数需要在可调范围内进行调整，其调整范围见表4。

### 4.3 优化结果

通过NSGA-II算法得到的Pareto最优解集如图7所示。\(f_1\)越小，表示蒸汽质量流量的优化值与额定值的差值越小，蒸汽质量流量可稳定在额定值附近；\(f_2\)越小，表示锅炉效率越大。黑色圆圈为多目标优化Pareto最优解集。

采用NSGA-II算法进行多目标优化后，得到多目标优化最优解集，选择最符合焚烧炉实际运行情况的参数组合，以期为焚烧炉司炉人员提供操作指导。优化后的焚烧炉运行参数推荐值见表5。

### 表4 可调变量的调整范围

#### Tab.4 Adjustment ranges of the adjustable variables

| 变量 | \(C_{T1}\) | \(C_{T2}\) | \(C_{T3}\) | \(C_{T4}\) | \(C_{T5}\) | \(C_{S1}\) | \(C_{S2}\) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 上限 | 3 | 3 | 3 | 3 | 3 | 1 | 1 |
| 下限 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 变量 | \(C_{S3}\) | \(C_{S4}\) | \(C_{S5}\) | \(C_{S6}\) | \(C_{S7}\) | \(C_{S8}\) | \(C_{S9}\) |
| 上限 | 1 | 1 | 1 | 8.0 | 8.0 | 8.0 | 8 |
| 下限 | 0 | 0 | 0 | 3.6 | 3.6 | 3.3 | 3 |
| 变量 | \(C_{S10}\) | \(t_{T4}/s\) | \(t_{T5}/s\) | \(t_{S1}/s\) | \(t_{S2}/s\) | \(t_{S3}/s\) | \(t_{S4}/s\) |
| 上限 | 5 | 35 | 35 | 50 | 80 | 180 | 255 |
| 下限 | 1 | 3 | 3 | 0 | 0 | 0 | 0 |
| 变量 | \(t_{S5}/s\) | \(v_{GN}/(r \cdot \text{min}^{-1})\) | \(v_{QN}/(r \cdot \text{min}^{-1})\) | \(v_{EN}/(r \cdot \text{min}^{-1})\) |
| 上限 | 300 | 822 | 969 | 1 230 |
| 下限 | 0 | 130 | 221 | 441 |

#### Fig.7 Pareto optimal solution set

图7 Pareto最优解集  
Fig.7 Pareto optimal solution set

#### Tab.5 Recommended values of the optimized incinerator operating parameters

| 参数 | 推荐值 | 参数 | 推荐值 | 参数 | 推荐值 |
| --- | --- | --- | --- | --- | --- |
| \(C_{T1}\) | 3 | \(C_{S5}\) | 1 | \(t_{S1}/s\) | 18 |
| \(C_{T2}\) | 3 | \(C_{S6}\) | 6 | \(t_{S2}/s\) | 60 |
| \(C_{T3}\) | 0 | \(C_{S7}\) | 7 | \(t_{S3}/s\) | 20 |
| \(C_{T4}\) | 1 | \(C_{S8}\) | 8 | \(t_{S4}/s\) | 180 |
| \(C_{T5}\) | 3 | \(C_{S9}\) | 8 | \(t_{S5}/s\) | 20 |
| \(C_{S1}\) | 0 | \(C_{S10}\) | 2 | \(v_{GN}/(r \cdot \text{min}^{-1})\) | 739 |
| \(C_{S2}\) | 1 | \(t_{T4}/s\) | 13 | \(v_{QN}/(r \cdot \text{min}^{-1})\) | 515 |
| \(C_{S3}\) | 1 | \(t_{T5}/s\) | 35 | \(v_{EN}/(r \cdot \text{min}^{-1})\) | 975 |
| \(C_{S4}\) | 0 | | | | |

### 5 结论

（1）提出了一种基于ISSA-ELM-NARMAX的垃圾焚烧炉燃烧过程动态模型，引入NARMAX对ELM进行改进，加强了系统的动态特性。通过IS-

## Page 8

SA优化ELM-NARMAX模型的初始参数，解决了ELM的输入权重、偏置随机和NARMAX的阶次确定导致ELM-NARMAX模型稳定性较差的问题。通过与BP模型、ELM-NARMAX模型、SSA-ELM-NARMAX模型进行对比分析可知，所建立的动态模型能较好地跟踪变工况情况下蒸汽质量流量、锅炉效率和第一烟道温度的变化情况，为后续实现多目标优化奠定了良好的模型基础。

(2) 选取蒸汽质量流量、焚烧炉锅炉效率和第一烟道温度3个指标作为多目标优化的目标函数，采用NSGA-II算法进行多目标优化，得到多目标优化最优解集，选取最佳操作参数，结果表明，所提出的控制策略可为焚烧炉司炉人员提供操作指导。

参考文献：

[1] 孙贵根, 田建东, 苏猛业. 生活垃圾焚烧发电技术基础与应用[M]. 合肥: 合肥工业大学出版社, 2019.

[2] MAGNANELLI E, TRANÁS O L, CARLSSON P, et al. Dynamic modeling of municipal solid waste incineration[J]. Energy, 2020, 209: 118426.

[3] 王天峥, 汤健, 夏恒, 等. 城市固废焚烧过程的回路控制半实物仿真平台[J]. 系统仿真学报, 2023, 35(2): 241-253. WANG Tianzheng, TANG Jian, XIA Heng, et al. Hardware-in-the-loop simulation platform of loop control for municipal solid waste incineration process[J]. Journal of System Simulation, 2023, 35(2): 241-253.

[4] 丁海旭, 汤健, 夏恒, 等. 基于TS-FNN的城市固废焚烧过程MIMO被控对象建模[J]. 控制理论与应用, 2022, 39(8): 1529-1540. DING Haixu, TANG Jian, XIA Heng, et al. Modeling of MIMO controlled object in municipal solid waste incineration process based on TS-FNN[J]. Control Theory & Applications, 2022, 39(8): 1529-1540.

[5] 程琳, 赵文杰. 基于GA-ELM的SCR脱硝系统动态建模[J]. 热力发电, 2019, 48(6): 29-33. CHENG Lin, ZHAO Wenjie. Dynamic modeling of SCR denitrification system based on GA-ELM[J]. Thermal Power Generation, 2019, 48(6): 29-33.

[6] 杨锡运, 康宁, 杨雨薇, 等. 基于EEMD的SOA-KELM风电功率概率性短期区间预测[J]. 动力工程学报, 2019, 39(11): 926-933, 952. YANG Xiyun, KANG Ning, YANG Yuwei, et al. Probabilistic short-term interval forecast of wind power based on EEMD and SOA-KELM model[J]. Journal of Chinese Society of Power Engineering, 2019, 39(11): 926-933, 952.

[7] 金秀章, 刘岳, 赵文杰, 等. 基于mRMR和MA-RELM的火电厂出口SO₂质量浓度预测[J]. 动力工程学报, 2022, 42(7): 664-670, 676. JIN Xiuzhang, LIU Yue, ZHAO Wenjie, et al. Prediction of SO₂ mass concentration at outlet of the thermal power plant based on mRMR and MA-RELM[J]. Journal of Chinese Society of Power Engineering, 2022, 42(7): 664-670, 676.

[8] 袁洪. 燃煤机组NOₓ生成量动态测量的研究[D]. 保定: 华北电力大学, 2019.

[9] 唐洪宇. 电站锅炉热效率及NOₓ排放量优化研究[D]. 哈尔滨: 哈尔滨理工大学, 2018.

[10] 陈琪. 基于极限学习机的电站锅炉燃烧系统建模及多目标优化[D]. 太原: 太原理工大学, 2019.

[11] SHIRVANI S, SHIRVANI S, JAZAYERI S A, et al. Optimization of the exergy efficiency, exergy destruction, and engine noise index in an engine with two direct injectors using NSGA-II and artificial neural network[J]. International Journal of Engine Research, 2023, 24(2): 579-594.

[12] ÖZAHI E, TOZLU A. Optimization of an adapted Kalina cycle to an actual municipal solid waste power plant by using NSGA-II method[J]. Renewable Energy, 2020, 149: 1146-1156.

[13] GU Xiaowei, WANG Xunhong, LIU Zaobao, et al. A multi-objective optimization model using improved NSGA-II for optimizing metal mines production process[J]. IEEE Access, 2020, 8: 28847-28858.

[14] 董泽, 马宁, 孟磊. 基于差分量子粒子群算法的锅炉NOₓ排放模型优化[J]. 动力工程学报, 2019, 39(3): 191-197. DONG Ze, MA Ning, MENG Lei. Model improvement for boiler NOₓ emission based on DEQPSO algorithm[J]. Journal of Chinese Society of Power Engineering, 2019, 39(3): 191-197.

[15] 付华, 刘昊. 多策略融合的改进麻雀搜索算法及其应用[J]. 控制与决策, 2022, 37(1): 87-96. FU Hua, LIU Hao. Improved sparrow search algorithm with multi-strategy integration and its application[J]. Control and Decision, 2022, 37(1): 87-96.

[16] 高红丽, 魏霞, 叶家豪, 等. 基于NSGA-II算法最优组合的风电功率预测的研究[J]. 水力发电, 2020, 46(2): 114-118. GAO Hongli, WEI Xia, YE Jiahao, et al. Research on wind power prediction based on optimal combination of NSGA-II algorithm[J]. Water Power, 2020, 46(2): 114-118.

