# Self-contained Python source packed with LZMA2 and Base85.
from base64 import b85decode
from lzma import decompress,FORMAT_RAW,FILTER_LZMA2

SOURCE = decompress(b85decode(
b';2qNoe**wCoF&DtUbM{nl`<RDOqEh2MMy6vK*{GMt)sh^WLf82)ZONZ%mUkPb+CvPNpN6f+@t+k%&<;KH+lZvNQ9q(U_yUTxaJWtohd6wmf!c23~B6_pdom~d^Q?u+*m(4Ezseu!>uPu(ub$s-{u*NpqbR|6gmpqDM9*NaoRnFGWSoM=s=`IexC%'
b'X?N;N}jVTA`E^~oe&QP$?08%6!5Gw2+{GAoUri!y7iy+_0^9-gi8p`sZSGiR%S62SZpXN{u#(y!W`q+Lb1I)f}MLqo1>4o44s%jG7csKXQ{!9_<(JL$Ff_JgR=Yl(C;l?Aev|x=R1`n(0hT%sisp<b7q9FJiWWO_(5lc~Ghu>IGVnM<P*yv8B8qL'
b'yGW!3`-(8jaF2<dxwio)d;j}Ou|{RMryT3$ON>x_%>ha0~sPDiG#-K(RZC)QxfUPA(12Hz8A@Cmd}we!QrtX<K!?DO6Ig!4K$aHi9Z3IpypAql;b?7I~U9HSx7t6l^c13SHc9KZs$L`zXNrLbErXvT`BEK7*F@65RRs95g4z>x;g+a~jSza0a=Li'
b'U{7SF{?e&i?i2!ouMxnrrzW{8E_k+2$9Cz`P&2OX%w*6=TN5+_)wKnW=54`|~&|+rNs>MvBow(|Y$8_T&q3wT^o=BL%LjLd7+JNZ2l{$=6D&9Y=WH4(CcySSnpHo;;v`AcGc9X79rNZK%KwLI-*Lb#-8=QtefrUeJhf;$-h>_$uOFnvw9kIJhwIZ'
b'Yc6g*z_@Nl4q!zGJJ$sXrIsp>9So?Br5jf-M0*Puujg(6HFk2T{~JYCf8@#y>d;kgxs(xas*IzZ-71Zd3!ZSN1=+6+9_Hp@px8GmwGgTcYaFE4wk=FA*BtyjrvAQ)^x1>>EnRZN%q%CLTD*cF70~OhqI21sqR5aNK<WO76$pQIf5znT;0?b5)%;S'
b'CfKt98DiHKyI8UUhsuECh1T`1LOM&a&j~6@hk276g5Z)oz7vys`lfW~O^#u8M#_OGH`d01C_EYD##W%;U9O9Xq&gz{u9q{I_4rNri@TkVhZf)71b8JwXX;$V@9rcVDTI-YVkP8u$kRY$_}H>eYCW=}@i7ZkhwP2loZ?g%snoJGs_2JyAboa@GEZN'
b'x%3#tb8VeQQR&wLABs%|+0_K@fveiCLcjx1|W=9X8In?LvsHL$VCEGZJj&TdfZ8YEH)B+;YOjyQ{5C6geG;j?>)Rruo0nh2Cs+Y_#mxi<&vN)T3<_!i_55VaaQ&JU9iTfdQwYOc>E}wh}27*VTUX?xfB||`19bdkayfI`ga!2&(twa^(_x)fjA8~'
b'F)OT3uCv@@9m_4f9pVX3L*=A}&^P6inD!bqoRnd*i!T4Gw)7qx9KG4!FD%XlmJg{Nbev$oV#59K<Z!`9|I=Dz7l^R!@<D1hecF;Xm{dncnHPVb#>6q27CE(BK2(T&DAPl(k_Yl@%Qb^z9Hf++X&E_+<x+vySdi|mmHikh4SLi&*iL&meAl&k-S{~'
b'}*4?=sq?tI4Iq&m-dz)2k6X>j^N?Ufc)@1DAlPTk3uy2i{ua_ih6)((Wg!Q2jP@LKoF?&q`__M#ZFV=zahLFUZjj#+AVGoQyNY!_n(hhCjOgsxIba&2|B(DG7{=sMqA!2eTXOD-Usq#X;E=5w}BRRNzS|$=3{5N_-ye5u19rD6DaSdmsueMVd=m#'
b'C=f($@Wt7jmShBL&e$nlGiy>2F1V$g%Va=O_TpEFrw`2&5i&f62A$fA1oGOk|r_IG+*UfiUN<1MrCl0%|lVKfg~*&V>Art8nGpUO1&kKZwJIDFUyx%nA+46x+}@15iboy3}Ic?3*EUaML>Fm5hD^A>g>{<e}%c};rWN5Y2CB?&n#*h8%)oD4LEbt'
b'+!7x^mQb~h-!XKTxWuZBeSEJSKQb7-w0xxewgUPU*9ilUs=Cn@gG?P~M_K8B&$$P6j3=Fpm5b2ja|TTDG<kIUYm<F93~-OD1zP+kmZe)z<4Iv&ARduk<rsr<lKnkc(#K$>`tlx&Xg2*n<7-)1CI=h&@m1H1%|+d54Q^4~{tSDyCh|SMqxEjzGDqb'
b'=O!rZf|1@kSa@3shaIO+N^FG9t=PB`xSGzs49mMsr@^K$zN{+}wC-B?2#l}fnLa5`&s<XY}+NNXb-1<a#L6)ZIQ*teyqMp}Z$ff+>K8Fz1|K-l-ypzx=4O)3W?}ZcDgId1s@|@DQXF3W|Rxx-k@5xZ8K-|1MX_;bOPVv|fqGm-Ohoy{fwWAj0Klg'
b'oF)#fEHYxebmotH>7iC%es2o)Nzt*5JwG%flP1L*>+3kG&&=tcu1oF>#|xB+UrP<cLYJO&>#-fGEbkl*8nE$eJk9}c`x(*VQNJP-rfJrqtJo_9kDBY65}m8;hI86UTDfAtDy0h->QfRp#y@dWYvM+N_hESlPIL#p^B&z7wb%Eq12--<&cF2))H4%'
b'm25{!i$9m+1jKa;<A???4(5o-WitaYW#{NZ&Hx{t)nLtc<>Xk+v-QQrW<Sx<aFyav!qRYw;*e-+XI95I$&Yu$l&Y$IXQ{7<fqXygYOG3t%lzvVYBH>?iofuomc+7nDpwu<eu1Cqxsn7hK69Ya&Iw(jisGHdFHA3qai%zv@Kq#kA0Fi^)y@^@gef9'
b'`)y@L&)9U;v`%9%h{GRUp;q9671711)!zOSf8H`Ds2ubV%-g{zpT#(T!so9rD6iWKB~3gxgB%(J;IqCsj#3Hub*}%@7BU8P7V^aC{nNtH#0QD5WVnO-&>%bX)>ghN(I`@KTMJw(t~Wb5+s3aQbjVm+N05LXafXePiEz@Qy4t{eMKhXNeXDRRr8br'
b'5UX>|m@`x$A-XLxJyWyDBO`g2wj1U_XFDjok563tb1;Vl_u60d1x3r{MnGOVYay7`QJ(h(g#w~r=5YkCRHJCXTl@uM9kzK`+gsrf%F4;Btvq&nScrPUdOT)5JC1maGiAJu!QJ&kw10$nhWqqu5E(ZP4KB@_1bjQxA|`W3-jU!raLWlh_(${2`cJ2'
b';n)9c=t4T^J*iLXi05ITjco}i>>RVbtkZ;+E#mhN_gQg$jy}PWi?O#|ke`(EN=cFh!^}gVFc&i*XnSxnA%`8*SPOI@rrzdv=jWU7hJ-IkGEfK;x_CX(w2}S$x-sx?fR50Tke04`1HfdcOk^<FCfx?XgQkbkwJq64s9KQRWZtHG=EJMX2o{d5X(%R'
b'DE0Eg$$;{~dH)`&8k*UJs)9}IY4;Z%!v0qYX|&5o9Ea)d2FKTT3!?RhoEFWUap!h}G)K|cJMUP<BQZAkeir=DqC9{hLRPmu9UO}DhVB3&-<t|6)>kw_U0;MH9qO~EZTK3?=qXNoiOT#mTqKqZZA@4^ocDJ?dJ>;jjQ$OLZ6{8Rr>6y^!e+{qwty3'
b'-#tObM!~lRNuMq8G4{vE!W=F}nV<)^P=(!R@JApU6QOxG-%Z=+d(dLSWo3?aOorpCY&~H%&Z6yfFIgLlzh}#bf+bo&{lDpFr#qFj8oewVqSPV;;-Qxp9DL3B57DecevknpgCfOr(~wpqRa?94jVm^F%bfZ16`t^C+tEph5^rdgW~OAhpmuN`uL%%'
b'-U3`e2$!)po4&2?pcyQX@#{mPe!2r<YRi#_njy3@mcWkNhbk3Ayu<^T^rrH)RMWntpk(R({&)&Bv#W=wx7K;U+;VRYKYXQ{MUhA^jv5(V#l;dbKx{gf$%@3Czk+ZK6Fn4H_>7L5v%(-JeR!7kOG}5F6`4o2>T_y8I^iA&P(5xNJEt`0i(f@T9Py|'
b'y4o#avR42'
),FORMAT_RAW,filters=[{"id":FILTER_LZMA2}])
exec(compile(SOURCE,__file__,"exec"))
