# Ana sayfadaki ayrıntılı, ekran görüntülü tanıtım. content.py ile aynı kural geçerli:
# yalnızca uygulamada olan özellikler. Satır: (görsel adı, başlık, metin, maddeler).

TOUR = {
    "en": {
        "what_h": "What Kapori is for",
        "what": "When you sell what you make at home, orders come in by message, deposits by bank transfer, and changes at the last minute. Kapori puts all of it in one order book on your phone, so you know what to make, for whom, by when, and how much money is still to come. It suits cakes, cookies, catering, flowers, sewing, crafts and anything else you make to order.",
        "rows": [
            ("neworder", "Take an order in three steps", "Choose the customer, add the products, set the delivery date. Your product list keeps names and prices, so you do not type them again for each order.", ["Options such as servings, flavour and extras, each with its own price difference", "One-off items for things that are not on your list", "Pickup or delivery, with date and time"]),
            ("detail", "Know who has paid and who has not", "Every order shows the total, what has been paid and what is still owed. Record the deposit first and each later payment as it arrives.", ["Five stages: quote, confirmed, in progress, ready, delivered", "Allergy warning right at the top of the order", "Call or message the customer from the order"]),
            ("today", "Start the day with a clear list", "The Today screen lists what is due today and tomorrow, with the time, the stage and the open balance.", ["This week's production list: how many of each product you have to make", "A warning when a delivered order has not been paid"]),
            ("calendar", "Never overbook a day", "Set how many orders you accept per day. The calendar shows how full each day is before you say yes to a customer.", ["Mark holidays and days off as closed", "Tap a day to see its orders"]),
            ("pdf", "Send a proper quote", "Turn any order into a PDF quote or a payment receipt with your business name and share it on WhatsApp.", ["Your payment details, also as a QR code", "Quotes and receipts, not tax invoices"]),
            ("money", "See what you have earned", "Payments received, open balances and orders still to deliver: by day, week or month.", ["Add your expenses and see what is left", "A summary for you, not bookkeeping"]),
            ("calculator", "Charge the right price", "Enter ingredients, packaging and your hours. Kapori adds overhead and profit and suggests a price.", ["Your own hourly rate, overhead and profit", "Save the price straight to a product"]),
        ],
        "more_h": "And also",
        "more": [("Customer notes", "Allergies and special requests stay with the customer, together with inspiration photos."), ("Reminders", "A reminder the day before delivery and one on the morning itself."), ("Backup", "To your own Google Drive or to a file. Your data does not go to us."), ("Search and filter", "Find an order by customer or show only the ones at a certain stage.")],
    },
    "pt": {
        "what_h": "Para que serve o Kapori",
        "what": "Quem vende o que faz em casa sabe como é: o pedido chega por mensagem, o sinal cai por transferência e sempre tem mudança de última hora. O Kapori junta tudo em um caderno de encomendas no celular: o que fazer, para quem, para quando e quanto ainda falta receber. Serve para bolos, doces, marmitas, flores, costura, artesanato e tudo mais que você faz sob encomenda.",
        "rows": [
            ("orders", "Encomendas em três passos", "Escolha o cliente, adicione os produtos e defina a data de entrega. Os nomes e preços ficam salvos na sua lista de produtos, e você não precisa digitar tudo de novo.", ["Opções como tamanho, sabor e extras, cada uma com a sua diferença de preço", "Itens avulsos para o que não está na lista", "Busca e filtro por status para achar qualquer encomenda"]),
            ("detail", "Saiba quem já pagou e quem ainda deve", "Cada encomenda mostra o total, o que já foi pago e o que falta. Registre primeiro o sinal e depois cada pagamento.", ["Cinco etapas: do orçamento à entrega", "Aviso de alergia no topo da encomenda", "Ligue ou mande mensagem para o cliente direto da encomenda"]),
            ("today", "Comece o dia com uma lista clara", "A tela Hoje mostra o que é para hoje e para amanhã, com horário, etapa e valor em aberto.", ["Lista de produção da semana: quantas unidades de cada produto", "Aviso quando uma encomenda entregue ainda não foi paga"]),
            ("calendar", "Não aceite mais do que dá conta", "Defina quantas encomendas você aceita por dia. Antes de dizer sim, veja no calendário se o dia já está cheio.", ["Marque feriados e folgas como dias fechados", "Toque em um dia para ver as encomendas"]),
            ("money", "Veja quanto você ganhou", "Pagamentos recebidos, valores em aberto e encomendas a entregar: por dia, semana ou mês.", ["Adicione as despesas e veja o que sobra", "Um resumo para você, que não substitui a contabilidade"]),
            ("calculator", "Cobre o preço certo", "Coloque os ingredientes, a embalagem e as suas horas de trabalho. O Kapori soma os custos fixos e o lucro e sugere um preço.", ["Com o seu valor por hora, custos e lucro", "Salve o preço direto em um produto"]),
        ],
        "more_h": "E também",
        "more": [("Orçamento e recibo em PDF", "Com o nome do seu negócio e os seus dados de pagamento, prontos para enviar pelo WhatsApp. Não são notas fiscais."), ("Anotações do cliente", "Alergias, pedidos especiais e fotos de inspiração ficam guardados."), ("Lembretes", "Um dia antes da entrega e de novo na manhã do dia."), ("Backup", "No seu próprio Google Drive ou em arquivo. Nós não recebemos os seus dados.")],
    },
    "tr": {
        "what_h": "Kapori ne işe yarar?",
        "what": "Evde yaptıklarını satıyorsan bilirsin: sipariş mesajla gelir, kapora havaleyle, değişiklik de hep son dakikada. Kapori hepsini telefonundaki tek bir sipariş defterinde toplar. Ne yapacaksın, kime, ne zamana yetişecek, daha ne kadar alacağın var, hepsi gözünün önünde olur. Pasta, kurabiye, ev yemeği, çiçek, dikiş, el işi, kısacası siparişle yaptığın her şey için kullanabilirsin.",
        "rows": [
            ("neworder", "Üç adımda sipariş al", "Müşteriyi seç, ürünleri ekle, teslim tarihini gir. Ürünlerin adı ve fiyatı listende kayıtlı kalır, her siparişte baştan yazmazsın.", ["Kişi sayısı, çeşit ve ekstralar gibi seçenekler; her birine ayrı fiyat farkı koyabilirsin", "Listende olmayan bir iş için tek seferlik ürün ekle", "Gelip alacak mı, sen mi götüreceksin; tarihi ve saatiyle"]),
            ("detail", "Kim ödedi, kim ödemedi, hep bil", "Her siparişte toplam tutarı, ödeneni ve kalanı görürsün. Önce kaporayı yaz, sonra para geldikçe ekle.", ["Beş aşama: teklif, onaylandı, hazırlanıyor, hazır, teslim edildi", "Alerji uyarısı siparişin en üstünde", "Siparişin içinden müşteriyi ara ya da mesaj at"]),
            ("today", "Güne ne yapacağını bilerek başla", "Bugün ekranında bugün ve yarın teslim edeceğin siparişler durur: saati, hangi aşamada olduğu ve kalan ödemesiyle.", ["Haftalık üretim listesi: hangi üründen kaç tane yapacaksın", "Teslim ettiğin ama parasını almadığın sipariş için uyarı"]),
            ("calendar", "Bir güne kaldırabileceğinden fazla iş alma", "Günde en fazla kaç sipariş alacağını belirle. Müşteriye “olur” demeden önce o günün ne kadar dolu olduğuna bak.", ["Tatil günlerini kapalı olarak işaretle", "Bir güne dokun, o günün siparişlerini gör"]),
            ("pdf", "Derli toplu bir teklif gönder", "Siparişten tek dokunuşla PDF teklif ya da ödeme makbuzu hazırla. Üstünde işletmenin adı yazar, WhatsApp'tan gönderirsin.", ["Ödeme bilgilerin üstünde, istersen QR kod olarak", "Bunlar teklif ve makbuzdur, fatura yerine geçmez"]),
            ("money", "Ne kazandığını gör", "Aldığın ödemeler, alacakların ve teslim edeceğin siparişler. Bugün, bu hafta ya da bu ay diye bakabilirsin.", ["Giderlerini de yaz, elinde ne kaldığını gör", "Senin için bir özet, muhasebe yerine geçmez"]),
            ("calculator", "Emeğinin karşılığını iste", "Malzemeyi, ambalajı ve kaç saat çalıştığını gir. Kapori genel giderleri ve kârını ekleyip sana bir fiyat önerir.", ["Saat ücretini, gider payını ve kâr oranını sen belirlersin", "Fiyatı doğrudan ürüne kaydet"]),
        ],
        "more_h": "Ayrıca",
        "more": [("Müşteri notları", "Alerjiler, özel istekler ve örnek fotoğraflar müşterinin kaydında durur."), ("Hatırlatma", "Teslimden bir gün önce ve teslim günü sabahı haber verir."), ("Yedek", "Kendi Google Drive'ına ya da bir dosyaya. Verilerin bize ulaşmaz."), ("Arama ve filtre", "Müşterinin adıyla ara ya da yalnızca belli bir aşamadaki siparişleri listele.")],
    },
    "es": {
        "what_h": "Para qué sirve Kapori",
        "what": "Si vendes lo que haces en casa, ya sabes cómo va: los pedidos llegan por mensaje, los anticipos por transferencia y los cambios, a última hora. Kapori lo reúne todo en un cuaderno de pedidos en tu teléfono: qué hacer, para quién, para cuándo y cuánto falta por cobrar. Sirve para pasteles, galletas, comida casera, flores, costura, manualidades y cualquier otra cosa que hagas por encargo.",
        "rows": [
            ("orders", "Pedidos en tres pasos", "Elige el cliente, añade los productos y pon la fecha de entrega. Los nombres y los precios quedan guardados en tu lista de productos, así no los escribes cada vez.", ["Opciones como tamaño, sabor y extras, cada una con su diferencia de precio", "Artículos sueltos para lo que no está en tu lista", "Busca y filtra por estado para encontrar cualquier pedido"]),
            ("detail", "Ten claro quién pagó y quién no", "Cada pedido muestra el total, lo pagado y lo pendiente. Registra primero el anticipo y luego cada pago.", ["Cinco etapas: del presupuesto a la entrega", "Aviso de alergia en la parte de arriba del pedido", "Llama o escribe al cliente desde el pedido"]),
            ("today", "Empieza el día con una lista clara", "La pantalla Hoy muestra lo que se entrega hoy y mañana, con hora, estado y saldo pendiente.", ["Lista de producción de la semana: cuántas unidades de cada producto", "Aviso si ya entregaste un pedido y todavía no te lo han pagado"]),
            ("calendar", "No aceptes más de lo que puedes hacer", "Define cuántos pedidos aceptas por día. Antes de decir que sí, mira en el calendario si ese día ya está lleno.", ["Marca festivos y descansos como días cerrados", "Toca un día para ver sus pedidos"]),
            ("money", "Mira cuánto has ganado", "Pagos recibidos, saldos pendientes y pedidos por entregar: por día, semana o mes.", ["Añade tus gastos y mira lo que queda", "Es un resumen para ti, no sustituye a la contabilidad"]),
        ],
        "more_h": "Y además",
        "more": [("Calculadora de precios", "Ingredientes, empaque y tus horas, más gastos fijos y ganancia: un precio sugerido que guardas en el producto."), ("Presupuesto y recibo en PDF", "Con el nombre de tu negocio y tus datos de pago, listos para WhatsApp. No son facturas fiscales."), ("Notas del cliente", "Alergias, peticiones especiales y fotos de inspiración."), ("Recordatorios", "Un día antes de la entrega y esa misma mañana."), ("Copia de seguridad", "En tu propio Google Drive o en un archivo. Nosotros no recibimos tus datos.")],
    },
}
