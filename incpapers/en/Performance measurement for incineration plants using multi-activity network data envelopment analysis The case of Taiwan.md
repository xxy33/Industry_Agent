## Page 1

Performance measurement for incineration plants using multi-activity network data envelopment analysis: The case of Taiwan

Po-Chi Chen a,*, Ching-Cheng Chang b, c, Ming-Miin Yu d, Shih-Hsun Hsu c

a Department of International Business, Chung Hua University, 707, Sec.2, WuFu Rd., Hsinchu 300, Taiwan, ROC
b Institute of Economics, Academia Sinica, 128 Academia Road, Sec 2, Nankang, Taipei 115, Taiwan, ROC
c Department of Agricultural Economics, National Taiwan University, 1, Sec. 4, Roosevelt Road, Taipei 10617, Taiwan, ROC
d Department of Transportation Science, National Taiwan Ocean University, 2, Pei-Ning Road Keelung, 202-24, Taiwan, ROC

ARTICLE INFO

Article history:
Received 3 January 2011
Received in revised form
8 August 2011
Accepted 12 August 2011
Available online 18 September 2011

Keywords:
Incinerator
Russell multi-activity network data
envelopment analysis
Undesirable outputs
Directional distance function

ABSTRACT

This study proposes the use of multi-activity network data envelopment analysis to appraise how incineration plants in Taiwan perform. Sample data from 2006 is used to examine the trade-offs between efficiency enhancement and pollution abatement. The respective efficiencies of the waste treatment and electricity generation are also assessed in a unified framework. The empirical results indicate that it is more important to improve the efficiency of waste treatment activity than of electricity generation activity in order to enhance the overall performance of Taiwan's incinerators. Since ownership, location and length of operations do not in general affect their performance, any improvement has to come from the careful monitoring of each process of the waste treatment operations. Furthermore, given that the policy in Taiwan has moved away from incineration to recycling, the problem of an over-supply of incinerators may become apparent in the near future. Our results indicate that the availability of capacity size may be an important factor when policy-makers consider whether to close down some existing incinerators.

© 2011 Elsevier Ltd. All rights reserved.

1. Introduction

The management of solid waste is one of the major everyday issues that face policy-makers at both national and regional levels (Adamides et al., 2009) as the cities and populations grow, and the needs for waste disposal increase in households and industries. Although waste management practices differ between developed and developing nations, urban and rural areas, and residential and industrial zones (Kuo et al., 2008), incineration is one of the most important activities in an integrated waste management system due to its capacity to destroy hazardous waste, reduce the mass and volume of residues, and recover energy content from unrecyclable as well as recyclable materials having significant heat values (Morselli et al., 2007). Thus, many countries, such as France, Denmark, Sweden, Japan, Korea, Taiwan, and so on, have adopted incineration as one of the tools for treating waste.

On the other hand, incineration has the disadvantage of producing toxic ash and polluted air during the incineration process. In the Kyoto Protocol, the incineration process is regarded as one of the major sources of greenhouse gases. In addition, the disposal of the ash residues is another problem that has to be dealt with, because they may contain toxic chemicals such as dioxins which can be hazardous to the environment and human health. Modern cleaning and emission control technologies such as gas purification can be adopted to lower their hazardous impact significantly.

A number of studies have demonstrated that emissions of toxic pollutants from modern incinerators have a relatively low environmental impact in comparison with other waste disposal activities (McKay, 2002; Mari and Domingo, 2010). According to Chang et al. (2002), Taiwan has adopted the activated carbon injection (ACI) technology for reducing dioxin emissions since 1997. Right now 21 out of 22 plants use the ACI technology (Kuo et al., 2008). However, the removal efficiencies for dioxins pertaining to ACI technology are not always the same and thus should be carefully monitored to ensure its effectiveness.

Previous literature regarding incineration plants covers political, socio-economic, technical, environmental, public health and industrial issues because of its multi-faceted nature. Nevertheless, most studies mainly regard incinerators as typical waste-to-energy utilities, and therefore focus on discussing one of the following:

## Page 2

how to improve their performance on energy recover or how to evaluate their performance on pollution control from an engineering or physical-chemical perspective (Autret et al., 2007; Yang et al., 2007; Morselli et al., 2007; Liamsanguan and Gheewala, 2007; Kuo et al., 2008; Pai et al., 2008; Sharifah et al., 2008; Tsai and Chou, 2006; Huang et al., 2006); how to identify the most appropriate locations and capacities for them since they are not-in-my-back-yard facilities (Alçada-Almeida et al., 2009); how to determine the distribution of the fair funds claimed by the residents for fair damages due to the installation of a new incinerator (Chang et al., 2009; Chiueh et al., 2008); how the risk perceptions of those living near an incinerator affect their psychological well being (Lima, 2004); to what extent the recycling volume would change following the introduction of an incineration tax (Sahlin et al., 2007), and so on. Most research, however, neglects the fact that, in addition to being waste treatment facilities, incineration plants are also production decision making units (DMUs) which provide the services of waste treatment and electricity to the public, with the undesirable pollutants of ash and dioxins being jointly produced. For example, if inefficiency exists during the process of providing waste treatment and electricity services through emitting toxic wastes and pollutants, these outputs should be treated as undesirable and reduced to improve the performance.

It is worth noting that, as undesirable outputs are jointly produced with desirable outputs, it makes sense for us to credit an incineration plant its provision of desirable outputs while making effort to control the toxic emissions from exceeding the environmental regulations. Therefore, whether the incinerators operate efficiently or not affects not only their own operating profitability, but also the cost of waste treatment and the quality of the environment they deliver to the public. Measuring and monitoring the production efficiency performance of incinerators are thus important steps for incinerator operators and policy-makers to detect management problems.

The major purpose of this study is to propose a multi-activity network data envelopment analysis (DEA) model to appraise the relative performance of incineration plants in Taiwan in which desirable and undesirable outputs are included simultaneously. DEA is a performance evaluation method that has the advantages of requiring neither price information nor a behavioral assumption in its construction. It is particularly useful when no objective standard is available to define efficient performance. The best-practice waste treatment profiles are developed which serve as standards for efficient plants that can be used as benchmarks for the less efficient ones to improve their performance while complying with the environmental requirements. By adopting this approach, the respective efficiencies from waste treatment to electricity generation and pollutant abatement are assessed in an integrated framework. In particular, the idea of the directional slacks-based inefficiency (SBI) measure developed by Fukuyama and Weber (2009) is incorporated into our model to allow inputs and outputs to change non-proportionally.

To our knowledge, very little research evaluates incineration performance, apart from an unpublished project implemented by COWI, a leading northern European consulting group. The DEA method was applied by COWI to assess the efficiencies of the incineration sector in Denmark, and also pointed out possible areas for improving future operations. Managing any organization requires the capability to effectively measure and analyze information that is generated by business processes (Sarkis and Weinrach, 2001). Thus, our study is intended to evaluate the management of the incineration sector and to provide policy-makers with information on how to upgrade the services of the incinerators.

The remainder of this paper is organized as follows. The next section will describe the efficiency evaluation framework and proposed methods. Then, the dataset is presented in Section three. Section four describes the empirical results. The final section concludes.

2. Methodology

2.1. The framework of incinerator performance evaluation

When developing an evaluation framework for an industry, it is important to organize the inputs, outputs, and production characteristics in a meaningful manner. A typical incinerator processes wastes that have been collected as input materials, and achieves its primary goal, i.e., the treatment (or destruction) of waste. As a secondary benefit, it recovers heat energy (i.e., cogeneration) from the combustion process (Yang et al., 2007). It thus consists of two production activities, namely, waste treatment and energy recovery (electricity generation). In the waste treatment activity, the plant operator employs labor, incineration equipment, and incurs other costs to sort and homogenize the feed waste before entering the incineration process. The hot air and gasses emerging from the incineration produces heat, which is then used by the energy recovery equipment (steam turbine-generator), labor and other operating costs to produce electric power as a secondary output to the public. In this study, we will provide efficiency measures on both activities. Note that our efficiency measure on energy recovery is based on the best-practice benchmark, and therefore focused on how each plant operates relative to its peers. In contrast, the conventional energy conversion efficiency is a ratio between outputs and inputs used and thus represents the engineering aspect of a conversion technology.

Fig. 1 provides a graphical representation of the operational activities and input/output relationships as mentioned. Specifically, these two activities are linked to each other via the disposed refuse as an intermediate product, since it is the output of the waste treatment activity, but is then utilized as an input in generating electric power. In the meantime, labor and other costs are shared in both activities. Ashes and dioxin emissions are jointly produced during incineration, causing environmental and health concerns, but they can be reduced by additional engineering or biological treatment as well as effective management on cleaning and proper removal of dust, slag, and other toxic materials. These additional treatment and technologies requires investment and may increase the operation cost of incineration plants.

Accordingly, the overall performance of an incinerator comprises several dimensions including the efficiencies of waste treatment, electricity production and pollutant abatement. Nevertheless, as Tone and Tsutsui (2009) pointed out, traditional DEA models deal with measures of the relative efficiency of DMUs regarding multiple inputs vs. multiple outputs, and neglect the intermediates and the relationships linking the different activities. Consequently, it is difficult to provide individual DMU managers with specific information regarding the sources of inefficiency within their DMUs (Lewis and Sexton, 2004).

In order to overcome this weakness, Färe and Grosskopf (2000) established the relationships among different production processes in their network DEA (NDEA) model, where more structure can be added to the model to better suit the application. Once this relationship is established, it provides insight regarding the sources of inefficiency and process-specific guidance to DMU managers in order to help them improve the DMU's efficiency (Yu, 2008). Tone and Tsutsui (2009) modified Färe and Grosskopf's model to incorporate the idea of a slack-based measure (SBM), and proposed the

## Page 3

network SBM (NSBM), which is non-radial in nature and is suitable for measuring efficiencies when inputs and outputs may change non-proportionally. However, Tone and Tsutsui's NSBM only considers the linking activity characteristics in the multi-division organizations and fails to take into account the problem of shared inputs between processes, which is very likely to appear in multi-division organizations, as well as the possibility of by-products of undesirable outputs.

In this study, we adopt the idea of Fukuyama and Weber (2009) to construct a Russell multi-activity network DEA (RMNDEA) model by combining the NSBM with Russell (1987) directional measure of inefficiency. Similar to NSBM, our model involves a non-radial measure which allows the degree of inefficiency for each input or output to be different, and hence can account for all the inefficiencies associated with the radial and non-radial slacks. More importantly, the adoption of the directional distance function allows us to gauge performance in terms of the increased output of goods and reduction in the output of bads simultaneously. To sum up, by using the RMNDEA model, we can cope with the problems of intermediates, shared inputs and undesirable outputs in a unified framework and obtain the efficiencies for each process or for each input and output at the same time.

The next section presents the proposed RMNDEA model, which incorporates the production relationship in Fig. 1. Because the DEA efficiency measure is a relative measure based on a reference technology specified, it is required to determine the orientation of the model before the efficiency measure is derived. In this study, the orientation is mixed. Since all feed waste entering the incinerators have to be treated, efficiency in the first stage should thus be evaluated in the sense of seeking the maximum contraction of inputs without altering the level of outputs, and is thus input-oriented. By contrast, given the volume of waste being treated, we would like to identify the maximum potential increase in energy recovery and the maximum reduction in pollutants as well. Therefore, for the electricity generation process, the efficiency measure is semi-graph orientated. (Färe et al., 1985).

2.2. The Russell multi-activity network DEA model (RMNDEA)

Now, the RMNDEA model is constructed according to the production characteristics of the incineration plants. Consider that there are \(k = 1, \ldots, K\) DMUs (incineration plants), and that each DMU engages in both waste treatment and electricity generation activities. Let \(X_k^T = (x_{1k}^T, x_{2k}^T, \ldots, x_{Fk}^T)\) and \(X_k^C = (x_{1k}^C, x_{2k}^C, \ldots, x_{Dk}^C)\) denote the dedicated input vectors associated with the treatment and generation activities, respectively, while \(X_k^{TC} = (x_{1k}^{TC}, x_{2k}^{TC}, \ldots, x_{Ck}^{TC})\) is the variable input vector shared by both activities of DMU \(k\). Because \(x_{ck}^{TC}\) is a shared input, it is assumed that some portion \(\mu_{ck}\) of this shared input \(c\) is allocated to the treatment activity, and the remaining \((1 - \mu_{ck})\) to the generation activity, in which \(\mu_{ck}\) is a decision variable to be determined by the DMU \(k\). Thus, for the treatment activity, \(X_k^T\) and \(\mu_k X_k^{TC}\) are employed to produce the intermediate output vector \(Y_k^I = (y_{1k}^I, y_{2k}^I, \ldots, y_{Rk}^I)\). In turn, the generation activity uses \(X_k^C\) and \((1 - \mu_k)X_k^{TC}\) associated with \(Y_k^I\) to jointly produce desirable output vector \(Y_k^C = (y_{1k}^C, y_{2k}^C, \ldots, y_{Mk}^C)\) and undesirable output vector \(B_k^C = (b_{1k}^C, b_{2k}^C, \ldots, b_{jk}^C)\), where \(\mu_k\) is the shared vector of DMU \(k\).

Accordingly, there are two production possibilities, \(T^T\) and \(T^G\), in our RMNDEA model, in which the production technology of \(T^T\) with constant returns to scale for the treatment activity can be defined as follows:

\[
T^T = \left\{ (x, y) : \sum_{k=1}^{K} z_k^T x_k^T \leq x_j^T \right\} \quad f = 1, \ldots, F, \\
\sum_{k=1}^{K} z_k^T \mu_{ck} x_{ck}^{TC} \leq \mu_{ck} x_{ck}^{TC} \quad c = 1, \ldots, C, \\
0 < \mu_{ck} < 1 \quad c = 1, \ldots, C, \\
\sum_{k=1}^{K} z_k^T y_{rk}^I = y_r^I \quad r = 1, \ldots, R, \\
z_k^T \geq 0 \quad k = 1, \ldots, K \right\} \quad (1)
\]

Furthermore, the production technology of \(T^G\) with constant returns to scale for the generation activity is:

## Page 4

\[
T^G = \left\{ (x, y, b) : \sum_{k=1}^{K} z_k^G x_{dk}^G \leq x_d^G \right. \quad d=1, \ldots, D, \\
\left. \sum_{k=1}^{K} z_k^G (1-\mu_{ck}) x_{ck}^G \leq (1-\mu_{ck}) x_{ck}^G c=1, \ldots, C, \right. \\
\left. 0 < \mu_{ck} < 1 \quad c=1, \ldots, C, \right. \\
\left. \sum_{k=1}^{K} z_k^G y_{rk}^G = y_r^G \quad r=1, \ldots, R, \right. \\
\left. \sum_{k=1}^{K} z_k^G y_{mk}^G \geq y_m^G \quad m=1, \ldots, M, \right. \\
\left. \sum_{k=1}^{K} z_k^G b_{jk}^G = b_j^G \quad j=1, \ldots, J, \right. \\
\left. z_k^G \geq 0 \quad k=1, \ldots, K \right.
\]

(2)

\[
\begin{align*}
L_c & < \mu_c < U_c \quad c=1, \ldots, C \tag{3-11}
\end{align*}
\]

In this model, the constraints (3-1)-(3-4) consist of the input-oriented technology of the waste treatment activity in which \(\beta_{ck}^T\) is the contraction rate of each shared input for DMU \(k'\). The semi-graph-oriented technology of the energy generation activity is formulated by the constraints (3-5)-(3-10) in which \(\beta_{mk}^{Gy}\) is the expansion rate of good outputs, while \(\beta_{jk}^{Gb}\) and \(\beta_{ck}^{Gb}\) are the contraction rates of bad outputs and shared inputs in the generation process, respectively. The equal weights of the objective function imply that the two production processes are equally important in estimating the overall performance.

It is noted that the dedicated inputs \(X^T\) and \(X^G\) in constraints (3-1) and (3-5) are both treated as quasi-fixed inputs so that they are not allowed to adjust in the short run and the constraints are in

\[
D \xrightarrow{RMN} \left( x^k, y^k, b^k; g \right) = \beta^{RMN} = \max_2 \left\{ \sum_{c=1}^{C} \beta_{ck}^{Tx} + \frac{1}{3} \left( \sum_{c=1}^{C} \beta_{ck}^{Gx} + \sum_{m=1}^{M} \beta_{mk}^{Gy} + \sum_{j=1}^{J} \beta_{jk}^{Gb} \right) \right\} \tag{3}
\]

(3)

Subject to

a. Waste treatment activity:

\[
\sum_{k=1}^{K} z_k^T x_{fk}^T = x_{fk}^T \quad f=1, \ldots, F, \tag{3-1}
\]

\[
\sum_{k=1}^{K} z_k^T \mu_{ck} x_{ck}^TG \leq \left( 1 - \beta_{ck}^{Tx} \right) \mu_{ck} x_{ck}^TG \quad c=1, \ldots, C, \tag{3-2}
\]

\[
\sum_{k=1}^{K} z_k^T y_{rk}^T = y_{rk}^T \quad r=1, \ldots, R, \tag{3-3}
\]

\[
z_k^T \geq 0 \quad k=1, \ldots, K \tag{3-4}
\]

b. Energy generation activity:

\[
\sum_{k=1}^{K} z_k^G x_{dk}^G = x_{dk}^G \quad d=1, \ldots, D, \tag{3-5}
\]

(3)

equal signs. If \(X^T\) and \(X^G\) are adjustable, we can instead impose constraints \(\sum_{k=1}^{K} z_k^T x_{fk}^T \leq (1 - \beta_{fk}^{Tx}) x_{fk}^T\) and \(\sum_{k=1}^{K} z_k^G x_{dk}^G \leq (1 - \beta_{dk}^{Gx}) x_{dk}^G\), respectively. In constraint (3-11), we also impose bounds for shared inputs to ensure that there is 'no free lunch' in which \(L_c\) and \(U_c\) are associated with the lower bound and upper bound given to the various shared inputs.

The equality constraints (3-3) and (3-7) on the intermediate products show that the linking activities also remain unchanged. That is, as Tone and Tsutsui (2009) indicated, the condition of a "fixed" link is imposed. In our case, this specification implies that the amount of refuse incinerated by each plant is limited to its current level in the short run.

Under these constraints, the optimal solution is evaluated by the waste treatment activity (\(\beta_{RMN}^T = \frac{1}{C} \sum_{c=1}^{C} \beta_{ck}^{Tx}\)) and electricity generation activity (\(\beta_{RMN}^G = \frac{1}{3} \left( \frac{1}{C} \sum_{c=1}^{C} \beta_{ck}^{Gx} + \frac{1}{M} \sum_{m=1}^{M} \beta_{mk}^{Gy} + \frac{1}{J} \sum_{j=1}^{J} \beta_{jk}^{Gb} \right)\)), and provides us with the overall technical inefficiency measure (\(\beta_{RMN}^{RMN} = \text{TIE}\)) for incineration plant \(k'\) with its two components \(\beta_{RMN}^{T} = \text{TIE} \cdot \text{T}\) and \(\beta_{RMN}^{G} = \text{TIE} \cdot \text{G}\). The \(\beta_{RMN}^{RMN}\) takes a value of zero if

## Page 5

and only if the incineration plant's waste treatment and electricity generation activities are both technically efficient at the same time, i.e., \(\rho_{RMN}^T = \rho_{RMN}^G = 0\). Its value is greater than zero if and only if the incineration plant is technically inefficient in at least one of the two sub-processes.

Furthermore, the overall inefficiency measure can be decomposed by each input used and output produced: \(\beta_{ck}^{Tx}\) are the inefficiency measures for each variable input used in the treatment process, and \(\beta_{ck}^{Gx}\), \(\beta_{mk}^{Gy}\) and \(\beta_{jk}^{Gb}\) are the inefficiency measures for variable inputs, desirable outputs and undesirable outputs, respectively, in the energy generation process. Therefore, one of the advantages of this model is that it can help us to identify the sources of inefficiency along with the direction and extent to which they can be improved.

The above model implicitly assumes that all incineration plants face similar demand for waste treatment from the local residents and commercial sector. However, it is known that some external factors such as socio-economic or demographic differences can also influence the efficiency of an incineration plant. Therefore, the following constraint can be added to the treatment process of the RMNDEA to capture such effects:

\[\sum_{k=1}^{K} z_k^T e_{hk}^T \leq e_{hk}^T, \quad h = 1, \ldots, H \tag{4}\]

where the \(e_{hk}, h = 1, \ldots, H\), are the uncontrollable external variables with a positive effect on the efficiency faced by DMU \(k\).

3. Empirical background and dataset

3.1. Waste treatment and incinerators in Taiwan

Taiwan is a small and densely populated country located in the eastern part of Asia, with a total population of more than 23 million and a total area of 36,189 km² in 2008 (Kuo et al., 2008). In recent decades, economic improvement has led to an increasing amount of municipal solid waste (MSW). Due to the difficulties in acquiring land for landfills and the maturity of MSW incineration technology, the Environmental Protection Administration (EPA) of Taiwan decided to use incineration as the major disposal method for solid waste starting in 1986. Moreover, in order to avoid the Not-in-My-Backyard (NIMBY) effect, the EPA allowed each county government to build its own incinerator to handle the local waste. Therefore, as of 2006, there were 22 incinerators nationwide processing up to 53% of solid waste each year (refer to Table 1).

In response to the environmental hazards caused by incineration, the EPA initiated a "Zero Waste" policy in 2003 to allay growing concerns over the environmental impacts of incineration.

Since then, recycling and the traditional methods of composting have become more popular. As shown in Table 1, the rate of recycling increased dramatically from 5.75% to 34.97% during the years 2000–2006, while the amount of refuse disposed of by incineration decreased from 4.32 to 4.16 million tons during the 2002–2006 period.

This decrease has attracted the attention of the operators of incineration plants and the EPA. Given that the policy has moved away from incineration to recycling, the over-supply of incinerators could pose a threat to the operation of the inefficient ones. In this study, we employ a sample data for 2006 to gauge the efficiency performance of the 22 incineration plants in Taiwan. A directional distance function is used to construct a modified DEA model in accordance with the production characteristics of incineration plants, while allowing for a differentiation between desirable (waste disposal and energy) and undesirable outputs (ashes and air pollution). This extension can help us to account for all the efficiencies that the model can identify, and demonstrate not only the trade-offs between site and facility efficiencies, but also the trade-offs between desirable and undesirable outputs.

3.2. Data description

The operation data on each incineration plant come from the 2007 Yearbook of Environmental Protection Statistics released by Taiwan's EPA. The data on emissions of pollutants can be obtained from the monthly monitoring database in the EPA website http://ivy4.epa.gov.tw/swims/?ctype=B&cid=swims&oid=www. Note that because the dioxin emission level is collected by a selective sampling procedure, there could be large variations in data quality. Nevertheless, a continuous sampling procedure with an 1-hour interval up to 5 times with CALUX bioassay method has been adopted since 2004 to enlarge the sample size and to enhance data accuracy.

As shown in Fig. 1, there are three inputs, one intermediate outputs and one external factor in the treatment process. The three inputs include two variable inputs, namely, labor and other costs, and one fixed input, incineration capacity, in which the variable inputs are also shared by the generation process. Labor is defined as expenditure on personnel. Other costs include the costs of gas purification, administration, maintenance, overheads, and other operations. The grate waste is the output in the treatment process, while it is also one of the inputs in the energy generation process. As for the external factor, plants located in rural areas may not have as strong a demand for waste disposal as those located in urban areas due to differences in income level and lifestyle. Therefore, we also consider the average family income to capture the economic influences on each plant's performance.

In the generation process, there are four inputs and three outputs. The four inputs contain two shared inputs (labor and other costs), one intermediate input of grate waste, and the generation capacity as the fixed input in this process. Instead of using electricity generation, the good output is defined as the electricity sold, since some of the electric power produced is used as an input in the waste treatment process.

As for the bad outputs, it is known that during the thermal process, residual products such as fly ashes, bottom ashes, waste water, dioxins, heavy metals and other pollutants (e.g., CO, NOx, SOx, etc) are generated (Shih and Ma, 2010). High concentrations of heavy metals such as lead, cadmium, copper, and zinc often present in fly ashes (Lam et al., 2010). On the other hand, it is generally accepted that dioxins (also referred to as PCDDs/PCDFs or chlorinated organics) are generated in the post-furnace by de novo or precursor synthesis, and their formation rates are related to the operating condition as well as carbon and metal contents in fly

## Page 6

Table 3 Overall inefficiency and its decompositions.

| Plant | Overall inefficiency | From waste treatment | From energy generation | Average inputs | Variable output | Good output | Bad outputs |
|-------|----------------------|----------------------|------------------------|--------------|----------------|------------|-------------|
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|       |                      |                      |                        |              |                |            |             |
|      

## Page 7

Table 4Further decomposition of inefficiency by individual input and output.

| Plant | Waste treatment (β^Tk) | Energy generation (β^Gk) | Energy generation (β^Gk) |
|-------|----------------------|-------------------------|-------------------------|
|       | Average | Labor | Others | Average | Labor | Others | Average | Ash | Dioxin |
| s1    | 0.708      | 0.727    | 0.689  | 0       | 0     | 0     | 0       | 0     | 0     |
| s2    | 0.671      | 0.693    | 0.650  | 0       | 0     | 0     | 0       | 0     | 0     |
| s3    | 0.107      | 0.105    | 0.109  | 0       | 0     | 0     | 0       | 0     | 0     |
| s4    | 0.404      | 0.477    | 0.331  | 0       | 0     | 0     | 0       | 0     | 0     |
| s5    | 0           | 0        | 0      | 0       | 0     | 0     | 0       | 0     | 0     |
| s6    | 0           | 0        | 0      | 0       | 0     | 0     | 0       | 0     | 0     |
| s7    | 0.593      | 0.593    | 0.593  | 0       | 0     | 0     | 0       | 0     | 0     |
| s8    | 0.422      | 0.505    | 0.339  | 0       | 0     | 0     | 0       | 0     | 0     |
| s9    | 0.377      | 0.481    | 0.273  | 0       | 0     | 0     | 0       | 0     | 0     |
| s10   | 0.604      | 0.539    | 0.669  | 0.177   | 0.041 | 0.312 | 0.423   | 0.122 | 0.725 |
| s11   | 0           | 0        | 0      | 0       | 0     | 0     | 0       | 0     | 0     |
| s12   | 0.608      | 0.578    | 0.638  | 0.319   | 0.297 | 0.340 | 0.089   | 0.178 | 0     |
| s13   | 0.205      | 0.148    | 0.262  | 0.039   | 0     | 0.077 | 0.177   | 0.144 | 0.210 |
| s14   | 0.638      | 0.661    | 0.614  | 0       | 0     | 0     | 0       | 0     | 0     |
| s15   | 0           | 0        | 0      | 0       | 0     | 0     | 0       | 0     | 0     |
| s16   | 0.471      | 0.415    | 0.526  | 0.426   | 0.314 | 0.537 | 0.274   | 0     | 0.549 |
| s17   | 0.870      | 0.860    | 0.880  | 0.561   | 0.530 | 0.591 | 0.217   | 0     | 0.433 |
| s18   | 0           | 0        | 0      | 0       | 0     | 0     | 0       | 0     | 0     |
| s19   | 0.726      | 0.686    | 0.766  | 0       | 0     | 0     | 0       | 0     | 0     |
| s20   | 0.491      | 0.423    | 0.559  | 0.526   | 0.444 | 0.608 | 0.385   | 0.143 | 0.628 |
| s21   | 0.646      | 0.595    | 0.697  | 0.652   | 0.601 | 0.702 | 0.035   | 0.010 | 0.060 |
| s22   | 0.785      | 0.754    | 0.816  | 0.411   | 0.326 | 0.496 | 0.277   | 0     | 0.553 |
| mean  | 0.424      | 0.420    | 0.428  | 0.141   | 0.116 | 0.167 | 0.085   | 0.027 | 0.144 |
| s.d.  | 0.293      | 0.290    | 0.304  | 0.225   | 0.200 | 0.254 | 0.139   | 0.058 | 0.250 |
| max   | 0.870      | 0.860    | 0.880  | 0.652   | 0.601 | 0.702 | 0.423   | 0.178 | 0.725 |
| min   | 0           | 0        | 0      | 0       | 0     | 0     | 0       | 0     | 0     |

are 0.116 and 0.167, respectively. This suggests that the improvements in both inputs are of equal importance in either process. As for the inefficiencies in relation to bad outputs, a somewhat different pattern is revealed in which the inefficiency scores of the dioxins are much larger than those of ashes for most of the inefficient plants. This indicates that although none of the Taiwan's plants exceeds the dioxin emission limits of EPA, there is still room to achieve lower-cost operations by reducing excess resources while maintaining or improving environmental quality through benchmarking.

4.2. Comparisons of performances based on operating factors

We now turn to consider whether the internal characteristics, such as the ownership, area, capacity and length of operation, affect the performance of plants. For ownership, because of historical and political reasons, the 22 incinerators in Taiwan are built and operated in accordance with several types of arrangements including: (1) public: those owned and operated by the local governments; (2) private: those built by the government but run by outside firms on contract; (3) BOT (Build Own Transfer): those built and operate the plants for a fixed number of years by outside firms, and then transferred to the local government. According to Table 5, the BOT plants appear to have the smallest inefficiency scores in terms of the overall performance. When comparing the public and private plants, it is interesting to find that the technical efficiency of the private plants is somewhat inferior to that of the public ones. In terms of the individual process, the public plants operate more efficiently in waste treatment but less in energy generation than the private ones, implying that they pay more attention to their primary goal of waste disposal, but less to selling electricity. Nevertheless, the Kruskal–Wallis test results in Table 5 shows that all p-values are all greater than 0.1, which suggest that there are no significant differences among different ownership. Note that since there are only 2 plants in the BOT group, we exclude them from the sample and perform the test again. This, however, does not change our conclusion.

Next, if we separate plants into three regions based on their geographic location, it can be found that plants located in the central region appear to be more efficient than those in the other two regions. Those located in the southern Taiwan perform the worst in the energy generation process. The test results also show that these results are not different statistically at the 10% significance level.

As for the impacts of capacity, because the construction cost of an incinerator is often enormous and, others being equal, most incinerators share similar maintenance requirements, it is expected

Table 5
Comparing inefficiency by ownership, area, size, and length of operation.

| Overall treatment | Waste treatment | Energy generation | Average | Variable inputs | Good output | Bad outputs |
|-------------------|------------------|-------------------|---------|----------------|-------------|-------------|
| **1. By ownership** |                  |                   |         |                |             |             |
| public            | 0.255            | 0.376             | 0.134   | 0.176          | 0.164       | 0.061       |
| private           | 0.277            | 0.464             | 0.090   | 0.149          | 0.016       | 0.105       |
|

## Page 8

that a plant with a larger operating capacity is more likely to exhibit economies of scale and benefit from lower-costs. The third and fourth parts of Table 5 present the performance measures classified by both of the incineration and generation capacities. The incineration capacities in this study range from 300 to 1800 tonnes/day and generation capacities range from 2326 to 49,000 kw/day (please refer to Table 2). We divide them into 2 and 3 groups, respectively. The test results confirm our expectations that larger incineration plants tend to be more efficient than the smaller ones.

Finally, the impact of length of operation is tested by the Pearson correlation coefficients. The results are displayed in Table 5. It is expected that years of operation should be positively correlated with the inefficiency measures because the more the years of operation, the older the equipment employed and the greater the cost of maintenance. However, none of the measures listed in Table 5 exhibit a positive relationship at the 5% significance level, which reveals that years of operation is not a critical factor in the performance of plants.

Generally speaking, the results of the comparison indicate that, with the exception of capacity size, neither ownership nor geographic location and length of operation have any significant impact on the performance of plants. Our case study implies that when designing a waste treatment plant, the economy of size is very important for the plant seeking to stand competitive while ensuring minimal release of harmful substances into the environment.

4.3. Policy implications

It has been found that, by using the RMNDEA model, the overall operating performance in terms of the ability to transform inputs used into outputs produced for each plant is calculated. The results obtained allow us to tell which plants operate inefficiently, how much in percentage terms each plant can be improved as well as where the plant needs to improve the most compared to its peers. This information may have important policy implications for both the operators of the plants and the policy-makers in the government.

The results show that there is a great deal of room for efficiency improvement on input uses. This suggests the need for the inefficient plants to mainstream cost saving by maximizing use of existing inputs and reducing redundancy in procurement. As for the policy-makers, the results can serve as a reference for the government to decide which plant would be a prime candidate for restructuring or termination. As mentioned previously, the refuse disposal policy in Taiwan had moved away from incineration to recycling and thus, in the near future, the over-supply of incinerators may pose a threat to the continuous operation of some of the existing plants. Then, the following question is "Which plants ought to be terminated?" From technical standpoint, the years of operation would be a major consideration since one would expect that more up-to-date incinerators would provide better performance. However, our results suggest that some incinerators are sized incorrectly and waste resources that can be used more wisely elsewhere. Thus, size should be the determining factor of an incinerator's operating efficiency and needs to be given due consideration in policy decisions.

In addition, fees for treating solid waste are usually pre-arranged with the local governments which cover a wide range from NT\(^\text{3}\) 739 to NT\(^\text{3}\) – 147 per metric ton. The negative fee means that rather than getting the waste treatment fee from the government, the plant instead pays the government to buy waste for treatment. This huge range suggests a wide bargaining potential. The inefficiency measures can serve as a reference for the government to vary the fees when renewing their contract, or alternatively as a basis for designing an incentive scheme to minimize pollution levels.

5. Conclusions

In this paper, we propose an efficiency measure to appraise the performance of incineration plants in Taiwan. Through decomposing the overall performance scores into waste treatment and energy generation processes, we can identify the sources of inefficiency. We find that the inefficiencies are mainly from inputs use in the waste treatment process and thus careful monitoring is needed to make significant progress. Ownership, location and years of operation do not affect the plants' performance in general. However, the size of the operation needs to be given due considerations when the policy-makers prepare the termination list.

Future research could further explore factors affecting the efficiency of energy conversion in the electricity generation process. We can also investigate the feedback effects from the electricity generation into the waste treatment. This is a "loop system" in the production network model mentioned by Cook et al. (2010) which requires a new measure of inefficiency. In addition, as the proposed model is conditional on the values of pre-assigned weights for two processes, one interesting follow-up would be to incorporate survey-based methodologies or expert opinions to determine these weights.

Acknowledgement

The authors wish to thank three anonymous referees for their comments and suggestions. This research is supported by National Taiwan University of the Republic of China under contract No. NTU-97R0064-41.

References

Adamides, E.D., Mitropoulos, P., Giannikos, I., Mitropoulos, I., 2009. A multi-methodological approach to the development of a regional solid waste management system. Journal of the Operational Research Society 60, 758–770. Alçada-Almeida, L., Coutinho-Rodrigues, J., Current, J., 2009. A multiobjective modeling approach to locating incinerators. Socio-Economic Planning Sciences 43, 111–120. Autret, E., Berthier, F., Lusezaneac, A., Nicolas, F., 2007. Incineration of municipal and assimilated wastes in france: assessment of latest energy and material recovery performances. Journal of Hazardous Materials B139, 569–574. Chang, M.-B., Lin, J.-J., Chang, S.-H., 2002. Characterization of dioxin emissions from two municipal solid waste incinerators in Taiwan. Atmospheric Environment 36, 279–286. Chang, N.-B., Chang, Y.-H., Chen, H.-W., 2009. Fair fund distribution for a municipal incinerator using gis-based fuzzy analytic hierarchy process. Journal of Environmental Management 90, 441–454. Chiueh, P.-T., Loa, S.-L., Chang, C.-L., 2008. A GIS-based system for allocating municipal solid waste incinerator compensatory fund. Waste Management 28 (12), 2690–2701. Cook, W.D., Liang, L., Zhu, J., 2010. Measuring performance of two-stage network structures by DEA: a review and future perspective. Omega 38, 423–430. Färe, R., Grosskopf, S., Lovell, C.A.K., 1985. The Measurement of Efficiency of Production. Kluwer Academic Publishers, Boston. Färe, R., Grosskopf, S., Lovell, C.A.K., Pasurka, C., 1989. Multilateral productivity comparisons when some outputs are undesirable: a nonparametric approach. Review of Economics and Statistics 71, 90–98. Färe, R., Grosskopf, S., 2000. Network DEA. Socio-Economic Planning Sciences 34, 35–49. Fukuyama, H., Weber, W.L., 2009. A directional slacks-based measure of technical inefficiency. Socio-Economic Planning Sciences 43 (4), 274–287. Huang, C.-M., Yang, W.-F., Ma, H.-W., Song, Y.-R., 2006. The potential of recycling and reusing municipal solid waste incinerator ash in Taiwan. Waste Management 26, 979–987. Kuo, J.-H., Tseng, H.-H., Srinivasa Rao, P., Wey, M.-Y., 2008. The prospect and development of incinerators for municipal solid waste treatment and characteristics of their pollutants in Taiwan. Applied Thermal Engineering 28, 2305–2314. Lam, C.H.K., Ip, A.W.M., Patrick Barford, J., McKay, G., 2010. Use of incineration MSW ash: a review. Sustainability 2, 1943–1968. Lewis, H.F., Sexton, T.R., 2004. Network DEA: efficiency analysis of organizations with complex internal structure. Computers and Operations Research 31 (9), 1365–1410.

## Page 9

Liamsanguan, C., Gheewala, S.H., 2007. Environmental assessment of energy production from municipal solid waste incineration. The International Journal of Life Cycle Assessment 12 (7), 529–536. Lima, M.L., 2004. On the influence of risk perception on mental health: living near an incinerator. Journal of Environmental Psychology 24, 71–84. Mari, M., Domingo, J.L., 2010. Toxic emissions from crematories: a review. Environment International 36, 131–137. McKay, G., 2002. Dioxin characterisation, formation and minimisation during municipal solid waste (MSW) incineration: review. Chemical Engineering Journal 86, 343–368. Morselli, L., Luzi, J., De Robertis, C., Vassura, I., Carrillo, V., Passarini, F., 2007. Assessment and comparison of the environmental performances of a regional incinerator network. Waste Management 27, 585–591. Ni, Y., Zhang, H., Fan, S., Zhang, X., Zhang, Q., Chen, J., 2009. Emissions of PCDD/Fs from municipal solid waste incinerators in China. Chemosphere 75, 1153–1158. Pai, T.Y., Chiou, R.J., Wen, H.H., 2008. Evaluating impact level of different factors in environmental impact assessment for incinerator plants using GM (1, N) Model. Waste Management 28 (10), 1915–1922. Russell, R.R., 1987. On the axiomatic approach to the measurement of technical efficiency. In: Eichhorn, W. (Ed.), Measurement in Economics: Theory and Application of Economic Indices. Physica-Verlag, Heidelberg, pp. 207–217. Sahlin, J., Ekvall, T., Bisaillon, M., Sundberg, J., 2007. Introduction of a waste incineration tax: effects on the Swedish waste flows. Resources, Conservation and Recycling 51, 827–846. Sarkis, J., Weinrach, J., 2001. Using data envelopment analysis to evaluate environmentally conscious waste treatment technology. Journal of Cleaner Production 9, 417–427. Sharifah, A.S.A.K., Abidin, H.Z., Sulaiman, M.R., Khoo, K.H., Ali, H., 2008. Combustion characteristics of Malaysian municipal solid waste and predictions of air flow in a rotary kiln incinerator. Journal of Material Cycles and Waste Management 10 (2), 116–123. Shih, H.-C., Ma, H.-W., 2010. Assessing the health risk of reuse of bottom ash in road paving. Chemosphere 82 (11), 1556–1562. Tone, K., Tsutsui, M., 2009. Network DEA: a slacks-based measure approach. European Journal of Operational Research 197, 243–252. Tsai, W.-T., Chou, Y.-H., 2006. An overview of renewable energy utilization from municipal solid waste (MSW) incineration in Taiwan. Renewable and Sustainable Energy Reviews 10, 491–502. Yang, W., Nam, H.-S., Choi, S., 2007. Improvement of operating conditions in waste incinerators using engineering tools. Waste Management 27, 604–613. Yu, M.-M., 2008. Assessing the technical efficiency, service effectiveness, and technical effectiveness of the world's railways through NDEA analysis. Transportation Research, Part A 42, 1283–1294.

