import sys; sys.path.insert(0,'.'); from render import *
P="/home/claude/midia/lote20261129b"; os.makedirs(P,exist_ok=True)
CTA="Link na bio · @calculatrabalho"
V={
"V-20261129-03_40h_em_6_dias":[("v","40h",MINT,"Trabalha 40h, mas em 6 dias?","Você também passa a ter direito à 2ª folga.",None,3.2),
 ("c","2",VERDE,"folgas por semana","A partir de 16/12, todo empregado tem 2 dias de descanso por semana.","Portaria MTE 2.041/2026, art. 4º",4.6),
 ("c","40h",VERDE,"não precisam cair","Quem já tem jornada de até 40h não tem redução proporcional das horas.","Portaria MTE 2.041/2026, art. 6º, § 2º",4.8),
 ("c","R$",OURO,"Salário igual","A mudança não pode reduzir o salário nem o piso.","Portaria 2.041/2026, art. 6º",4.0),
 ("v",None,None,"Calcule o seu grátis","Calculadoras trabalhistas grátis",CTA,3.6)],
}
I={
"E-20261129-03_acordo_aviso_metade":("c","ACORDO NA DEMISSÃO",VERDE,"R$ 2.125","de aviso prévio, e não R$ 4.250","No acordo, o aviso indenizado cai pela metade. Ex.: 7 anos de casa (51 dias), salário de R$ 2.500.","Calcule o seu acordo: link na bio · @calculatrabalho"),
}
for n,c in V.items(): print(n, video(P,n,c),"s")
for n,a in I.items():
    slide(f"{P}/{n}.png",*a)
    im=Image.open(f"{P}/{n}.png"); d=ImageDraw.Draw(im); d.text((80,1350-190),"Fonte: CLT, art. 484-A, I, a · Lei 12.506/2011",font=M(32),fill=CINZA); im.save(f"{P}/{n}.png"); print(n)
