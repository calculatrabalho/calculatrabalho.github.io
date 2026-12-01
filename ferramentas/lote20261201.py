import sys; sys.path.insert(0,'.'); from render import *
P="/home/claude/midia/lote20261201"; os.makedirs(P,exist_ok=True)
CTA="Link na bio · @calculatrabalho"
V={
"V-20261201-01_falta_2_folgas_1_dia":[("v","1 dia",MINT,"Faltou 1 dia? Não perde 2 folgas","A partir de 16/12, as 2 folgas juntas valem 1 dia de pagamento.","Portaria MTE 2.041/2026",3.4),
 ("c","2 = 1",VERDE,"2 folgas, 1 valor","O pagamento das 2 folgas da semana, somado, é o de 1 dia de trabalho.","Portaria MTE 2.041/2026, art. 11, I",4.6),
 ("c","-1",VERM,"Falta sem justificativa","Quem falta sem motivo justificado perde esse valor único do repouso, e não 2.","Portaria MTE 2.041/2026, art. 12",4.6),
 ("c","seg-dom",OURO,"A conta é por semana","A semana vai de segunda a domingo. Férias e faltas justificadas por lei não contam.","Portaria 2.041, art. 12, §§ 2º e 4º",4.6),
 ("v",None,None,"Calcule o seu grátis","Calculadoras trabalhistas grátis",CTA,3.6)],
"V-20261201-02_hora_extra_reflexo_folgas":[("v","+1/6",MINT,"Hora extra toda semana?","Ela também aumenta o pagamento das suas folgas.","Portaria MTE 2.041/2026",3.4),
 ("c","1/6",VERDE,"o reflexo nas folgas","A partir de 16/12, as horas extras habituais somam 1/6 do valor da semana no pagamento do repouso.","Portaria 2.041, art. 11, § 7º",4.8),
 ("c","R$ 214,29",VERDE,"10h extras na semana","Salário de R$ 3.000: hora R$ 14,29 (÷ 210) e hora extra de 50% R$ 21,43.","Decreto 13.173/2026, art. 5º",4.6),
 ("c","+R$ 35,71",OURO,"a mais no repouso","R$ 214,29 ÷ 6 = R$ 35,71 no pagamento das folgas daquela semana.","Portaria 2.041, art. 11, § 7º",4.4),
 ("v",None,None,"Calcule o seu grátis","A calculadora de hora extra já mostra esse valor",CTA,3.6)],
}
for n,c in V.items(): print(n, video(P,n,c),"s")
slide(f"{P}/E-20261201-01_falta_justificada.png","v","A PARTIR DE 16/12",None,"R$ 0","de desconto nas folgas por falta justificada","Férias e faltas da CLT (art. 473) não tiram o pagamento das folgas.","Portaria 2.041, art. 12, § 2º · Calcule: link na bio")
