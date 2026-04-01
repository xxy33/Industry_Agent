## Page 1

# 基于ASPEN PLUS模拟的污泥自热干燥焚烧发电工艺  

霍小华  
(山西大学工程学院,太原 030013)  

**摘要:** 基于ASPEN PLUS模拟平台,对机械脱水后含水率为70%的污泥经热干燥后再进入循环流化床焚烧的模拟计算,与其他焚烧过程计算方法相比,可以快速实现污泥焚烧过程的模拟,并可方便对焚烧工艺及物流参数进行优化调整。结果显示:完全可用污泥焚烧后的烟气对污泥进行干燥;用污泥焚烧后的烟气(300~400℃)对污泥进行干燥,可将污泥含水率由70%降至60%左右,而不需要额外的热源;随着污泥含水率由70%降低到60%,污泥的发电效率不断增加。  

**关键词:** 电厂锅炉;循环流化床;ASPEN PLUS;污泥;焚烧模拟  

**中图分类号:** TK61  
**文献标识码:** B  

随着城市污水处理厂排放水质的提高,污泥产量越来越大,焚烧成为污泥减量化、资源化处理的有效途径。  

目前,国内外对污泥焚烧的研究主要基于焚烧热特性和焚烧过程中重金属的排放两个方面。HOSSAIN M.K., MENEN J.A.和THIPKHUNTHOD P.等人研究了污泥的热解特性,产气主要为CO、CO₂、CH₄、C₂H₄、C₂H₆和H₂,其中碳氢化合物占到了50%,即可通过燃烧这些产气回收热量[1-2]。温俊明,丘纪华, WANG X.等人对城市污泥的焚烧特性进行了研究,分析得出污泥的焚烧过程由5个阶段组成:水分的挥发,挥发份的低温挥发,中温挥发,高温挥发以及焦炭的燃烧,此外得出烧结特性主要受燃烧温度的影响[3-4]。SHIMIZU T., HAN J.等人研究了NOₓ以及重金属和碱金属的迁移特性,发现温度是影响这些排放特性的关键因素。污泥中的含水量直接影响到焚烧温度,因此,本文从降低污泥含水量的角度出发,考察污泥焚烧排放的烟气是否可用作热源对污泥进行干燥。用烟气作热源可降低排烟热损失,减少高品位能耗[5-6]。  

## 2 污泥自热干燥焚烧工艺  

### 2.1 干燥焚烧过程  

污泥干燥焚烧流程如图1所示。焚烧炉排放的烟气首先作为蒸汽发生器的热源,与水换热后进入空预器,将焚烧用的空气预热至200℃左右,从空预器出来的烟气再去往干燥器,将含水率高的初始污泥干燥到一定程度后再送入流化床焚烧炉。该工艺特点:干燥后排放烟气温度低于100℃,显著降低了排烟热损失;烟气体积减小,从而降低了后续烟气净化设备的负荷。  

<center>图1 污泥焚烧工艺流程图</center>  

### 2.2 ASPEN PLUS 建模  

在使用ASPEN PLUS建立模型时,用到的主要反应器模块为RSTOIC、RYIELD和RGIBBS。表1列出了上述反应器所需要的参数和输入变量以及模块的应用范围。除了反应器模块外,在焚烧工艺的模拟中还用了FLASH2、SSPLIT、HEATX、COMPR等模块,如图2所示。

## Page 2

### 表1 焚烧炉建模时所需的反应器模型

| 反应器模块 | 输入变量 | 应用范围 |
| --- | --- | --- |
| RSTOIC | 压力、热量和反应方程式 | 模块用来计算特定反应的反应产物和计算反应热值 |
| RYIELD | 压力、温度和产率 | 对已知反应产物的分布比例、未知反应动力学模型的化学反应器进行计算。根据用户设定的化学反应当量来计算各种反应产物的流量 |
| RGIBBS | 压力、产物成分 | 用以模拟计算单相化学平衡，或对并行的多组分进行相平衡和化学平衡计算，对热当量反应平衡时系统的自由能最小来进行反应计算。这个模块不需要进行化学反应计算，特别是对于多流体项的情况，可以在没有化学反应式的情况下确定相平衡 |

DRY-REAC 和 DRY-FLSH 模块合在一起模拟干燥过程。DECOMP 模块是将 NC（非常规物质，此处为污泥）分解为单元素分子和灰分并将分解热导入 BURN 模块。BURN 模块运用最小 Gibbs 自由能的方法计算出焚烧炉出口组成和温度。SEPARATE 模块模拟焚烧产物的气固分离。

HEATER1 模块模拟锅炉的蒸发受热面。HEATER2 模块模拟空气预热器。TURBINE 模块模拟汽轮机。另外，为使污泥干燥到所需程度及依据污泥元素分配焚烧产物，在流程模拟中还加入了干燥函数和产率函数的 Fortran 块。在焚烧过程中，考虑的焚烧产物包括： \( \text{H}_2\text{O} \)、\( \text{N}_2 \)、\( \text{O}_2 \)、\( \text{NO}_2 \)、\( \text{NO} \)、\( \text{SO}_2 \)、\( \text{SO}_3 \)、\( \text{S} \)、\( \text{H}_2 \)、\( \text{CO} \)、\( \text{CO}_2 \)、灰分。

图2 ASPEN PLUS 模块流程图

建模假设条件为：

(1) 焚烧炉处于稳定运行状态；
(2) 空气与污泥颗粒在炉内瞬间完全混合；
(3) 污泥中的 \( \text{C} \)、\( \text{H} \)、\( \text{O} \)、\( \text{N} \)、\( \text{S} \) 全部转为气相；
(4) 焚烧炉内的压力相同，无压力降；
(5) 污泥中的灰分为惰性物质，在焚烧过程中不参与反应；

(6) 污泥颗粒温度均匀，无梯度；
(7) 反应速度快，且达到了平衡。

### 2.3 ASPEN PLUS 模拟用的污泥组成

在使用 ASPEN PLUS 模拟时，污泥来自北京市某污水处理厂，含水率为 \( 70\% \)，其工业分析和元素分析见表 2。

表2 污泥的工业分析和元素分析

| 工业分析/% | 元素分析/% | 低位发热量/(kJ·kg\(^{-1}\)) |
| --- | --- | --- |
| \( V_d \) | \( F_{d} \) | \( A_d \) | \( W_d \) | \( A_e \) | \( C_e \) | \( H_e \) | \( O_e \) | \( N_e \) | \( S_e \) |
| 27.02 | 29.43 | 43.55 | 70 | 13.068 | 8.829 | 1.26 | 5.109 | 1.5 | 0.234 | 1 907.306 |

### 2.4 焚烧条件

焚烧压力 \( 1 \text{ atm} \)，焚烧产生的烟气预热空气后温度控制在 \( 200 \degree \text{C} \) 左右，空气被预热至 \( 200 \degree \text{C} \) 后再通入焚烧炉，过量空气系数 \( \alpha \) 取 \( 1.3 \)。所需空气量按下式计算：

理论空气量：\( V_0 = \frac{(C_w/12+H_w/4+S_w/32-O_w/32)*22.4}{0.21*100} \)

## Page 3

实际空气量: \(V_k = \alpha * V^0\)。

### 2.5 计算初始条件

假定污泥含水率为 \(70\%\)，日处理量为 \(300 \, \text{t/d}\)。过热器出口蒸汽压力 \(4 \, \text{MPa}\)，蒸汽温度为 \(400 \, ^\circ \text{C}\)。汽轮机出口蒸汽压力 \(0.02 \, \text{MPa}\)；汽轮机效率假定为 \(\eta = 0.38\)；发电机效率假定为 \(\eta_m = 0.99\)；厂用电率假定为 \(5\%\)。

### 3 模拟结果

用污泥焚烧后的尾气（350 \(^\circ \text{C}\) 左右）去干燥初始污泥，可将污泥含水率降至 \(60\%\) 左右。随着焚烧所用污泥含水率的降低，焚烧后的烟气温度应不断升高，如表 3 所示。

表 3 干燥污泥焚烧对应参数

| 项目    | 含水率/% |
|---|---|
| 参数    | 60    | 63    | 67    |
| 炉膛入口污泥温度/(\(^\circ \text{C}\)) | 353    | 365    | 420    |
| 炉膛反应温度/(\(^\circ \text{C}\)) | 1 225    | 1 158    | 1 084    |
| 锅炉给水流量/(\(^\circ \text{C} \cdot \text{h}^{-1}\)) | 26.604    | 26.201    | 23.508    |
| 汽机输出功/(\(^\circ \text{W} \cdot \text{kW}^{-1}\)) | 2 609.27    | 2 569.73    | 2 305.62    |
| 空气预热器入口尾气温度/(\(^\circ \text{C}\)) | 718    | 673    | 673    |
| 干燥器入口尾气温度/(\(^\circ \text{C}\)) | 625    | 583    | 589    |
| 乏气排气温度/(\(^\circ \text{C}\)) | 353    | 365    | 420    |
| 发电效率/%    | 34.0    | 33.4    | 29.5    |

注：发电效率定义如下：

\[\eta_{\text{发电}} = \frac{\text{汽轮机输出} + \text{发电机效率}}{\text{燃料和燃料带入能量} (V + \text{显热})} \times 100\%\]

由表 3 可知，污泥含水率的高低影响到炉膛燃烧温度以及发电效率。随含水率增加，炉膛温度急剧下降。当含水率为 \(60\%\) 时，炉膛温度 \(1 225 \, \text{K}\)；含水率增加至 \(63\%\) 时，炉膛温度降至 \(1 158 \, \text{K}\)；炉膛温度降至 \(1 084 \, \text{K}\)，当含水率增加至 \(67\%\)。含水率越高，燃烧后烟气中水分含量越高，蒸发带走的潜热越多，导致了炉膛温度越低。同时由表 3 可看出，用焚烧后的烟气干燥污泥，当干燥烟气温度控制在 \(400 \, ^\circ \text{C}\) 以下时，只可以将含水率由 \(70\%\) 降至 \(60\%\)，且污泥含水率越低，发电效率越高。污泥含水率由 \(70\%\) 降至 \(60\%\) 时，发电效率由 \(29.5\%\) 提高到 \(34.0\%\)。即，用低温烟气干燥污泥可显著提高发电效率。

由表 4 可知，焚烧排放的烟气成分中主要污染物为 \(CO_2\)、\(SO_3\)、\(SO_2\)、\(NO\)。随污泥含水率降低，\(NO\)、\(SO_2\)、\(CO_2\) 的摩尔流量增加，而 \(SO_3\) 的摩尔流量减少。低温时，在 \(N\) 的存在形式中，\(N_2\) 是最稳定的，随着炉膛温度的急剧增加，破坏了 \(N_2\) 原子间的强作用力，促进了 \(N\) 向氧化物的方向转化。在能达到的干燥程度内，含水率的降低，促进了碳的完全燃烧。

表 4 不同干燥程度下燃烧产物及其含量

| 烟气组分量/(\( \text{kmol} \cdot \text{s}^{-1} \)) | 含水率/% |
|---|---|
|    | 60    | 63    | 67    |
| \(H_2O\)    | 0.108 488 32 | 0.120 206 81 | 0.139 149 09 |
| \(N_2\)    | 0.142 596 41 | 0.142 600 25 | 0.142 602 96 |
| \(O_2\)    | 0.006 289 44 | 0.006 291 34 | 0.006 288 67 |
| \(NO\)    | 1.91E-05   | 1.14E-05   | 5.997 4E-06  |
| \(SO_2\)    | 0.000 245 76 | 0.000 240 65 | 0.000 229 88 |
| \(SO_3\)    | 7.63E-06   | 1.27E-05   | 0.000 023 501 |
| \(CO_2\)    | 0.025 523 95 | 0.025 523 47 | 0.025 523 47 |
| TOTAL    | 0.283 170 745 | 0.294 886 737 | 0.313 823 626 |

### 4 结论

通过 ASPEN PLUS 模拟，可以得出如下结论：

(1) 污泥可作为替代能源来焚烧发电，用自身焚烧释放的热量对其进行干燥可实现热量的平衡；

(2) 在保证干燥烟气温度不致过高的情况下，污泥干燥程度越好，发电效率越高；

(3) 焚烧产生的烟气中主要污染物为 \(CO_2\)、\(SO_3\)、\(SO_2\)、\(NO\)。其中，\(NO\)、\(SO_2\)、\(CO_2\) 的含量随污泥含水率降低而增加，而 \(SO_3\) 的含量降低。

### 参考文献：

[1] MENENDEZ J A, DOMINGUEZ A, INGUANZO M, et al. Microwave Pyrolysis of Sewage Sludge: Analysis of the Gas Fraction[J]. J. Anal. Appl. Pyrolysis, 2004(71): 657-667.

[2] THIPKHUNTHOD P, MEEYOO V, RANGSUVIGIT P, et al. Pyrolytic Characteristics of Sewage Sludge[J]. Chemosphere, 2006(64): 955-962.

[3] 丘纪华, 程纪东. 污泥的焚烧特性和化学动力学分析[J]. 华中科技大学学报(自然科学版), 2005, 33(8): 25-26.

[4] WANG Xingrun, JIN Yiying, WANG Zhinyu, et al. A Search on Sintering Characteristics and Mechanisms of Dried Sewage Sludge[J]. Journal of Hazardous Materials, 2008(160): 489-494.

## Page 4

Sludge Auto-thermal Drying and Incineration Generation Simulation with ASPEN PLUS

HUO Xiao-hua  
(Engineering College of Shanxi University, Taiyuan 030013, China)

Abstract: Based on the ASPEN PLUS simulation platform, drying and fluidized bed incineration process of mechanically dewatered sludge with 70% moisture content was simulated. Compared with other calculation methods, this method could achieve sludge incineration simulation rapidly, and could further optimize the technology or adjust the stream parameter conveniently. The obtained results showed that the heat of flue gas (about \(300 \sim 400 \, ^\circ \text{C}\)) could be used to dry the initial sludge, and the moisture content of sludge could be reduced to 60% without additional energy and the generation efficiency increased with the decrease of moisture content from 70% to 60%.

Key words: power plant boiler; circulating fluidized bed; ASPEN PLUS; sludge; incineration simulation

[责任编辑: 王 静]

(上接第 427 页)

5 结束语

通过将尾部烟道吹灰系统由蒸汽吹灰改造为燃气脉冲激波吹灰，不仅有效保证了锅炉尾部受热面的清洁，而且防止了尾部受热面的吹损。为各燃煤电站解决锅炉尾部烟道的积灰及安全问题提供了很好的借鉴经验。

The Application of Gas Pulse Soot in Coal-fired Boiler Rear Flue Blowing

ZHANG Guo-ping  
(Yangcheng International Power Generation Co. Ltd., Jincheng 048000, China)

Abstract: This paper introduced the reasons of changing the rear flue steam blowing into the gas pulse soot blowing. It also stated the work principle, technical characteristics and matters needing attention in operation maintenance of the gas blowing device system, and had a comparison with the steam blowing in security and economic aspects.

Key words: power plant boiler; gas; pulse shock wave blowing; rear flue heating surface; application

[责任编辑: 王 静]

