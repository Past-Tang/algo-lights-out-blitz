import os

_TABLE = """3
7 0 3
1h 1q s
6h 62 1k 5o
dh ci 34 bo 0 r
3c1 3e2 64 308 3mg 1n0
dk1 dg2 c4 dc8 c0g 3d0 be0
rc1 r42 o4 qs8 o4g 6p0 mu0 0 6r
6r01 6rg2 1g4 6o08 6tgg dh0 6020 7dk0 3do0
rd01 rc02 304 rb08 r00g r10 qr20 o040 6r80 mrg0
1mr01 1mp02 604 1mn08 1m10g 1m10 1ln20 1g140 dm80 1dng0 0 1mr
dmo01 dms02 c04 dm008 dnc0g 3c10 dg020 drc40 rc80 c00g0 erd00 6re00
0 3
t 1e
2t 0 0 n 1d
171 2li 1ek jo
4eh 8s2 5dk 278 0 ll
27m1 5am2 23g4 8e8 2nag 4bf0
8ne1 43h2 8724 10s8 ammg 0 0 4bn aml
49rg1 alao2 4br84 41o8 41o0g a5dp0 5bla0 24ts0
h3n81 127e02 hbmo4 g3g8 g3g8g 107010 lbaq0 8hrk0 0 5aql
8htr01 lalb02 8gto04 20708 8ltl0g l2ln10 80s020 123n40 alql80 h2rng0
125rn01 h0tog2 121rh04 80e08 12lrb0g g0s0h0 101o120 487e40 1allb80 0 0 125rn 2lbal
h2eto01 1alalc02 h2utk04 100s08 h0es00g 1ahams10 hauqk20 h0es40 g0e0080 18hbesg0 latal00 8h7eu00
d
0 0 t 1e
1p9 3k2 33c
1p9h 1e3i 1kf4 um8
34dl 135e 0 0 0 7as ara hrh
e2gs1 b49m2 dg7a4 6s2m8 3a7cg 1p9p0
3b2r01 70k3g2 6q0to4 1oles8 5n07cg e53h0 5d8hm0
qkbm21 j7j4c2 tl1oo4 e2kts8 6h2dig 3gk710 0 0 53mqh 8lmsa
1ce53ag1 et8n002 1mo0eqg4 1o181o08 qq4dmgg s2ge10 re05di0 1rh2g3k0 1hkkdb80
7ea5s301 dbh8m702 rd01re04 m7hadc08 s0a0700g 70a0s10 sdah6m20 mrg0er40 qm2hsd80 eskao7g0
1rh8lo701 tok8s0g2 eoa0e684 j8u4ico8 1lh25mr8g 1o181o10 1mp01lna0 k8rcl2s0 0 0 0 1rh8lo7 2hbdmka 4a7dn2h
1rgkae1o01 3ap2hb3c02 6rc00tmk04 5hn2g6lc08 70qk8jmo0g e0503g10 700k03g020 5gf256rg40 6oq18tao80 3dn00arcg0 1lch8thl00 toa570u00
r
eh n2
jap bhq 5rk
0 0 0 0 4qu 9sb jgt 1357
goke1 8s2r2 4ehl4 278r8 135eg
ata0q1 gc51o2 2jajm4 kb1be8 goksg laoap0
kdm8s01 2hmle02 g618704 ammh3g8 862hog a6ol0t0 her20e0
2gr5boo1 49ro1do2 87hhblg4 g30a0s08 41ga3gg gb3qgqp0 8jn03ra0 51malhs0
186olbho1 k3caho42 a1k50ti4 40s20dh8 20c1870g 0 0 0 0 50r2le7 8hrk0rd gbhokdb 1070t2ne
2g6oakse01 48esg2mr02 84se2hql04 g2o7k8er08 103050e0g g0o0k0e010 81s325re20 42e7h8lb40 247e81rd80 183c5ae7g0
kard9230q01 2g3c2l3ho02 g2s3d2hrm04 akdb218re08 g0o0k0s0g aldaq08qo10 g0c0501o020 2l3aqgbmo40 k0r0p8nes80 k0r0l8seg0 l2qr88io700
akelmg8jc001 g2m1n8l7e002 2g1m0l8e7004 kalmm8hc3g08 80602g1o0g ka5mo8lc0s10 2h9mql2e0c20 g06018070040 ahemqh23gc80 a06o2l1osg0 a0eo6l2gtp00 hamqn210di00
0 r
1q7 0 pj
0 0 0 5rk bhq jap
eac81 bgsg2 d3p04 7li08
34dloh 7as0sa 69pecs 0 0 elrle ll0ll
323ang1 75742o2 eauonc4 sldt1m8 1oa3g4qg 1g4b58f0
310qan21 72hogdh2 629infgk 0 0 0 0 21ohdda 53dase1 8ne0et2 ge7amok
b30nnt4k1 r41lqhhs2 1oajn13l84 3nkb0841s8 1ubnrjvacg s59rohap0 83gh6nam0 0 rc0dm06r
7ekbge08081 r20dda73g2 6lhbc01dmo4 3b8hmt2hm08 1m42qml61og 7pnfrftssh0 7dk3hq50sa0 75lrlivq940 0 lbak05aql
sdah6m201m01 msgae7503n02 qr20trag7304 e7larcl8e008 1m216laks30g dgg8lc5ao710 seal6r2l0e20 rb08rn1aos40 7da1se0kto80 m7hadc08dgg0
b0c0bofo94c1 r0g0qol0seg2 1g141j1f9vv44 3b243dqhbmo48 1m10hl9aho70g s0l0toh0qml0 80e08gdcake0 0 0 0 0 3migbhq19do 50motan3d0k 8heto03neh2 gacdlalm6a1
3hlah9lg40grc01 2rgga3hoa11rc02 3bd20fesl23g004 1oslamrfak73c08 6r201lml0e7c0g 1m7galaoa4ce010 3hmag9la4a0sc20 3dg026qo0ldos40 sealfdm5atho80 2rbg23ne8l03gg0 7d2g9osgadn100 2m7kagqp04dm200
3d
78t bhe
16li1 n3k2 bn84
2e3k6h 5b5g62 2t8c1k 17hc5o
135egm1 278r872 4ehl4r4 8s2r2s8 goke1dg
adaeoja1 gshapb02 13r0u2kq4 25ng1tao8 8e8tag6g 2hc5dp2n0
21oh5casc1 53cageges2 aim1dn2mo4 5bb8ho4008 2llk6r8mog 18ran01et0 ge4bbace0
830k710dih g710digtsa 0 0 0 0 0 0 41o8jal73 a3cl710ln h7d0tgh9l 10e24aoam7 21scatc16o 42ouk6m80r
1070h1b0l6701 2gdgag3h0ndg2 58ao19dq4bag4 2kdc8kesa0dg8 1a6mkbnelbn0g l3ba5rga6o10 ahl50tm4db20 50r2ke10mrk0 20e126kl3ho0
2l6la0tl25qo01 40e0h0lg58os02 8ltl0gsda17e04 h0rgg83ckaln08 257d84r38g6r0g k8ms42or12rc10 h1r216oa5tl20 l2ln10m7gaes40 40e0h1l2k7380 l8lc0alnk83bg0
526r58n0426rm01 8ker85dg258qm02 g0s0h0ao1a33g04 10lor2ldc04bce08 213hrl0mm10kda0g 203g243b2lbge10 243n3gahll0ilg20 185m7ak0qq43hm40 80e08gd8age680 18hmsa106qkbaog0 251moha03k87er00
42jhm2lem610tg001 a4arn4067e2hdo002 587b38l9rc5a0s004 201o0h05c0agce008 8473259lcl2e700g 2k9lnk86sfa573g10 4ajmm0hf3mkajho20 8433gl23ao8l1os40 g0e0483a1a0sc80 85b3bl8jdoak0e0g0 48nnd017e6h807d00 2g9m7la66n0g03e00
6r
0 0 78t bhe
7571h egbhq cdhgs
38u8171 31bk2li qda1ek 2s740jo
135egm1l 0 0 0 0 278r872 5dkrkd5 8s2r2s8 hrh0hrh
1l3m83gk61 3ilnk6p0e2 7d03ada4s4 6s5g5as9o8 1pbr2tgjgg 5i4r175310
1ggd5bh0rc1 3h8s86oh3c2 72lrhdcac04 e5bn26m0dc8 sajekbaa0cg 1o50s0hmhdh0 1g22ol0t0tm0
610d2ks43mq1 1m83bl33o4042 3gl7e27ag9mo4 2cuchg9b572k8 3cgelag1l1mqg 1oajnh2li1mp0 0 0 kera4053mqh 12mrh808lmsa
d92mok3nekbg01 s2kes25lc2mo02 1rd0seh872g5c04 3n250781osamm08 3eo8c359am0bb0g tqhe005ota1lh0 2rk2n3527018qi0 70l3n8hld80dk0 2m521mgbne58780
70agto24qm0lr301 dgg8lc5ao710rn02 qo24tma56r251m04 lcl20rk2ms48o008 qm2hsd800d8htm0g dbh8m702m0h2dn10 6l8lr0857d240320 3b48dnkarck8dg40 1m216laks30gtr80 s1a3n48dbl0org0
c080d0age084dma1 s0k0s0g0r0k8tmh2 1o1a1r12hlhaho10k 1g141j1f1vh4dgldo 0 0 0 0 0 0 0 1o1a1rh21lda1or 2k3b2h3n253b0l0 42734amll8j3h0g 8ges81dmq08to48 gisvhjq19tbssiv 105o724dmoh3geg2 20pgikpnngnp47qq
e0583n0246lg1adho01 r0842lg5a61o21drc02 1lg123moa51ms48gqk04 1aoah03ck2lne8kc3c08 1lc18jhm8183mhauto0g qm8kaor00lhp2k6m010 db4a7cd801oq58gqo20 6li51m7k0ms1ah7es40 3ah2kr0a1feq52dgc80 1lgh0dn52jmp24am0g0 r0846l2l1o6g8dnd00 e0583n120qmag73e00
0 6r
3keh 5on2
neg9l 0 0 5ot0n b8mhd
4qu1p9h 9sb1e3i jgt1kf4 13570um8
4ehl4r4lh 278r87202 135egm1lk 8s2r2s808 0 ll0ll0ll
0 0 0 0 0 0 465746p2d 8e8dq6uks gshql0d1r 11p2lim05n 23g4r1fdae 4318e0je5c
12to6o1db81m1 ge4bbag0ldd2 8725ll6700e4 43h0ra7e5dg8 21gke43d8tmg 0 0 hes0tq404bn 1aqk0lda0aml
a3clf307g52eo1 h7f05n0ao8kqo2 10u65em0jc01m04 20c183g11m8ldo8 g618e20r53r8g 21cfa3b40dg06p0 12es0fd806l3li0 k6pam7g03oln40
ahll2trlato43b81 l3b253n2g3c203g2 k38a1r48qmke784 hbmo5e0akdc8ge08 40o2ge106okbmog kbdqg07allh21o10 85osaqm49n0k5ga0 58qqhes2hm087040 0 2ldag0lbak05aql
a4rea10dagql856o01 harbh20sg8o0k8es02 50d0k1r246lahse04 h2rng03nl2m042o708 agqo8k7e2h1l0k030g 1a3b52esh8lg50o010 8htr01to8l0d84s320 k0m050rg48lchae740 ahqr8h702103257e80 4aergam01albk23cg0
586k507d48mll833d01 80e08gdcale1o43neg2 181k181r121l9a5ot04 a0dgake780dhq58qo08 g8schaqml2ce420010g 12hrd0lm08l3ao08qoh0 2k3b2h9nel8nd8ahm720 181m1ahos01e6qk8qo40 g0s0h0qolac3k84er80 0 0 24bne00trk8g0125rn 5amla00laql802lbal
1a0qga07d249lcl0e6o01 201o0h0dc5ajgf0gbes02 4a3mh0gr3a47dm48dcc04 8g7e209mrk0mtpa470008 h2etk07do859oq520sc0g 124tro02rn08lg12h6ms10 249rn007nd8g00qh8uqo20 48hne808erl0lho8kce040 h0es40jdm819rm4ag1o80 521do2133c12mre24cdcg0 403g120qoal70s10utl00 581b00k2rgh23ao0l6ou00
rd
ehq7 0 6cpj
or31p9 t0n3k2 eae33c
0 0 0 0 4qu1p9h 9sb1e3i jgt1kf4 13570um8
dhm0mhd0dh cije67clpi 34dloh3lm4 bofeqdbluo 0 r0r0r0r0r
6kep0e2go401 eamugr41o802 tk0d9l8jgg04 rgm0lbh71008 75fcbm2e200g m8jc4skc4010
3hatomm5602do1 6q1ll078n05dc2 dcbc06rgbgahk4 qohrl8s01oles8 ll26o3dg8tab0g r05lhbg8gekdd0 e59na5l50687e0
6t1d0mgjcq5bq4s1 euhc10g7h3dog1s2 7d8e617d8k04br84 3gl7f25b43di1as8 1sb3siu6c98rjhkg s51o83ckbdq4r10 83gg6p8eu5aoa60 0 3dg1mo0rc0dm06r
20c1870g3ca5rc8al 0 0 0 0 0 0 0 0 81o40r2get2mm58 k38a1r48qmke784 1070h3balo02ndka 24ep0mokbmmg3ail 40s24dcak0t86rl2 85osaqm49n0k5ga0 g3g0gdg2hrh8hlha 1070t2ne00tqhe1o1
6r80qra01r8gs32kql01 erk0orh03bl8m742o002 s0a0700g6o8kre8h6l04 or50lbg8dn0adch8m008 1r2g7384rd85702l1l0g rg18os42mrk20sl8lg10 r30kql21tma06m2h0d20 70a0s103c52erh2lc40 re05r30hqo2lsd840380 rc02rb0arg12o758lbg0
dmo0ddog9n05abdlake701 8sel0drt2vl8q9ctn0af02 daoldg01bdlg873984es04 fhrl7env34u0e9d7jbtf08 r0g8qkl8s3g8beo02rn0g dg80dcage781dg248re10 6g486o507e4ammtan0t20 e4an6oanmvi2a417j8mf40 e6qkeqqk0tm10mlc2im680 e7qlmrqlmsu0r7ntn3sng0 0 dmo03dm00rdg06rc01mr
6li53m6k00sd2k8dc1006o01 e1t8lnea01ms42gse2g0es02 tmq003dl03ar8g1rm580sc04 rn08lg3ig2m7hajmoak1o008 73al3rb183dm2gfdala3gc0g m0480r00k1rgl26qpal70s10 38120r0a07e259lmlau1o20 m74akqrg51mrga5bealc3g40 7eqh1o1g2jhlak9ms5a07080 rdo05mo01bdb08mto2kce0g0 s3ihaetg0ktma173g18es100 db4a5cdg0aosha3b00g6o200
1mr
1q78t 2sbhe
1et0jap 2segbhq 4qm85rk
16ngeac81 2f2obgsg2 4s78d3p04 8p9o7li08
goke1dgl5o1 8s2r2s808s2 4ehl4r4lhe4 278r8720278 135egm1lk3g
56l7c9l0tg3c1 8e8lclg1do3e2 htgf1ad20o064 12ro0ulc4c0308 474el838eo3mg 18m2mshbg6o1n0
ldd1mq5m40s2gc1 10s0hm1bna1m40s2 25rc81o33l3a8ho4 8725ll80ammh3g8 2hmp3g0735dd270g 21ogdl3n2mo4e10 2klgbdolm13h8c20
24to0uqg0da7b40dg1 5alc1ap80shb3q0to2 25tk2e6k1r00tl1oo4 20s41ma3nham2hg08 20s08dg57ea4qh80og 52msgce2ms03e0lhp0 2lql03a19oa7hgbri0 12eu0be0lgh9lg4r40
25er0ioo8arl00el5ag1 58qoh8tok0r0g0s0g002 a1m6andhab0k81qkdag4 4atm1bg2l3b243g20008 g3g8hllas3h272hdagg 52rek01qldc8ge080010 85orahmpa0d4as25dai0 1a6mkbn0kdg21o100040 a4ms87388dl1bg0ldao0
40e0h1l2k7380r38k6l01 a0r1a3g42dnk0rnl2e002 l1l2g7d8hqma01m81tl04 1a3b52esh8lg50o010rg08 2k6ma5tr2lre2gtmah7d0g 58dckarnl8er18dnhams10 agqo8k7e2h1l0k030g1r20 l0lg18msh2db0adgg2ln40 a0r0ag1o84tm05tr8l0e80 40e0h0lg58os02or52lcg0
203g243b2l9geh0hrd02mq01 506o5a73g05orah3b0g06o02 agdca56tql2tl1a6os82o604 l8qm42hms0gdb8gdmq40qm08 1aklb01dbeka1mk2be123000g laqlk0hlg20esaletoh3am10 aldaq06qmhar042hr88g0620 5a6ll0ndg81lc0hdmo4bao40 2k3b2hbne5bbe58cdg270q80 181m1ahot01m78l3b010r0g0 g0s0h0qolas3g8re00mrb00
k0dg5a3hh04r0a4fdm48tc001 120to806rig9rghaldmalce002 211oohadb58jho04700k83n004 403g120qoal30sh0gtn81arg08 8170q4bln5800ealelmgajdo0g g2e1s8hbdih30710ms00hdms10 104s3gh3mqh2jg38403mh0erc20 208o7524tlg59o0lamqna17dg40 g0e0483b1aks384ergg2jmk80 210os58gqm258e71000e251rgg0 120to011rc42g7eakerala0sd00 k0dg5a1ho8103ch2mrf240de00
0 1mr
0 0 1q78t 2sbhe
0 0 0 1et0jap 2segbhq 4qm85rk
6hsg2e3k6h 62n85b5g62 1kqk2t8c1k 5oe817hc5o
135egm1lk3gr 0 0 0 0 34dloh3lm4o 4ehl4r4lhe4 9v7lia9lsvi hrh0hrh0hrh
646lf03r8g27m1 eae85g5bl05am2 sltheo9o8023g4 1parq3cg71008e8 3gk709l1lag2nag 308magu1nh04bf0
0 0 0 0 0 0 0 10oa721mker86kl 21ogdl3n2mo4e10 43h2qqj3g072dm5 8725ll80ammh3g8 ge49b2n30e08reh 10s0hm1bna1m40s2 20o50s0hmhdm2qqk
di1qla06k6ra01l9la1 fapv8l93kca1a8v3uk2 o41kajgger84s1a384 eijso5fqsqhl3ut3pk8 eqgsc2eqh808nmg9oqg 6p0dekcf0g0gb3qgqp0 0 0 2hrd8g0kera4053mqh 4are5012mrh808lmsa
s2ket26l92dr59dml8s81 1o58to4bao5dg05ms06rg2 3gagrh8hlhag352r2le6o4 24uv0fql4gl7plrm2lbig8 3hqkrba5rga6oh1c005g8g 1rl2s00bhqk3b203c00dh0 r21dbaj0s81rk1bc05dq0 e1a7eh3aqg0r81rc07dk0 0 alla02ldag0lbak05aql
1r2g7384rd85702l1l0g0d01 3b48dnkarck8dg403g180s02 6o84qmal03ahqo8l7d2k1r04 dng2lg4arb42lch0es5a3n08 rd01re04r00kqm25tral7e0g mrg0er400r50dbk8rnlaes10 tm811la4qr846l0h7eakto20 3c42dblao0ha3bl2ms58rg40 qo24tma56r251m041o2g7080 rg18os42mrk20sl8lg10m0g0
161s14hgpdls56ajsnf9s0mqn1 e0a0e080dga4er8hdb2g06og2 1s1d1vh4pgddfsh6mbctk0o7v4 1o1a1rh21lda1or00e6qk0qm48 1q191p11hnd9dqa3ms2pumetlg 0 0 0 0 0 0 1l12hm185rn2hlg2ge0c4bne 253mi13ceh1mrk86op0geq25 4t7kkkm6ph6kan4cdkh4uji6 84e78kdakg9mr42alca5os84 gnsp1m66opj2ht1cdm0fj56c 10koralbcck20050motan3d0k
3dp05qoqh23c42nnd0l73mk23mk01 7deg8otsak7ea42lc10lmn256m002 e1l8h7dg10e758nn324elg1athk04 cesl2lg484s3i100r4a3nf05bdg08 r0846lilbo1ga7mo8l80qh2esc0g dlc18rho85g02gam7ha3mmag1rc10 dbca0seq1001k2jhl2kems1adn020 1m0g8db5alg3ok0dnl8lg08hces40 esd2k0da13o710jc02h7esk0jdk80 b0u4adn080sea5b3nh20qnagb3cg0 ddo85toql2es08kql846mqk8gqp00 7dig2oqs8k6oagarn586se85ari00
6rd
t3keh 1e5on2
2tq16li1 5ot0n3k2 9lcgbn84
171q38u8171 2lio31bk2li 1ek60qda1ek jom2s740jo
goke1dgl5o1r1 8s2r2s808s2r2 4ehl4r4lhe404 278r8720278r8 135egm1lk3grg
2nag6g9p9o0e2gs1 4318e0je5c0b49m2 kqkth6k3m0dg7a4 52oari5e0r06s2m8 465746p2d03a7cg 5am2m83gk701p9p0
ammgrd2r20e1860g01 ge08r0lrl0r20e1002 12tm40s1hqhl48s2004 43h2qqk05bb8ho4008 18rcho03himmh3g800g 10s86qhrhbc270g010 1aao5msar0hok610020
20o51o83ckfd23agbm01 41o83ck7f2lc5300hn02 83gh6lae6073agqh23g4 g712delc12grlao25ho8 10e24qpag6keoak6k9oog 20s48lglce0675am8gs10 41o0gr0aesk9l2g1h0eq0 81g50e046p2ln12lq06s0
g3g8glgaj3g0sd51am1bc01 186o581ogbmo1es8g0127e02 2k5c0kmt25l826rg9akke704 1a6m4a7e506o40704000g3g8 l3ba5rnalrg86mg3akl61gg ahll2to53c0ge0800107010 58qiger26lh0dm43am53hi0 2gdha70gbdq03n24008hrk0 1070h3aahos0b319amg8r80
50d0k1r246lahse04s0a47e01 80s123b5ae0gamr0am0hadb02 h1r216oa5tl20ql0lr005rd04 123n40dnk2rglaer1adgh2m708 247e81rd807d210e2k6oags00g 48esg2mr02msg8e0583c1a0710 8gto04tm851ralreag1m8hsd20 h0rgg83ckaln08lbl00rk0mr40 20708gqoak0ea1rda00dahqm80 k0m050rg48lchae740074aesg0
12hrd0lm1gkdb2ha7dhacet0hra01 2kbbeh073h2g3ga0dca1eqohbb002 506o6a5rn205dq0ar308mm4amoq04 243n008tm42getahmrak0tq1bmo08 a4dmahe084dnc03dogan398ge60g 2lbamg26m081rhalrn24dao43dm10 4a3dh2k078getm007dl0r3h2j3g20 487e406rl0ne0almr2les2g8re40 40n0r8ketg13mmg3hmh01lla6oq80 25bmm12se521o02gdc85ddqh06mg0 18hmta1o6ok0qmkbdo58top0mmt00
583b18ktrgl3mqhajn3a01m64a0qk01 8473i52lap0lmo20alnh03neah1o002 h2eto01tra4006ka7mm0g73ck0jmk04 12hdmu5001salmm8h03gg86018g7e008 58jbd8hto0k3m1h0nge8403ch8utk0g 1akalg0aldt8g1lq02rb4267e2ldrg10 5ajal80tl8hblg00nbd217e6l83nc20 12kdli4a0ts2hgdq11o710jc12hbes40 h8urc2hs02l2ddh24700g80612gto80 8h7eu00mto25c08k9ln083cf05argg0 423hp2hqlag83dk0jml04fesha07100 2k1lgkaetsahbdil33n02m6oa4am200""".split("\n")


def _run():
    table = _TABLE
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    bc = int.bit_count
    twos = (2,) * 12
    b32 = (32,) * 20
    cache = {}

    bflag = getattr(os, "O_BINARY", 0)
    for name in os.listdir(inp):
        if not name.endswith(".in"):
            continue
        fd = os.open(inp + "/" + name, os.O_RDONLY | bflag)
        lines = os.read(fd, 8192).split(b"\n")
        os.close(fd)

        idx = 1
        ans = []
        append = ans.append
        for _ in range(int(lines[0])):
            hw = lines[idx]
            idx += 1
            info = cache.get(hw)
            if info is None:
                H, W = map(int, hw.split())
                vals = tuple(map(int, table[H * 12 + W - 13].split(), b32))
                nulls = (0,)
                for nv in vals[W:]:
                    nulls = (*nulls, *map(nv.__xor__, nulls))
                info = cache[hw] = (
                    H,
                    W,
                    (1 << W) - 1,
                    vals,
                    nulls if len(vals) > W else None,
                )

            H, W, mask, piv, nulls = info
            it = map(int, lines[idx:idx + H], twos)
            idx += H
            cur = next(it)
            prev = p = 0
            for b in it:
                p = (p << W) | cur
                prev, cur = cur, b ^ prev ^ cur ^ ((cur << 1) & mask) ^ (cur >> 1)

            acc = (p << W) | cur
            while cur:
                bit = cur.bit_length() - 1
                acc ^= piv[bit]
                cur ^= 1 << bit

            if nulls is None:
                append(bc(acc >> W))
            elif acc & mask:
                append(-1)
            elif not acc:
                append(0)
            else:
                append(min(map(bc, map((acc >> W).__xor__, nulls))))

        ofd = os.open(
            out + "/" + name[:-3] + ".out",
            os.O_WRONLY | os.O_CREAT | os.O_TRUNC | bflag,
            0o644,
        )
        os.write(ofd, ("\n".join(map(str, ans)) + "\n").encode())
        os.close(ofd)

    os._exit(0)


_run()
