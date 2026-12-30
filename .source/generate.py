from pathlib import Path
import json
import os
os.chdir(Path(__file__).resolve().parent)
items=json.loads(Path('menu.json').read_text(encoding='utf8'))
def save(f,s):
 p=Path('..')/f;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf8')
host='https://altapas.org/'
maps='https://www.google.com/maps/search/?api=1&amp;query=Al+Tapas+Rua+Cais+de+Santar%C3%A9m+26+Lisboa'
trip='https://www.tripadvisor.pt/Restaurant_Review-g189158-d27648763-Reviews-Al_Tapas-Lisbon_Lisbon_District_Central_Portugal.html'
social=['https://www.instagram.com/altapaslisboa/']
addr='Rua Cais de Santarém, 26'
phone='+351 913 890 527'
tel='tel:+351913890527'
email='atlantikroot@gmail.com'
mailto='mailto:'+email
paths=['','menu/','location/','faq/','portuguese-petiscos/','seafood-tapas/','wine-and-tapas/','reviews/']
urls=[]
icons=['M5 3h4l2 5-3 2q2 4 6 6l2-3 5 2v4q0 3-4 2Q5 18 3 7q-1-4 2-4Z','M20 10Q20 15 12 22Q4 15 4 10a8 8 0 1 1 16 0M15 10a3 3 0 1 1-6 0a3 3 0 1 1 6 0','M22 12a10 10 0 1 1-20 0a10 10 0 1 1 20 0M12 6v6l4 2','M3 12h18m-7-7 7 7-7 7','M2 6h20M2 12h20M2 18h20']
icons.append('M2 5h20v14H2z M2 5l10 8 10-8')
def ic(k):return f'<svg aria-hidden="true" width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.6"><path d="{icons[k]}"/></svg>'
def a(url,label,cls=''):return f'<a class="{cls}" href="{url}">{label}</a>'
def btn(url,label,cls='btn'):return a(url,label+ic(3),cls)
for pt in [False,True]:
 def t(x,y):return y if pt else x
 lang=t('en','pt')
 prefix=t('','pt/')
 labels=t(['Home','Menu','Visit us','FAQs','Portuguese petiscos','Seafood tapas','Wine & tapas','Guest reviews'],['Início','Ementa','Visite-nos','Perguntas','Petiscos portugueses','Tapas do mar','Vinho e tapas','Opiniões'])
 hours=t('Daily, 11 am – 7 pm','Todos os dias, 11h – 19h')
 heading=t('Tapas & wine <em>in Alfama</em>','Tapas e vinho <em>em Alfama</em>')
 desc=t('Discover Portuguese petiscos, Iberian ham, regional cheeses and grilled prawns, paired with carefully selected Portuguese wines in the heart of Alfama.','No coração de Alfama, prove petiscos portugueses, presunto ibérico, queijos regionais e gambas grelhadas com vinhos portugueses escolhidos a rigor.')
 search_titles={
  '':t('Al Tapas | Authentic Tapas & Wine in Alfama, Lisbon','Al Tapas | Tapas autênticas e vinho em Alfama, Lisboa'),
  'menu/':t('Portuguese & Iberian Tapas Menu | Al Tapas Lisbon','Ementa de tapas portuguesas e ibéricas | Al Tapas Lisboa'),
  'location/':t('Tapas Near Lisbon Cruise Terminal | Al Tapas Alfama','Tapas perto do Terminal de Cruzeiros de Lisboa | Al Tapas Alfama'),
  'portuguese-petiscos/':t('Traditional Portuguese Petiscos in Alfama | Al Tapas','Petiscos tradicionais portugueses em Alfama | Al Tapas'),
  'seafood-tapas/':t('Seafood Tapas in Alfama, Lisbon | Al Tapas','Tapas do mar em Alfama, Lisboa | Al Tapas'),
  'wine-and-tapas/':t('Portuguese Wine & Cheese in Alfama | Al Tapas Lisbon','Vinhos e queijos portugueses em Alfama | Al Tapas Lisboa')}
 search_descriptions={
  'menu/':t('Explore our menu of grilled prawns, traditional codfish cakes, Iberian ham, Portuguese cheeses and more. Discover our dishes, wines and prices.','Da tábua de queijos portugueses às gambas grelhadas, passando pelos pastelinhos de bacalhau e pelo presunto ibérico, consulte a ementa, os vinhos e os preços.'),
  'location/':t('Enjoy Portuguese tapas and wine around six minutes’ walk from Lisbon Cruise Terminal. Find our restaurant, opening hours and directions in Alfama.','A cerca de seis minutos a pé do Terminal de Cruzeiros de Lisboa, descubra as nossas tapas e vinhos portugueses. Veja o horário e como chegar a Alfama.'),
  'portuguese-petiscos/':t('Discover authentic Portuguese flavours, from codfish cakes and veal croquettes to regional cheeses and traditional cured meats in Lisbon’s Alfama.','Em Alfama, prove petiscos tradicionais portugueses, dos pastelinhos de bacalhau e croquetes de vitela aos queijos regionais e enchidos.'),
  'seafood-tapas/':t('Enjoy grilled prawns, Cantabrian anchovies, marinated boquerones and traditional Portuguese codfish cakes with a glass of Portuguese wine.','Acompanhe as gambas grelhadas, as anchovas do Cantábrico, os boquerones marinados e os pastelinhos de bacalhau com um copo de vinho português.'),
  'wine-and-tapas/':t('Discover Portuguese wines by the glass, regional cheeses and Iberian ham. Explore our favourite wine and tapas pairings in Alfama, Lisbon.','Descubra vinhos portugueses a copo, queijos regionais e presunto ibérico. Conheça as nossas sugestões de vinhos para acompanhar as tapas em Alfama, Lisboa.')}
 faq=[
 (t('What is the email address for Al Tapas?', 'Qual é o email do Al Tapas?'),t('For enquiries, email Al Tapas at ', 'Para informações, contacte o Al Tapas pelo email ')+a(mailto,email)+'.'),
 (t('When are you open?','Qual é o horário?'),hours+'.'),
 (t('What can two people share for under €30?','O que se pode partilhar por menos de 30 €?'),t('Two codfish cakes (€4.50), piquillo peppers (€6.50) and grilled prawns (€13.50) come to €24.50, before drinks.','Dois pastelinhos de bacalhau (4,50 €), pimentos de piquillo (6,50 €) e gambas grelhadas (13,50 €) ficam por 24,50 €, sem bebidas.')),
 (t('Do you have vegetarian options?','Há opções vegetarianas?'),t('We have a vegetarian salad (€8.90) and tomato and mozzarella salad (€8.50). Please check ingredients and allergens with the team before ordering.','Temos salada vegetariana (8,90 €) e salada de tomate e mozzarella (8,50 €). Confirme os ingredientes e alergénios com a equipa antes de pedir.')),
 (t('Can I book a table?','Posso reservar mesa?'),t('Call us to check availability. ','Ligue-nos para consultar a disponibilidade. ')+a(tel,phone)),
 (t('Where is Al Tapas?','Onde fica o Al Tapas?'),a(maps,addr+', 1100-104 Lisboa ↗'))]
 guides=[
 (t('Start with two codfish cakes, then pass around a board of Portuguese cheeses or cured meats.','Comece com dois pastelinhos de bacalhau e partilhe uma tábua de queijos ou enchidos portugueses.'),t('For a light lunch, try the codfish cakes with bread and olives. To explore our cheeses, compare a slice of Azores cheese with the sheep’s milk cheese.','Para um almoço leve, acompanhe os pastelinhos com pão e azeitonas. Para conhecer os nossos queijos, compare o queijo da ilha com o de ovelha.'),[0,8,9,21,22],'presunto-salmon.webp'),
 (t('From Cantabrian anchovies to grilled prawns, try a few plates from the sea in Alfama.','Das anchovas do Cantábrico às gambas grelhadas, prove os sabores do mar em Alfama.'),t('Choose marinated white anchovies for a little acidity, or Cantabrian anchovies for a saltier bite. Follow with grilled prawns and a side of bread.','Escolha boquerones marinados para um toque de acidez ou anchovas do Cantábrico para um sabor mais salgado. A seguir, peça gambas grelhadas e pão.'),[10,11,13,14],'terrace-lunch-tulip.webp'),
 (t('Find a Portuguese wine to enjoy with our cheeses, Iberian ham and seafood in Alfama.','Escolha um vinho português para acompanhar os nossos queijos, presunto ibérico e marisco em Alfama.'),'',[],'cheese-wine-walnut-halves-v2.webp')]
 dishes=[]
 corrections={0:'Codfish cakes (2)',1:'Veal croquettes (2)',2:'Sheep’s milk cheese',4:'Azores cheese',5:'Iberian ham',9:'Portuguese cured meat board',10:'Marinated white anchovies',14:'Grilled prawns',16:'Prawns with mayonnaise',23:'House salad',25:'Azores cheese',31:'Chocolate fudge with ice cream'}
 for i,row in enumerate(items):
  x,b,c=row
  x=x.replace('2/un.','(2)').replace('Peito Frango','Peito de Frango')
  b=corrections.get(i,b)
  price=t('€'+c.split()[0].replace(',','.'),c)
  dishes.append(f'<li><div>{x}<small>{b}</small></div><strong>{price}</strong></li>')
 def listing(ids):return '<ul>'+''.join(dishes[i] for i in ids)+'</ul>'
 cats=t(['Tapas','Salads','Extras','Sandwiches','Desserts'],['Tapas','Saladas','Extras','Sandes','Sobremesas'])
 for n,path in enumerate(paths):
  route=prefix+path;urls.append(host+route)
  rel='../'*route.count('/') or './'
  def link(i):return rel+prefix+paths[i]+'index.html'
  descriptions={
   'sangria-boquerones.webp':t('White sangria, marinated anchovies on toast and bread on the Al Tapas terrace','Sangria branca, boquerones em tostas e pão na esplanada do Al Tapas'),
   'terrace-lunch-tulip.webp':t('Grilled prawns with lime, a sandwich and a glass of beer','Gambas grelhadas com lima, uma sandes e um copo de cerveja'),
   'presunto-salmon.webp':t('Iberian ham and smoked salmon with cherry tomatoes','Presunto ibérico e salmão fumado com tomate-cereja'),
   'cheese-wine-walnut-halves-v2.webp':t('Portuguese cheeses with jam, red wine, bread and a bowl of walnuts','Queijos portugueses com doce, vinho tinto, pão e uma taça de nozes')}
  def photo(name):return f'<img loading="lazy" src="{rel}assets/{name}" alt="{descriptions[name]}">'
  title=[search_titles[''],t('Menu & prices','Ementa e preços'),t('Hours & directions','Horário e localização'),t('Frequently asked questions','Perguntas frequentes'),*labels[4:]][n]
  if n==6:title=t('Portuguese wine & tapas','Vinhos portugueses e petiscos')
  intro=[desc,t('Explore all 35 dishes, from Portuguese codfish cakes to grilled prawns. Prices include VAT.','Conheça os 35 pratos, dos pastelinhos de bacalhau às gambas grelhadas. Preços com IVA incluído.'),addr+', 1100-104 Lisboa. '+hours+'.',t('Opening hours, vegetarian choices, prices and table enquiries at Al Tapas.','Horários, opções vegetarianas, preços e reservas no Al Tapas.'),*[g[0] for g in guides],t('Read independent reviews and see diners’ photos of Al Tapas in Alfama.','Leia as opiniões e veja as fotografias de quem já visitou o Al Tapas em Alfama.')][n]
  if n==2:intro+=' '+t('About six minutes on foot from Lisbon Cruise Port at Jardim do Tabaco.','A cerca de seis minutos a pé do Terminal de Cruzeiros de Lisboa no Jardim do Tabaco.')
  data={'@context':'https://schema.org','@type':'Restaurant','@id':host+'#restaurant','name':'Al Tapas','url':host,'image':host+'assets/sangria-boquerones.webp','telephone':phone,'email':email,'address':{'@type':'PostalAddress','streetAddress':addr,'addressLocality':'Lisboa','postalCode':'1100-104','addressCountry':'PT'},'openingHours':'Mo-Su 11:00-19:00','servesCuisine':['Portuguese','Spanish'],'priceRange':'€€','hasMenu':host+prefix+'menu/','sameAs':social+[trip]}
  nav=''.join(a(link(i),labels[i],"active" if n==i else "") for i in [0,1,2,7,3])
  logo=a(link(0),'Al Tapas<span>Tapas &amp; Wine Bar</span>','logo')
  switch=f'<a class="lang" aria-label="{t("Português","English")}" href="{rel}{t("pt/","")}{path}index.html">{t("PT","EN")}</a>'
  full=search_titles.get(path,title+' | Al Tapas · Alfama, '+t('Lisbon','Lisboa'))
  summary=search_descriptions.get(path,intro)
  if n in (4,5):intro=summary
  html=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{full}</title><meta name="description" content="{summary}"><meta name="google-site-verification" content="d2CQPelj1Gsy1ip_5LHzSZwanrkH1OHQbqF58Kcbh1c">
  <link rel="canonical" href="{host+route}"><link rel="alternate" hreflang="en" href="{host+path}"><link rel="alternate" hreflang="pt" href="{host}pt/{path}">
  <meta property="og:title" content="{full}"><meta property="og:description" content="{summary}"><meta property="og:url" content="{host+route}"><meta property="og:image" content="{host}assets/sangria-boquerones.webp">
  <link rel="icon" href="{rel}assets/icon.svg"><link rel="stylesheet" href="{rel}style.css"><script defer src="{rel}app.js"></script>
  <script type="application/ld+json">{json.dumps(data,ensure_ascii=False)}</script></head>
  <body id="home"><header>{logo}<nav id="nav">{nav}</nav><div class="actions">{switch}{a(tel,ic(0)+t("Call us","Ligar"),"call")}<button id="toggle" aria-label="{t('Navigation','Navegação')}" aria-expanded="false" aria-controls="nav">{ic(4)}</button></div></header><main>'''
  menu=btn(link(1),t('View menu','Ver ementa'))
  go=t('Get directions','Como chegar')
  visit=btn(maps,go,'text')
  band=f'<aside id="contact">{a(maps,ic(1)+addr+", Lisboa")}<span>{ic(2)}{hours}</span><div class="contact-links">{a(tel,ic(0)+phone)}{a(mailto,ic(5)+email)}</div></aside>'
  if n==0:
   html+=f'''<section class="hero"><div class="copy"><div class="tag">{t('Lisbon, Portugal','Lisboa, Portugal')}</div><h1>{heading}</h1><p>{desc}</p><div class="links">{menu}{visit}</div></div>
  <div class="gallery"><img fetchpriority="high" src="{rel}assets/sangria-boquerones.webp" alt="{descriptions['sangria-boquerones.webp']}">
  {photo('terrace-lunch-tulip.webp')}{photo('presunto-salmon.webp')}
  <div class="controls"><button aria-label="{t('Previous photo','Foto anterior')}">{ic(3)}</button><span aria-live="polite">01 / 03</span><button aria-label="{t('Next photo','Foto seguinte')}">{ic(3)}</button></div></div></section>{band}
  <section class="wrap" id="about"><div class="tag">Al Tapas</div><h2>{t('For the table','Para a mesa')}</h2><div class="cards">'''
   for i,g in enumerate(guides,4):html+=a(link(i),photo(g[3])+f'<h3>{labels[i]} {ic(3)}</h3><p>{g[0]}</p>')
   html+=f'</div></section><section id="menu" class="wrap pick"><h2>{t("A taste of the menu","Sugestões da ementa")}</h2>{listing([0,8,12,14])}<div class="links">{menu}{btn(link(2)+"#cruise",t("Walk from Lisbon Cruise Port","A pé do Terminal de Cruzeiros"),"text")}</div></section>'
  else:
   html+=f'<section class="wrap inner"><div class="tag">Alfama · Lisboa</div><h1>{title}</h1><p>{intro}</p>'
   if n==1:
    html+='<div class="jump">'+''.join(a(f'#cat{i}',x) for i,x in enumerate(cats)) +a(link(6),t('Wine list','Carta de vinhos'))+'</div>'
    for i,(start,end) in enumerate([(0,15),(15,21),(21,25),(25,31),(31,35)]):html+=f'<h2 id="cat{i}">{cats[i]}</h2>'+listing(range(start,end))
    html+='<p>'+t('Ask about today’s specials and tell us about any allergies before ordering.','Pergunte pelos pratos do dia e informe-nos de eventuais alergias antes de pedir.')+'</p>'
   elif n==2:
    html+=f'''<div class="links">{btn(maps,go)}{a(tel,phone,"text")}{a(mailto,email,"text")}</div><h2>{t('Finding us in Alfama','Chegar a Alfama')}</h2><p>{t('Look for number 26 on Rua Cais de Santarém, towards the river in Alfama. Visiting Lisbon Cathedral or Casa dos Bicos? Open a walking route from either landmark.','Procure o número 26 na Rua Cais de Santarém, na zona ribeirinha de Alfama. Se estiver na Sé ou na Casa dos Bicos, consulte o percurso a pé.')}</p>'''
    for origin in ['Sé de Lisboa','Casa dos Bicos']:html+=btn('https://www.google.com/maps/dir/?api=1&amp;origin='+origin.replace(' ','+')+'&amp;destination=Al+Tapas+Rua+Cais+de+Santarem+26+Lisboa&amp;travelmode=walking',origin,'text')+' '
    walk='https://www.google.com/maps/dir/?api=1&amp;origin=Terminal+de+Cruzeiros+de+Lisboa+Doca+Jardim+do+Tabaco&amp;destination=Rua+Cais+de+Santar%C3%A9m+26+Lisboa&amp;travelmode=walking'
    html+=f'''<h2 id="cruise">{t('Lunch near Lisbon Cruise Port','Almoçar perto do Terminal de Cruzeiros de Lisboa')}</h2>
    <p>{t('From Jardim do Tabaco quay, walk west towards Casa dos Bicos along Rua do Cais de Santarém. Look for Al Tapas at number 26. The mostly flat walk through lower Alfama is about 400 metres, or six minutes, according to Google Maps.','A partir do cais do Jardim do Tabaco, siga pela Rua do Cais de Santarém em direção à Casa dos Bicos. Encontra o Al Tapas no número 26. Segundo o Google Maps, o percurso pela zona baixa de Alfama é quase plano e demora cerca de seis minutos a pé (400 metros).')}</p>
    {btn(walk,t('Walk from Jardim do Tabaco','Percurso desde o Jardim do Tabaco'),'text')}
    <p>{t('Docked at Santa Apolónia? That’s a different terminal. Open directions from your current location after leaving the port. Allow extra time to get back through security before your ship’s all-aboard time.','Desembarcou em Santa Apolónia? É outro terminal. Ao sair do porto, consulte o percurso a partir da sua localização. Reserve tempo para passar pelo controlo de segurança antes da hora limite de embarque.')}</p>
    <p>{t('For a light lunch, try codfish cakes and a tomato and mozzarella salad. If you have a departure time, ask us about the wait before ordering.','Para um almoço leve, experimente os pastelinhos de bacalhau e a salada de tomate e mozzarella. Se tiver hora marcada para sair, pergunte pelo tempo de espera antes de pedir.')}</p>
    <div class="links">{menu}{btn(link(6),t('Wine list','Carta de vinhos'),'text')}</div>'''
   elif n==6:
    house=t('Al Tapas house wine · Lisboa','Vinho da casa Al Tapas · Lisboa')
    glass=t('Glass','Copo')
    bottle=t('Bottle','Garrafa')
    def money(v):
     if v is None:return '—'
     num=str(v) if isinstance(v,int) else f'{v:.2f}'
     return t('€'+num,num.replace('.',',')+' €')
    def wines(group,rows,last=bottle):
     cols=[glass,last] if last else [t('Serving','Dose')]
     head=''.join(f'<th scope="col">{v}</th>' for v in cols)
     body=''
     for name,*values in rows:
      assert len(values)==len(cols)
      body+=f'<tr><th scope="row">{name}</th>'+''.join(f'<td>{money(v)}</td>' for v in values)+'</tr>'
     return f'<table class="wines"><caption>{group}</caption><thead><tr><th scope="col">{t("Selection","Seleção")}</th>{head}</tr></thead><tbody>{body}</tbody></table>'
    html+='<p>'+t('Explore our selection of Portuguese wines by the glass and bottle, from the freshness of Vinho Verde to the elegant wines of Dão and the richness of the Douro. Prices include VAT.','Descubra a nossa seleção de vinhos portugueses a copo e à garrafa, da frescura do Vinho Verde à elegância dos vinhos do Dão e à riqueza dos vinhos do Douro. IVA incluído.')+'</p>'
    html+=wines(t('White wines','Brancos'),[(house,5,18),('Quinta da Lagoalva',6,23),('Planalto · Douro',6,23),('Borges Encruzado · Dão',8,29)])
    html+=wines(t('Red wines','Tintos'),[(house,5,18),('Quinta da Lagoalva',6,23),('Quinta dos Carvalhais · Dão',7,25),('Duas Quintas · Douro',8,30)])
    html+=wines(t('Vinho Verde & rosé','Verde e rosé'),[(t('Vinho Verde or rosé · ask about today’s labels','Verde ou rosé · consulte os rótulos disponíveis'),6,23)])
    html+=wines(t('Sparkling wine','Espumantes'),[('Murganheira Reserva Bruto',None,33),(t('House demi-sec','Meio seco da casa'),8,28)])
    html+=wines(t('Port & Moscatel','Porto e Moscatel'),[('Porto LBV',8, ),(t('Dry white Port','Porto Branco Seco'),6),('Porto Tawny',6),('Moscatel de Setúbal',6)],None)
    html+=wines('Sangria',[(t('White or red','Branca ou tinta'),7.5,22),(t('Sparkling','Espumante'),8.5,26)],t('1 L jug','Jarro 1 L'))
    pairings=[
     (t('Portuguese cheese board','Tábua de queijos portugueses'),'Quinta dos Carvalhais · Dão'),
     (t('Azorean cheese','Queijo da Ilha'),'Duas Quintas · Douro'),
     (t('Iberian ham','Presunto ibérico'),'Borges Encruzado · Dão'),
     (t('Grilled prawns','Gambas grelhadas'),'Planalto · Douro'),
     (t('Codfish cakes','Pastelinhos de bacalhau'),'Vinho Verde'),
     (t('Portuguese cured meat board','Tábua de enchidos portugueses'),t('Quinta da Lagoalva · Red','Quinta da Lagoalva · Tinto'))]
    rows=''.join(f'<tr><th scope="row">{dish}</th><td>{wine}</td></tr>' for dish,wine in pairings)
    html+=f'''<h2 id="pairings">{t('Our Favourite Pairings','As nossas combinações favoritas')}</h2>
    <p>{t('Here are six Portuguese wines we like to serve with our tapas.','Sugerimos seis vinhos portugueses para acompanhar os nossos petiscos.')}</p>
    <div class="feature pairings"><figure>{photo(guides[2][3])}<figcaption>{t('For something particularly Portuguese, try our cheese board with a glass of Tawny Port.','Para uma combinação bem portuguesa, experimente a nossa tábua de queijos com um cálice de Porto Tawny.')}</figcaption></figure>
    <table aria-labelledby="pairings"><thead><tr><th scope="col">{t('From our menu','Da nossa ementa')}</th><th scope="col">{t('Our wine recommendation','O vinho que sugerimos')}</th></tr></thead><tbody>{rows}</tbody></table></div>
    {menu}'''
   elif n==3:html+=''.join(f'<details><summary>{q}</summary><p>{ans}</p></details>' for q,ans in faq)
   elif n==7:html+=f'<div class="links">{btn(trip,"Tripadvisor")}{btn(maps,"Google Maps","text")}</div>'
   else:
    g=guides[n-4];html+=f'<div class="feature">{photo(g[3])}<p>{g[1]}</p></div>'+listing(g[2])+menu
   html+='</section>'+band
  html+=f'''</main><footer>{logo}<div>{nav}</div><div>{''.join(a(link(i),labels[i]) for i in [4,5,6])}</div><div>{a(social[0],"Instagram ↗")}{a(trip,"Tripadvisor ↗")}</div><small>© Al Tapas · {t('Photos edited with AI. Serving suggestions only.','Fotografias editadas com IA. Sugestões de apresentação.')}</small></footer></body></html>'''
  save(route+'index.html',html)
save('sitemap.xml','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+u+'</loc></url>' for u in urls)+'</urlset>')
save('robots.txt','User-agent: *\nAllow: /\nSitemap: '+host+'sitemap.xml\n')
