import sys; sys.path.insert(0,'.'); from render import *
P="/home/claude/midia/lote20261215"; os.makedirs(P,exist_ok=True)
CTA="Link na bio · @calculatrabalho"
V={
"V-20261215-01_domestico_entra_na_regra":[
 ("v","16/12",MINT,"Doméstico entra","O decreto da nova jornada vale para empregados urbanos, rurais e domésticos.","Decreto 13.173/2026, art. 1º",4.4),
 ("c","2 dias",OURO,"de repouso por semana","Todo empregado tem 2 dias de repouso de 24 horas. Um deles, de preferência, no domingo.","Portaria MTE 2.041/2026, art. 4º",4.8),
 ("c","42h",VERDE,"por semana","De 16/12/2026 a 15/12/2027, a duração normal não passa de 42 horas semanais.","Portaria MTE 2.041/2026, art. 16",4.4),
 ("c","0%",VERM,"de redução salarial","Sem redução salarial nominal, proporcional ou de qualquer outra espécie.","Portaria MTE 2.041/2026, art. 16",4.4),
 ("v",None,None,"Calcule o seu grátis","Veja quanto vale a sua hora. Use a calculadora.",CTA,3.8)],
"V-20261215-02_nivel_superior_2_5_teto":[
 ("v","2,5x",MINT,"o teto do INSS","Diploma de nível superior e salário a partir disso: sem regras de duração e controle da jornada.","Portaria MTE 2.041/2026, art. 9º",4.8),
 ("c","2 dias",OURO,"de repouso continuam","Mesmo nesse caso, os 2 dias de repouso semanal ficam assegurados.","Portaria MTE 2.041/2026, art. 9º",4.4),
 ("c","Os dois",VERDE,"juntos","A regra pede diploma de nível superior e salário a partir de 2,5 vezes o teto do INSS.","Portaria MTE 2.041/2026, art. 9º",4.8),
 ("c","Dúvida?",VERM,"Fale com o RH","Confira com o RH ou o sindicato se esse caso vale para você.","Portaria MTE 2.041/2026, art. 9º",4.4),
 ("v",None,None,"Calcule o seu grátis","Veja quanto vale a sua hora. Use a calculadora.",CTA,3.8)],
}
for n,c in V.items(): print(n, video(P,n,c),"s")
