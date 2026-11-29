import sys; sys.path.insert(0,'.'); from render import *
P="/home/claude/midia/lote20261129"; os.makedirs(P,exist_ok=True)
CTA="Link na bio · @calculatrabalho"
V={
"V-20261129-01_banco_de_horas_1612":[("v","15/12",MINT,"Tem banco de horas?","O que acontece com o seu saldo quando a 6x1 acabar.",None,3.2),
 ("c","até 15/12",VERDE,"o saldo continua seu","As horas acumuladas até 15/12 são compensadas ou pagas pelas regras do acordo que criou o banco.","Portaria MTE 2.041/2026, art. 13, § 5º",5.2),
 ("c","16/12",VERDE,"começa a regra nova","As horas trabalhadas a partir de 16/12 seguem o novo limite de 42h por semana.","EC 141/2026",4.6),
 ("c","!",OURO,"Leia o seu acordo","É nele que está o prazo para folgar ou receber essas horas.",None,4.0),
 ("v",None,None,"Calcule o seu grátis","Calculadora de hora extra e de rescisão",CTA,3.6)],
"V-20261129-02_folga_trabalhada_dobro":[("v","2x",MINT,"Trabalhou na folga?","Você pode ter direito a receber esse dia em dobro.",None,3.2),
 ("c","2x",VERDE,"o dia de folga","Trabalho em dia de repouso é pago em dobro, com base no valor do dia normal.","Portaria MTE 2.041/2026, art. 5º, § 6º",4.8),
 ("c","!",OURO,"A exceção","Se a empresa der outra folga na mesma semana, não tem pagamento em dobro.",None,4.4),
 ("c","2",VERDE,"folgas por semana","A partir de 16/12, toda semana tem 2 dias de descanso remunerado.","EC 141/2026",4.2),
 ("v",None,None,"Calcule o seu grátis","Calculadoras trabalhistas grátis",CTA,3.6)],
}
C={
"C-20261129-01_folga_no_domingo":[("v",None,None,None,"Folga no domingo: de quanto em quanto tempo?","As regras da portaria do fim da 6x1, setor por setor.","Arraste para o lado →"),
 ("c","COMÉRCIO",VERDE,"1 a cada 3","semanas","A folga tem que cair no domingo pelo menos 1 vez a cada 3 semanas.","Portaria MTE 2.041/2026, art. 5º, § 4º"),
 ("c","DEMAIS SETORES",VERDE,"1 a cada 4","semanas","De preferência, a folga cai no domingo pelo menos 1 vez a cada 4 semanas.","Portaria MTE 2.041/2026, art. 5º, § 5º"),
 ("c","MULHERES",VERDE,"1 a cada 2","semanas","Para as empregadas que trabalham aos domingos, o revezamento é quinzenal.","CLT, art. 386 · Portaria 2.041, art. 5º, § 3º"),
 ("c","ESCALA",OURO,"todo mês","escala de revezamento","Onde há trabalho aos domingos, ela é organizada mensalmente, num quadro sujeito à fiscalização.","Portaria MTE 2.041/2026, art. 5º, § 2º"),
 ("v",None,None,None,"E as folgas da semana?","A partir de 16/12, são 2 por semana, uma de preferência no domingo. Calcule seus direitos grátis.",CTA)],
}
I={
"E-20261129-01_ferias_2_dias":("c","FÉRIAS",VERDE,"2 dias","antes da folga ou do feriado","As férias não podem começar nesses 2 dias. Com 2 folgas por semana a partir de 16/12, atenção ao marcar.","CLT, art. 134, § 3º · Portaria 2.041, art. 4º, § 5º"),
"E-20261129-02_checklist_rescisao":("v","GRÁTIS",None,None,"Checklist da rescisão","Confira item por item antes de assinar. Baixe o PDF grátis:\ncalculatrabalho.github.io\n/checklist-rescisao",CTA),
}
for n,c in V.items(): print(n, video(P,n,c),"s")
for n,s in C.items(): carrossel(f"{P}/{n}",s); print(n,len(s),"telas")
for n,a in I.items(): slide(f"{P}/{n}.png",*a); print(n)
