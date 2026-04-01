## Page 1

MULTIPLE RECYCLE FUEL CYCLE FOR SPENT NUCLEAR FUEL COMPONENTS INCINERATION IN FUSION-FISSION HYBRID

V.E. Moiseenko<sup>1,2,3</sup>, S.V. Chernitskiy<sup>4</sup>, O. Ågren<sup>1</sup>

<sup>1</sup>Uppsala University, Uppsala, Sweden;
<sup>2</sup>Institute of Plasma Physics, National Science Center "Kharkov Institute of Physics and Technology", Kharkiv, Ukraine;
<sup>3</sup>V.N. Karazin Kharkiv National University, Kharkiv, Ukraine;
<sup>4</sup>Westinghouse Electric Company, Czech Republic

E-mail: volodymyr.moiseyenko@angstrom.uu.se

A multiple recycle fuel cycle (MRFC) is analyzed using a simple numerical model. A straightforward approach to MRFC has some unfavorable features like strong variation of the neutron multiplication factor and accumulation of americium isotopes which would likely hamper its practical usage. A solution proposed here is addition of \(^{238}\)U both to initial fuel and the recycled fuel.

PACS: 52.55.Hc,28.41.Vx,28.52.-s

INTRODUCTION

The problem of accumulation of spent nuclear fuel (SNF) is of global importance. This process continue and the amount of SNF is grow incrementally since it remains almost untouchable in the geological storages. Such a treatment of SNF has serious disadvantages and risks. Some of them are:

- Risk of theft and usage of SNF components for anti-humanitarian purposes, such as dirty bomb, etc.;
- Risks of accidents and consequent poisoning of surrounding environment;
- Extremely long storage time, about 300 000 years, and huge associated expenses;
- Waste of useful resources. Fissile and fertile elements which constitute the majority of SNF could be used for energy production in nuclear power plants;
- The current way of handling with SNF conflicts with basic principles of a sustainable society.

The alternative method of SNF handling is its nuclear incineration. There are several approaches to how to implement incineration. Here the transmutation of the transuranium content of SNF is considered. This content can be obtained after extraction of uranium, fission products and slug material from SNF. The transuranium content is the most radioactive component of the SNF. Uranium is almost not radioactive. The fission products decay relatively quickly, for about 300 years. They contain plenty of chemical elements including some quite valuable. Then, using the obtained transuranic substance, a nuclear fuel is made.

Burning of the transuranic mixture can be performed in fast reactors only. Non-moderated fission neutrons are necessary to provide efficient fission for all transuranic elements. In the MeV range of neutron energies which is occupied by fission neutrons, the fission cross-sections are much lower than for fission of \(^{235}\)U with thermal neutrons. This is the reason to use fuel with highest concentration of fissile material. It is expected that the percentage of burning will be less than in the light water reactors because of bigger influence of neutron capture by fission products and influence of high level DPA on physical properties of fuel.

In these conditions, the only way to achieve full SNF incineration is realization in a multiple recycle fuel cycle (MRFC) [1]. This fuel cycle consists in burning of the fuel in a fast nuclear reactor, then, after the normalization of heat release, reprocessing it with separation of fission products, adding fissile materials (in our case this is transuranium content of SNF), fabricating new fuel from this composition and repeating these all in a cyclic way.

All critical fission reactors are controlled essentially due to existence of the delayed neutrons. They are only in a small fraction, and this is a physical limitation for critical reactors which has a large negative impact on their safety. The fuel based on the transuranium content of SNF has much less delayed neutrons than the fuel for the light water reactors. So, the only possible solution that provides sufficient safety is a sub-critical system. Among other proposals, the stellarator-mirror (SM) hybrid [2] seems more suitable for industrial transmutation. The device is aimed for steady-state operation. In a subcritical system, neutron reactions are controlled by an external neutron source (in our case by a plasma neutron generator), which substantially increases the safety and also provides more flexibility in the control. From a safety point of view, these externally generated neutrons essentially replace the actions of delayed neutrons and can drastically improve reactor safety.

The MRFC realization with the SM hybrid is considered in these studies. The paper is composed of the following sections. A simple environment-independent 0D model aimed to investigate the basic properties of the MRFC for fast reactors is presented in the next section. The result of calculations for straightforward application of MRFC are presented and analyzed in the Section 2. An improved version of MRFC is proposed and discussed in the Section 3. The last Section gives summary and proposals for future research.

## Page 2

1. NUMERICAL MODEL

A chain of nuclear transformations caused by neutron irradiation of uranium-238 is displayed in Fig. 1 (see, e.g. [3]).

\[
\begin{align*}
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am} \quad \text{Am} \\
& \text{Am

## Page 3

Fuel isotope content

| Isotope | FP | \(^{238}U\) | \(^{239}Pu\) | \(^{239}Pu\) | \(^{240}Pu\) | \(^{241}Pu\) | \(^{242}Pu\) | \(^{241}Am\) | \(^{243}Am\) |
|---------|----|-------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
| Quantity | 0.0 | 0.0 | 0.0 | 0.574 | 0.0226 | 0.0042 | 0.005 | 0.0098 | 0.0011 |

Note that in the calculations beta decays of \(^{239}U\) to \(^{239}Pu\) and \(^{243}Pu\) to \(^{243}Am\) is assumed immediate. Thus, \(^{239}U\) and \(^{243}Pu\) are not considered. The neutron capture processes are blocked for two isotopes, \(^{241}Am\) and \(^{243}Am\), on which the nuclear chain ends.

The calculations were performed for fixed neutron flux \(\Phi = 0.0002 \text{ barn}^{-1} \text{day}^{-1}\) with the periods of 600 days. At the end of each period a part the fission products (50%) is substituted with the corresponding quantity of fuel. Also, the efficient neutron multiplication factor, \(k_{\text{eff}}\), the ratio of neutron production and loss rates, are calculated. In the computations, the computed \(k_{\text{eff}}\) values neglect neutron losses in slug material, coolant, etc, and therefore values of \(k_{\text{eff}}\) exceeding unity will result from the calculations.

2. MRFC WITH Pu-Am FUEL

The MRFC process is realized with the fuel made of spent nuclear fuel by deletion of uranium and fission products. Its isotope content is given in Table. With the same start-up fuel, the time evolution of fuel components is displayed in Fig. 2 for first, fifth, twentieth and hundredth time periods (\(k = 1, k = 5, k = 20, k = 100\)). These time evolutions do not reveal any complex behaviors.

The solution of the system of equations (1) and (2) depends on initial conditions. Nevertheless, all the solutions converge to the same periodical process in which the initial fuel for each cycle is identical. This happens not fast, just for \(k > 100\).

As it is seen in the Fig. 2, the main fissionable isotope \(^{239}Pu\) content decreases greatly. \(^{240}Pu\) and \(^{241}Pu\) does not variate much. \(^{242}Pu\) and americium isotopes increase significantly. \(^{241}Am\) reaches very high concentration, up to 25% which is quite bad. This isotope is radioactive, as well as associated with it \(^{242}Cm\) and \(^{238}Pu\) which are not accounted for in this simple model (1) and (2). Very high concentration of \(^{241}Am\) causes problems for efficient reprocessing of the fuel. Another serious deficiency of this version of MRFC is big variation of \(k_{\text{eff}}\) from cycle to cycle: it reduces from 2.36 at the first cycle to 1.88 at the hundredth cycle.

Fig. 3. Time evolution of \(k_{\text{eff}}\), fission products (FP), \(^{238}U\), \(^{239}Pu\), \(^{239}Pu\) (left chart), \(^{240}Pu\), \(^{241}Pu\), \(^{242}Pu\), \(^{241}Am\) and \(^{242}Am\) (right chart) for MRFC with U-Pu-Am fuel

## Page 4

sub_title[[150, 67, 416, 81]]

text[[91, 94, 476, 174]]

text[[91, 176, 476, 228]]

text[[91, 230, 476, 378]]

text[[494, 67, 880, 134]]

text[[494, 136, 880, 202]]

text[[494, 204, 880, 229]]

title[[578, 245, 797, 258]]

text[[494, 274, 880, 355]]

title[[625, 370, 751, 382]]

title[[215, 393, 352, 406]]

text[[91, 422, 476, 544]]

text[[91, 546, 476, 572]]

text[[494, 398, 880, 550]]

text[[690, 588, 880, 600]]

title[[172, 640, 800, 682]]

text[[325, 696, 646, 710]]

text[[91, 724, 880, 792]]

