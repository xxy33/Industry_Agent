## Page 1

城市生活垃圾焚烧炉燃烧室三维辐射传热的Monte-Carlo解法

吕亮，吴占松
（清华大学热能工程系，北京 100084）

摘要：以某发电厂的400 t/d往复移动式炉排垃圾焚烧炉为对象，采用燃烧室三维辐射传热的Monte-Carlo法对炉内的温度分布和各壁面上的热流分布进行求解。并将计算结果与实际运行数据进行了对比，二者十分符合。分析了能束中心点发射和随机点发射模型的温度分布。计算表明：采用中心点发射模型会使温度偏高15℃左右，不同的烟气吸收系数K对计算结果没有显著的影响。
图8表1参4
关键词：环境工程学；垃圾焚烧炉；Monte-Carlo解法；辐射传热；三维
中图分类号：X705 文献标识码：A

Three-dimensional Monte-Carlo Modeling of Radiative Transfer in a Municipal Solid Waste Incinerator

LU Liang, WU Zhan-song
(Department of Thermal Engineering, Tsinghua University, Beijing 100084, China)

Abstract: Taking a 400 t/d MSW (Municipal Solid Waste) traveling grate plant of incineration in Tianjin as study object, three-dimensional Monte-Carlo method is used to study temperature and wall flux distribution in this MSW incinerator. The calculating results are compared with operating data. The comparison indicates that the model can predicate temperature field in incinerator chamber adequately. Moreover, two different emission models, central-point and random-point model, are calculated respectively, the results reveal that the temperature obtained from central-point model is higher about 15℃ than random-point model. The gas absorption coefficient K has no distinct affect through the results used different K. Figs 8, table 1 and refs 4.
Keywords: environmental engineering; waste incinerator; Monte-Carlo; radiative transfer; three-dimensional

在众多的垃圾处理方法中，焚烧法以其高容积率、处理彻底、可回收热能等优点而成为一种被广泛接受的处理方式，尤其在发达国家得到了较多应用。其中机械炉排焚烧炉是目前大型生活垃圾焚烧炉的主流型式，其结构示于图1。燃烧过程在绝热燃烧室（图中假想面以下部分，也称I燃室）中完成；热烟气从I燃室出来进入烟气余热回收区对水冷壁放热。从图中可以看出：这种炉子的结构不规则，大大不同于电站锅炉。为了设计效率高、燃烧充分、长期安全运行以及仿真培训的需要，必须详细了解炉内的流动、燃烧和传热过程。若采用零维传热模型只能给出燃烧室的平均特性而不能描述炉内的温度分布和热流分布，而其结构的不规则也限制了一维分段模型的应用。因此，采用三维辐射传热模型是非常有必要的。三维辐射传热计算方法主要有3种[1]：热流法、分区法和Monte-Carlo法。热流法是把

## Page 2

空间的辐射问题近似简化为沿二维或者三维空间坐标方向的几个辐射热流,因此它在计算原理上就存在着误差。分区法的原理是将炉膛容积和炉膛面积进行分区,认为每个区的温度和介质性质均匀,它的难点在于计算各个区域间的总热交换面积,对于复杂结构的炉型,总热交换面积的求解是十分困难的。

Monte-Carlo法是一种随机的统计方法,和分区法一样,它也要把炉膛空间和炉膛面积划分成若干小体积单元和小面积单元,认为每个单元的温度和介质性质均匀。热辐射本质上是光子传播能量的过程,因此将各单元的辐射能量划分成若干能束,认为每个能束在空间不衰减,其辐射方向和射程按随机法则决定,然后按照方向和射程决定该能束被哪个单元吸收,按各个小体积和小面积单元顺序反复进行,求出各个单元吸收的辐射热流。

1 基本方程

1.1 单元划分及能束的发射方程

将炉膛划分为 \(M\) 个小体积单元 \(dV\) 和 \(N\) 个小面积单元 \(dA\)。对于任意 \(1\) 个小体积单元 \(dV\) 有:

\[
4\sigma KT_g^d dV = \Phi_h + \Phi_r + \Phi_c
\] (1)

式中: \(K\)——烟气的吸收系数

\(T_g\)——小体积单元 \(dV\) 中的烟气温度, \(K\)

\(\Phi_h\)——\(dV\) 中的放热流量, 比如燃烧放热

\(\Phi_r\)——\(dV\) 中的辐射吸热流量

\(\Phi_c\)——以对流方式向 \(dV\) 传递的热流量

图1 烧炉结构及 Monte-Carlo 计算分区简图

Fig 1 Sketch of the incinerator and its Monte-Carlo calculation partitioning

对于任意一个小面积单元 \(dA\) 有:

\[
\varepsilon_0\sigma T_g^d dA = \Phi_a + \Phi_r + \Phi_c
\] (2)

式中: \(\varepsilon_0\)——壁面黑度

\(T_g\)——小面积单元 \(dA\) 的壁面温度

\(\Phi_a\)——\(dA\) 上通过壁面工质的净吸热流量, 对于绝热壁面, 此项为0

\(\Phi_c\)、\(\Phi_r\)——\(dA\) 中的对流及辐射换热流量

每个小单元划分为 \(N\) 个能束, 对于每一个能束, 由介质中的布格尔定律求出能束的辐射射程 \(s\) 为:

\[
s = -\frac{1}{K} \ln(1 - R_s)
\] (3)

\(0 \le R_s < 1\), 为一个随机数。

而辐射的方向角 \(\theta\) 和 \(\eta\) 仍然可以用随机数 \(R_\theta\) 和 \(R_\eta\) 来确定。对于小体积单元, 向各个方向的辐射机会均等, 有:

\[
\theta = 2\pi R_\theta
\] 

\[
\eta = \cos^{-1}(1 - 2R_\eta)
\] 

而对于小面积单元, 只能向沿法线方向的辐射, 有:

\[
\eta = \cos^{-1}\sqrt{1 - R_\eta}
\] 

确定了射程和方向角后, 从任意一点 \((x_1, y_1, z_1)\) 发射的能束, 其接收点的坐标为:

\[
z_2 = z_1 + s \cdot \sin \eta \cdot \cos \theta
\] 

\[
x_2 = x_1 + s \cdot \sin \eta \cdot \sin \theta
\] 

\[
y_2 = y_1 + s \cdot \cos \eta
\] 

在任一单元中, \(N\) 个能束的发射点位置也是根据单元的中心坐标 \((x_0, y_0, z_0)\) 由随机法则决定, 如:

\[
x_{i1} = x_{i0} + (R_s - 0.5)\Delta x
\] 

当计算的随机距离 \(s\) 足够大时, 能束 \(n_i\) 可能碰到壁面。假定壁面是漫射灰表面, 则 \(n_i\) 有可能被壁面吸收, 也有可能被反射, 其能否被吸收, 也由随机法来计算。已知壁面的黑度 \(\varepsilon_b\), 取一个随机数 \(R_s\), 若满足 \(R_s \le \varepsilon_b\), 则该能束被壁面吸收, 该处壁面获得了一个能束的能量。否则, 能束在该壁面处被反射, 且这部分能量大小不发生变化, 只是方向发生改变, 其方向角仍用上述处理面积单元的方法计算。但是, 其吸收距离应当从原距离 \(s\) 中减去从原发射点到反射点的距离 \(s_0\)。

\[
s^* = s - s_0
\] 

1.2 小单元的能量方程

在确定了每个小单元的所有能束的吸收位置后, 可以建立起能量方程。

小体积单元的能量方程为:

\[
4K\sigma T_g^d dV = \sum_{i=1}^{M} R_{wi,j} \Phi_{wi} + \sum_{i=1}^{N} R_{wi,j} \Phi_{wi} + \Phi_s (4)
\] 

式中, \(R_{wi,j}\) 表示小体积单元 \(dV\) 发射出的 \(N\) 个能束中被小体积单元 \(dV\) 吸收的份额。\(R_{wi,j}\) 意义相

## Page 3

同。

小面积单元的能量方程为：

\[
\varepsilon_{b} \sigma T_{b i} d A_{i} = \sum_{i=1}^{M} R_{b i j} \Phi_{b i} + \sum_{i=1}^{N} R_{b i i} \Phi_{b i} + \Phi_{b} \quad (5)
\]

对于绝热壁面有 \(\Phi_{b} = 0\)，对于垃圾料层表面 \(\Phi_{b}\) 的计算涉及到料层内垃圾的水分析出、挥发分热解以及固定碳燃烧等过程，笔者已另外撰文叙述。

每个单元都有一定的体积和面积，所以其发射的能束有可能被自身吸收，此部分能量没有从单元中发射出去，在计算每个单元的辐射能时应当首先把这部分能量扣除，所以：

\[
\Phi_{b i} = (1 - a_{b i}) 4 K \sigma T_{b i} d V_{i} \quad (6)
\]

\[
\Phi_{b i} = (1 - a_{b i}) \varepsilon_{b} \sigma T_{b i} d A_{i} \quad (7)
\]

式中，\(a_{b i}\) 和 \(a_{b i}\) 是单元 \(d V_{i}\) 和 \(d A_{i}\) 的自身吸收系数，等于被自身吸收的能束个数 \(n_{b}\) 除以能束总数 \(N_{b}\)。

将式(6)和式(7)分别代入式(4)和式(5)可以建立一个 \(M + N\) 个能量方程组成的方程组，可以迭代求解各个单元的温度。

## 2 方程求解

计算过程见图2，编程语言采用Fortran。首先假定各个单元的温度 \(T_{b i}\)，这里取为1000K。然后对每个单元用Monte-Carlo法进行计算，求出其每个能束的吸收位置，再由能量方程(4)和(5)，求解得到新的温度，反复迭代直到精度满足计算要求。

图2 Monte-Carlo法计算程序流程图  
Fig 2 Calculation flow chart by the Monte-Carlo method

## 3 计算结果

以天津双港垃圾焚烧厂的400 t/d焚烧炉为计算对象。炉排长度 \(X = 11.2 \, \text{m}\)，分为4段；炉排宽度为 \(Z = 6.78 \, \text{m}\)。在额定工况下，垃圾处理量为4.63 kg/s，垃圾热值为6140 kJ/kg，一次风量为16.58 kg/s，没有投入二次风和助燃油。炉内空间及壁面划分有784个单元；其中体积单元有 \(M = 408\) 个，每个单元的体积为 \(dV = 1.0 \times 1.0 \times 1.13 \, (\text{m}^3)\)；面积单元有 \(N = 376\) 个，每个单元的面积为 \(dA = 1.13 \, \text{m}^2\)。烟气的吸收系数 \(K\) 对计算结果的影响不大，所以取为常数，对火焰区 \(K = 0.77 \, \text{m}^{-1}\)，对烟气区 \(K = 0.4 \, \text{m}^{-1}\)。能束的个数必须达到 \(10^5\) 量级，所以取每个单元的能束个数为 \(N_{b} = 150\)，则总能束数为 \(1.176 \times 10^5\) 个。绝热壁面的黑度 \(\varepsilon_{b} = 0.85\)，假想面的黑度 \(\varepsilon_{b} = 1.0\)，垃圾表层黑度 \(\varepsilon_{b} = 0.90\)。

### 3.1 在额定工况下的炉内温度分布

表1为3个温度测点 \(T_{1}\)、\(T_{2}\)、\(T_{3}\) 的计算值和现场实测值的对比。其中 \(T_{1}\) 位于1燃室上方，运行时需保证它不低于850℃；\(T_{2}\) 代表了水平烟道的入口温度，\(T_{3}\) 位于燃尽炉排末端上方，一般保证它不超过500℃，否则说明燃烧状况不好，在燃尽炉排上还有一定量未燃烧的垃圾；\(T_{0}\) 在现场并没有测点，它代表了1燃室出口的混合平均温度，实测值一栏的 \(T_{0}\) 是理论燃烧温度。

表1 3个温度测点计算值与实测值对比  
Tab. 1 Comparison of calculated temperature with measured ones at 3 different points

|    | \(T_{1}\) | \(T_{2}\) | \(T_{3}\) | \(T_{0}\) |
|---|---|---|---|---|
| 计算值/℃ | 864.9  | 596.8  | 455.1  | 929.8  |
| 实测值/℃ | 842.4  | 583.4  | 475.3  | 913.6  |
| 误差/%  | 2.68   | 2.29   | 4.26   | 1.78   |

图3为炉膛中心截面(\(Z = 2.825 \, \text{m}\))温度分布。从图中可以看出：\(X = 4.5\)、\(Y = 0.5 \, \text{m}\)处温度最高，此处为炉排的中部，说明垃圾的挥发分在这里析出速度最大，且在离开料层后即发生剧烈燃烧。图4为 \(X = 5.5 \, \text{m}\) 处截面温度分布。从图中可以看出，沿炉膛深度方向(\(Z\)方向)上，温度分布是中心对称的。

### 3.2 在额定工况下炉内各表面的辐射热流分布

图5中曲线1为垃圾层表面中心处接受的辐射热流量，曲线2为前墙 \(Y = 0.5 \, \text{m}\) 处的热流量。同样可以看出：在炉排中后部位置处的壁面接收的辐射热流量最大。

### 3.3 随机点发射和中心点发射模型的对比

能束发射过程的模拟可以是随机点发射或者中心点发射，对于二者的区别可以从2方面进行考察。

(1) 可以考察辐射能逸出系数 \(\phi\)，其定义为单

## Page 4

### 图 3 \(Z = 2.825 \, \text{m}\) 截面（与前墙平行）温度分布

**Fig 3** Temperature distribution over a cross-section at \(Z = 2.825 \, \text{m}\) (parallel to the front wall)

### 图 4 \(X = 5.5 \, \text{m}\) 截面（与前墙垂直）温度分布

**Fig 4** Temperature distribution over a cross-section at \(X = 5.5 \, \text{m}\) (perpendicular to the front wall)

### 图 5 辐射热流量分布曲线

**Fig 5** Distribution of radiation heat flux

元实际发射的热流量与按 \(4\sigma KT^4_g dV\) 计算的热流量之比。图 6 给出了采用不同模型计算得到的 \(\phi\) 与理论计算值的对比。从图中可以看出，随机点发射模型得出的 \(\phi\) 与理论计算值十分接近，而中心点发射模型与理论值的差距较大。(2) 可以考察炉内的温度分布。图 7 给出了采用随机点和中心点发射在 \(Z = 2.825 \, \text{m}\)，\(Y = 4.5 \, \text{m}\) 处炉膛温度分布曲线。从图中可以看出，中心点发射模型在此处计算出的温度偏高约 \(15^\circ \text{C}\)。

### 3.4 吸收系数 \(K\) 的影响

图 8 为烟气区吸收系数 \(K = 0.4\) 和 \(K = 0.6\) 时炉内温度分布。从图中可以看出：吸收系数的变化对炉内温度分布并没有显著的影响，因此在实际计算中可以取为常数。

### 图 6 体积单元的辐射能逸出系数 \(\phi\)

**Fig 6** Unit volume's radiation energy emission coefficient \(\phi\)

### 图 7 不同发射模型的温度分布

**Fig 7** Temperature distribution obtained with the different emission models

对炉内温度分布并没有显著的影响，因此在实际计算中可以取为常数。

### 图 8 吸收系数 \(K\) 不同时的温度分布

**Fig 8** Effect of changing absorption coefficient \(K\) on temperature distribution

### 4 结 论

应用 Monte-Carlo 方法求解垃圾焚烧炉燃烧室内三维辐射换热问题，可以方便地求得燃烧室的温度分布和壁面热流量分布。现场运行数据与计算结果是十分吻合的。因此，可以用此方法分析在各种工况下焚烧炉燃烧室的运行情况，计算得出的热流量分布可以作为炉膛设计及材料选取的依据。

### 参考文献：

[1] 秦裕琨. 炉内传热[M]. 北京：机械工业出版社，1991：165-175.  
[2] 王应时，范维程，周力行，等. 燃烧过程数值计算[M]. 北京：科学出版社，1986：154-156.  
[3] 孙昭星. 锅炉燃烧室辐射换热的 Monte-Carlo 解法[J]. 电机工程学报，1984 4(4)：49-58.  
[4] 马晓茜. 垃圾焚烧炉热力模型研究[J]. 化学工程，2000，28(4)：36-40.

