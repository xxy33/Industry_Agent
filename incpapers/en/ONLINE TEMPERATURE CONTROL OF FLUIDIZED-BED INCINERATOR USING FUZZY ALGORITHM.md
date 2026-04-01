## Page 1

フラジイ制御導入による流動層型焼却炉運転の自動化†

岡安祥夫・倉谷隆博・今井 弘

味の素株式会社†

工場の環境保全対応の基盤である廃棄物用焼却炉の運転安定化、自動化が望まれていた。今回流動層型焼却炉の流動層温度制御にフラジイ制御方式がはじめて導入された。この炉は廃棄物などプロセスの変動要因が多く、また流動炉の熱容量が極めて大きいため、温度変化の検出遅れが生じ、炉の運転にPID制御が適用できず、運転員による手動運転を余儀なくされていた。プロセス動特性の定量的解析及び運転員や運転記録の定性的解析をもとに、入出力変数が絞り込まれ、メンバーシップ関数とフラジイ制御規則が設定された。炉の定常運転時において、流動層温度のオンライン自動制御が導入されたことにより、手動運転とほぼ同等の運転性能が実現され、運転員が1時間程度なら安心して計器室から離れられる「1hr無人化」が達成された。

1. 緒言

これからのグローバルなコスト競争力の強化や国内の若手労働力不足への対応として、工場プラントの運転安定化と自動化、省人化が必須である。運転安定化、自動化に関してはコストパフォーマンスと実現性をふまえて、TPMなどの現場改善活動や計測制御技術の導入により各種取り組みがかなり進展している。しかし工場全体を見るとプロセスの複雑さから手動運転を余儀なく続けている技術的にはトルネックなプラントもある。

今回取り組んだ流動層型焼却炉（FI炉）は、余剰汚泥やヒューマス（余剰有機物）などの焼却用に1981年に導入以来、装置の基本的課題である高温の砂の流動状態安定化に取り組み、装置的な改善や燃焼条件等の工夫がなされたが、プロセスの複雑さから運転員による手動操作を余儀なくされていた設備のひとつである。環境保全対応として工場の重要な基盤設備であり、流動層温度制御に関して各運転員のノウハウによる運転から自動化への取り組みは重要な課題であった。

一方フラジイ制御技術の実用化は、1980年以来様々なプラントに応用されるその有用性がすでに実証されている。いずれも運転員の知識ノウハウをフラジイ制御規則に表現し、整理する方法がとられている。

またゴミ焼却炉などへのフラジイ制御の応用についても、いくつかの適用例があるが3,4,5)、従来の制御システムからより適切な制御への改善や動特性解析への応用などであり、流動層型焼却炉の運転自動化へフラジイ制御方式を直接導入したという事例はみられない。今回筆者らはFI炉の流動層温度制御に、定量的及び定性的解析をベースとしてフラジイ制御方式を1991年にはじめて導入、構築し、運転員が計器室から短時間ではあるが安心して離れられる1hr自動運転を実現した。現在まで長期間にわたり順調な運転を続けている。

2. FI炉の設備概要と燃焼制御の特徴

FI炉の設備概要をFig. 1に示す。炉は流動炉の中に、燃料としてヒューマス、余剰汚泥（処理能力：約30乾燥トン/日）及び重油（約100ℓ/本・hr）と燃焼用空気（ノズル：約400本）が送入され、燃焼及び流動状態を保持するもので、安定に燃焼を継続するには流動層温度を800℃前後に制御する必要がある。但し重油は6本のノズルの何本かが点火され、点火本数に対応し重油流量はステップ状に変わる。

炉の温度が700℃程度まで低下すると不完全燃焼の恐れがあり、また900℃近くになると炉の寿命を短くする危険性がある。

次に炉の燃焼プロセス及び制御系の特徴を述べる。

燃料のヒューマスは各種プロセスから排出されるもので、プロセスの変動により発熱量や含水率が変化し、炉の運転状況に大きく影響を与える。また流動層の砂は残渣が蓄積されてきた場合には常温の新しい砂で入れ替えることを行う。

炉内の流動層温度及び炉出口ガス温度の測定は、流動砂による摩耗対策のため肉厚の保護管におさめられた熱電対によるので、応答性がよくない。更に流動層温度の化学工学論文集

## Page 2

Quantitative Analysis① Step response → dead time, time constant② Random response → correlation between state variables and manipulated variables③ Hearing from operators → operation know-how④ Analysis of operation records → operation techniqueCreating fuzzy rules and membership functions① Incinerator② Fluidized bed③ Air nozzle④ Air box⑤ Burner(Heavy oil nozzle)⑥ Humus⑦ Sludge⑧ Air for combustion⑨ Cooling air⑩ Exhaust gas⑪ Heavy oil⑫ ThermocoupleFig. 1 Outline of fluidized bed incinerator計測は熱容量の極めて大きい砂温度が対象になるため,温度変化が始まるまでの無駄時間や時定数は非常に大きく,自動制御の難しい対象になっている.上記のように炉には燃焼制御にかかわるいろいろなプロセス外乱があり,燃焼変動の検知に大きな遅れがあるため,従来のPID方式などでの自動制御が困難であった.このためオペレータが安心して設備から離れられない状況になっており,また運転操作も人により異なり熱練を要していた.オペレータは炉の流動層温度を管理中におさめるために,炉の温度変化が起こると焼却物,重油及び空気流量を各人のノウハウで調整していた.3. ファジイ制御システムの設計1987年当時,日本においてもファジイ制御方式を導入し効果をあげているという応用事例が発表されはじめたのを契機に,筆者らも自動運転が困難なFI炉の流動層温度制御にファジイ制御方式の導入を試みた.3-1 炉内流動層温度のファジイ制御構築手順従来ファジイ制御構築の一般的な手順は,オペレータの運転ノウハウを整理し,それをファジイ制御規則として表現,整理する方法がとられている.今回対象とした炉の燃焼温度制御に関しては,プロセスの外乱が多種多様であることから,オペレータ各人各様の手動運転の方法がとられていた.例えば,ある運転Fig. 2 Procedure for development of fuzzy control systemFig. 3 Outline of the on-line fuzzy control system状態に変化が起きたときの対応についてのアンケートの結果は,12名で8通りのパターンとなった.このためオペレータの運転ノウハウの整理だけで,ファジイ制御構築は困難と判断し,Fig. 2に示すように定量的解析及び定性的解析をもとにした構築手順をとることにした.定量的解析を進めるため炉の運転データ収集システム(AI, DI信号:36点)を用意し,データ解析を行った.炉の燃焼制御特性を知るために,ステップ応答法により無駄時間,遅れ(時定数)の把握及びランダム信号応答法(M系列信号)により状態変数及び操作変数間の相関の大きさを把握した.これによりオペレータの運転ノウハウをより正確に理解することができる.定性的解析ではオペレータの運転ノウハウを収集するため,運転のポイントとなる「知識」の部分をヒヤリングするとともに,運転操作の実際の記録「技」をとらえ統合することにした.3-2 ファジイ制御システムの構成最終的に構築した炉の流動層温度制御用のファジイ制御システムのハードウェア構成をFig. 3に示す.1989年に取り組みを開始し,データ解析システム,運転支援

## Page 3

Table 1 Step response characteristics

| Quantity | Characteristics | Fluidized bed Temperature | Exhausted gas Temperature |
|-----------|-----------------|----------------------------|--------------------------|
| Flow rate of humus (increase) | DT (dead time) | 32.8 min | 2.0 min |
|               | TC (time constant) | 64.2 min | 5.2 min |
|               | G (gain) | 18.6°C/min⁻¹ | 8.8°C/min⁻¹ |
| Flow rate of humus (decrease) | DT | 39.2 min | 1.8 min |
|               | TC | 74.4 min | 8.8 min |
|               | G | 26.9°C/min⁻¹ | 10.6°C/min⁻¹ |
| Flow rate of heavy oil (increase) | DT | 8.0 min | 2.4 min |
|               | TC | 39.2min | 8.0 min |
|               | G | 18.4°C/100l·hr⁻¹ | 20.9°C/100l·hr⁻¹ |
| Flow rate of heavy oil (decrease) | DT | 17.6 min | 2.0 min |
|               | TC | 77.0 min | 23.2 min |
|               | G | 27.2°C/100l·hr⁻¹ | 27.4°C/100l·hr⁻¹ |

1) Revolutions per minute at the humus pump; rpm [min⁻¹] is used for flow rate of humus.
2) (Flow rate of heavy oil)=(Number of oil nozzles ignited)×(Flow rate of heavy oil per an oil nozzle: 100l·h⁻¹)

システムを逐次経てオンライン制御システムを構築した。ファジイ制御用ソフトウェアとしては下記の仕様のものを用いた。

- 制御規則最大個数：256
- 前件部最大命題個数：5
- 後件部最大命題個数：2

データをデータロガー経由で2分毎にファジイコントローラに取り込み、操作量決定のためにファジイ推論の計算を行う。この結果をFAコントローラを通して制御に用いた。

4. 結 果

4-1 FI炉運転の定量的及び定性的解析結果

1) ステップ応答特性

燃料のヒューマス、汚泥及び重油の流量をステップ状に上下に変化させ、その時の流動層温度と炉出口ガス温度の変化を測定し応答特性を解析した。ステップ応答を無駄時間＋一次遅れで近似し、各操作量ごとの無駄時間、時定数及び静的ゲインを求めた。その結果をTable 1に示す。汚泥に関しては明確な応答データが得られなかったが、流動層温度及び炉出口ガス温度とも各操作量に関し、大きな無駄時間と時定数を持っていることが分かった。また両温度とも各操作量の増加、減少方向によりその応答特性も異なっていることがわかった。ここで重油の流量はノズルの点火本数の変化に対応してステップ状に変化させた。

2) ランダム応答特性

操作変数を無相関で変化させ観測データに現れる変化を解析した。結果をTable 2に示す。大きな特徴としては炉出口ガス温度の変化の19分後に流動層温度に変化が現れ、また操作変数として重油の及ぼす影響が大きいことがわかった。

これらの相関関係から流動層温度を目的変数とする回帰式モデルを作成することも可能であるが、プロセスの無駄時間や時定数が大きいため数式モデルによる制御は困難であると判断した。

3) 運転員からの知識ノウハウ収集

運転員12名から運転操作に関し聞き取り調査を行い、「知識」の要点をまとめた。

(1) 流動層温度については、その絶対値と変化の勾配に注意しており、管理用（800±20℃）をはずれるかどうか予測しながら操作する。

(2) 運転上特に温度下降の防止に注意する。

(3) 燃焼安定時であっても、プロセス外乱により流動層温度が変動するため、10～30分間隔で温度監視を行う。

4) 運転操作記録よりの「技」の収集

運転員の「技」のノウハウを収集するため、運転員の操作記録と温度変化の自動記録を突き合わせる方法をとった。運転員が記録した度合いを表現する温度変化の傾きと自動記録計の温度変化との対応をとった。これにより流動層温度変化速度のメンバーシップ関数作成に役立てた。

4-2 メンバーシップ（MS）関数とファジイ制御規則の設定

炉の制御特性の定量的及び定性的解析をもとにして、化学工学論文集

## Page 4

Table 2 Cross correlation and delay

| Correlation function | No. | No. 1 | No. 2 | No. 3 | No. 4 | No. 5 |
|----------------------|-----|-------|-------|-------|-------|-------|
| **State Variable**  |     |       |       |       |       |       |
| Fluidized bed temperature | 1  | -     | 19    | -2    | 28    | 14    |
| Exhausted gas temperature | 2  | -20   | 0.6   | -0.6  | 0.6   | -0.3  |
| Humus flow rate | 3  | 2     | -8    | 0     | 0     | 20    |
| Heavy oil flow rate | 4  | -26   | -6    | 0     | 0     | -19   |
| Air flow rate (for combustion) | 5  | -15   | -5    | -20   | -20   | -20   |

1) —: auto-correlation  
2) upper row: delay [min]  
3) lower row: extreme value of cross correlation  

Fig. 4 に示す5つのMS関数（入力側：4，出力側：1）を設定した。入力側の一つである時間に関するMS関数は定量的解析結果を反映したもので，一つの操作が行われてからその効果が現れるまでは次の操作が出力されないように，抑制時間の考え方を今回はじめて導入し設定した特徴的なMS関数である。流動層温度のMS関数は管理市付近で安定になるように，温度が管理市付近にあるときは操作を変化させる規則が容易に働かないように，また温度低下時の操作量は上昇時より大きめに設定した。流動層温度変化速度及び炉出口ガス温度変化速度のMS関数は運転ノウハウを参照に設定したもので，勾配データへのノイズ混入を配慮し変化がほとんどないMMの市を大きく，交わりを少なく設定した。出力側は結果的にMS関数はひとつに絞り込み，重油ノズル点火増減数のMS関数を設定した。ヒューマン投入量，一次空気流量など他の操作変数はすべて外乱として扱うことにした。ファジイ制御規則に関しては，自動化のレベルを定常操作時“1hr無人化”を実現するということで，できるかぎり制御規則の簡素化をはかった。運転支援時の56規則から最終的には30個に減らしていった。燃料としての質が変化するフューマスに関する制御規則と流動層温度にあまり影響を与えない一次空気に関する制御規則を削除し，重油に関する制御規則のみを残した。Table 3に最終的に設定したファジイ制御規則の一部を示す。基本的な規則は流動層温度と流動層温度変化速度の状況に対して重油の操作量をどう設定するかを決めている。抑制時間の考え方を制御規則の中で使用するにあたって，Fig. 4 Membership functions

## Page 5

Table 3 Part of fuzzy rules

(1) If RYU = ST • DRYU = SA • TOIL = LA Then OIL = PB
(2) If RYU = ST • DRYU = SM • TOIL = LA Then OIL = PB
(3) If RYU = ST • DRYU = MM • TOIL = GT Then OIL = PM
(4) If RYU = ST • DRYU = ML • TOIL = GT Then OIL = ZE
(5) If RYU = ST • DRYU = LA • TOIL = GT Then OIL = ZE
(6) If RYU = SM • DRYU = SA • TOIL = LA Then OIL = PM
(7) If RYU = SM • DRYU = SM • TOIL = GT Then OIL = PM
(8) If RYU = SM • DRYU = MM • TOIL = GT Then OIL = PS
(9) If RYU = SM • DRYU = ML • TOIL = GT Then OIL = PM
(10) If RYU = SM • DRYU = LA • TOIL = GT Then OIL = ZE

(21) If RYU = GT • DRYU = SA • TOIL = LA Then OIL = ZE
(22) If RYU = GT • DRYU = SA • TOIL = LA Then OIL = ZE
(23) If RYU = GT • DRYU = MM • TOIL = LA Then OIL = NM
(24) If RYU = GT • DRYU = ML • TOIL = LA Then OIL = NM
(25) If RYU = GT • DRYU = LA • TOIL = LA Then OIL = NB
(26) If RYU = SM • DGAS = SA • TOIL = IS Then OIL = PM
(27) If RYU = SM • DGAS = SM • TOIL = IS Then OIL = PS
(28) If RYU = MM • DGAS = MM • DRYU = MM • TOIL = IS Then OIL = ZE
(29) If RYU = ML • DGAS = ML • TOIL = IS Then OIL = NS
(30) If RYU = ML • DGAS = LA • TOIL = IS Then OIL = NM

流動層温度の変動が緊急状態にあるとみなせる場合には，抑制時間を短くし先を見越した的確な操作が出力されるように配慮した．定量的解析の結果から炉出口ガス温度の変化は，流動層温度の変化と相関が大きく応答が速いので，この知見を活かした5つの規則を設定した．

流動層温度の時間応答を参考にして，制御規則周期は2分に設定した．ファジイ推論の結果は制御規則の適合度を集約したものでその結果の確からしさも計算されるので，推論結果は確からしさ30%以上の場合が出力されるように設定した．

5. 実運転結果と評価

以上のような各種技術的検討の末1991年2月より流動層型焼却（FI）炉のオンラインファジイ制御の実稼働に入り，現在まで長期間にわたり順調に稼働している．ファジイ制御での運転は手動運転時とほぼ同等の制御性（800±50℃）があることがわかった．Fig. 5にファジイ制御導入後と導入前（手動運転時）の流動層温度変化を比較した．それぞれ1ヶ月間の運転データをもとに，1時間ごとの温度の出現頻度（%）を分布として表したものである．

Table 4にはTable 3のファジイ規則がどのように働くかを炉の運転のある時間経過を抜き出して示した．規則番号の項は制御規則のうち適合度の大きい順に3項目まで示してある．規則のうち最も適合度大なるものが

average temp.
After 796℃
Before 797℃

Each one hours' operation data for a month

Fig. 5 Apparent frequency of fluidized bed temperature before and after introducing the fuzzy control system

採用され，適用された場合は重油／火の点火本数が変化していることがわかる．

汚泥投入停止という大きな外乱を与えても，重油／火が1本づつ順次停止されることにより，流動層温度は約800℃と管理市内に保つことができた．

## Page 6

Table 4 Progress of the fuzzy rules

| Time elapsed | Rule number [≥3] | RYU [°C] | DRYU [°C/10min] | TGAS [°C] | DGAS [°C/10min] | OIL [number] | IOIL [number] |
|----------------|------------------|----------|------------------|----------|------------------|--------------|--------------|
| 11:44          | 7,8             | 787      | -5.0            | 766      | 12.2             | 0            | 1            |
| 11:59          | 8,24            | 785      | -1.3            | 768      | 1.1             | 0            | 1            |
| 12:17          | 2,26,3          | 779      | -5.0            | 757      | -7.2            | +2           | 1→3         |
| 12:39          | 4              | 778      | 7.5             | 794      | 17.5            | 0            | 3            |
| 12:43          | 9,10            | 781      | 8.8             | 803      | 15.6            | -1           | 3→2         |
| 13:13          | 8              | 802      | 2.5             | 794      | -7.2            | 0            | 2            |
| 14:15          | 7,8             | 791      | -3.8            | 787      | -10.6           | 0            | 2            |
| 14:21          | 7              | 787      | -6.3            | 780      | -11.7           | +1           | 2→3         |
| 14:45          | 9              | 787      | 6.3             | 821      | 14.7            | -1           | 3→2         |
| 15:30          | 7,8             | 791      | -5.0            | 791      | -5.3            | 0            | 2            |
| 15:39          | 7,24,8          | 790      | -5.0            | 792      | -1.7            | 0            | 2            |
| 15:41          | 8,24            | 787      | -2.5            | 796      | 4.2             | 0            | 2            |
| <15:54 Stop the flow of sludge> | | | | | | |
| 16:19          | 9              | 793      | 6.3             | 774      | -25.6           | -1           | 2→1         |
| 16:43          | 9              | 807      | 6.3             | 777      | 12.2            | -1           | 1→0         |
| 17:11          | 7              | 812      | -7.5            | 747      | -14.4           | +1           | 0→1         |

1) TGAS: Exhausted gas temperature  
2) IOIL: Total number of heavy oil nozzles ignited at the each time  
3) Other marks used in Fig. 4  

またヒューマス投入量の変化を与えた場合も同様に、流動層温度を管理市内に保つことができることも確認している。

本ファジイ制御システムのメンテナンスは、従来の制御システムと同様にハードウェアは定期点検などの保全とソフトはフロッピデイスクによるバックアップ等で対応可能である。

従来の制御方式では自動化が困難であったFI炉の燃焼制御に、はじめてファジイ制御方式を導入し自動運転を実現した。プロセスの立ち上げ、停止などの非定常運転を除き、通常運転時に安心して計器室を離れることができる「1hr無人化」が実現でき、制御面から工場の基盤設備である流動層型焼却炉の安定運転を一層押し進めることができた。

今回燃焼制御の定量的解析と運転操作の定性的解析を統合化する手順で、ファジイ制御構築をおこなったが、CPプラントへの導入方法含めてファジイ制御システム構築の開発手順を確立することができた。

またファジイ制御導入の成功要因を考えると、狙いを“完全無人化”ではなく“1hr無人化”に設定し、制御対象や制御方法の絞り込みを行ったことが挙げられる。また現場のオペレータやスタッフの改善意欲と全面的な協力があったことが大きい。

ここで達成した「1hr無人化」とは、人の管理下での無人化を表し、1時間という値を意味していない。しかし工場のプラントから出される燃えにくい汚泥など焼却物処理の大きな変動への対応や炉の安全対策の問題など、長時間無人運転にはまだ大きな課題が残されている。

6. 結言

流動層型焼却炉の現状の課題は、工場全体の廃棄物の量や質が変化する中で、更なる制御性の改善をはかっていくことである。

他の工場プラント運転へのファジイ制御の適用を考えると、オペレータが監視、判断を多く要しているプロセスへの展開がポイントである。運転のレベルは今のままでよいのかどうか、ニーズ発掘が重要である。またファジイシステム技術をエキスパートシステムやニューロなどのAI技術の一つとして位置づけ、新しい制御技術として応用を進めていく必要がある。現在では安価なモジュール構成のファジイコントローラが使用できるが、ソフトウェア開発やメンテナンスを含めたコストパフォーマンスや技術の標準化も重要である。

[謝辞] 本システムの開発にあたって、開発に参画したメンバー各位に感謝すると共に、ソフトウェア作成等にご協力いただいた富士フラム制御(株)の伊藤修、島田良和両氏に深くお礼を申し上げます。

Literature cited

1) Hirota, K.: Application Trend of Fuzzy Control, J. of the Soc. of Instr. and Control Engineers (in Japanese), 28, No. 11, 970-975 (1989)  
2) Holmbland, L. P. and J. J. Ostergaard: Control of Cement Kiln by Fuzzy Logic, Fuzzy Information and Decision Processes, North-Holland Pub, p. 389-399

## Page 7

On-Line Temperature Control of Fluidized Bed Incinerator using Fuzzy Algorithm

Sachio Okayasu, Takahiro Kuratani and Hiroshi Imai

Ajinomoto, Co., Inc., Tokyo 104

Key Words: Fuzzy Control, Incinerator, Fluidized Bed, Factory Plant, Industrial Wastes, On-Line Temperature Control

Automatic control of incinerators for their stable operation has been desired for the preservation of the environment in the factory. An on-line fuzzy control system has been successfully introduced for temperature control of the fluidized bed of incinerator for industrial wastes. In this case, manual control can be applied to the plant instead of a PID control system, because of the complexity of the waste materials and the large delay in detection of the temperature change in the fluidized bed sand. On the basis of analyzing the dynamic performance of the process and the know-how of skilled operators, membership functions and fuzzy control rules are selected, then determined carefully for the system. Introduction of the system resulted in almost the same performance as manual control. Subsequently the operators are freed from manual operation in the control room for an hour.

