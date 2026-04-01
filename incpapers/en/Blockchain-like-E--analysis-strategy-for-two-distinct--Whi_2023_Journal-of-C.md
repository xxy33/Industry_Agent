## Page 1

Blockchain-like \( E_\alpha \) analysis strategy for two distinct "White-box" modeling methodologies to simulate the incineration of oily sludge

Yuanfeng Qi \(^{a,b,c,*}\), Wei Wang \(^{a,b}\), Xiao Quan \(^{a,e}\), Chenxi Fan \(^{a,c}\), Baoxin Ge \(^{b,c,e}\), Chang Xu \(^{b,c}\), Mingyang Cui \(^{c}\), Qinyan Yue \(^{d}\), Baoyu Gao \(^{d}\), Yue Gao \(^{d,*}\), Kai He \(^{b,c,e,**}\)

\(^{a}\) School of Environmental and Municipal Engineering, Qingdao University of Technology, Qingdao, 266033, PR China  
\(^{b}\) Jiangsu ATK Environmental Engineering Co., Ltd., Wuxi, 214000, PR China  
\(^{c}\) Sinochem Environment Equipment Engineering (Liang Su) Co., Ltd., Wuxi, 214000, PR China  
\(^{d}\) School of Environmental Science and Technology, Shandong University, Qingdao, 266237, PR China  
\(^{e}\) School of Civil Engineering, Sun Yat-sen University, Zhuhai, 519082, PR China

**ARTICLE INFO**

Handling Editor: Prof. Jiri Jaromir Klemeš

Keywords:
Activation energy analysis  
Kinetic models  
Oily sludge  
Non-isothermal incineration  
Data reproducibility

**ABSTRACT**

The upstream oily sludge (UOS) incineration process conducted in a co-current flow rotary kiln was examined by TG/DTG/DSC thermal analysis and simulated by distinct "White-Box" kinetic models. Inspired by the "Blockchain" idea, novel activation energy (\(E_\alpha\)) analysis strategy was first put forward to overcome the questions encountered in the modeling processes. Thermal analysis indicated UOS incineration was a non-isothermal process formed by three reaction stages. Full-range \(E_\alpha\) analysis combined with core-point \(E\) analysis revealed three multi-step reactions were respectively carried out in the three stages of UOS incineration, and each multi-step reaction was dominated by a specific single-step reaction. The "White Box" kinetic models utilized to simulate the original TG data were respectively established via the Sectionalized Single-step Reaction Approach (SSRA) and the Gaussian-Distributed Activation Energy Model (G-DAEM). Data reproducibility evaluation indicated the "kinetic triplet" of the dominant single-step reaction was beneficial for the construction of SSRA models, and the "kinetic triplet matrix" of the multi-step reaction was rewarding for the establishment of G-DAEM models. Discrepancy analysis manifested the efficiency of G-DAEM models was superior to that of SSRA models because G-DAEM models are more flexible in depicting the complex UOS incineration process.

**1. Introduction**

Attributing to the urgent demand for energy and resource, the development of oil and gas industries in China were booming in the past decade (Hu et al., 2013). Annually, a large amount of upstream oily sludge (UOS) is generated from the upstream oil production processes, such as petroleum exploitation (Hu et al., 2013), drilling operations (Njuguna et al., 2022), crude oil dehydration (Gao et al., 2021), and crude oil storage (Hochberg et al., 2022). The high content of bio-toxic complex (Hu et al., 2020) as well as the bio-restrictive petroleum hydrocarbons (Hamidi et al., 2021) endow UOS with toxicity and ignitability features. As a consequence of the risk to biological ecology and human security, safety management of UOS is compulsory because UOS has been assigned as hazardous waste to the Toxic Residual List of China (China, 2021; Qi et al., 2022). Recently, various eco-friendly techniques are proposed for UOS disposals, such as extraction and separation (Zhang et al., 2022), gasification (Xu et al., 2014), solidification (Gao et al., 2021), incineration (Cao et al., 2022), and pyrolysis (Li et al., 2022). Oxygen-enriched incineration via rotary kiln incinerator (Ma et al., 2011) is a superior technique, which is highlighted by the "4E-properties" (Huber et al., 2016), i.e., Energy recovery, Economic efficiency, Environmental safety, and Ease of implementation. However, attributing to the complex mass-to-energy transformations (Gan et al., 2022) and the temperature-varying operating procedure of the rotary kiln incinerator (detailed in Section 3.1), a precise simulation of the UOS incineration process is challenging.

A variety of mass- or energy-based thermal analysis techniques (Li et al., 2022) are utilized to examine the mass or energy variations throughout the UOS incineration process, such as thermogravimetry

* Corresponding author. School of Environmental and Municipal Engineering, Qingdao University of Technology, Qingdao, 266033, PR China.  
** Corresponding author. School of Environmental Science and Technology, Shandong University, Qingdao, 266237, PR China.  
*** Corresponding author. Jiangsu ATK Environmental Engineering Co., Ltd., Wuxi, 214000, PR China.  
E-mail addresses: qiyuanfeng@qut.edu.cn (Y. Qi), ygao@sdu.edu.cn (Y. Gao), hekai7@mail.sysu.edu.cn (K. He).

https://doi.org/10.1016/j.jclepro.2022.135678  
Received 8 October 2022; Received in revised form 15 December 2022; Accepted 16 December 2022  
Available online 19 December 2022  
0959-6526/© 2022 Elsevier Ltd. All rights reserved.

## Page 2

Terminologies

Abbreviations
ANN Artificial Neural Network
ASTM American Society for Testing and Materials
DEVD Dynamic \( E_d \) Variation Degree
DSC Differential Scanning Calorimetry
DTA Differential Thermal Analysis
DTG Derivative Thermogravimetry
FNN Fuzzy Neural Network
FWHM Full Width at Half Maximum
G-DAEM Gaussian-Distributed Activation Energy Model
ICTAC International Confederation for Thermal Analysis and Calorimetry
MSE Mean Square Error
PFD Probability Density Function
PT Peak Temperature
SSRA Sectionalized Single-step Reaction Approach
TG Thermogravimetry
UOS Upstream Oily Sludge

Symbols
A pre-exponential factor (s\(^{-1}\))
E the activation energy (KJ mol\(^{-1}\))
R gas constant (8.314 J K\(^{-1}\) mol\(^{-1}\))
N finite series level of \( P(u) \)
T reaction temperature (K)
\( \alpha \) conversion degree (%)
\( \beta \) heating rate (K min\(^{-1}\))
\( u \) the independent variable of \( P(u) \), \( u = \frac{E_a}{RT_a} \)

Subscripts
\( \alpha \) certain conversion degree
\( i \) the i-th heating rate
\( |j| \) the \( j^{th} \) single-step reaction
\( t \) certain reaction time
mean mean value

orioniginal data
\( p \) the peak point in the DTG curve
on extrapolated onset point
end extrapolated end point
sh peak-shoulder
0.05/0.95 \( \alpha \) is 0.05/0.95
reg regenerated data

Functions
\( D(E) \) distribution of \( E_d \)
\( f(\alpha) \) the reaction mode
\( g(\alpha) \) the integral form of the reaction mode
\( K(T) \) Arrhenius rate constant
\( P(u) \) temperature integral function
\( Y(\alpha) \) function for solving the \( A \) and \( f(\alpha) \) or \( g(\alpha) \)
\( \Phi(E, T) \) natural exponential function of \( -g(\alpha) \)

Algorithms
Friedman algorithm algorithm to calculate \( E_d \) with DTG data
FWO algorithm the Flynn-Wall-Ozawa algorithm
Kissinger peak algorithm algorithm to calculate \( E_p \) and \( A_p \) of DTG peak
KAS algorithm the Kissinger-Akahira-Sunose algorithm
Starink algorithm a modified FWO algorithm

Quotation marks
“Black-Box” models models established by way of machine learning
“Block” segmented by “Fingerprints”
“Blocks” formed by adjacent “Block”
“Fingerprints” five feature points of DTG curves
“kinetic triplet” a combination of E, A, and f (α)
“kinetic triplet matrix” matrix of “kinetic triplet”
“multi-step reaction” a reaction has a “kinetic triplet matrix”
“single-step reaction” a reaction has a constant “kinetic triplet”
“White-Box” models models established on thermal parameters
“four big questions” four problems in the modeling process

(TG), derivative thermogravimetry (DTG), differential thermal analysis (DTA), differential scanning calorimetry (DSC). Thermal data of mass-to-energy transformations that emerged in UOS incineration processes are recorded and visualized by way of various thermal curves (Vyazovkin et al., 2011, 2020). Meanwhile, models are considered an efficient method to interpret various thermal data (Li et al., 2022; Liu et al., 2020; Qi et al., 2021) for the simulation of complex thermal curves, which can be roughly categorized as “Black-Box” models and “White-Box” models. On the one hand, “Black-Box” models are established via machine learning (Zhuang et al., 2022; Tang et al., 2022), such as Artificial Neural Networks (ANN) (Naqvi et al., 2018) and Fuzzy Neural Networks (FNN) (Zhang and Tao, 2018). Thermal curves are reappeared or simulated by the well-trained “Black-Box” models (Zhuang et al., 2022). The “Black-Box” models mainly focus on the statistical features of thermal data, however, details of the reactions that participated in the mass-to-energy transformations are omitted during the modeling process. On the contrary, “White-Box” models (Lin et al., 2019; Mandapati and Ghodke, 2021) are constructed on thermal kinetic parameters of the reactions involved in the mass-to-energy transformation process. The parent formula depicted in Eq. (1) is the cornerstone for the “White-Box” model construction (Chen et al., 2022), which is derived from the theoretical reaction rate equation. Specifically, Func.1 (or Func.2) in Eq. (1) is a certain “single-step reaction” that occurred under isothermal (or non-isothermal) conditions (Vyazovkin et al., 2011). By solving the precise “kinetic triplet” (Chen et al., 2022), i.e., the activation energy (E), the pre-exponential factor (A), and the reaction mode (f(α)), “White-Box” models could be straightforwardly established for an accurate simulation of the thermal curves.

\[
\begin{align*}
\text{Func.1:} \quad \frac{d\alpha}{dt} &= K(T)f(\alpha) = A \exp \left( -\frac{E}{RT} \right) f(\alpha); \\
\text{Func.2:} \quad \frac{d\alpha}{dT_a} &= K(E_a, T_a)f(\alpha) = \frac{A_a}{\beta_i} \exp \left( -\frac{E_a}{RT_a} \right) f(\alpha); \\
\text{d}T_a &= \beta_i d\alpha; \quad K(E_a, T_a) = A_a \exp \left( -\frac{E_a}{RT_a} \right)
\end{align*}
\]

Where \( \alpha \) is the extent of conversion of the reactant to products, and \( \alpha = \frac{W_i - W_e}{W_i - W_c} \times 100\% \) or \( \frac{1 - W_i / W_i}{1 - W_e / W_i} \times 100\% \) which could be calculated by the initial, instantaneous, and final weight of the UOS sample (\( W_i, W_e, \) and \( W_e \)) in TG data. \( t \) is the reaction time; \( \beta_i \) is the heating rate; \( R \) is the gas constant and \( f(\alpha) \) is the reaction mode. In Func.1, \( K(T), A, E, \) and \( T \) denoted the Arrhenius rate constant, the pre-exponential factor, apparent activation energy, and the constant reaction temperature under isothermal conditions; and \( K(E_a, T_a), A_a, E_a, \) and \( T_a \) in Func.2 denoted those parameters conducted under non-isothermal conditions at a certain \( \alpha \).

Because the “kinetic triplet” of a strict “single-step reaction” is

## Page 3

unique and substantially unchanged (Vyazovkin et al., 2011; Wang et al., 2018a), a model established via Eq. (1) is appropriate to simulate an incineration process conducted under a single-step reaction. However, the incineration of heterogeneous substances such as heavy oil (Cao et al., 2022), coal (Wang et al., 2022), tar (Wang et al., 2018a), biomass (Boubacar Laouge and Merdun, 2020) as well as UOS (Gan et al., 2022), the related reaction is not a “single-step reaction” but a complex “multi-step reaction”, which indicate the “kinetic triplet” is not constant but varies with the extension of the incineration process. If the “White-Box” model was arbitrarily established on Eq. (1) for a multi-step reaction, the data reproducibility (Chen et al., 2022) of the model (i.e., the accuracy of the simulated data regenerated from the model) can not be guaranteed, and the discrepancy between the simulated thermal curves and the actual ones will significant (Siddiqi et al., 2021). Therefore, when the incineration process of complex substances is simulated by a “White-Box” model, the “four big questions” should be clarified (Vyazovkin et al., 2020; Qi et al., 2021; Iwasaki et al., 2020): First, whether the reaction that occurred throughout the incineration process a single-step or multi-step? Second, if the reaction was multi-step but dominated or restricted by a single-step sub-reaction, is the parent formula (Eq. (1)) adequate for the modeling of the multi-step reaction? Third, when the “White-Box” models are utilized to simulate the actual thermal curves, which factor(s) affect the data reproducibility of the model? And last, how to trace the discrepancy between the simulated thermal curve and the actual thermal curve? The International Confederation for Thermal Analysis and Calorimetry (ICTAC) Kinetics Committee suggested that activation energy analysis (i.e., \(E_a\) analysis) (Qi et al., 2021) is a promising tool to overcome to the first two questions, in addition, various \(E_a\) calculation algorithms have been proposed in their early reports (Vyazovkin et al., 2011). Unfortunately, procedure of \(E_a\) analysis is not specified. Recently, Iwasaki (Iwasaki et al., 2020) and other researchers (Zhu et al., 2023; Rasool et al., 2021) surveyed the factors that affect the data reproducibility of the model, however, methods to trace the discrepancy between the simulated data and the actual thermal data are not referred. To the best of our knowledge, a systematical \(E_a\) analysis strategy to answer the “four big questions” has not been proposed.

Based on distinct hypotheses on a multi-step reaction, two different types of modeling methodologies (Vyazovkin et al., 2020) are proposed in the past decade. On the one hand, suppose a multi-step reaction is formed with finite and independent sub-reactions (Qi et al., 2021; Chen et al., 2022; Boubacar Laouge and Merdun, 2020; Fawzy et al., 2022), the “White-Box” model of a multi-step reaction is a sum of the models of the single-step sub-reactions. And this type of modeling methodology has been successfully utilized in simulating the pyrolysis of hemp stem (Chen et al., 2022) and olive tree pruning residues (Fawzy et al., 2022), and combustion of sida waste (Boubacar Laouge and Merdun, 2020). On account of the multi-step reaction being sectionalized as finite parts, we vividly denoted this modeling methodology as Sectionalized Single-step Reaction Approach (SSRA) in our previous study (Qi et al., 2021). On the other hand, assuming a multi-step reaction is formed with infinite single-step sub-reactions and activation energies of which are following Gaussian distribution (Lancha et al., 2021; Ma et al., 2019; Zhang et al., 2014), the modeling methodology for the construction of the “White-Box” model is colloquially defined as Gaussian-Distributed Activation Energy Model (G-DAEM) (Vyazovkin et al., 2020). G-DAEM models for multi-step reactions have been widely utilized in depicting the thermal decomposition of a complex substance, such as the incineration or pyrolysis of biomass (Zhang et al., 2014), heavy oil (Ma et al., 2019), coal (Jiang et al., 2022), and bitumen (Zanoni et al., 2020). However, the data reproducibility evaluation of “White-Box” models constructed via SSRA and G-DAEM for the simulation of the UOS incineration process are few reported.

The current “White-box” models to simulate the complex UOS incineration process indicate a need to correlate the thermal kinetic behavior analysis of reactions and the data reproducibility evaluation of models. The elucidation of the discrepancy between the actual and the simulated UOS incineration data is a necessary step toward an increased understanding of distinct modeling methodologies. Thus, based on a systematical scrutinization of the UOS incineration process via TG and DSC techniques, a novel Blockchain-like \(E_a\) analysis strategy is first proposed to overcome the universal “four big questions” encountered throughout the modeling process. Two types of “White-box” models for the simulation of the UOS incineration process are constructed via SSRA and G-DAEM modeling methodologies. Lastly, based on the data reproducibility evaluation of the “White-box” models, the discrepancies between the actual and the simulated TG curves are traced and interpreted. With the implementation of the novel Blockchain-like \(E_a\) analysis strategy reported in this study, the “White-Box” model of superior mathematical accuracy and interpretability is achieved to simulate the complex incineration process.

2. Materials and methods

2.1. Pretreatment of raw UOS samples

The raw UOS samples were collected from an oil-water separation tank of an oil production plant in Jiangsu Province, China. The pretreatment schedule was conducted as follows: initially, the visible pebbles of the raw UOS samples were tweezed out; and then the raw UOS samples were dried at 105 °C for 12 h and pressed through a No.100 standard mesh (150 μm of diameter) to remove the fine sand; last, the screened UOS samples were collected, fine-mixed and stored in a glass sample bottle.

2.2. Thermal analysis of the UOS incineration process

The UOS incineration process conducted in a co-current flow rotary kiln incinerator was simulated and examined in an SDT Q600 thermoanalyzer (TA instrument, USA) (Huber et al., 2016), and mass/energy values versus reaction time/temperature were simultaneously recorded via TG/DSC techniques. Around 11–19 mg of UOS sample was pressed as circular lamina (5 mm in diameter) in avoiding of asymmetrical heat-transfer effect (Tran et al., 2022), and then the lamina was settled in a corundum crucible and shifted into the testing platform of the thermo-analyzer. The examining conditions were set as follows: heating rate (\(\dot{\rho}_i\)) was set at 5, 10, 15, and 20 K/min, respectively, and the air-flow rate was constant at 100 ml/min under 102.00 Kpa. Each experiment was performed in triplicate, and the thermal data were recorded and averaged.

2.3. Thermal data/curve treatment and processing

The original TG data recorded from 380 K to 1100 K was employed for the construction of “White-Box” models, in addition, the model established via SSRA (or G-DAEM) modeling methodology was denoted as the SSRA model (or G-DAEM model). The normalization treatment of the original TG data was carried out under the guidance of the American Society for Testing and Materials standards (ASTM E1868-10) (ASTM, 2021): According to equation (1) of ASTM E1868-10, the percent mass loss (%) of UOS simple at a certain operating temperature was initially calculated from the original TG data. Then the percent residual mass (%) was obtained via 100% minus the percent mass loss (%). Hence the original TG data of the UOS incineration process was normalized as the percent residual mass (%). The DTG data were obtained by differentiating the normalized TG data. It should be noted that three types of TG data/curve were referred to in this study: first, the “original TG data/curve”, which was directly recorded by the thermo-analyzer; second, the “normalized TG data/curve”, which was obtained by normalizing the “original TG data/curve” with the method mentioned above; third, the “regenerated TG data/curve”, which was calculated by SSRA model or G-DAEM model. Logically, the “original TG data/curve” was initially

## Page 4

normalized as “normalized TG data/curve” for the construction of the SSRA (or G-DAEM) model, and then the “regenerated TG data/curve” calculated from the SSRA (or G-DAEM) model was utilized to simulate the “original TG data/curve”. The logical relationship between the three types of TG data/curve was illustrated in Fig. S-1.

The OriginPro 2021 software was employed for thermal data processing and modeling, and a variety of algorithms (detailed in section 3.2.2) were programmed with Origin C programming tools. Additionally, the Flynn-Wall-Ozawa (FWO) algorithm (ASTM, 2016) was employed as the control algorithm to calculate the “kinetic triple” (detailed in section 3.3.2) or “kinetic triple matrix” (detailed in section 3.4.1) of the reaction involved in the UOS incineration process.

3. Results and discussion

3.1. Analysis of the UOS incineration process

3.1.1. Details of UOS incinerated in actual rotary kiln incinerator

UOS incinerated in an actual co-current flow rotary kiln incinerator (Fig. 1) is normally controlled by a “staircase-like” operating temperature procedure and monitored by various temperature and weight sensors (Ma et al., 2014). Along with the radial direction of the incinerator (denoted in Fig. 1), the incineration zone is constituted by three successive zones: (i) The preheating zone starts at the inlet of the rotary kiln incinerator and is connected to the feeding system (Huber et al., 2016). Temperature is elevated from ambient temperature to the UOS ignition point under a constant heating rate; (ii). Considerable heat (Fig. 2 c) is released and extracted (Ma et al., 2011; Zhao et al., 2020) in combusting zone, and the incineration temperature is constant or slightly higher than the UOS ignition point; (iii) The ending zone occurs in the secondary combustion chamber (Liu et al., 2023). The incineration temperature is dramatically increased to fuse the residual dust and to burn out the organic compounds (such as dioxins and VOCs) (Shunda et al., 2022). Hence the UOS incinerated in a rotary kiln is a non-isothermal process.

3.1.2. UOS incineration simulated in the thermal analyzer

The TG (normalized), DTG, and DSC curves of UOS incinerated under various heating rates are depicted in Fig. 2, and the original TG curves are supplied in Fig. S-4. Attributing to the temperature hysteresis effect (Chen et al., 2022; Boubacar Laouge and Merdun, 2020; Huang et al., 2022), profiles of TG/DTG/DSC curves, as well as temperatures of various DTG/DSC peak (Table 1), are simultaneously shifted to the right side with the heating rate (β₁) increased from 5 K/min to 20 K/min. Noteworthily, three mass peaks in the DTG curves (Fig. 2 b), three energy peaks in DSC curves (Fig. 2 c), and three weight loss staircases in TG curves (Fig. 2 a) are synchronously emerged, which are just in parallel with the three incineration zones of the UOS incinerated in an actual rotary kiln (Fig. 1).

Furthermore, where a bigger weight loss emerges in the TG curve, there a stronger mass/energy peak is detected in the DTG/DSC curve. To be more specific: (i) The first TG weight loss is 12.93–14.68%, correspondingly, the temperatures of the first DTG peak and the first exothermic DSC peak both emerge within 555.77–584.48 K, which is mainly caused by the decomposition or combustion of heavy or light constituents (Liu et al., 2020; Mo et al., 2021); (ii) The second TG weight loss is 18.12–20.63%, and temperatures of the second DTG peak and the second exothermic DSC peak are located at 704.43–738.17 K, which is generated from the combustion of the heavy petroleum hydrocarbons in UOS sample (Wang et al., 2018b); (iii) The third TG weight loss is 4.16–5.36%, correspondingly, a weak DTG peak and an endothermic DSC peak are detected with the peak values at 921.21–950.97 K. The melting of amorphous silica (Zhu et al., 2023), and the decomposition of carbonate (Mo et al., 2021) or sulfate minerals (Wang et al., 2018b) result in this phenomenon.

3.1.3. Three reaction stages

Feature points (Huang et al., 2022) are of great significance in thermal curves, such as the beginning or ending points of the TG weigh loss staircases (denoted by the horizon blue dash line in Fig. 2 a), and peak points or the peak-shoulder points (Mandapati and Ghodke, 2021) in DTG (Fig. 2 b) curves. Specifically, the precise temperatures of the beginning and ending points of each TG curve are obtained via the extrapolated onset temperature (T<sub>on</sub>) and extrapolated end temperature (T<sub>end</sub>) (Qi et al., 2021). As an example, the T<sub>on</sub> and T<sub>end</sub> of the TG curve (β₁ = 20 K/min) are co-illustrated in Fig. 2 a. And the T<sub>on</sub> and T<sub>end</sub> of TG curves obtained under β₁ = 5, 10, and 15 K/min are depicted in Fig. S-2. In addition, the DTG peak-shoulder (denoted by the blue dash line in Fig. 2 b) is generated from an overlap of the first two DTG peaks. And the peak-shoulder point can be interpreted as a joint that the former reaction is close to the end while the following reaction has just begun (Li et al., 2022; Siddiqi et al., 2021; Chen et al., 2021).

Relying on the T<sub>on</sub> and T<sub>end</sub> of the TG curve as well as the DTG peak-shoulder temperature (T<sub>sh</sub>), three reaction stages involved in the UOS incineration process are segmented: (i) The first stage (hereafter stage 1). The temperature interval of stage 1 ranges from the 1st T<sub>on</sub> to T<sub>sh</sub>; (ii) The second stage (hereafter stage 2). The temperature interval of stage 2 starts from T<sub>sh</sub> to the 1st T<sub>end</sub>, and (iii) The third stage (hereafter stage 3), and the temperature interval of stage 3 ranges from the 2nd T<sub>on</sub> to the 2nd T<sub>end</sub>. One may observe that the first and the second exothermic DSC peak (Fig. 2 c) occurred in stage 1 and stage 2, respectively. The endothermic DSC peak is carried out in stage 3. With the extension of the UOS incineration process conducted under various heating rates, the specific temperatures of the above-mentioned feature points, i.e., T<sub>on</sub>, T<sub>end</sub>, T<sub>sh</sub>, and peak point temperature (T<sub>p</sub>) of DTG are listed in Table 1.

3.2. Blockchain-like \(E_a\) analysis strategy

3.2.1. Procedure

Activation energy (E<sub>a</sub>) plays a dominant role (Chen et al., 2022; Boubacar Laouge and Merdun, 2020; Huang et al., 2022) in “kinetic triplet”. By taking the partial differential of Func.2 (Eq. (1)) in respect of

## Page 5

Table 1
Specific temperatures of the feature points in stages 1, 2, and 3.

| UOS Stages | Specific temperatures of feature points | β₁ = 5 (K/min) | β₁ = 10 (K/min) | β₁ = 15 (K/min) | β₁ = 20 (K/min) |
|-----------|----------------------------------------|----------------|----------------|----------------|----------------|
| Stage 1   | 1st T<sub>on</sub> (K)                         | 506.14         | 520.66         | 527.46         | 535.09         |
|           | T<sub>p</sub> (K)                               | 555.77         | 567.35         | 584.45         | 574.44         |
| Stage 2   | T<sub>sh</sub> (K)                             | 608.14         | 616.06         | 626.89         | 636.22         |
|           | T<sub>p</sub> (K)                               | 704.43         | 709.69         | 717.74         | 738.14         |
| Stage 3   | 1st T<sub>end</sub> (K)                         | 717.95         | 722.80         | 734.07         | 754.44         |
|           | 2nd T<sub>on</sub> (K)                         | 855.97         | 871.26         | 885.02         | 887.48         |
|           | T<sub>p</sub> (K)                               | 921.21         | 954.47         | 938.82         | 950.97         |
|           | 2nd T<sub>end</sub> (K)                         | 959.45         | 985.39         | 989.06         | 1007.46        |

Note.
a the extrapolated onset temperature (T<sub>on</sub>) and extrapolated end temperature (T<sub>end</sub>) are obtained from TG curves, peak-shoulder temperature (T<sub>sh</sub>) and peak temperature (T<sub>p</sub>) is obtained from DTG curves.
b temperature interval of stage 1 ranges from the 1st T<sub>on</sub> to T<sub>sh</sub>.
c temperature interval of stage 2 ranges from the T<sub>sh</sub> to the 1st T<sub>end</sub>; and.
d temperature interval of stage 3 ranges from the 2nd T<sub>on</sub> to the 2nd T<sub>end</sub>.

0. The \( E_a \) value is the slope of the line plotted by \(\ln(\beta_{1,2}^{\text{eff}})\) versus \( T^{-1} \), which is non-significantly varied with diverse \( \alpha \) (Vyazovkin et al., 2011). Otherwise, if \( A \) or \( f(\alpha) \) (or both) is dependent on \( T \), the \( E_a \) value will significantly varies with \( \alpha \), which indicate not a strict single-step reaction but a multi-step reaction will occur (Boubacar Laouge and Merdun, 2020; Fawzy et al., 2022; Tran et al., 2022). Statistically, the “non-significance” or “significance” of \( E_a \) value variation are defined as lower than or higher than 5% (Vyazovkin et al., 2020).

For Single-step reaction:
\[
E_a = -R \left[ \frac{\partial \ln(\beta_{1,2}^{\text{eff}})}{\partial T^{-1}} \right] = 0 \text{ and } \frac{\partial f(\alpha)}{\partial T^{-1}} = 0
\]

(2)

For Multi-step reaction:
\[
E_a = -R \left[ \frac{\partial \ln(\beta_{1,2}^{\text{eff}})}{\partial T^{-1}} \right] = \frac{\partial \ln A}{\partial T^{-1}} - \frac{\partial f(\alpha)}{\partial T^{-1}} \bigg|_a
\]

However, a statistically significant \( E_a \) variation is not a sufficient condition to distinguish a multi-step reaction from a single-step reaction, because ICTAC Kinetics Committee indicated (Vyazovkin et al., 2011) that if a single-step reaction is examined under a broad heating rate region, \( E_a \) variation value will exceed 5% and extend to 10% or more. Analogous conclusions were reported in Laouge’s (Boubacar Laouge and Merdun, 2020) and Chen’s (Chen et al., 2022) studies, and they emphasized the temperature hysteresis effect led to a significant \( E_a \) variation of a single-step reaction. A special case was reminded by ICTAC Kinetics Committee (Vyazovkin et al., 2020): when a multi-step reaction was dominated by a single-step sub-reaction, \( E_a \) variation value of multi-step reaction will be around 15%. Analogous phenomena is frequently reported in the pyrolysis or incineration of complex synthesized materials such as plastic (Zhu et al., 2023) and polymeric waste (Kumar et al., 2023). Therefore, for the reactions that occur in stages 1, 2, and 3 of the UOS incineration process, we recommended when the variations of \( E_a \) value is lower or higher than 10%, a single-step or multi-step reaction can be ascertained. And if the variation of \( E_a \) value is around 15%, a multi-step reaction dominated by a single-step sub-reaction should be further certified. Because SSRA and G-DAEM modeling methodologies focus on diverse hypotheses on a multi-step reaction, the “four big questions” request to be thoroughly overcame. Inspired by the “Blockchain” idea that maintained a database unforgettable and traceable (Yi, 2022), we proposed a “Blockchain-like” \( E_a \) analysis procedure which is detailed as follows:

Fig. 2. TG (a), DTG (b), and DSC (c) curves obtained under various heating rates (\(\beta_i = 5, 10, 15, \text{ and } 20 \text{ K/min}\)).

temperature (\( T \)), the universal expression of \( E_a \) is obtained in Eq. (2) (Cao et al., 2022; Mandapati and Ghodke, 2021; Zhu et al., 2023), which reveals the mathematical relationships between \( E_a \), \( A \), and \( f(\alpha) \) at a certain \( \alpha \). As it was mentioned above, theoretically, \( A \) and \( f(\alpha) \) of a strict single-step reaction are both independent with \( T \), i.e., \(\frac{\partial f(\alpha)}{\partial T^{-1}} = 0\) and \(\frac{\partial \ln A}{\partial T^{-1}} = 0\).

## Page 6

Step 1: Full-range \(E_{\alpha}\) analysis. To scrutinize the tendency of \(E_{\alpha}\) value throughout a stage by various differential and integral calculation algorithms. A multi-step reaction or single-step reaction will be initially affirmed.

Step 2: Core-point \(E\) analysis. The “twin points” emerged at the full width at half maximum peak (FWHM) (Farjas et al., 2010) and the peak point of DTG is the most representative three featured points because the area covered by the three points occupied the majority of the DTG peak. By comparing the \(E\) values of the 3 feature points to the \(E_{\alpha}\) mean value of the full-range, one can confirm a multi-step reaction is dominated by a single-step sub-reaction or not.

Step 3: Dynamic “in-block” \(E_{\alpha}\) variation analysis, which is the core of the “Blockchain-like” \(E_{\alpha}\) analysis strategy. Five points, i.e., 3 feature points as well as the beginning and ending points, divide the DTG curves as four “blocks”. By analyzing the “in-block” \(E_{\alpha}\) variation degree, factors that affected the date reproducibility of “White-Box” models (Chen et al., 2022; Boubacar Laouge and Merdun, 2020) are certified, and discrepancies between the simulated UOS incineration process and the actual UOS incineration process are traced.

3.2.2. Step 1: Full-range \(E_{\alpha}\) analysis

The model-free iso-conversional method (Liu et al., 2020; Mandapati and Ghodke, 2021; Chen et al., 2022) is an objective way of solving the \(E_{\alpha}\) values without the requirement for accurate \(A_{\alpha}\) values and \(f(\alpha)\) expressions. And calculation methods for \(E_{\alpha}\) values are categorized as differential algorithms and integral algorithms (Vyazovkin et al., 2011; Boubacar Laouge and Merdun, 2020). Specifically, differential algorithms are derived from Func.2 of Eq. (1), and differential-featured thermal data (like DTG data) is requested. The Friedman algorithm (Chen et al., 2022; Boubacar Laouge and Merdun, 2020) is greatly applied to calculate \(E_{\alpha}\) value, which is depicted in Eq. (3):

\[
\ln \left[ \beta_i \left( \frac{d\alpha}{dT} \right)_{\alpha} \right] = \ln [A_{\alpha} f(\alpha)] - \frac{E_{\alpha}}{RT_{\alpha,i}}
\]  

(3)

Where \(A_{\alpha}\) is the pre-exponential factor at a given \(\alpha\), \(T_{\alpha,i}\) is the absolute temperature of a given \(\alpha\) under \(\beta_i\). The implementation of this algorithm for \(E_{\alpha}\) and \(\ln [A_{\alpha} f(\alpha)]\) value at a given \(\alpha\) is detailed as follows:

(i) to calculate \(\ln \left[ \beta_i \left( \frac{d\alpha}{dT} \right)_{\alpha} \right]\) values with \(\left( \frac{d\alpha}{dT} \right)_{\alpha}\) of DTG data and the corresponding \(\beta_i\);

(ii) to plot a line via \(\ln \left[ \beta_i \left( \frac{d\alpha}{dT} \right)_{\alpha} \right]\) versus \(\frac{1}{T_{\alpha,i}}\) and linearly fitted;

(iii) \(E_{\alpha}\) value can be solved from the slope of the linearly fitted line, i.e., \(E_{\alpha} = \frac{E_{\alpha}}{R}\).

(iv) value of \(\ln [A_{\alpha} f(\alpha)]\) is the intercept of the linearly fitted line.

Moreover, if the reaction mode of a target reaction is affirmed or hypothesized, the specific expression of \(f(\alpha)\) and value of \(A_{\alpha}\) can be fitted via linear regression of \(\ln [A_{\alpha} f(\alpha)]\). In addition, the Function-Y(\(\alpha\)) is employed in this study to fit \(\ln [A_{\alpha} f(\alpha)]\) for solving \(f(\alpha)\) and \(A_{\alpha}\) value, which is detailed in section 3.3. It should be noted that Function-Y(\(\alpha\)) is only suitable for the target reaction is hypothesized as a single-step reaction.

To integrate Func.2 of Eq. (1) with respect to temperature, the fundamental expression of integral algorithms is obtained in Eq. (4) and Eq. (5). The deduction processes of \(g(\alpha)\) and \(P(u)\) had been reported elsewhere (Qi et al., 2021; Mandapati and Ghodke, 2021; Huang et al., 2022). One may notice that \(P(u)\) has no accurate mathematical solution, hence the approximate approach of \(P(u)\) is conducted by way of keeping a finite series level of \(N\) value.

\[
g(\alpha) = \int_{0}^{\alpha} \frac{d\alpha}{f(\alpha)} = \frac{A_{\alpha}}{\beta_i} \int_{T_0}^{T} \exp \left( -\frac{E_{\alpha}}{RT_{\alpha}} \right) dT = \frac{A_{\alpha} E_{\alpha}}{R \beta_i} p(u), u = \frac{E_{\alpha}}{RT_{\alpha}}
\]  

(4)

\[
P(u) = \int_{\infty}^{u} \frac{e^{-u}}{u^2} du = \frac{e^{-u}}{u^2} \left( 1 - \frac{2!}{u} + \frac{3!}{u^2} - \frac{4!}{u^3} + \ldots \right) \\
= \frac{e^{-u}}{u^2} \sum_{N=1}^{\infty} (-1)^{N-1} \frac{N!}{u^{N-1}}; N \geq 1
\]  

(5)

Where the \(g(\alpha)\) is the integral form of reaction mode-\(f(\alpha)\); \(P(u)\) is the temperature integral function, and the \(N\) value is the finite series level of \(P(u)\). Based on the determination of the \(N\) value, three representative integral algorithms are proposed:

i Kissinger-Akahira-Sunose algorithm (KAS, Eq. (6)). which is developed from the modified C-R equation (Lin et al., 2019; Siddiqi et al., 2021; Jiang et al., 2022). And the solution of \(P(u)\) is simplified as the determination of \(N\) value is 1;

\[
P(u) = \frac{R^2 T_{\alpha}^2}{E_{\alpha}^2} \exp \left( -\frac{E_{\alpha}}{RT} \right)
\]  

(6)

\[
\ln \left( \frac{\beta_i}{T_{\alpha,i}^2} \right) = \ln \left( \frac{A_{\alpha} R}{E_{\alpha} g(\alpha)} \right) - \frac{E_{\alpha}}{RT_{\alpha,i}}
\]  

(7)

ii Flynn-Wall-Ozawa algorithm (FWO, Eq. (7)) is derived from the Doyle approximate equation (Cao et al., 2022; Liu et al., 2020; Mandapati and Ghodke, 2021), and \(P(u)\) is simplified at \(N = 2\). Additionally, FWO is highlighted as a promising algorithm by ASTM E1641-16 (ASTM, 2016), which is utilized as the control algorithm in the following sections.

\[
P(u) = 0.00484 \exp \left( -1.0516 \frac{E_{\alpha}}{RT_{\alpha}} \right)
\]  

(7)

\[
\ln \beta_i = \ln \left[ \frac{A_{\alpha} R}{E_{\alpha} g(\alpha)} \right] - 5.311 - 1.052 \frac{E_{\alpha}}{RT_{\alpha,i}}
\]  

(8)

iii Starink algorithm (Eq. (8)) (Boubacar Laouge and Merdun, 2020; Rasool et al., 2021) is also generated from the Doyle approximate equation but the exponential index value of \(R\), \(T\) as well as \(E\) is simultaneously modified.

\[
P(u) = \frac{R^{1.92} T_{\alpha}^{1.92}}{E_{\alpha}^{1.92}} \exp \left( -1.0008 \frac{E_{\alpha}}{RT_{\alpha}} - 0.312 \right)
\]  

(8)

\[
\ln \left( \frac{\beta_i}{T_{\alpha,i}^{1.92}} \right) = \ln \left[ \frac{A_{\alpha} R^{0.92}}{E_{\alpha} g(\alpha)} \right] - 0.312 - 1.0008 \frac{E_{\alpha}}{RT_{\alpha,i}}
\]  

(8)

\[
E_{\alpha} \text{ obtained under the KAS, FWO, and Starink algorithm is also carried out by linear regression as same as the calculation procedure of the Friedman algorithm. Take FWO (Eq. (7)) algorithm for instance, } E_{\alpha} \text{ is the slope of a fitted line which is plotted by } \ln \

## Page 7

integral algorithms. DTG data is differential-featured and is more sensitive to background noise than integral-featured TG data (Cao et al., 2022; Mandapati and Ghodke, 2021; Boubacar Laouge and Merdun, 2020). Hence \(E_d\) values calculated under KAS, FWO, and Starnik algorithms are superior for modeling use.

Furthermore, \(E_d\) curves of stage 1 and stage 2 display opposite profiles, which confirm the peak shoulder is a joint that links the ending of stage 1 to the beginning of stage 2 (Mo et al., 2021). In combination with Fig. 3 A and B, the trend of \(E_d\) values starting from stages 1 to stage 2 exhibits a volcano-like profile, and the highest \(E_d\) values emerge around the peak-shoulders. Take \(E_d\) curves plotted by the FWO algorithm for instance, when the \(\alpha\) of stage 1 increases from 0.85 to 0.95, \(E_d\) value is sharply accelerated from 125.41 kJ/mol to 139.21 kJ/mol, however, as the incineration process extends to the beginning of stage 2, \(E_d\) surge to 157.48 kJ/mol at \(\alpha = 0.05\). Although reactions of stages 1 and 2 are both exothermic, however, the diverse profiles of \(E_d\) curves indicated the specific reactions that occurred before and after the peak-shoulders are different. Therefore, peak-shoulder points of DTG curves are reasonable for the segmentation of UOS incineration processes in Fig. 2 a.

Average \(E_d\) value (i.e., \(\overline{E_d}\)) calculated from diverse algorithms are approximate (Table 2). In the same stage, \(\overline{E_d}\) values are sequenced as follows: Friedman > FWO \(\geq\) Starnik > KAS. Additionally, one may see that although \(\text{R}^2\) of \(E_d\) gained under the FWO algorithm is slightly lower than from the Starnik algorithm, but the complexity of the calculation process is significantly cut down. Moreover, attributing to the variation of \(E_d\) values versus \(\overline{E_d}\) value, i.e., the variation degree (\(\Delta E_d / \overline{E_d}\)) are significantly higher than 10% (Table 2), the multi-step reaction occurs in stages 1, 2, and 3 of UOS incineration, which is a coincidence with the study reported by Liu (Liu et al., 2020).

3.2.3. Step 2: Core-point E analysis

The peak point (PT) and the point at full width at half maximum peak (FWHM) are significant in DTG curves. The details of the former have been listed in Table 1, and the latter is examined in Fig. 5 d. Specifically, two points at FWHM are obtained in any DTG curve, which can be considered as “twin points”. To denote the left point at FWHM as \(L_{0.5p}\) and the right point at FWHM as \(R_{0.5p}\), the emerging temperatures of \(L_{0.5p}\) and \(R_{0.5p}\) under various heating rates (Fig. 2 b) are obtained in Table 3.

Table 3

Emerging temperatures of the “twin points” at full width at half maximum (FWHM) obtained from DTG curves.

| Heating rate \(\beta_1\) (K/min) | Stage 1 | Stage 2 | Stage 3 |
|-----------------------------|---------|---------|---------|
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R_{0.5p}\) | \(R_{0.5p}\) | \(R_{0.5p}\) |
| \(L_{0.5p}\)                 | \(R

## Page 8

Furthermore, one may observe the area covered by the "twin points" occupy the major region of DTG curves.

Kissinger peak algorithm (Boubacar Laouge and Merdun, 2020; Fawzy et al., 2022; Jiang et al., 2022) is an efficient way of scrutinizing the activation energy of peak point (Ep) that emerged in DTG curves, related reports can be found elsewhere (Cao et al., 2022; Mandapati and Ghodke, 2021; Zhang et al., 2021) and the mathematical derivation process has been supplied in our previous study (Qi et al., 2021). For stages 1, 2, and 3, the activation energy of PT, L0.5p, and R0.5 (which are respectively denoted as Ep, EL-0.5p, and ER-0.5p) calculated via the Kissinger peak algorithm are illustrated in Fig. 4 a, b, and c, respectively. One may see that Ep values are approximately equal to the values of EL-0.5p and ER-0.5p in the same stage. Furthermore, in Fig. 4 d, the mean value of EL-0.5p and ER-0.5p, i.e., Emean is approximate to EL-0.5p, ER-0.5p, and Ep. Specifically, the Emean value of stage 1 (or stage 2) is 113.74 kJ/mol (or 140.59 kJ/mol), which is only 0.84 kJ/mol (or 0.37 kJ/mol) lower than that of Ep1 (or Ep2). On account of the non-significant Ea variation in the major area of the DTG curve, the related sub-reaction can be roughly considered as a single-step reaction, which reveals multi-step reaction in each UOS incineration stage is dominated by a single-step sub-reaction.

3.2.4. Step 3: Dynamic "in-block" Ea variation analysis

As the core of "Blockchain-like" Ea analysis strategy proposed in this study, the dynamic "in-block" Ea variation analysis is utilized in revealing the evolution of a multi-step reaction, the implementation procedure of which is detailed as follows:

(i) "Fingerprints". Five points of each DTG curve, i.e., the point at α = 0.05 and 0.95, the peak point, and the "twin-points" at L0.5p and R0.5p are selected as the "fingerprints". For a better understanding, the location of the five "Fingerprints" of stage 2 operated under βi = 20 K/min is examined in Fig. 5 d. To avoid the influence of physical variation (Li et al., 2022; Mandapati and Ghodke, 2021; Kumar et al., 2023), the point at α = 0.05 and 0.95 are selected to substitute the beginning and the ending points, and activation energies of which are denoted as E0.05 and E0.95. Additionally, the activation energies of the five "fingerprints", i.e., E0.05, E0.95, Ep, EL-0.5p and ER-0.5p are calculated via the FWO algorithm.

(ii) "Block" and "Blocks". With the five "Fingerprints" as well as the activation energies, DTG curves are segmented into four fundamental "Block", which is respectively labeled as B1∈(E0.05, EL-0.5p), B2∈(EL-0.5p, Ep), B3∈(Ep, ER-0.5p) and B4∈(ER-0.5p, E0.95). Additionally, an example of the B1 to B4 is also denoted in Fig. 5 d. the "Blocks" are formed by adjacent fundamental "Block". For instance, B1-2 denoted "Blocks" formed by B1 and B2, similarly, B2-4 is the "Blocks" formed by B2, B3, and B4.

(iii) "DEVD". The dynamic Ea variation degree (DEVD) occurred inside a "Block" or "Blocks" is introduced in Eq. (9). Specifically, when x = y, values of DEVD of Bx-y meant the total variation value of Ea occurs inside a certain fundamental "Block". For instance, the DEVD of B1-1 is the dynamic Ea variation degree occurred inside B1.

\[
\begin{align*}
DEVD \text{ of } B_{x-y} &= \frac{E_{B_{x-y}} - E_{B_{x-y}}^{\text{mean}}}{E_{B_{x-y}}^{\text{mean}}} \times 100\%; \\
x \leq y; \quad x \text{ or } y \in [1, 2, 3 \text{ or } 4]
\end{align*}
\]

(9)

DEVD of Bx-y calculated for stages 1, 2, and 3 of the UOS incineration process are respectively displayed in Fig. 5 a, b, and c by way of the checkerboard diagram. One may see diagonal values of the checkerboard diagram are the DEVD values of the fundamental "Block" in each stage. DEVD of B1-1, B2-2, and B3-3 is approximately equal to 5%, which indicates the reaction that occurred in each fundamental "Block" can be considered as a direct single-step reaction (Mandapati and Ghodke, 2021; Iwasaki et al., 2020). DEVD values of B4-4 are 8.02–16.56%, which means the reaction in the fourth block is a representative multi-step reaction (Boubacar Laouge and Merdun, 2020; Zhu et al., 2023). Furthermore, one can observe that the region covered by "twin-points"

Fig. 4. Core-point E analysis: (a) activation energy of the peak point, Ep, (b) EL-0.5p of L0.5p point at FWHM, (c) ER-0.5p of R0.5p point at FWHM, ER-0.5p; (d) comparison of Ep, EL-0.5p, ER-0.5p, and Emean of stages 1, 2 and 3.

## Page 9

at FWHM is \(B_{2-3}\), which is the area utilized for the core-point \(E\) analysis. The DEVD values of \(B_{2-3}\) are significantly higher than 5%, i.e., 8.37% of stage 1 (Figs. 5 a), 11.54% of stage 2 (Figs. 5 b), and 8.68% of stage 3 (Fig. 5 c), which indicate each sub-reaction of the multi-step reactions of stages 1, 2, or 3 is not a mathematically strict single-step reaction (Jiang et al., 2022; Huang et al., 2022). As more “Blocks” are involved, higher DEVD values are calculated. B4 plays a key role in evaluating the DEVD values of \(B_{1-4}\), (i.e., 29.65% of stage 1, 29.50% of stage 2, and 17.96% of stage 3) which is a coincidence with Cao's study (Cao et al., 2022).

3.3. UOS incineration model established via SSRA methodology

3.3.1. Function-\(Y(\alpha)\)

As “White-Box” models are established via SSRA modeling methodology, the “kinetic triplet” of the dominant single-step reaction is required. Function-\(Y(\alpha)\) (Mandapati and Ghodke, 2021) is a promising way of solving the value of pre-exponential factor (A) and the expression of reaction mode (\(f(\alpha)\) or \(g(\alpha)\)). By rearranging Eq. (3), the differential expression of Function-\(Y(\alpha)\) is depicted in Eq. (10) (Liu et al., 2020; Iwasaki et al., 2020). Furthermore, with the \(E_{\alpha}\) values calculated by Friedman algorithm, A and \(f(\alpha)\) are obtained by fitting the profiles of Function-\(Y(\alpha)\) (Vyazovkin et al., 2011; Mandapati and Ghodke, 2021).

\[
Y(\alpha) = \beta_1 \frac{d\alpha}{dT} \exp \left( \frac{E_{\alpha}}{RT} \right) = Af(\alpha)
\]

\[
if : f(\alpha) = (1 - \alpha)^n; LnY(\alpha) = LnA + Ln(f(\alpha)) = LnA + nLn(1 - \alpha)
\]

(10)

The integral expression of Function-\(Y(\alpha)\) is depicted in Eq. (11), which is obtained by rewriting Eq. (4). Additionally, \(E_{\alpha}\) values calculated via the integral algorithm (KAS, FWO as well as Starink algorithm) are required to plot the curves of Function-\(Y(\alpha)\), and A and \(g(\alpha)\) are obtained by fitting the profiles of Function-\(Y(\alpha)\).

\[
Y(\alpha) = \frac{E_{\alpha}}{R\beta_1} p(u) = \frac{1}{A} g(\alpha)
\]

\[
LnY(\alpha) = Ln(g(\alpha)) - LnA
\]

\[
if : f(\alpha) = (1 - \alpha)^n; g(\alpha) = \begin{cases} if n = 1 & -ln(1 - \alpha) \\ if n \neq 1 & \frac{(1 - \alpha)^{1-n}}{(1 - n)} \end{cases}
\]

(11)

For stages 1, 2, and 3, the curves of Function-\(Y(\alpha)\) plotted by Eq. (10) and Eq. (11) are illustrated in Fig. S-3. Although curves of Function-\(Y(\alpha)\) are plotted via distinct formulas, one may observe that analogous profiles of \(Y(\alpha)\) versus \(\alpha\) are displayed at the same stage. Hence the Function-\(Y(\alpha)\) depicted in Eq. (10) and Eq. (11) is equivalent in solving the “kinetic triplet”, and the only difference is \(LnA\) and \(f(\alpha)\) are obtained via Eq. (10), while \(LnA\) and \(g(\alpha)\) are gained via Eq. (11). Additionally, values of \(LnA\) and expressions of \(f(\alpha)\) or \(g(\alpha)\) obtained by Function-\(Y(\alpha)\) are listed in Table 4 and the specific solution procedure is detailed in the following section.

3.3.2. Solution of “kinetic triple”

To suppose the dominant single-step reaction of each stage of UOS incineration follows the \(N^{th}\)-order, i.e., \(f(\alpha) = (1 - \alpha)^n\) (Qi et al., 2021; Rasool et al., 2021), values of \(LnA\) as well as the reaction order (\(n\)) of \(f(\alpha)\) or \(g(\alpha)\) are obtained by way of linear regression of \(LnY(\alpha)\). With \(E_{\alpha}\) values which have been calculated by Friedman, KAS, FWO, and Starink algorithms (in Table 2), the “kinetic triplet” of the dominated single-step reaction of stages 1, 2, and 3 are obtained in Table 4.

Attributing to the higher coefficient of determination (R\(^2\)), KAS, FWO, and Starink algorithms are superior to that of the Friedman algorithm (Fawzy et al., 2022; Zhang et al., 2021) for the solution of “kinetic triplet”. Henceforth the “kinetic triplet” obtained via KAS, FWO, and Starink algorithms is applied to establish SSRA models. Additionally, the “kinetic triplet” of the dominant single-step sub-reaction in stages 1, 2, and 3 of UOS incineration is depicted in Eq. (12)–(14), respectively.

## Page 10

stage 1 stage 2 stage 3 \(\overline{A} = e^{23.88}\); \(e^{22.84}\); \(e^{40.77}\) \(\overline{E_a}\) obtained from KAS algorithm \(\overline{E_a} = 114.78\); \(g(\alpha) = \frac{(1 - \alpha)^{-0.24}}{0.24}\); \(136.61; \frac{(1 - \alpha)^{0.39}}{0.39}; \frac{317.99}{(1 - \alpha)^{-0.15}}\)  

\[\overline{E_a} \text{obtained from FWO algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starlink algorithm}\]  

\[\overline{E_a} \text{obtained from Starl

## Page 11

(i) sub-reactions involved in the multi-step reaction is 1st order single-step reaction, and the amount of those sub-reactions are maximum (m); (ii) each sub-reaction occurred at a certain \(\alpha\) of the multi-step reaction within a unique and minimum operating temperature interval, and the sub-reaction is independent without interaction. (iii) the "kinetic triplet" of every sub-reaction is constant. As the multi-step reaction extended to a certain \(\alpha\), the values of \(A_{\alpha}, E_{\alpha}\) as well as the expression of \(f(\alpha)\) or \(g(\alpha)\) of the multi-step reaction is equal to the values of \(A_{p}, E_{p}\) and \((1 - \alpha)\) or \(- \ln (1 - \alpha)\) of the corresponding sub-reaction.

One can imagine that there are infinite numbers of single-step sub-reactions involved in a multi-step reaction, and the number of sub-reactions is maximum. The 1st single-step sub-reaction is denoted as \(|1|\) and the last single-step sub-reaction is denoted as \(|m|\). As the multi-step reaction of certain UOS incineration stages is carried out to \(T_{\alpha}\), only the \(j\)th sub-reaction occurs (the extent of conversion throughout the \(j\)th sub-reaction is denoted as \(\alpha_{|j|}\)) (Lança et al., 2021; Zhang et al., 2014). In another word, the \(j\)th sub-reaction is instantaneously finished in a minimum operating temperature interval \((T_{\alpha|j})\). The "kinetic triplet" of the \(j\)th sub-reaction (depicted in Eq. (19)) is \(A_{\alpha|j}, E_{\alpha|j}\), and \(f(\alpha_{|j|})\) or \(g(\alpha_{|j|})\), which are constant and equal to \(A_{p|j}, E_{p|j}\), and \((1 - \alpha|j|)\) or \(- \ln (1 - \alpha|j|)\). With the reaction temperature extended, sub-reactions are carried out one by one, and the "kinetic triplet" of each sub-reaction is a column of the "kinetic triplet matrix" [(3 × m)] of a multi-step reaction, which is depicted in Eq. (20).

\[\begin{cases}
\text{"kinetic triplet" of the } j^{\text{th} \text{ reaction}} \\
\text{occurred at } T_{\alpha|j} \\
\end{cases}
\begin{cases}
A_{\alpha|j} = A_{p|j} = \frac{\beta_{j} E_{\alpha|j}}{RT_{\alpha|j}^2} \exp \frac{E_{\alpha|j}}{RT_{\alpha|j}}; \\
E_{\alpha|j} \simeq E_{p|j} \\
f(\alpha_{|j|}) = (1 - \alpha_{|j|}); \text{ or } g(\alpha_{|j|}) = -\ln (1 - \alpha_{|j|})
\end{cases}
\tag{19}\]

"kinetic triplet matrix" of multi-step reaction

\[\begin{bmatrix}
A_{p|1} & \cdots & A_{p|j} & \cdots \\
E_{p|1} & \cdots & E_{p|j} & \cdots \\
f(\alpha_{|1|}) & \cdots & f(\alpha_{|j|}) & \cdots \\
\text{or } g(\alpha_{|1|}) & \cdots & \text{or } g(\alpha_{|j|}) & \cdots
\end{bmatrix}
\begin{cases}
A_{p|m} \\
E_{p|m} \\
f(\alpha_{|m|}) \\
\text{or } g(\alpha_{|m|})
\end{cases}
\tag{20}\]

3.4.2. Compensation effect

Universally, as a single-step reaction occurred under non-isothermal conditions, not only \(T_{p}\) of the peak point but also a certain \(T_{\alpha}\) of \(\alpha\) are right-shift with the increase of heating rate (Ma et al., 2019), meanwhile, the \(A_{\alpha}\) values varied with the extension of \(E_{\alpha}\). This temperature hysteresis phenomenon is normalized called as "compensation effect" (Boubacar Laouge and Merdun, 2020). Based on this effect, an empirical function (in Eq. (21)) (Zhang et al., 2020) has been put forward by ASTM E1641-16 (ASTM, 2016) to refine the \(Ln A_{\alpha}\) value with the \(E_{\alpha}\) calculated via FWO algorithm (Eq. (7)):

\[Ln A_{\alpha} = aE_{\alpha} + b;
\tag{21}\]

Where a and b are the linear parameters of \(Ln A_{\alpha}\) versus \(E_{\alpha}\). In Fig. 6, one may observe that the "compensation effect" (Boubacar Laouge and Merdun, 2020; Fawzy et al., 2022; Huang et al., 2022) is eligible for the multi-step reaction of UOS incineration stages even if \(E_{\alpha}\) is calculated by KAS algorithm (Eq. (6)); FWO algorithm (Eq. (7)), and the Statink algorithm (Eq. (8)). The \(R^2\) values of \(Ln A_{\alpha}\) versus \(E_{\alpha}\) in stage 1, 2 and 3 are 0.91–0.93, 0.97–0.98, and 0.99, respectively, which display significant linearity between \(Ln A_{\alpha}\) and \(E_{\alpha}\). We infer this finding will be of great convenience for further application in simplifying the calculation process of the "kinetic triplet matrix": based on the \(E_{\alpha}\) values versus \(\alpha\), the linear parameters (i.e., a and b) of \(Ln A_{\alpha}\) versus \(E_{\alpha}\) can be solved by linear regression only if finite \(A_{\alpha}\) values of multi-step reaction are calculated under Eq. (19) (e.g., 4 or 5 of \(A_{\alpha}\) values), and "kinetic triplet matrix" [(3 × m)] of the multi-step reaction depicted in Eq. (20) can be directly solved. Besides, the calculation process for \(K(E_{\alpha}, T_{\alpha})\) and \(\Phi(E_{\alpha}, T_{\alpha})\) of G-DAEM models (Eq. (17)) will be dramatically simplified because of the linear relation between \(Ln A_{\alpha}\) and \(E_{\alpha}\) (Chen et al., 2022; Boubacar Laouge and Merdun, 2020). Attributing to the limitations of coverage in the current study, those inferences will be reported in the future.

3.4.3. \(D(E_{\alpha})\) and G-DAEM model

When the value of \(N\) in \(P(u)\) is 1 (or 2), the differential formula of the G-DAEM model (Func. 1 in Eq. (17)) can be rearranged as Eq. (22) (or Eq. (23)) (Lin et al., 2019; Lancha et al., 2021). The rearranging processes of both Eq. (22) and Eq. (23) are supplied in S-2 (Eq. S4–S9). Additionally, \(E_{\alpha}\) values calculated via KAS algorithm (Eq. (6)) at various \(\alpha\) are required for Eq. (22) because \(N\) in \(P(u)\) is 1, on the other hand, \(E_{\alpha}\) values calculated via FWO or Starink algorithm (Eq. (7) or 8) are proper for Eq. (23).

\[\frac{d\alpha}{dt} = \int_{0}^{\infty} \frac{\beta_{j} E_{\alpha}}{RT_{\alpha}^2} \exp (-1) D(E_{\alpha}) dE_{\alpha}; \text{ w} \alpha \in N = 1
\tag{22}\]

\[\frac{d\alpha}{dt} = \int_{0}^{\infty} \frac{\beta_{j} E_{\alpha}}{RT_{\alpha}^2} \exp \left( \frac{2RT_{\alpha}}{E_{\alpha}} - 1 \right) D(E_{\alpha}) dE_{\alpha}; \text{ w} \alpha \in N = 2
\tag{23}\]

One may observe that not only \(K(E_{\alpha}, T_{\alpha})\) but also \(\Phi(E_{\alpha}, T_{\alpha})\) are eliminated in Eq. (22) and Eq. (23). If a significantly high \(E_{\alpha}\) values emerged at a relatively lower \(T_{\alpha}\), i.e., \(\frac{2RT_{\alpha}}{E_{\alpha}} \cong 0\) (or \(\frac{2RT_{\alpha}}{E_{\alpha}} - 1 \cong -1\)), it indicated that DTG curves regenerated by Eq. (22) and Eq. (23) will be approximate despite \(E_{\alpha}\) values are calculated via KAS, FWO, or Starink algorithm. This interesting mathematical approach is important to elucidate the discrepancy between the calculated TG curves (Fig. 8) and the original TG curves.

On account of unique \(E_{\alpha}\) existed at solo \(\alpha\) and the full range of \(E_{\alpha}\) emerged within \(\alpha \in [0, 1]\), therefore, \(D

## Page 12

Table 4: LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (a) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (b) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (c) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (d) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (e) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (f) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (g) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (h) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (i) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (j) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (k) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (l) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (m) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (n) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (o) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (p) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (q) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (r) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (s) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (t) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (u) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (v) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (w) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (x) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (y) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (z) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (aa) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (bb) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (cc) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (dd) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (ee) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (ff) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (gg) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (hh) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (ii) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (jj) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (kk) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (ll) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (mm) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (nn) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (oo) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (pp) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (qq) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (rr) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (ss) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (tt) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (uu) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (vv) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (ww) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (xx) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (yy) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (zz) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (aa) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (bb) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (cc) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (dd) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (ee) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (ff) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (gg) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (hh) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (ii) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (jj) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (kk) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (ll) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (mm) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (nn) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (oo) LRA and \(\alpha\) for the dominant single-gene sub-fraction of strains 1, 2, and 3. (pp) LRA and \(\

## Page 13

Fig. 6. Linear fitting of \(Ln A_d\) versus \(E_d\) of stages 1, 2, and 3 of the UOS incineration process. Where, \(E_d\) values were calculated via (a) KAS, (b) FWO, and (c) Starink algorithm, respectively.

Fig. 7. \(D(E_d)\) fitted by PDF of \(N(\mu, \sigma^2)\) via \(\frac{dN}{dE_d}\) versus \(E_d\). Where, \(E_d\) calculated via the KAS algorithm: (a) stage 1, (d) stage 2, and (g) stage 3; \(E_d\) calculated via FWO algorithm: (b) stage 1, (e) stage 2, and (h) stage 3; \(E_d\) calculated via Starink algorithm: (c) stage 1, (f) stage 2, and (i) stage 3.

## Page 14

Fig. 8. Data reproducibility assessment for the regenerated TG curves derived from SSRA models (A) and G-DAEM models (B) as the heating rate, \(\beta_i\) is 10 K/min (a) the original TG curves versus the regenerated TG curves; (b) (c) and (d), the MES and Residuals calculated for stages 1, 2, and 3, respectively.

## Page 15

increase of residuals (Fig. 8 A and Fig. S-5 C, E, and G) (Chen et al., 2022). The DEVD values in the dynamic"in-block" \(E_{a}\) variation analysis (Fig. 5 a-c) could be utilize to interpret this phenomenon. For instance, the values of DEVD of the 4 fundamental blocks, i.e., \(B_{1-1}\) to \(B_{4-4}\) increased with the extension of each stage, and the values of \(\frac{E_{a}}{E_{a}}\) at \(B_{4-4}\) are higher than those of \(B_{3-3}\), \(B_{2-2}\), and \(B_{1-1}\), which elevates the discrepancy between the simulated TG curves and the original TG curves. Also, the DEVD of the adjacent 2 or 3 blocks possesses the same ability in depicting this trend. Therefore, the discrepancy of SSRA models is accumulated with the DEVD values of the involved blocks, and the regions covered by the \(B_{4-4}\) block is the major contributor to lower the accuracy of the data reproducibility.

On the other hand, simulated TG curves and residuals curves calculated by G-DAEM model exhibit volcano-like profiles (Fig. 8 B, and Fig. S-5 D, F, and H). One may observe that where a higher discrepancy of \(\frac{dE}{dE_{a}}\) to \(D(E_{a})\) is emerging around the center point of \(N(\overline{E_{a}},\sigma^2)\), there is significant isolation of the regenerated TG curve apart from the original curve. This tendency is caused by the PDF of the Gaussian function (in Fig. 6) which is employed to fit the \(D(E_{a})\) curve.

(ii) \(E_{a}\) values calculated via KAS, FWO, and Starink algorithms are advantageous for the SSRA and G-DAEM model establishment because those integral algorithms possess a prior anti-noise performance in comparison with that of FWO algorithms. However, it seemed that if the values of \(\frac{2RT_{a}}{E_{a}} \approx 0\) (Eq. (23), detailed in section 3.4.2), higher finite series level of the expansion terms for \(P(u)\) played a limited role in elevating the accuracy of the simulated TG data which is calculated via the G-DAEM model.

(iii) the data reproducibility of G-DAEM models is superior to that of SSRA models, and which is mainly attributed to the \(D(E_{a})\) function endowed a more flexible ability (Lança et al., 2021; Zhang et al., 2014; Lin et al., 2020) for G-DAEM models in depicting complex multi-step reactions. Therefore, the G-DAEM modeling methodology can be considered an "upgrade version" of the SSRA modeling methodology.

4. Conclusions

UOS incinerated in a rotary kiln is a non-isothermal process. The TG/DSC examinations indicated the UOS incineration process is formed by three reaction stages. To simulate the complex UOS incineration process by way of "White Box" models, a novel Blockchain-like \(E_{a}\) analysis strategy is first put forward to overcome the "four big questions" exhibited in the modeling process. Relays on a variety of \(E_{a}\) calculation algorithms, i.e., Friedman, KAS, FWO, and Starink algorithms, the full-range \(E_{a}\) analysis certified that three multi-step reactions occurred in three stages of UOS incineration because the variation degree \((\Delta E_{a} / \overline{E_{a}})\) of stages 1,2 and 3 are significantly higher than 10%. Based on the core-point \(E\) analysis, \(E_{a}\) values ranging from \(E_{L-0.5p}\) to \(E_{R-0.5p}\) are nearly constant, which verified that every multi-step reaction of the UOS incineration process is dominated by a specific single-step reaction.

SSRA and G-DAEM modeling methodologies are employed to establish the "White Box" models on the normalized TG and DTG thermal data. The "kinetic triplet" of the specific dominant single-step reaction is obtained via Function-Y(α) and applied for the construction of SSRA models, and the "kinetic triplet matrix" \(([3 \times m])\) of the multi-step reaction, which is formed by the "kinetic triplet" of the sub-reactions, is employed to construct the G-DAEM models. Data reproducibility evaluation indicated although the MSE values (4.08–4.23 × 10\(^{-5}\)) for G-DAEM models of stage 1 are proximate to those calculated by SSRA models (2.37-3.68 × 10\(^{-5}\)), however, much lower MSE values (2 or 1 magnitude) displayed in stage 2 or stage 3. Therefore, the G-DAEM models are more accurate in simulating the UOS non-isothermal incineration conducted in a co-current flow rotary kiln. Discrepancy conducted by dynamic "in-block" \(E_{a}\) variation analysis indicated that \(D(E_{a})\) endowed G-DAEM models with a flexible ability in depicting the complex multi-step reactions of UOS incineration.

**CRediT authorship contribution statement**

Qi Yuanfeng: Conceptualization, Methodology, Formal analysis, Investigation, Writing – original draft, Visualization, Resources. Wei Wang: Methodology, Data curation, Investigation, Calculation, Visualization. Xiao Quan: Formal analysis, Visualization, Writing – original draft. Chenxi Fan: Visualization, Writing – review, Calculation. Baoxin Ge: Investigation, Calculation, Visualization. Chang Xu: Conceptualization, Methodology. Mingyang Cui: Investigation, Writing – review & editing. Qinyan Yue: Supervision. Baoyu Gao: Supervision. Yue Gao: Supervision, Writing – review. Kai He: Resources, Calculation, Writing – review & editing, Supervision.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Data availability**

The authors do not have permission to share data.

**Acknowledgments**

This study is supported by the Key Research and Development Program (Major technical innovation projects) of Shandong Province (No. 2020CXGC011204), the China Scholarship Council (No.202000810011), the Taodu Elite Program of Yixing City (No.CX201909C), the Guangdong Basic and Applied Basic Research Foundation (No. 2019B1515120052) and Guangdong Foundation for Program of Science and Technology Research (No. 2020B1212060053). Furthermore, all authors appreciate the guidance from Dr. Toshimitsu Hata of Kyoto University.

**Appendix A. Supplementary data**

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2022.135678.

**References**

ASTM, 2016. Decomposition Kinetics by Thermogravimetry Using the Ozawa/Flynn/Wall Method, E1641-16. ASTM Committee on Standards, ASTM, 2021. Standard Test Method for Loss-On-Drying by Thermogravimetry, E1868-10. ASTM Committee on Standards.

Boubacar Laouge, Z., Merdun, H., 2020. Pyrolysis and combustion kinetics of Sida cordifolia L. using thermogravimetric analysis. Bioresour. Technol. 299, 122602 https://doi.org/10.1016/j.biortech.2019.122602.

Cao, Y., Liu, Y., Li, Z., Zong, P., Hou, J., Zhang, Q., Gou, X., 2022. Synergistic effect, kinetics, and pollutant emission characteristics of co-combustion of polymer-containing oily sludge and cornstalk using TGA and fixed-bed reactor. Renew. Energy 185, 748–758. https://doi.org/10.1016/j.renene.2021.12.039.

Chen, B., Yuan, M., You, Y., Wang, S., Shen, J., Han, X., Jiang, X., Guo, Y., 2021. Simulation analysis of Co-Pyrolysis of oil shale and wheat straw based on the combination of chain reaction kinetics and improved CPD models. Energy Convers. Manag. 243, 114405 https://doi.org/10.1016/j.enconman.2021.114405.

Chen, F., Zhang, F., Yang, S., Liu, H., Wang, H., Hu, J., 2022. Investigation of non-isothermal pyrolysis kinetics of waste industrial hemp stem by three-parallel-reaction model. Bioresour. Technol. 347, 126402 https://doi.org/10.1016/j.biortech.2021.126402.

China, 2021. National Hazardous Waste List. https://www.mee.gov.cn/xxgk2018/xxgk/xxgk02/202011/t20201127_810202.html.

Farjas, J., Butchosa, N., Roura, P., 2010. A simple kinetic method for the determination of the reaction model from non-isothermal experiments. J. Therm. Anal. Calorim. 102 (2), 615–625. https://doi.org/10.1007/s10973-010-0737-5.

Fawzy, S., Osman, A.I., Farrell, C., Al-Muhtaseb, A.a.H., Harrison, J., Rooney, D

## Page 16

TGA and artificial neural networks. Fuel 233, 529-538. https://doi.org/10.1016/j.fuel.2018.06.089.

## Page 17

Zhao, R., Qin, J., Chen, T., Wang, L., Wu, J., 2020. Experimental study on co-combustion of low rank coal semicode and oil sludge by TG-FTIR. Waste Manag. 116, 91–99. https://doi.org/10.1016/j.wasman.2020.08.007.

