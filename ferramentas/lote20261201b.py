import sys; sys.path.insert(0,'.'); from render import *
P="/home/claude/midia/lote20261201b"; os.makedirs(P,exist_ok=True)
CTA="Link na bio · @calculatrabalho"
F5="Portaria MTE 2.041/2026, art. 11, § 5º"
V={
"V-20261201-03_horista_16667":[("v","+16,667%",MINT,"Ganha por hora?","A partir de 16/12, suas 2 folgas podem vir embutidas no valor da hora.","Portaria MTE 2.041/2026",3.4),
 ("c","1/6",VERDE,"da jornada da semana","Para o horista, o pagamento das 2 folgas, somado, é a jornada da semana ÷ 6.","Portaria 2.041, art. 11, II e § 4º",4.6),
 ("c","R$ 11,67",VERDE,"hora de R$ 10,00 com as folgas","10,00 + 16,667% = 11,67 por hora trabalhada (em R$).",F5,4.4),
 ("c","Holerite",OURO,"Tem que vir separado","O valor das folgas precisa aparecer discriminado no recibo. Pagar tudo junto, sem separar, é proibido.",F5,4.8),
 ("v",None,None,"Calcule o seu grátis","Calculadoras trabalhistas grátis",CTA,3.6)],
}
R="Portaria MTE 2.041/2026"
C={
"C-20261201-01_holerite_2_folgas":[("v",None,None,None,"2 folgas por semana. E no holerite?","O que muda no pagamento do repouso a partir de 16/12.","Arraste para o lado →"),
 ("c","AS 2 FOLGAS",VERDE,"2 = 1","valem 1 dia, somadas","O pagamento das 2 folgas da semana, juntas, é o de 1 dia de trabalho, com as horas extras habituais.",R+", art. 11, I"),
 ("c","MENSALISTA",VERDE,"=","mesmo salário","Quem ganha por mês já tem as folgas pagas no salário. A 2ª folga não gera acréscimo, e o salário não pode diminuir.",R+", art. 11, §§ 1º e 3º"),
 ("c","HORA EXTRA",OURO,"1/6","das horas extras da semana","Fez hora extra habitual? 1/6 do valor delas na semana entra no pagamento das folgas.",R+", art. 11, § 7º"),
 ("c","FALTA",VERM,"1 vez","e não 2","Faltou sem justificativa? Perde o valor do repouso da semana uma vez só. A semana vai de segunda a domingo.",R+", art. 12 e § 4º"),
 ("v",None,None,None,"Confira o seu holerite","Calculadora de hora extra grátis:\ncalculatrabalho.github.io\n/hora-extra",CTA)],
}
for n,c in V.items(): print(n, video(P,n,c),"s")
for n,s in C.items(): carrossel(f"{P}/{n}",s); print(n,len(s),"telas")
