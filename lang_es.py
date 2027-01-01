"""Spanish copy of the site: everything a reader of /es/ sees that is not in
templates/es/ or the data/ translations. The registry entry in build.py (LANGS)
points here; see the i18n note there for the names every lang_<code>.py defines.
"""

MONTHS = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
             "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
MONTHS_SHORT = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sept", "oct", "nov", "dic"]

# UI strings: the English text is the key (tr() in build.py, t() in templates).
STRINGS = {
    # Brand / breadcrumbs / navigation
    "Home": "Inicio",
    "Archive": "Archivo",
    # 404 page (swapped in by its script under /<lang>/)
    "Page not found — Spanified": "Página no encontrada | Spanified",
    "Not found": "No encontrada",
    "Lost in Spain?": "¿Te has perdido por España?",
    "This page doesn't exist (anymore).": "Esta página no existe (o ya no).",
    "Here's the way back": "Así puedes volver",
    "Today's digest": "La edición de hoy",
    "Page {n}": "Página {n}",
    "Spain Daily Digest": "España al Día",
    # Category display names (slug.capitalize() is the key)
    "Property": "Inmobiliario",
    "Housing": "Vivienda",
    "Economy": "Economía",
    "Politics": "Política",
    "Work": "Trabajo",
    "Visa": "Visados",
    "Health": "Sanidad",
    "Migration": "Migración",
    "Taxes": "Impuestos",
    "Events": "Agenda",
    "Culture": "Cultura",
    "Science & nature": "Ciencia y naturaleza",
    "Around Spain": "Por España",
    "regional": "toda España",
    "News": "Noticias",
    # Digest meta (digest_meta_title / digest_meta_description)
    "Spain News in English": "Noticias de España",
    "Spain News in English, {day}": "Noticias de España, {day}",
    "Spain News {day}": "Noticias de España, {day}",
    "Spain News {day}, {year} | Spain Daily Digest": "Noticias de España, {day} de {year} | España al Día",
    "Spain news, {date}: {title}": "Noticias de España, {date}: {title}",
    "; plus {n} more stories": "; y {n} noticias más",
    "Spain Daily Digest for {date} — the day's top news from Spain, summarized in English.":
        "España al Día del {date}: las noticias más importantes de España, resumidas.",
    # digest.html
    "Spain Daily Digest for {date} — the day's top stories from Spain, summarized in English.":
        "España al Día del {date}: las noticias más importantes del día en España, resumidas.",
    "Spain Daily Digest:": "España al Día:",
    "Edited by": "Editado por",
    "{n} story": "{n} noticia",
    "{n} stories": "{n} noticias",
    "◆ IMPORTANT": "◆ IMPORTANTE",
    "Explainer:": "Guía:",
    "Calculator:": "Calculadora:",
    "More news on this topic:": "Más noticias sobre este tema:",
    "Sunday shopping reminder": "Recordatorio para las compras del domingo",
    "Mercadona is closed tomorrow": "Mercadona cierra mañana",
    "Most supermarkets in Spain shut on Sundays. If the fridge is looking empty, shop today.":
        "La mayoría de los supermercados de España cierran los domingos. Si la nevera está vacía, haz la compra hoy.",
    "Mercadona is closed today": "Mercadona cierra hoy",
    "Corner shops, petrol-station stores and some city-centre supermarkets stay open.":
        "Abren las tiendas de barrio, las de las gasolineras y algunos supermercados del centro.",
    "Enjoyed this digest? Share it with a friend.": "¿Te ha gustado esta edición? Compártela con alguien.",
    "Tools and guides for today's news": "Calculadoras y guías para las noticias de hoy",
    "This digest is based on real news, created with the help of AI and reviewed by a human.":
        "Esta edición se basa en noticias reales, se elabora con ayuda de IA y la revisa una persona.",
    "More digests": "Más ediciones",
    "Copied!": "¡Copiado!",
    # Share (partials/share.html, attach_share)
    "Share:": "Compartir:",
    "Share on {network}": "Compartir en {network}",
    "Copy link": "Copiar enlace",
    "Copy": "Copiar",
    "{headline} — Spain Daily Digest": "{headline} | España al Día",
    "{title} — via Spanified": "{title}, vía Spanified",
    # Subscribe CTA card (partials/cta-form-card.html)
    "Free · Every morning · 5-minute read": "Gratis · Cada mañana · 5 minutos de lectura",
    "Spain's top news, in English, every morning": "Las noticias más importantes de España, cada mañana",
    "One short email a day — what happened in Spain and why it matters. Free, no spam, unsubscribe anytime.":
        "Un email breve al día: qué ha pasado en España y por qué importa. Gratis, sin spam y te das de baja cuando quieras.",
    "Join 1,000+ email subscribers · cancel anytime": "Únete a más de 100 suscriptores · date de baja cuando quieras",
    "Subscribe free": "Suscribirme gratis",
    # Hub cards (hub_card, partials/hub-cards.html)
    "Calculator": "Calculadora",
    "Guide": "Guía",
    "Net Salary Calculator": "Calculadora de sueldo neto",
    "Your payslip after IRPF and Social Security, and the Renta refund.":
        "Tu nómina después del IRPF y la Seguridad Social, y la devolución de la Renta.",
    "Autónomo Tax Calculator": "Calculadora de impuestos para autónomos",
    "Social security quota and IRPF for the self-employed.": "Cuota de la Seguridad Social e IRPF de los autónomos.",
    "Property Buying Cost Calculator": "Calculadora de gastos de compra de vivienda",
    "ITP, IVA/IGIC, AJD, notary and registry fees by region.": "ITP, IVA/IGIC, AJD, notaría y registro por comunidad autónoma.",
    "Rental Yield Calculator": "Calculadora de rentabilidad del alquiler",
    "Net yield, cash flow and IRR with resident and non-resident taxes.":
        "Rentabilidad neta, flujo de caja y TIR con impuestos de residentes y no residentes.",
    "Electricity Bill Calculator": "Calculadora de la factura de la luz",
    "PVPC and tariff comparison for your monthly bill.": "PVPC y comparación de tarifas para tu factura mensual.",
    "A {n}-minute read": "{n} minutos de lectura",
    # archive.html
    "Spanish News in English: Daily Archive — Spain Daily": "Archivo diario de noticias de España | España al Día",
    " — Page {n}": ", página {n}",
    "Browse every Spain Daily edition: Spanish news in English, summarized each day from the Spanish press.":
        "Todas las ediciones de España al Día: las noticias de España, resumidas cada día a partir de la prensa española.",
    " Page {n}.": " Página {n}.",
    "Spain Daily archive": "Archivo de España al Día",
    " — page {n}": ", página {n}",
    "Every edition of the Spain Daily digest.": "Todas las ediciones de España al Día.",
    "Latest": "Última",
    "{n} news": "{n} noticias",
    "No digests yet. Check back soon.": "Todavía no hay ediciones. Vuelve pronto.",
    "« First": "« Primera",
    "← Prev": "← Anterior",
    "Next →": "Siguiente →",
    # category.html
    "{name} News in Spain, in English — Spanified": "{name}: noticias de España | Spanified",
    "{name} news in Spain": "{name}: noticias de España",
    "{n} news · newest first · updated every morning": "{n} noticias · las más recientes primero · se actualiza cada mañana",
    "Get {name} news in your inbox every morning →": "Recibe cada mañana las noticias de {name} en tu email →",
    "{name} in Spain: calculators and guides": "{name} en España: calculadoras y guías",
    "→ Read the full digest": "→ Leer la edición completa",
    # Articles (article.html, articles.html, article_toc_html, load_articles)
    "Articles": "Artículos",
    "Articles — Spanified": "Guías prácticas para vivir en España | Spanified",
    "Spanified articles — practical guides to living in Spain: electricity, taxes, visas, property and everyday life.":
        "Artículos de Spanified: guías prácticas para vivir en España sobre la luz, los impuestos, los visados, la vivienda y el día a día.",
    "Spanified articles": "Artículos de Spanified",
    "Practical guides to living in Spain — learned by doing.": "Guías prácticas para vivir en España, aprendidas sobre el terreno.",
    "No articles yet. Check back soon.": "Todavía no hay artículos. Vuelve pronto.",
    "{n} min read": "{n} min de lectura",
    "By": "Por",
    "Dmytro Shvechikov": "Dmytro Shvechikov",
    "Founder and Editor": "Fundador y editor",
    "In this guide": "En esta guía",
    "Frequently asked questions": "Preguntas frecuentes",
    "Key takeaway": "Idea clave",
    "Good to know": "Conviene saber",
    "Related calculators and guides": "Calculadoras y guías relacionadas",
    "Found this useful? Share it with a friend.": "¿Te ha resultado útil? Compártelo con alguien.",
    "Written from first-hand experience in Spain and reviewed by a human.":
        "Escrito a partir de la experiencia propia en España y revisado por una persona.",
    # Video player (video_embed_html); the videos themselves are in English
    "Video chapters": "Capítulos del vídeo",
    "{n} chapters": "{n} capítulos",
    "Play video": "Ver el vídeo",
    "Play video: {caption} ({mins} min)": "Ver el vídeo (en inglés): {caption} ({mins} min)",
    "{caption}. <a {link}>Watch on YouTube</a>": "{caption}. Vídeo en inglés. <a {link}>Verlo en YouTube</a>",
    # ...unless the video has a Spanish audio track ("audio_es" in data/videos.json)
    "Play video (Spanish audio): {caption} ({mins} min)": "Ver el vídeo (con audio en español): {caption} ({mins} min)",
    "{caption}. Spanish audio. <a {link}>Watch on YouTube</a>": "{caption}. Con audio en español. <a {link}>Verlo en YouTube</a>",
    # Home page (index.html). Adapted for the Spanish edition: it summarizes
    # the Spanish press in Spanish, so "in English" claims are dropped.
    "Spain Daily: Spanish News in English | Spanified": "España al Día: las noticias de España, cada mañana | Spanified",
    "Spanish news in English, every morning: Spain Daily sums up Spain's top stories on rents, taxes, visas and jobs. Read online or by email. Free.":
        "Las noticias de España, cada mañana: España al Día resume lo más importante sobre alquileres, impuestos, visados y empleo. Léelo en la web o por email. Gratis.",
    "Spain Daily": "España al Día",
    "Spanified Spain Daily": "Spanified España al Día",
    "Spain Daily newsletter": "Newsletter España al Día",
    "Spanified: Spain Daily, a free morning newsletter with Spain's top news in plain English, plus calculators, quizzes and guides for life in Spain.":
        "Spanified: España al Día, una newsletter gratuita cada mañana con las noticias más importantes de España en lenguaje claro, además de guías para vivir en España.",
    "Free daily newsletter with Spain's top news in plain English, a 5-minute read.":
        "Newsletter diaria y gratuita con las noticias más importantes de España en lenguaje claro, en 5 minutos de lectura.",
    "Spain Daily digest": "Resumen de España al Día",
    "Spanish news in English: Spain Daily, every morning": "Las noticias de España, cada mañana: España al Día",
    "Spain Daily by": "España al Día, de",
    " is a daily digest of Spanish newspapers in English: your 5-minute catch-up on what's happening in Spain.":
        ", es un resumen diario de la prensa española: cinco minutos para ponerte al día de lo que pasa en España.",
    "Get Spain Daily by email": "Recibir España al Día por email",
    "Read today's edition": "Leer la edición de hoy",
    "Free. One email around 08:00 Madrid time, seven days a week. Join 1,000+ email subscribers, cancel anytime.":
        "Gratis. Un email sobre las 08:00, hora de Madrid, los siete días de la semana. Únete a más de 100 suscriptores y date de baja cuando quieras.",
    "Read the full edition: {date}": "Leer la edición completa del {date}",
    "Browse past editions": "Ver ediciones anteriores",
    "How Spain Daily works": "Cómo funciona España al Día",
    "Spanish news sources": "fuentes de noticias españolas",
    "El País, El Mundo and 9 more": "El País, El Mundo y 9 más",
    "email in English": "email al día",
    "Around 08:00 Madrid time, every day": "Sobre las 08:00, hora de Madrid, cada día",
    "minutes to read": "minutos de lectura",
    "And you're up to speed on Spain": "Y ya estás al día de lo que pasa en España",
    "About Spain Daily": "Sobre España al Día",
    "What is Spain Daily?": "¿Qué es España al Día?",
    "Spain moves fast. Every morning we read the Spanish press cover to cover and hand you only the news that affects your life.":
        "En España pasan muchas cosas cada día. Cada mañana leemos la prensa española de arriba abajo y te contamos solo lo que afecta a tu vida.",
    "What you get": "Qué recibes",
    "A daily Spain news digest: short summaries in plain English, zero clickbait.":
        "Un resumen diario de la actualidad de España: noticias breves en lenguaje claro, sin titulares engañosos.",
    "What it covers": "De qué trata",
    "Rents, taxes, visas, jobs and the other stories that change daily life here.":
        "Alquileres, impuestos, visados, empleo y el resto de noticias que cambian el día a día.",
    "Who it's for": "Para quién es",
    "People who live in Spain, are planning the move or are watching from afar.":
        "Para quien vive en España, prepara la mudanza o sigue el país desde fuera.",
    "Spanish newspapers in English: what we read": "¿Qué periódicos leemos?",
    "Spain Daily is a newsletter, not a newspaper. We do not report the news ourselves: every day we aggregate the Spanish press, translate and summarize the stories in English, and link each one to its source.":
        "España al Día es una newsletter, no un periódico. No hacemos periodismo propio: cada día reunimos lo que publica la prensa española, lo resumimos y enlazamos cada noticia a su fuente.",
    "Sources": "Fuentes",
    "agency": "agencia",
    "International news makes the cut only when it directly affects Spain. It is":
        "Lo internacional entra solo cuando afecta directamente a España. Es",
    "Spanish news in English": "la prensa española en cinco minutos",
    ", built for the English-language reader who wants the Spanish press without reading it in Spanish.":
        ", pensada para quien quiere estar al día sin leer una docena de periódicos.",
    "How Spain Daily is made": "Cómo se hace España al Día",
    "How it works": "Cómo funciona",
    "We aggregate the Spanish press": "Reunimos la prensa española",
    "National dailies, wires and regional titles. We pick what affects your life: rents, taxes, visas, jobs.":
        "Diarios nacionales, agencias y cabeceras regionales. Elegimos lo que afecta a tu vida: alquileres, impuestos, visados y empleo.",
    "We summarize in plain English": "Lo resumimos en lenguaje claro",
    "Short factual briefs with links to the sources, AI-assisted and checked by":
        "Notas breves y factuales con enlace a las fuentes, redactadas con ayuda de IA y revisadas por",
    "the editor": "el editor",
    " before every send.": " antes de cada envío.",
    "You read it in 5 minutes": "Lo lees en 5 minutos",
    "In your inbox around 08:00 Madrid time, seven days a week.":
        "En tu bandeja de entrada sobre las 08:00, hora de Madrid, los siete días de la semana.",
    "Who makes the digest": "Quién hace el resumen",
    "Founder and editor, based in Spain": "Fundador y editor, vive en España",
    "Dmytro shapes each edition himself: he checks every AI-written summary against the original reporting and cuts anything that falls short.":
        "Dmytro prepara cada edición en persona: compara cada resumen hecho con IA con la noticia original y quita lo que no está a la altura.",
    "Meet the editor": "Conoce al editor",
    "editions": "ediciones",
    "since {date}": "desde el {date}",
    "followers on Threads and Reddit, all languages combined": "seguidores en Threads y Reddit, sumando todos los idiomas",
    "News by topic": "Noticias por tema",
    "Latest news by topic": "Últimas noticias por tema",
    "Interactive tools and quizzes": "Calculadoras y tests interactivos",
    "More from Spanified": "Más de Spanified",
    "Practical calculators, quick quizzes and guides for life in Spain. Free, no sign-up.":
        "Calculadoras prácticas, tests rápidos y guías para vivir en España. Gratis y sin registro.",
    "Calculators for life in Spain": "Calculadoras para vivir en España",
    "Taxes, property and bills worked out in plain English.":
        "Impuestos, vivienda y facturas, calculados paso a paso.",
    "Open calculator": "Abrir la calculadora",
    "Quizzes, two minutes each": "Tests de dos minutos",
    "{title} quiz cover": "Portada del test {title}",
    "Take the quiz": "Hacer el test",
    "Latest articles": "Últimos artículos",
    "Practical guides to living in Spain — learned by doing, written in plain English.":
        "Guías prácticas para vivir en España, aprendidas sobre el terreno y escritas en lenguaje claro.",
    "Read the article": "Leer el artículo",
    "All articles": "Todos los artículos",
    "Questions": "Preguntas",
    "Questions, answered": "Preguntas frecuentes",
    "The short version of what readers ask us most. Anything else?":
        "Respuestas breves a lo que más nos preguntan. ¿Tienes otra duda?",
    "Write to us": "Escríbenos",
    "Subscribe": "Suscribirse",
    "Start tomorrow morning with Spain Daily": "Empieza mañana el día con España al Día",
    "Join 1,000+ email subscribers. Free, one email a day, cancel anytime.":
        "Únete a más de 100 suscriptores. Gratis, un email al día y te das de baja cuando quieras.",
}

# --- ES: static pages -------------------------------------------------------
# Latest-edition preview on /subscribe and /es/subscribe
# (partials/latest-edition-preview.html).
STRINGS.update({
    "The latest edition, as it arrived in readers' inboxes": "La última edición, tal como llegó a los lectores",
    "And {n} more stories.": "Y {n} noticias más.",
    "Read this edition in full": "Leer la edición completa",
})
# Site header (partials/header.html, shared by both languages).
STRINGS.update({
    "Spanified home": "Spanified: página de inicio",
    "Spain news in plain English": "Las noticias de España, cada mañana",
    "Show menu": "Mostrar menú",
    "Hide menu": "Ocultar menú",
    "Calculators": "Calculadoras",
    "Quizzes": "Tests",
    "Real or AI? — Spain news": "¿Real o IA? Noticias de España",
    "Real Law or Myth? — Spanish law": "¿Ley real o mito? Leyes españolas",
    "About": "Sobre nosotros",
    "Contact": "Contacto",
})

# Shared partials: breadcrumbs, language switcher, feed link, subscribe form, cookie banner.
STRINGS.update({
    "Breadcrumb": "Ruta de navegación",
    "Editor": "Editor",
    "Confirm": "Confirmar",
    "Success": "Suscripción confirmada",
    "Unsubscribe": "Darse de baja",
    "Language": "Idioma",
    "Spain Daily podcast": "Podcast Spain Daily (en inglés)",
    "Email address": "Correo electrónico",
    "you@example.com": "tu@email.com",
    'I agree to receive Spain Daily and accept the <a href="{privacy}">data privacy statement</a> and <a href="{terms}">Terms of Use</a>.':
        'Acepto recibir España al Día, la <a href="{privacy}">política de privacidad</a> y las <a href="{terms}">condiciones de uso</a>.',
    "Leave this field empty": "Deja este campo vacío",
    "Cookie choice": "Cookies",
    "We’d like to use cookies for analytics and ad measurement, ours and our partners’.":
        "Queremos usar cookies, propias y de terceros, para analítica y medición de anuncios.",
    "Cookie policy": "Política de cookies",
    "<strong>Necessary</strong> — always on: calculator and quiz state, your cookie choice, bot check on forms.":
        "<strong>Necesarias</strong>: siempre activas. Guardan el estado de calculadoras y tests, tu elección de cookies y la verificación antibots de los formularios.",
    "<strong>Analytics</strong> — Google Analytics counts visits and popular pages.":
        "<strong>Analítica</strong>: Google Analytics cuenta las visitas y las páginas más vistas.",
    "<strong>Marketing</strong> — Meta Pixel measures sign-ups from our Facebook and Instagram ads.":
        "<strong>Marketing</strong>: el píxel de Meta mide las suscripciones que llegan desde nuestros anuncios en Facebook e Instagram.",
    "Reject": "Rechazar",
    "Accept": "Aceptar",
    "Settings": "Configurar",
    "Save choices": "Guardar",
})
# OG image cards (og_images.py).
STRINGS.update({
    "SPAIN DAILY": "ESPAÑA AL DÍA",
    "GUIDE": "GUÍA",
    "CALCULATOR": "CALCULADORA",
    "5-minute read": "5 minutos de lectura",
    "{n}-minute read": "{n} min de lectura",
    "Every morning": "Cada mañana",
    "Spain's top news, in English.": "Las noticias de España, resumidas.",
})

# --- Quizzes ---
STRINGS.update({
    # Home page quiz block
    "Real stories from Spain, mixed with inventions. Can you tell which is which?":
        "Noticias y leyes reales de España mezcladas con inventos. ¿Sabes distinguirlas?",
    "Take the quiz: {title}": "Hacer el test: {title}",
    # Quiz pages (quiz.html, quiz-result.html, quiz-success.html, quiz-subscribed.html)
    "Quiz": "Test",
    "Spanified quiz": "Test de Spanified",
    "Some of these really happened in Spain. The rest we made up. Can you guess which is which?":
        "Algunas de estas cosas pasaron de verdad en España. El resto nos lo hemos inventado. ¿Sabes cuál es cuál?",
    "Try the first one. Real or fake?": "Empieza por la primera. ¿Real o falsa?",
    "Start the quiz": "Empezar el test",
    "2 minutes · 10 questions · no email needed to play": "2 minutos · 10 preguntas · no hace falta email para jugar",
    "Your answers": "Tus respuestas",
    "Your persona is sealed": "Tu personaje está sellado",
    "Open it with your email": "Ábrelo con tu email",
    "Confirm the link we send you and your persona opens right away. You also get Spain's top news in English every morning, free.":
        "Confirma el enlace que te enviamos y tu personaje se abre al momento. Además recibirás cada mañana las noticias más importantes de España, gratis.",
    "Reveal my persona": "Ver mi personaje",
    "{n} daily editions · free · unsubscribe anytime": "{n} ediciones diarias · gratis · date de baja cuando quieras",
    "No thanks, just show my result": "No, gracias, solo quiero ver mi resultado",
    "Your persona": "Tu personaje",
    "Think a friend would score higher? Send it.": "¿Crees que alguien sacaría más nota? Mándaselo.",
    "Spain's news, in plain English": "Las noticias de España, en lenguaje claro",
    "One sharp email every morning. Free, unsubscribe anytime.":
        "Un email claro cada mañana. Gratis y te das de baja cuando quieras.",
    "↺ Retake the quiz": "↺ Repetir el test",
    "Try the other quiz: {title}": "Prueba el otro test: {title}",
    "Try the other quiz": "Prueba el otro test",
    "Play now →": "Jugar ahora →",
    "Take the quiz yourself": "Haz tú el test",
    "Share your result": "Comparte tu resultado",
    "Your friend scored <strong>{score}/10</strong> — {title}": "Te retan con un <strong>{score}/10</strong>: {title}",
    "{result} — {quiz} — Spanified": "{result} | {quiz} | Spanified",
    "{result} — {quiz}": "{result}: {quiz}",
    "Can you beat {score}/10? Take the quiz": "¿Superas el {score}/10? Haz el test",
    "Subscribed — your quiz result — Spanified": "Suscripción confirmada: tu resultado del test | Spanified",
    "You're subscribed — see your {title} quiz result.": "Suscripción confirmada. Mira tu resultado del test «{title}».",
    "Email confirmed. Spain Daily arrives tomorrow morning.": "Email confirmado. España al Día te llega mañana por la mañana.",
    "{title} quiz result": "Resultado del test {title}",
    "Can't wait until tomorrow?": "¿No puedes esperar a mañana?",
    "Read the latest digest": "Leer la última edición",
    "Your result is on another device": "Tu resultado está en otro dispositivo",
    "Your result lives on the device and browser where you took the quiz. Open this page from there, or retake the quiz here. It takes 2 minutes and needs no email.":
        "Tu resultado se guarda en el dispositivo y el navegador donde hiciste el test. Abre esta página desde allí o repite el test aquí. Son 2 minutos y no hace falta email.",
    "Retake the quiz": "Repetir el test",
    "Quiz signup received — Spanified": "Hemos recibido tu suscripción desde el test | Spanified",
    "Quiz signup received. Confirm your email to reveal your result.":
        "Hemos recibido tu suscripción. Confirma tu email para ver tu resultado.",
    "Check your inbox": "Revisa tu bandeja de entrada",
    "One click left": "Te queda un clic",
    "You're subscribing to <strong>Spain Daily</strong> — one free email every morning. Click the confirmation link in your email — your quiz result will open right after.":
        "Te estás suscribiendo a <strong>España al Día</strong>, un email gratis cada mañana. Pulsa el enlace de confirmación del email y tu resultado del test se abrirá justo después.",
    "<strong>Open the email</strong> from Spain Daily (arrives within a minute)":
        "<strong>Abre el email</strong> de España al Día (llega en menos de un minuto)",
    "<strong>Click the confirmation link</strong> inside": "<strong>Pulsa el enlace de confirmación</strong> que lleva dentro",
    "<strong>Your quiz result opens</strong> — persona, score breakdown and shareable badge":
        "<strong>Se abre tu resultado del test</strong>: personaje, desglose de la puntuación e insignia para compartir",
    "Until you click that link, you're <strong>not</strong> subscribed yet — your result stays locked.":
        "Hasta que pulses ese enlace, tu suscripción <strong>no</strong> estará activa y tu resultado seguirá bloqueado.",
    "Can't find the email?": "¿No encuentras el email?",
    "Check your <strong>Spam</strong> and <strong>Promotions</strong> tabs — it often lands there.":
        "Mira en las pestañas de <strong>Spam</strong> y <strong>Promociones</strong>. Suele acabar ahí.",
    "If you find it, mark it as <strong>not spam</strong> or move it to your inbox.":
        "Si lo encuentras, márcalo como <strong>no es spam</strong> o muévelo a la bandeja de entrada.",
    "Wrong address?": "¿Dirección equivocada?",
    "{title} — Spanified": "{title} | Spanified",
    "{title} — 10 questions, 2 minutes, half of it really happened in Spain. Take the quiz:":
        "{title}: 10 preguntas, 2 minutos y la mitad es real. Haz el test:",
})


# --- Calculators ---
STRINGS.update({
    # Breadcrumbs of the amount pages
    "{amount} per month": "{amount} al mes",
    "Take home {amount} a month": "Llevarte {amount} al mes",
    # OG cards (CALCULATOR_OG and the amount pages)
    "IRPF, Social Security & Renta, by region": "IRPF, Seguridad Social y Renta, por comunidad",
    "Cuota, IRPF & take-home pay, by region": "Cuota, IRPF y sueldo neto, por comunidad",
    "ITP, IVA/IGIC & AJD, by region": "ITP, IVA/IGIC y AJD, por comunidad",
    "Net yield after costs & tax": "Rentabilidad neta tras gastos e impuestos",
    "PVPC vs fixed-price tariffs": "PVPC frente a tarifas de precio fijo",
    "{net} net a year  •  {rate} effective rate": "{net} netos al año  •  tipo efectivo {rate}",
    "Cuota {quota} a month  •  {rate} total burden": "Cuota de {quota} al mes  •  {rate} de carga total",
    "{gross} gross  •  {net} net yield": "{gross} bruta  •  {net} neta",
    # Breadcrumbs and share texts (render_calculators)
    "Net Salary": "Sueldo neto",
    "Autónomo Tax": "Impuestos de autónomos",
    "Property Buying Cost": "Gastos de compra de vivienda",
    "Rental Yield": "Rentabilidad del alquiler",
    "Electricity Bill": "Factura de la luz",
    "Spain Net Salary Calculator — payslip, IRPF and Renta refund by region — Spanified":
        "Calculadora de sueldo neto: nómina, IRPF y Renta por comunidad | Spanified",
    "Autónomo Tax Calculator — Spain self-employed taxes — Spanified":
        "Calculadora de impuestos para autónomos en España | Spanified",
    "Spain Property Buying Cost Calculator — ITP, IVA/IGIC & AJD by region — Spanified":
        "Calculadora de gastos de compra de vivienda: ITP, IVA/IGIC y AJD | Spanified",
    "Spain Rental Yield Calculator — net yield after tax — Spanified":
        "Calculadora de rentabilidad del alquiler después de impuestos | Spanified",
    "Spain Electricity Bill Calculator — PVPC & Tariff Comparison — Spanified":
        "Calculadora de la factura de la luz: PVPC y comparador de tarifas | Spanified",
    # Shared by the calculator templates
    "Frequently Asked Questions": "Preguntas frecuentes",
    "More Spain calculators": "Más calculadoras para España",
    " — your payslip after IRPF and Social Security, the Renta refund and every region compared.":
        ": tu nómina después del IRPF y la Seguridad Social, la devolución de la Renta y todas las comunidades comparadas.",
    " — social security quota and IRPF if you are self-employed.":
        ": la cuota de la Seguridad Social y el IRPF si trabajas por cuenta propia.",
    " — ITP, IVA/IGIC, AJD, notary and registry fees by region, before you buy.":
        ": ITP, IVA/IGIC, AJD, notaría y registro por comunidad, antes de comprar.",
    " — net yield, cash-on-cash and IRR of a Spanish rental, with resident and non-resident taxes.":
        ": rentabilidad neta, rentabilidad sobre lo invertido y TIR de un alquiler en España, con impuestos de residentes y no residentes.",
    "Calculation Error:": "Error de cálculo:",
    "Please check your inputs or contact support if the problem persists.":
        "Revisa los datos o escríbenos si el problema continúa.",
    # calculator-electricity.html
    "Spain Electricity Bill Calculator": "Calculadora de la factura de la luz",
    "Monthly electricity bill + supplier comparison — contracted power, kWh, taxes and VAT, in English.":
        "Tu factura de la luz mensual y una comparativa de comercializadoras: potencia contratada, kWh, impuestos e IVA.",
    "Consumption": "Consumo",
    "Billing period": "Periodo de facturación",
    "Length of the bill you are modelling. Most Spanish bills cover 30 days (some meters bill bimonthly — use 60 then).":
        "Duración de la factura que quieres simular. La mayoría de las facturas en España son de 30 días (algunas son bimestrales: usa entonces 60).",
    "days ·": "días ·",
    "Contracted power": "Potencia contratada",
    "Your contracted capacity in kW (potencia contratada). You pay the capacity charge for it every day — see the supplier cards for the €/kW/day rate. Typical flats: 3.45–5.75 kW.":
        "Tu potencia contratada en kW. Pagas el término de potencia por ella todos los días: el precio en €/kW/día está en las fichas de las comercializadoras. Lo habitual en un piso: de 3,45 a 5,75 kW.",
    "Total kWh used during the billing period on a flat (fv) tariff. Check the number on your bill — it is the 'energía consumida' figure.":
        "Total de kWh consumidos en el periodo con una tarifa fija. Lo encontrarás en tu factura como «energía consumida».",
    "kWh / period ·": "kWh / periodo ·",
    "kW ·": "kW ·",
    "kWh ·": "kWh ·",
    "kWh": "kWh",
    "Subtotal": "Subtotal",
    "Total": "Total",
    "Punta (peak)": "Punta",
    "kWh consumed during peak hours (typically weekdays 10:00–14:00 and 18:00–22:00). The most expensive period on time-of-use tariffs.":
        "kWh consumidos en horas punta (normalmente de lunes a viernes de 10:00 a 14:00 y de 18:00 a 22:00). Es el periodo más caro en las tarifas por franjas.",
    "Llano (shoulder)": "Llano",
    "kWh consumed during shoulder hours — usually early morning and midday, priced between punta and valle.":
        "kWh consumidos en horas llano, normalmente a primera hora y a mediodía, con un precio entre punta y valle.",
    "Valle (off-peak)": "Valle",
    "kWh consumed during off-peak hours — nights and weekends. The cheapest period; shift laundry, dishwasher and EV charging here.":
        "kWh consumidos en horas valle: noches y fines de semana. Es el periodo más barato, así que conviene poner aquí la lavadora, el lavavajillas y la carga del coche eléctrico.",
    "Total consumption:": "Consumo total:",
    "Lowest estimated bill": "Factura estimada más baja",
    "Suppliers": "Comercializadoras",
    "+ Add supplier (up to 5)": "+ Añadir comercializadora (hasta 5)",
    "Default rates are illustrative figures based on typical Spanish market offers — always check the current tariff sheet (hoja de información) before switching supplier.":
        "Los precios por defecto son orientativos y se basan en ofertas habituales del mercado español. Antes de cambiar de comercializadora, revisa siempre la hoja de información de la tarifa actual.",
    "Supplier comparison": "Comparativa de comercializadoras",
    "Supplier": "Comercializadora",
    "Power": "Potencia",
    "Energy": "Energía",
    "Tax (5.11%)": "Impuesto (5,11 %)",
    "VAT": "IVA",
    "Saving": "Ahorro",
    "Bill breakdown": "Desglose de la factura",
    "Results are estimates for educational purposes. Regulated charges (electricity tax, network access, metering) change over time and your actual bill may differ.":
        "Los resultados son estimaciones con fines informativos. Los cargos regulados (impuesto eléctrico, peajes de acceso, medida) cambian con el tiempo y tu factura real puede ser distinta.",
    "Paying too much for electricity? Share this calculator.": "¿Pagas demasiado de luz? Comparte esta calculadora.",
    # "More Spain calculators" lists (the English keys start with " — ")
    " — ITP, IVA, AJD, notary and registry fees by region.": ": ITP, IVA, AJD, notaría y registro por comunidad.",
    " — ITP, IVA/IGIC, AJD, notary and registry fees by region.": ": ITP, IVA/IGIC, AJD, notaría y registro por comunidad.",
    " — compare with a payslip: IRPF, Social Security and the Renta refund.":
        ": compáralo con una nómina: IRPF, Seguridad Social y devolución de la Renta.",
    " — compare your salary with working as self-employed: quota and IRPF.":
        ": compara tu sueldo con trabajar por cuenta propia: cuota e IRPF.",
    " — estimate the monthly bill and compare tariffs, useful for the running costs of a rental.":
        ": calcula la factura mensual y compara tarifas, útil para los gastos de un piso en alquiler.",
    " — estimate the monthly bill and compare tariffs.": ": calcula la factura mensual y compara tarifas.",
    " — estimate your monthly bill and compare tariffs.": ": calcula tu factura mensual y compara tarifas.",
    " — net yield, cash flow and IRR of a rental flat after tax.":
        ": rentabilidad neta, flujo de caja y TIR de un piso en alquiler después de impuestos.",
    " — quota and IRPF if you are self-employed.": ": cuota e IRPF si trabajas por cuenta propia.",
    " — social security quota and IRPF if you are self-employed, or run your lets as a business.":
        ": cuota de la Seguridad Social e IRPF si trabajas por cuenta propia o gestionas tus alquileres como actividad económica.",
    " — what changes if you go freelance: Social Security brackets, form 130, IVA and deductions.":
        ": qué cambia si te haces autónomo: tramos de la Seguridad Social, modelo 130, IVA y deducciones.",
    " — your own region, age, family and months as autónomo.": ": con tu comunidad, tu edad, tu familia y tu antigüedad como autónomo.",
    " — your own region, family, flexible pay and the Beckham law.":
        ": con tu comunidad, tu familia, la retribución flexible y la Ley Beckham.",
    " — your own rent, mortgage, tax status, cash-on-cash and IRR.":
        ": con tu alquiler, tu hipoteca, tu residencia fiscal, la rentabilidad sobre lo invertido y la TIR.",
    " — your payslip after IRPF and Social Security, every region compared.":
        ": tu nómina después del IRPF y la Seguridad Social, con todas las comunidades comparadas.",
    "Autónomo taxes in Spain: the complete guide": "Impuestos de autónomos en España: la guía completa",
    # Region names (the <option> labels; build.py parses the English ones)
    "Andalusia": "Andalucía",
    "Aragon": "Aragón",
    "Asturias": "Asturias",
    "Balearic Islands": "Illes Balears",
    "Basque Country": "País Vasco",
    "Canary Islands": "Canarias",
    "Cantabria": "Cantabria",
    "Castilla and Leon": "Castilla y León",
    "Castilla-La Mancha": "Castilla-La Mancha",
    "Catalonia": "Cataluña",
    "Ceuta": "Ceuta",
    "Extremadura": "Extremadura",
    "Galicia": "Galicia",
    "La Rioja": "La Rioja",
    "Madrid": "Madrid",
    "Melilla": "Melilla",
    "Murcia": "Región de Murcia",
    "Navarre": "Navarra",
    "Valencian Community": "Comunidad Valenciana",
    # Shared calculator UI
    "Item": "Concepto",
    "Amount": "Importe",
    "Per month": "Al mes",
    "Per year": "Al año",
    "Region": "Comunidad",
    "Parameters": "Datos",
    "Property type": "Tipo de vivienda",
    "Reset to defaults": "Volver a los valores iniciales",
    "Personalise this calculation": "Personaliza este cálculo",
    "Personalise it in the Spain salary calculator": "Personalízalo en la calculadora de sueldo neto",
    "Spain Salary Calculator": "Calculadora de sueldo neto",
    "Versus Madrid": "Frente a Madrid",
    "reference": "referencia",
    "Lower": "Menos",
    "Higher": "Más",
    "Lower price": "Más barata",
    "Higher price": "Más cara",
    "Net a month": "Neto al mes",
    "Net a year": "Neto al año",
    "month": "mes",
    "months": "meses",
    "years": "años",
    "yr": "año",
    "a month": "al mes",
    "a year": "al año",
    "{amount} a month": "{amount} al mes",
    "€/mo": "€/mes",
    "€/yr": "€/año",
    "%/yr": "%/año",
    "€ / yr ·": "€ / año ·",
    "% of price": "% del precio",
    "% of rent": "% del alquiler",
    # Link grids (partials/*-links.html, *_links())
    "Net salary for other common wages": "Sueldo neto para otros sueldos habituales",
    "Net salary by monthly wage": "Sueldo neto según el sueldo mensual",
    "{amount} gross to net in Spain": "{amount} brutos en neto en España",
    "{amount} gross per month to net in Spain": "{amount} brutos al mes en neto en España",
    "Autónomo net pay by annual net revenue": "Lo que le queda a un autónomo según su rendimiento neto anual",
    "What an autónomo must earn to take home...": "Lo que tiene que ganar un autónomo para llevarse...",
    "Autónomo net pay on {amount} a year in Spain": "Neto de un autónomo con {amount} al año en España",
    "What an autónomo must earn to take home {amount} a month": "Lo que tiene que ganar un autónomo para llevarse {amount} al mes",
    "Rental yield by purchase price": "Rentabilidad del alquiler según el precio de compra",
    "Rental yield on a {amount} property in Spain": "Rentabilidad del alquiler de una vivienda de {amount} en España",
    # calculator-net-salary.html
    "Spain Net Salary Calculator": "Calculadora de sueldo neto",
    "Your payslip after Social Security and IRPF, what the Renta will refund or charge, and how your take-home pay compares across every region, including the foral Navarre and Basque Country.":
        "Tu nómina después de la Seguridad Social y el IRPF, lo que te devolverá o te cobrará la Renta y cómo queda tu sueldo neto en cada comunidad, incluidas las forales Navarra y País Vasco.",
    "Calculator views": "Vistas de la calculadora",
    "Calculator": "Calculadora",
    "Tax brackets by region": "Tramos del IRPF por comunidad",
    "Jump to your payslip ↓": "Ir a tu nómina ↓",
    "Salary": "Sueldo",
    "I know my": "Conozco mi",
    "Gross salary": "Sueldo bruto",
    "Target net pay": "Neto que quiero",
    "Gross: work out your net pay. Target net: work out the gross salary you need to take home that amount.":
        "Bruto: calcula tu sueldo neto. Neto que quiero: calcula el bruto que necesitas para cobrar esa cantidad.",
    "Amount per": "Importe por",
    "Adjust the amount": "Ajusta el importe",
    "Payslips a year": "Pagas al año",
    "14 prorated": "14 prorrateadas",
    "14: two extra payslips, usually in June and December. Prorated: the two extras are spread over 12 equal payslips. Your yearly total is the same.":
        "14: dos pagas extra, normalmente en junio y diciembre. Prorrateadas: las dos extras se reparten en 12 nóminas iguales. El total del año es el mismo.",
    "Where you live": "Dónde vives",
    "Your tax residence is the region where you spent the most days of the year; it sets the regional half of IRPF. Ceuta and Melilla residents pay 40% of the IRPF.":
        "Tu residencia fiscal es la comunidad donde pasaste más días del año; marca la mitad autonómica del IRPF. Los residentes en Ceuta y Melilla pagan el 40 % del IRPF.",
    "Payslip withholding uses one national table, so it is the same in every region; the regional difference shows up at the Renta. The Basque Country and Navarre are different: they run their own (foral) IRPF and withholding tables, and the Beckham law does not apply there.":
        "La retención de la nómina usa una única tabla estatal, así que es igual en todas las comunidades; la diferencia autonómica aparece en la Renta. El País Vasco y Navarra son distintos: tienen su propio IRPF foral y sus tablas de retención, y allí no se aplica la Ley Beckham.",
    "Tax regime": "Régimen fiscal",
    "Standard": "General",
    "Beckham law": "Ley Beckham",
    "Beckham law: special regime for people who moved to Spain for work (art. 93 LIRPF). 24% flat up to €600,000, 47% above, no deductions. Region and family do not change the tax. Not available in Navarre or the Basque Country.":
        "Ley Beckham: régimen especial para quien se traslada a España por trabajo (art. 93 LIRPF). Un 24 % fijo hasta 600.000 € y un 47 % por encima, sin deducciones. La comunidad y la familia no cambian el impuesto. No se aplica en Navarra ni en el País Vasco.",
    "About you": "Sobre ti",
    "Age": "Edad",
    "Under 65": "Menos de 65",
    "From 65 your personal minimum rises by €1,150, and by €1,400 more from 75.":
        "A partir de los 65 años tu mínimo personal sube 1.150 €, y 1.400 € más a partir de los 75.",
    "Contract": "Contrato",
    "Permanent": "Indefinido",
    "Temporary (under 1 year)": "Temporal (menos de 1 año)",
    "Temporary contracts pay 1.60% unemployment contribution instead of 1.55%, and contracts under a year have a 2% minimum withholding.":
        "Los contratos temporales cotizan un 1,60 % por desempleo en lugar de un 1,55 %, y los de menos de un año tienen una retención mínima del 2 %.",
    "Your disability": "Tu discapacidad",
    'Officially recognised degree. It raises your minimum and your deductible expenses. "With help" means you need assistance from others or have reduced mobility.':
        "Grado reconocido oficialmente. Sube tu mínimo y tus gastos deducibles. «Con ayuda» significa que necesitas ayuda de terceras personas o tienes movilidad reducida.",
    "None or under 33%": "Ninguna o menos del 33 %",
    "33% to 64%": "Del 33 al 64 %",
    "33% to 64%, with help or reduced mobility": "Del 33 al 64 %, con ayuda o movilidad reducida",
    "65% or more": "65 % o más",
    "Joint tax return": "Declaración conjunta",
    "Joint return (tributación conjunta): €3,400 off the base for a married couple, assumed here with a spouse without income; €2,150 for a single parent living with their children. On the payslip this only changes the income below which nothing is withheld, so above about €17,000 the withholding stays the same and the saving comes at the Renta. Basque Country: 4,896 € off the base for any family unit. Navarre: your spouse’s own personal minimum (2,364 €) or +668 € for a single parent, taken off the tax.":
        "Tributación conjunta: 3.400 € menos de base para un matrimonio, aquí con el cónyuge sin ingresos; 2.150 € para una familia monoparental que vive con sus hijos. En la nómina solo cambia el límite por debajo del cual no se retiene nada, así que a partir de unos 17.000 € la retención es la misma y el ahorro llega en la Renta. País Vasco: 4.896 € menos de base para cualquier unidad familiar. Navarra: el mínimo personal propio del cónyuge (2.364 €) o 668 € más para familias monoparentales, restados del impuesto.",
    "No, individual return": "No, declaración individual",
    "Married, spouse without income": "Casado/a, cónyuge sin ingresos",
    "Single parent with children": "Familia monoparental con hijos",
    "Moved town for this job": "Me he mudado por este trabajo",
    "Geographic mobility: if you accepted a job that made you move your home to another municipality, you deduct €2,000 more in the year of the move and the next one.":
        "Movilidad geográfica: si aceptaste un trabajo que te obligó a trasladar tu residencia a otro municipio, deduces 2.000 € más el año del traslado y el siguiente.",
    "Family": "Familia",
    "Children under 3": "Hijos menores de 3",
    "Children (and adopted or fostered children) under 3 who live with you. Each adds an extra €2,800 to the minimum.":
        "Hijos (también adoptados o en acogida) menores de 3 años que viven contigo. Cada uno suma 2.800 € más al mínimo.",
    "Children 3–24": "Hijos de 3 a 24",
    "Children aged 3 to 24 who live with you and earn under €8,000 a year. Disabled children count at any age.":
        "Hijos de 3 a 24 años que viven contigo y ganan menos de 8.000 € al año. Con discapacidad cuentan a cualquier edad.",
    "Shared with the other parent": "Compartidos con el otro progenitor",
    "Each parent applies half of the child minimum when both are entitled to it, e.g. with shared custody or separate tax returns.":
        "Cada progenitor aplica la mitad del mínimo por hijos cuando los dos tienen derecho, por ejemplo con custodia compartida o declaraciones separadas.",
    "Children with a disability": "Hijos con discapacidad",
    "Add a child with an officially recognised disability. They must also be counted above.":
        "Añade un hijo con una discapacidad reconocida oficialmente. También tiene que estar contado arriba.",
    "Add child": "Añadir hijo",
    "Parents 65–74": "Ascendientes de 65 a 74",
    "Parents or grandparents aged 65 to 74 who live with you at least half the year and earn under €8,000.":
        "Padres o abuelos de 65 a 74 años que viven contigo al menos medio año y ganan menos de 8.000 €.",
    "Parents 75+": "Ascendientes de 75+",
    "Parents or grandparents aged 75 or older who live with you. Each adds €1,400 on top.":
        "Padres o abuelos de 75 años o más que viven contigo. Cada uno suma 1.400 € más.",
    "Parents with a disability": "Ascendientes con discapacidad",
    "Add a parent or grandparent with an officially recognised disability who lives with you. Count them above if 65 or older; a younger one is counted automatically.":
        "Añade a un padre o abuelo con una discapacidad reconocida oficialmente que viva contigo. Si tiene 65 años o más, cuéntalo también arriba; si es más joven, se cuenta solo.",
    "Add parent": "Añadir ascendiente",
    "Flexible pay": "Retribución flexible",
    "Benefits paid instead of salary are free of IRPF up to a limit, but still pay Social Security.":
        "Las ventajas que se cobran en lugar de sueldo están exentas de IRPF hasta un límite, pero siguen cotizando a la Seguridad Social.",
    "Health insurance": "Seguro médico",
    "Private health insurance through your employer. Tax-free up to €500 per insured person (€1,500 if disabled).":
        "Seguro médico privado a través de tu empresa. Exento hasta 500 € por persona asegurada (1.500 € con discapacidad).",
    "People": "Personas",
    "Insured people: you, your spouse and children. €500 each is tax-free.":
        "Personas aseguradas: tú, tu cónyuge y tus hijos. 500 € por cada una están exentos.",
    "{label}: how it is paid": "{label}: cómo se paga",
    "From my salary": "Sale de mi sueldo",
    "On top of salary": "Además del sueldo",
    "Meal card": "Tarjeta restaurante",
    "Ticket or card for meals on working days. Tax-free up to €11 a day (about €2,420 a year).":
        "Tique o tarjeta para comidas en días laborables. Exento hasta 11 € al día (unos 2.420 € al año).",
    "Public transport": "Transporte público",
    "Transport card for commuting. Tax-free up to €1,500 a year.": "Tarjeta de transporte para ir al trabajo. Exenta hasta 1.500 € al año.",
    "Nursery": "Guardería",
    "Nursery school fees for children under 3, paid to the school. Fully tax-free.":
        "Cuotas de guardería de hijos menores de 3 años, pagadas al centro. Totalmente exentas.",
    "Pension and more": "Pensiones y más",
    "Your pension plan": "Tu plan de pensiones",
    "What you pay into a pension plan. It reduces your taxable base by up to €1,500, or more through a company plan.":
        "Lo que aportas a un plan de pensiones. Reduce tu base imponible hasta 1.500 €, o más con un plan de empresa.",
    "Employer pension": "Aportación de la empresa",
    "What your employer pays into your company pension plan. It is taxable pay, but you deduct it again, up to €8,500.":
        "Lo que tu empresa aporta a tu plan de pensiones de empleo. Tributa como sueldo, pero lo vuelves a deducir, hasta 8.500 €.",
    "Hours a week": "Horas a la semana",
    "Used for your net hourly pay (hours × 52 weeks).": "Sirve para calcular tu neto por hora (horas × 52 semanas).",
    "Accident insurance": "Accidentes de trabajo",
    "Workplace accident premium (AT/EP) your employer pays. It depends on the activity: about 1.5% for offices, up to 7% for construction.":
        "Cotización por accidentes de trabajo y enfermedades profesionales (AT/EP) que paga tu empresa. Depende de la actividad: un 1,5 % en oficinas y hasta un 7 % en la construcción.",
    "Your monthly payslip": "Tu nómina mensual",
    "Monthly payslip breakdown": "Desglose de la nómina mensual",
    "You keep": "Te quedas",
    "At the Renta": "En la Renta",
    "Payslip withholding vs the tax you really owe": "La retención de la nómina frente al impuesto que debes de verdad",
    "Where your employer's money goes": "Adónde va el dinero que paga tu empresa",
    "How it's calculated": "Cómo se calcula",
    "Social Security": "Seguridad Social",
    "Annual IRPF (your Renta)": "IRPF anual (tu Renta)",
    "Tax brackets": "Tramos del IRPF",
    "Combine state and regional": "Sumar estatal y autonómico",
    "Tax brackets, scrolls horizontally": "Tramos del IRPF, se desplaza en horizontal",
    "Payslip withholding": "Retención de la nómina",
    "Employer cost": "Coste para la empresa",
    "The same salary in every region": "El mismo sueldo en cada comunidad",
    "Net pay by region, scrolls horizontally": "Neto por comunidad, se desplaza en horizontal",
    "Difference": "Diferencia",
    "IRPF brackets, scrolls horizontally": "Tramos del IRPF, se desplaza en horizontal",
    "Taxable base": "Base liquidable",
    "State": "Estatal",
    "h": "h",
    "Regional": "Autonómico",
    "Every region at a glance": "Todas las comunidades de un vistazo",
    "Combined state and regional rate on the first euro, at 30,000 €, at 60,000 € and at the top. Click a region to see its full scale.":
        "Tipo estatal más autonómico en el primer euro, a 30.000 €, a 60.000 € y en el tramo más alto. Pulsa una comunidad para ver su escala completa.",
    "Rates by region, scrolls horizontally": "Tipos por comunidad, se desplaza en horizontal",
    "First €": "Primer €",
    "30,000 €": "30.000 €",
    "60,000 €": "60.000 €",
    "Top": "Máximo",
    "Top from": "Máximo desde",
    "Share your calculation: the link keeps every setting.": "Comparte tu cálculo: el enlace guarda todos los datos.",
    # calculator-net-salary-amount.html
    "Net a month, 12 payments": "Neto al mes, 12 pagas",
    "{amount} on the payslip": "{amount} en la nómina",
    "Net a month, 14 payments": "Neto al mes, 14 pagas",
    "plus 2 extra payslips of {amount}": "más 2 pagas extra de {amount}",
    "from {amount} gross": "de {amount} brutos",
    "From {amount} gross to net": "De {amount} brutos a neto",
    "Employee Social Security (6.5%)": "Seguridad Social del trabajador (6,5 %)",
    "IRPF income tax": "IRPF",
    "Net pay after the Renta": "Neto después de la Renta",
    "Effective rate (Social Security + IRPF)": "Tipo efectivo (Seguridad Social + IRPF)",
    "Tax on your next euro (IRPF)": "Impuesto sobre tu próximo euro (IRPF)",
    "IRPF withheld on your payslips": "Retención de IRPF en tus nóminas",
    "Expected Renta refund": "Devolución prevista de la Renta",
    "Expected Renta payment": "Pago previsto en la Renta",
    "What the employer pays in total": "Lo que paga la empresa en total",
    "{amount} gross in every region": "{amount} brutos en cada comunidad",
    "Net pay after the Renta, best first. Madrid is highlighted.": "Neto después de la Renta, de mayor a menor. Madrid aparece destacada.",
    "How salary tax works, on video": "Cómo tributa el sueldo, en vídeo",
    "The Social Security contribution, IRPF withholding, 12 or 14 payslips and the Renta behind these figures, with one worked salary.":
        "La cotización a la Seguridad Social, la retención de IRPF, las 12 o 14 pagas y la Renta que hay detrás de estas cifras, con un sueldo de ejemplo.",
    "Neighbouring wages": "Sueldos cercanos",
    "Estimate based on the {year} Social Security rates and AEAT IRPF scales; regional deductions are not included. Not tax advice.":
        "Estimación basada en los tipos de cotización de {year} y en las escalas de IRPF de la AEAT; no incluye las deducciones autonómicas. No es asesoramiento fiscal.",
    # calculator-autonomo.html
    "Autónomo Tax Calculator Spain": "Calculadora de impuestos para autónomos",
    "Taxes for autónomos in Spain, whether you freelance or are self-employed: Social Security quota + IRPF by region, income and family situation.":
        "Los impuestos de los autónomos en España: cuota de la Seguridad Social e IRPF según tu comunidad, tus ingresos y tu situación familiar.",
    "Annual net revenues": "Rendimiento neto anual",
    "Your total annual net revenue before any deductions. This is the starting point for all calculations — SS bracket, expenses deduction, and IRPF base are all derived from this figure.":
        "Tu rendimiento neto anual, antes de cualquier reducción. Todo el cálculo parte de esta cifra: el tramo de la Seguridad Social, la deducción de gastos y la base del IRPF.",
    "Tax region": "Comunidad autónoma",
    "Your autonomous community determines the regional half of your IRPF. Each region sets its own tax brackets and rates independently. Madrid is the lowest (top rate ~20.5%), Valencia among the highest (top rate ~29.5%).":
        "Tu comunidad autónoma marca la mitad autonómica de tu IRPF. Cada una fija sus propios tramos y tipos. Madrid es la más baja (tipo máximo de un 20,5 %) y la Comunidad Valenciana, de las más altas (tipo máximo de un 29,5 %).",
    "Navarre and the Basque Country use a separate foral tax system and aren't supported yet.":
        "Navarra y el País Vasco tienen un sistema fiscal foral propio y todavía no están incluidos.",
    "Autónomo type": "Tipo de autónomo",
    "Affects the SS bracket deduction: Individual = 7% of revenue (no cap). Director of your own SL = 3% (no cap). IRPF always uses a flat 10% deduction for everyone, on net profit after Social Security (max €3,000 in 2026).":
        "Cambia la deducción para el tramo de la Seguridad Social: persona física = 7 % de los ingresos (sin límite); administrador de tu propia SL = 3 % (sin límite). En el IRPF todos aplican un 10 % fijo sobre el rendimiento neto tras la Seguridad Social (máximo 3.000 € en 2026).",
    "Individual freelancer": "Autónomo persona física",
    "Company director / shareholder": "Administrador o socio de una sociedad",
    "Time as autónomo": "Antigüedad como autónomo",
    "New autonomos (first 12 months) pay a flat Tarifa Plana of €80/month plus the MEI levy, about €88.65/month in 2026. After month 12, the standard bracket-based quota applies.":
        "Los autónomos nuevos (primeros 12 meses) pagan una tarifa plana de 80 € al mes más el MEI, unos 88,65 € al mes en 2026. Pasado el mes 12 se aplica la cuota normal por tramos.",
    "< 1 year (tarifa plana ≈ €89/mo)": "< 1 año (tarifa plana ≈ 89 €/mes)",
    "1–2 years": "1 a 2 años",
    "> 2 years": "> 2 años",
    "Personal circumstances (optional)": "Situación personal (opcional)",
    "Age affects your personal minimum allowance, which reduces IRPF. Under 65: base €5,550. Age 65–74: +€1,150. Age 75+: +€1,400 additional. These are the state amounts; Madrid, Valencia, Andalucía and some other regions use higher ones for the regional half.":
        "La edad cambia tu mínimo personal, que reduce el IRPF. Menos de 65 años: 5.550 €. De 65 a 74: +1.150 €. Desde 75: +1.400 € más. Son los importes estatales; Madrid, la Comunidad Valenciana, Andalucía y otras comunidades usan importes más altos para la mitad autonómica.",
    "Dependent children": "Hijos a cargo",
    "Dependent children (under 25, living with you, income under €8,000/yr) increase your personal minimum: 1st child +€2,400 · 2nd +€2,700 · 3rd +€4,000 · 4th+ +€4,500 each (state amounts; several regions use higher ones for the regional half).":
        "Los hijos a cargo (menores de 25, que viven contigo y ganan menos de 8.000 € al año) suben tu mínimo: 1.º hijo +2.400 € · 2.º +2.700 € · 3.º +4.000 € · 4.º y siguientes +4.500 € cada uno (importes estatales; varias comunidades usan importes más altos para la mitad autonómica).",
    "Of which under 3 years old": "De ellos, menores de 3 años",
    "Each child under 3 adds an extra €2,800 (state amount; higher in some regions) to your personal minimum on top of the base child allowance. Must not exceed the total number of dependent children.":
        "Cada hijo menor de 3 años suma 2.800 € más a tu mínimo (importe estatal; más alto en algunas comunidades), además del mínimo por hijo. No puede superar el número total de hijos a cargo.",
    "Disability level": "Grado de discapacidad",
    "Disability allowances added to your personal minimum: 33–64% disability +€3,000 (plus €3,000 more with reduced mobility, total €6,000) · 65%+ disability +€12,000 always (€9,000 + €3,000 mobility supplement).":
        "Mínimo por discapacidad que se suma al tuyo: del 33 al 64 %, +3.000 € (y 3.000 € más con movilidad reducida, 6.000 € en total) · 65 % o más, siempre +12.000 € (9.000 € + 3.000 € por asistencia).",
    "None": "Ninguna",
    "33%+ (moderate)": "33 %+ (moderada)",
    "65%+ (severe)": "65 %+ (grave)",
    "Reduced mobility": "Movilidad reducida",
    "Reduced mobility (movilidad reducida) or need for third-party assistance: adds €3,000 on top of a 33–64% disability allowance (total €6,000). At 65%+ disability the €3,000 supplement applies automatically.":
        "Movilidad reducida o necesidad de ayuda de terceras personas: suma 3.000 € al mínimo por una discapacidad del 33 al 64 % (6.000 € en total). Con un 65 % o más, esos 3.000 € se aplican siempre.",
    "Dependent parents 65+": "Ascendientes de 65+",
    "Each cohabiting parent over 65 (or disabled, any age) adds €1,150. They must live with you and have annual income under €8,000 (excl. exempt income).":
        "Cada ascendiente mayor de 65 años que vive contigo (o con discapacidad, a cualquier edad) suma 1.150 €. Debe convivir contigo y tener rentas anuales inferiores a 8.000 € (sin contar las exentas).",
    "Of which over 75": "De ellos, mayores de 75",
    "Each cohabiting parent over 75 adds an extra €1,400 on top of the €1,150 above. Cannot exceed the number of dependent parents 65+. Same cohabitation and income conditions apply.":
        "Cada ascendiente mayor de 75 años suma 1.400 € más, además de los 1.150 € anteriores. No puede superar el número de ascendientes de 65+. Se aplican las mismas condiciones de convivencia y rentas.",
    "Tarifa plana — flat €80/month for first 12 months, plus the MEI levy (≈ €88.65/month charged). €80 was set for 2023–2025; no 2026 rule has fixed a new amount yet, so this is an estimate.":
        "Tarifa plana: 80 € al mes durante los primeros 12 meses, más el MEI (se cobran ≈ 88,65 € al mes). Los 80 € se fijaron para 2023-2025 y ninguna norma de 2026 ha fijado todavía un importe nuevo, así que es una estimación.",
    "60% Ceuta/Melilla reduction applied (art. 68.4 LIRPF). It covers income earned in Ceuta or Melilla, so this assumes your activity is carried on there.":
        "Se aplica la bonificación del 60 % de Ceuta y Melilla (art. 68.4 LIRPF). Cubre las rentas obtenidas en Ceuta o Melilla, así que se supone que tu actividad se desarrolla allí.",
    "Net take-home": "Neto que te queda",
    "Monthly SS": "Cuota mensual",
    "SS bracket": "tramo",
    "Total IRPF": "IRPF total",
    "effective rate": "tipo efectivo",
    "Total tax burden": "Carga fiscal total",
    "SS": "SS",
    "Net": "Neto",
    "Gross revenues": "Rendimiento bruto",
    "Social Security (annual)": "Seguridad Social (anual)",
    "General expenses deduction (IRPF · 10% after SS)": "Gastos de difícil justificación (IRPF · 10 % tras la SS)",
    "SS bracket basis (expenses deduction)": "Base para el tramo de la SS (deducción de gastos)",
    "Reduced net income": "Rendimiento neto reducido",
    "IRPF — state component": "IRPF, parte estatal",
    "IRPF — regional component": "IRPF, parte autonómica",
    "How IRPF is calculated": "Cómo se calcula el IRPF",
    "Effective SS rate:": "Tipo efectivo de la SS:",
    "Effective IRPF rate:": "Tipo efectivo del IRPF:",
    "Total tax burden:": "Carga fiscal total:",
    "Results are approximate and for educational purposes only. Tax rules change frequently. Consult a gestor or tax advisor for professional advice.":
        "Los resultados son aproximados y solo orientativos. Las normas fiscales cambian a menudo. Para tu caso, consulta a un gestor o asesor fiscal.",
    "Know a fellow autónomo? Share this calculator.": "¿Conoces a otro autónomo? Comparte esta calculadora.",
    # calculator-autonomo-amount.html
    "Assumes {year} rules, an established autónomo (2+ years), individual, living in Madrid, age 35, no dependants. Net revenue means income after business expenses, before Social Security and IRPF.":
        "Con las normas de {year}, un autónomo consolidado (más de 2 años), persona física, que vive en Madrid, de 35 años y sin hijos. El rendimiento neto son los ingresos menos los gastos del negocio, antes de la Seguridad Social y el IRPF.",
    "Net revenue needed a year": "Rendimiento neto necesario al año",
    "First year, tarifa plana": "Primer año, con tarifa plana",
    "You take home": "Te llevas",
    "a month after quota and IRPF": "al mes después de la cuota y el IRPF",
    "Net a month, established": "Neto al mes, consolidado",
    "{amount} quota a month": "{amount} de cuota al mes",
    "Net a month, tarifa plana": "Neto al mes, con tarifa plana",
    "first 12 months, €80 + MEI quota": "primeros 12 meses, cuota de 80 € + MEI",
    "from {amount} net revenue": "de {amount} de rendimiento neto",
    "From {amount} net revenue to take-home pay": "De {amount} de rendimiento neto a lo que te queda",
    "Net revenue": "Rendimiento neto",
    "Social Security quota ({amount} a month, bracket {bracket})": "Cuota de la Seguridad Social ({amount} al mes, tramo {bracket})",
    "IRPF income tax ({rate} of revenue)": "IRPF ({rate} del rendimiento)",
    "Take-home pay": "Lo que te queda",
    "Total burden (Social Security + IRPF)": "Carga total (Seguridad Social + IRPF)",
    "IRPF taxable base (after quota and {amount} allowance)": "Base del IRPF (tras la cuota y la reducción de {amount})",
    "Personal minimum": "Mínimo personal",
    "{amount} net revenue in every region": "{amount} de rendimiento neto en cada comunidad",
    "Take-home pay after Social Security and IRPF, best first. Madrid is highlighted.":
        "Lo que te queda después de la Seguridad Social y el IRPF, de mayor a menor. Madrid aparece destacada.",
    "Take-home pay by region, scrolls horizontally": "Neto por comunidad, se desplaza en horizontal",
    "How autónomo tax works, on video": "Cómo tributa un autónomo, en vídeo",
    "The Social Security brackets, tarifa plana and IRPF behind these figures, with worked examples at different revenues.":
        "Los tramos de la Seguridad Social, la tarifa plana y el IRPF que hay detrás de estas cifras, con ejemplos para distintos rendimientos.",
    "Neighbouring amounts": "Importes cercanos",
    # calculator-property-buying-cost.html
    "Spain Property Buying Cost Calculator": "Calculadora de gastos de compra de vivienda",
    "ITP, IVA/IGIC & AJD stamp duty plus notary and registry fees — by region.":
        "ITP, IVA o IGIC y AJD, más notaría y registro, por comunidad autónoma.",
    "Property price": "Precio de la vivienda",
    "The agreed purchase price of the property. All taxes (ITP, IVA/IGIC, AJD) are calculated as a percentage of this figure. Minimum €10,000.":
        "El precio de compra pactado. Todos los impuestos (ITP, IVA/IGIC, AJD) se calculan como un porcentaje de esta cifra. Mínimo 10.000 €.",
    "Your autonomous community sets the ITP transfer-tax rate (3–13%) and the AJD stamp-duty rate (0–1.5%). Madrid and Navarre are among the cheapest at 6% ITP; Catalunya tops out at 13% on high-value resales.":
        "Tu comunidad autónoma fija el tipo del ITP (del 3 al 13 %) y el del AJD (del 0 al 1,5 %). Madrid y Navarra están entre las más baratas, con un 6 % de ITP; Cataluña llega al 13 % en las viviendas de segunda mano más caras.",
    "ITP rates shown are general rates — reduced rates may apply for first homes, under-35s, families and rural areas.":
        "Los tipos de ITP son los generales; puede haber tipos reducidos para la primera vivienda, menores de 35 años, familias y zonas rurales.",
    "Resale (second-hand) homes pay ITP transfer tax. New builds pay 10% IVA plus AJD stamp duty. Instead of IVA, the Canary Islands charge 7% IGIC, and Ceuta (0.5%) and Melilla (4%) charge IPSI. You never pay both.":
        "La vivienda de segunda mano paga ITP. La obra nueva paga un 10 % de IVA más el AJD. En lugar del IVA, Canarias cobra un 7 % de IGIC, y Ceuta (0,5 %) y Melilla (4 %) cobran el IPSI. Nunca se pagan los dos.",
    "Resale (second-hand)": "Segunda mano",
    "New build": "Obra nueva",
    "Calculate buying costs": "Calcular los gastos de compra",
    "Total buying costs": "Gastos de compra totales",
    "Total taxes": "Impuestos totales",
    "Notary & Registry": "Notaría y registro",
    "Cost breakdown": "Desglose de los gastos",
    "You may qualify for a reduced rate": "Puede que tengas derecho a un tipo reducido",
    "Reduced ITP or AJD rates may apply if: you are under 35, this is your first home, you have a large family (3+ children) or a disability ≥33%. Check with your regional tax authority (comunidad autónoma).":
        "Puede haber tipos reducidos de ITP o AJD si tienes menos de 35 años, es tu primera vivienda, eres familia numerosa (3 hijos o más) o tienes una discapacidad igual o superior al 33 %. Consúltalo con la hacienda de tu comunidad autónoma.",
    "Buying in Spain? Share this calculator.": "¿Compras casa en España? Comparte esta calculadora.",
    # calculator-rental-yield.html
    "Spain Rental Yield Calculator": "Calculadora de rentabilidad del alquiler",
    "Net rental yield after tax, gross yield, cash-on-cash, IRR and monthly cash flow — for residents and non-residents, with Spanish purchase, rental and sale taxes.":
        "Rentabilidad neta después de impuestos, rentabilidad bruta, rentabilidad sobre lo invertido, TIR y flujo de caja mensual, para residentes y no residentes, con los impuestos españoles de compra, alquiler y venta.",
    "Jump to results ↓": "Ir a los resultados ↓",
    "Purchase": "Compra",
    "Purchase price": "Precio de compra",
    "The agreed price of the property. Purchase taxes are calculated on it. Minimum €10,000.":
        "El precio pactado de la vivienda. Los impuestos de compra se calculan sobre él. Mínimo 10.000 €.",
    "Your autonomous community sets the ITP transfer-tax rate (3–13%) and the AJD stamp-duty rate (0–1.5%) used for the purchase.":
        "Tu comunidad autónoma fija el tipo del ITP (del 3 al 13 %) y el del AJD (del 0 al 1,5 %) que se aplican a la compra.",
    "Resale homes pay ITP transfer tax. New builds pay 10% IVA plus AJD stamp duty. Instead of IVA, the Canary Islands charge 7% IGIC, and Ceuta (0.5%) and Melilla (4%) charge IPSI. You never pay both.":
        "La segunda mano paga ITP. La obra nueva paga un 10 % de IVA más el AJD. En lugar del IVA, Canarias cobra un 7 % de IGIC, y Ceuta (0,5 %) y Melilla (4 %) cobran el IPSI. Nunca se pagan los dos.",
    "Resale": "Segunda mano",
    "Closing costs": "Gastos de compraventa",
    "Notary, land registry, gestoría and valuation, as a percentage of the price. Purchase tax is added separately. 1.5–2.5% is typical.":
        "Notaría, registro, gestoría y tasación, como porcentaje del precio. El impuesto de compra se suma aparte. Lo habitual es un 1,5-2,5 %.",
    "Include renovation": "Incluir reforma",
    "Add an initial renovation. It is added to your cash outlay and amortized separately, and the flat is not rented during the works.":
        "Añade una reforma inicial. Se suma al dinero que pones y se amortiza aparte, y el piso no se alquila mientras duran las obras.",
    "Renovation cost": "Coste de la reforma",
    "Works duration": "Duración de las obras",
    "Months of the first year without rent.": "Meses del primer año sin alquiler.",
    "Value after repairs": "Valor tras la reforma",
    "Estimated market value once the works are done. The sale price grows from this value.":
        "Valor de mercado estimado al terminar las obras. El precio de venta se revaloriza a partir de este valor.",
    "Rent & costs": "Alquiler y gastos",
    "Monthly rent": "Alquiler mensual",
    "Rent you charge per month in year 1, before vacancy.": "El alquiler que cobras cada mes el primer año, antes de los meses vacíos.",
    "Vacancy": "Vacío",
    "Share of the year the flat stands empty or unpaid.": "Parte del año en que el piso está vacío o sin cobrar.",
    "Rent growth": "Subida del alquiler",
    "Yearly rent increase. Regulated residential leases are limited by the rent-update index.":
        "Subida anual del alquiler. En los alquileres de vivienda la actualización está limitada por el índice de referencia.",
    "IBI": "IBI",
    "Annual municipal property tax (Impuesto sobre Bienes Inmuebles).": "Impuesto municipal anual sobre la vivienda (Impuesto sobre Bienes Inmuebles).",
    "Community fee": "Comunidad",
    "Monthly homeowners association fee.": "Cuota mensual de la comunidad de propietarios.",
    "Home insurance": "Seguro de hogar",
    "Rent insurance": "Seguro de impago",
    "Optional non-payment insurance.": "Seguro opcional contra el impago del alquiler.",
    "Maintenance": "Mantenimiento",
    "Repairs and upkeep as a percentage of rent.": "Reparaciones y mantenimiento, como porcentaje del alquiler.",
    "Management": "Gestión",
    "Property manager fee as a percentage of rent. 0 if you self-manage.": "Honorarios de la gestora como porcentaje del alquiler. 0 si lo gestionas tú.",
    "Expense growth": "Subida de los gastos",
    "Yearly increase of IBI, community fee and insurance. Maintenance and management follow the rent.":
        "Subida anual del IBI, la comunidad y los seguros. El mantenimiento y la gestión siguen al alquiler.",
    "Rent and expense growth start in year 2, so the year-1 yields and monthly cash flow stay the same. They move the IRR, profit when sold, the chart and the year-by-year table.":
        "Las subidas del alquiler y de los gastos empiezan el segundo año, así que la rentabilidad y el flujo de caja del primer año no cambian. Sí mueven la TIR, el beneficio al vender, el gráfico y la tabla año a año.",
    "Financing": "Financiación",
    "Use a mortgage": "Con hipoteca",
    "Down payment": "Entrada",
    "Share of the price paid in cash. Taxes and costs are paid in cash on top.":
        "Parte del precio que pagas con ahorros. Los impuestos y gastos se pagan aparte, también con ahorros.",
    "Interest rate": "Tipo de interés",
    "Fixed annual rate.": "Tipo fijo anual.",
    "Term": "Plazo",
    "Opening fee": "Comisión de apertura",
    "One-off bank fee, paid in cash.": "Comisión única del banco, que pagas con ahorros.",
    "Taxes": "Impuestos",
    "Tax residency": "Residencia fiscal",
    "Residents pay IRPF at their marginal rate. Non-residents pay IRNR: 19% (EU/EEA, on net income) or 24% (outside the EU/EEA, on gross rent).":
        "Los residentes pagan IRPF a su tipo marginal. Los no residentes pagan IRNR: un 19 % (UE/EEE, sobre el rendimiento neto) o un 24 % (fuera de la UE/EEE, sobre la renta bruta).",
    "Spanish resident": "Residente en España",
    "Non-resident (EU/EEA)": "No residente (UE/EEE)",
    "Non-resident (outside EU/EEA)": "No residente (fuera de la UE/EEE)",
    "Marginal IRPF rate": "Tipo marginal del IRPF",
    "The rate on your next euro of income (state + regional), typically 19–47%. Rental income is added on top of your other income.":
        "El tipo de tu próximo euro de renta (estatal + autonómico), normalmente del 19 al 47 %. El alquiler se suma al resto de tus ingresos.",
    "Rental reduction": "Reducción por alquiler",
    "50%: standard long-term home let. 60%: renovated in the last 2 years, or lease signed before 26 May 2023. 70% / 90%: stressed housing zones, if conditions are met. A new 15–100% scale (RDL 29/2026) applies to leases signed from 1 December 2026. It is not modelled here, see the FAQ.":
        "50 %: alquiler de vivienda habitual. 60 %: vivienda rehabilitada en los 2 últimos años o contrato anterior al 26 de mayo de 2023. 70 % / 90 %: zonas tensionadas, si se cumplen las condiciones. Los contratos firmados desde el 1 de diciembre de 2026 tienen una nueva escala del 15 al 100 % (RDL 29/2026). Aquí no se incluye; mira las preguntas frecuentes.",
    "Apply the Audiencia Nacional 2025 ruling (net base, under appeal)": "Aplicar la sentencia de la Audiencia Nacional de 2025 (base neta, recurrida)",
    "Judgment of 28 July 2025 (rec. 636/2021) lets non-EU owners deduct expenses. The Supreme Court has admitted an appeal, so the current rule is 24% on gross rent. Tick to see the best case: 24% on net income.":
        "La sentencia de 28 de julio de 2025 (rec. 636/2021) permite a los propietarios de fuera de la UE deducir gastos. El Tribunal Supremo ha admitido un recurso, así que la norma vigente sigue siendo el 24 % sobre la renta bruta. Márcala para ver el mejor caso: un 24 % sobre el rendimiento neto.",
    "Building share of value": "Parte del valor que es construcción",
    "Amortization applies to the building only, not the land. Use the construction value ÷ total cadastral value from your IBI bill (valor catastral). 70% is a common default.":
        "Solo se amortiza la construcción, no el suelo. Usa el valor catastral de la construcción ÷ el valor catastral total de tu recibo del IBI. Un 70 % es un valor habitual.",
    "Exit": "Venta",
    "Holding period": "Años hasta vender",
    "Years until you sell (1–50).": "Años hasta que vendes (de 1 a 50).",
    "Property value growth": "Revalorización de la vivienda",
    "Average yearly increase of the property value.": "Subida media anual del valor de la vivienda.",
    "Selling costs": "Gastos de venta",
    "Agent fee and other costs of selling, as a percentage of the sale price.": "Honorarios de la inmobiliaria y otros gastos de la venta, como porcentaje del precio de venta.",
    "Municipal plusvalía": "Plusvalía municipal",
    "Local land-value gain tax (plusvalía municipal), paid by the seller. Depends on your town and cadastral data; enter your own estimate.":
        "Impuesto municipal sobre el incremento de valor de los terrenos (plusvalía municipal), que paga quien vende. Depende de tu municipio y de los datos catastrales; pon tu propia estimación.",
    "Net yield": "Rentabilidad neta",
    "after expenses & tax, year 1": "tras gastos e impuestos, primer año",
    "Gross yield": "Rentabilidad bruta",
    "rent ÷ price": "alquiler ÷ precio",
    "Cash-on-cash": "Sobre lo invertido",
    "year 1, on cash invested": "primer año, sobre tu dinero",
    "Cash flow / month": "Flujo de caja / mes",
    "year 1, after tax": "primer año, tras impuestos",
    "incl. sale": "con la venta",
    "Cash needed up front": "Dinero necesario al comprar",
    "Profit when sold": "Beneficio al vender",
    "Your position year by year": "Tu posición año a año",
    "Total net position (cash + property)": "Posición neta total (dinero + vivienda)",
    "Cumulative net cash flow + net equity (value − mortgage).": "Flujo de caja neto acumulado + patrimonio neto (valor − hipoteca).",
    "Total equity / asset value": "Patrimonio total / valor del inmueble",
    "Property value with yearly appreciation, minus the mortgage still owed.": "Valor de la vivienda con su revalorización anual, menos la hipoteca pendiente.",
    "Cumulative net cash flow": "Flujo de caja neto acumulado",
    "Rent after costs, mortgage and tax, minus the cash you put in up front.":
        "El alquiler tras gastos, hipoteca e impuestos, menos el dinero que pusiste al comprar.",
    "Invested capital": "Capital invertido",
    "Initial cash outlay + mortgage principal repaid to date.": "Dinero inicial + capital de la hipoteca amortizado hasta la fecha.",
    "Years since purchase. Tap or hover the chart to read a year.": "Años desde la compra. Toca o pasa el ratón por el gráfico para ver un año.",
    "Year-1 rental tax": "Impuestos del alquiler, primer año",
    "Over {n} years": "En {n} años",
    "Year-by-year table": "Tabla año a año",
    "Year-by-year cash flow table, scrolls horizontally": "Tabla del flujo de caja año a año, se desplaza en horizontal",
    "Year": "Año",
    "Rent": "Alquiler",
    "Expenses": "Gastos",
    "Mortgage": "Hipoteca",
    "Interest": "Intereses",
    "Tax": "Impuestos",
    "Cash flow": "Flujo de caja",
    "Cumulative": "Acumulado",
    "IRR": "TIR",
    "NOI": "Rend. neto",
    "Net operating income": "Rendimiento neto de explotación",
    "Renting out a flat in Spain? Share this calculator.": "¿Alquilas un piso en España? Comparte esta calculadora.",
    # calculator-rental-yield-amount.html
    "Net yield, resident": "Rentabilidad neta, residente",
    "after costs and tax, year 1": "tras gastos e impuestos, primer año",
    "{rent} a month, {annual} a year": "{rent} al mes, {annual} al año",
    "Cash flow a month": "Flujo de caja al mes",
    "after costs and tax, no mortgage": "tras gastos e impuestos, sin hipoteca",
    "Rent needed on a {amount} property": "Alquiler necesario para una vivienda de {amount}",
    "Monthly rent for each target gross yield and the net yield it leaves, by tax status. The {pct} row is the Spanish average.":
        "Alquiler mensual para cada rentabilidad bruta objetivo y la rentabilidad neta que deja, según la residencia fiscal. La fila del {pct} es la media española.",
    "Rent needed by target yield, scrolls horizontally": "Alquiler necesario según la rentabilidad, se desplaza en horizontal",
    "Rent a month": "Alquiler al mes",
    "Rent a year": "Alquiler al año",
    "Net, resident": "Neta, residente",
    "Net, EU/EEA": "Neta, UE/EEE",
    "Net, non-EU": "Neta, fuera de la UE",
    "From {rent} a month to net yield": "De {rent} al mes a la rentabilidad neta",
    "Rent after 5% vacancy, minus running costs": "Alquiler tras un 5 % de vacío, menos los gastos",
    "Rental tax, Spanish resident": "Impuesto sobre el alquiler, residente en España",
    "Rental tax, EU/EEA non-resident (19%)": "Impuesto sobre el alquiler, no residente UE/EEE (19 %)",
    "Rental tax, non-EU non-resident (24% on gross rent)": "Impuesto sobre el alquiler, no residente fuera de la UE (24 % sobre la renta bruta)",
    "Net yield: resident / EU/EEA / non-EU": "Rentabilidad neta: residente / UE/EEE / fuera de la UE",
    "Purchase tax (ITP, Madrid)": "Impuesto de compra (ITP, Madrid)",
    "Closing costs (2%)": "Gastos de compraventa (2 %)",
    "Total invested": "Inversión total",
    "IRR over 30 years, incl. sale": "TIR a 30 años, con la venta",
    "{amount} property in every region": "Una vivienda de {amount} en cada comunidad",
    "Net yield for a resident at {rent} a month, best first. Madrid is highlighted. Only the purchase tax changes.":
        "Rentabilidad neta para un residente con {rent} al mes, de mayor a menor. Madrid aparece destacada. Solo cambia el impuesto de compra.",
    "Net yield by region, scrolls horizontally": "Rentabilidad neta por comunidad, se desplaza en horizontal",
    "Purchase tax": "Impuesto de compra",
    "Neighbouring prices": "Precios cercanos",
    "Estimate based on {year} rules: regional ITP tables, art. 23.2 LIRPF reduction, IRNR rates of 19% and 24%. Rent is rounded to €5. Not tax advice. Last tax data verification: October 2026.":
        "Estimación con las normas de {year}: tablas autonómicas del ITP, reducción del art. 23.2 LIRPF y tipos del IRNR del 19 % y el 24 %. El alquiler se redondea a 5 €. No es asesoramiento fiscal. Última revisión de los datos fiscales: octubre de 2026.",
})


# --- Calculator links in digests ---
STRINGS.update({
    # STORY_TOOLS anchors ("Calculadora:" lines in Spanish digests)
    "Autónomo tax calculator: your quota and IRPF": "Calculadora de impuestos de autónomos: tu cuota y el IRPF",
    "work out what you'd pay as an autónomo": "calcula lo que pagarías como autónomo",
    "self-employed in Spain: estimate your net income": "autónomo en España: estima tus ingresos netos",
    "Electricity bill calculator: PVPC vs fixed tariffs": "Calculadora de la factura de la luz: PVPC frente a tarifa fija",
    "check what your electricity bill should be": "comprueba cuánto debería costar tu factura de la luz",
    "compare your power bill with the PVPC": "compara tu factura de la luz con el PVPC",
    "Rental yield calculator: net yield after tax": "Calculadora de rentabilidad del alquiler: rentabilidad neta tras impuestos",
    "does a rental flat in Spain pay off?": "¿sale a cuenta un piso de alquiler en España?",
    "work out net rental yield and cash flow": "calcula la rentabilidad neta y el flujo de caja de un alquiler",
    "Property buying cost calculator: ITP, IVA and fees by region":
        "Calculadora de gastos de compra de vivienda: ITP, IVA y gastos por comunidad",
    "what buying a home in Spain really costs": "lo que cuesta de verdad comprar una vivienda en España",
    "estimate taxes and fees on a home purchase": "estima los impuestos y gastos de comprar una vivienda",
    "Spain net salary calculator: take-home pay after IRPF": "Calculadora de sueldo neto: lo que cobras tras el IRPF",
    "work out your net salary in Spain": "calcula tu sueldo neto en España",
    "what a gross salary means after tax": "cuánto queda de un sueldo bruto tras impuestos",
    # story_amount_pages anchors
    "take-home pay on {amount} gross a month": "sueldo neto con {amount} brutos al mes",
    "net pay on a {amount} gross salary in Spain": "sueldo neto con {amount} brutos al año en España",
    "what an autónomo must bill to take home {amount} a month":
        "cuánto debe facturar un autónomo para ganar {amount} netos al mes",
    "autónomo net pay on {amount} a year": "ingresos netos de un autónomo que factura {amount} al año",
    "rental yield on a {amount} property in Spain": "rentabilidad del alquiler de una vivienda de {amount} en España",
})


# Spanish twins of CATEGORY_META / CATEGORY_DESCRIPTIONS (same slugs).
CATEGORY_META = {
    "economy": ("Economía de España: inflación, empleo y PIB | Spanified", "La economía de España, explicada: crecimiento del PIB, inflación, salarios y datos del Banco de España. Las cifras que afectan a tus precios y ahorros."),
    "politics": ("Política en España: leyes y elecciones | Spanified", "La política española sin ruido: pactos de gobierno, elecciones autonómicas, nuevas leyes y relación con la UE. Lo que se decide en Madrid, explicado."),
    "work": ("Empleo en España: derechos laborales, SMI y contratos | Spanified", "Empleo y trabajo en España: contratación, salario mínimo (SMI), derechos laborales, huelgas y reformas. Lectura esencial si trabajas en España."),
    "property": ("Inmobiliario en España: precios, hipotecas y alquiler | Spanified", "El mercado inmobiliario en España: precios por comunidad, topes al alquiler, leyes de vivienda e hipotecas. Para compradores, inquilinos y caseros."),
    "events": ("Agenda de España: festivos, fiestas y huelgas | Spanified", "Qué pasa en España: festivos nacionales, fiestas, huelgas que afectan a los viajes y grandes citas culturales. La vida diaria del país, en breve."),
    "health": ("Sanidad en España: SNS y listas de espera | Spanified", "La sanidad en España, explicada: novedades del sistema público (SNS), listas de espera, nuevos tratamientos y alertas sanitarias."),
    "taxes": ("Impuestos en España: IRPF, Renta y plazos | Spanified", "Los impuestos en España, claros: tramos del IRPF, plazos de la Renta y del modelo 720, deducciones y reformas de Hacienda. Qué pagas y cuándo."),
    "visa": ("Visados y residencia en España: nómada, NIE y TIE | Spanified", "Visados y residencia en España: permiso de nómada digital, Ley Beckham, trámites de NIE y TIE y normas de extranjería. El papeleo, explicado."),
    "housing": ("Alquiler en España: derechos del inquilino y precios | Spanified", "Alquiler y acceso a la vivienda en España: precios, derechos del inquilino (LAU), desahucios y planes autonómicos. Lo que te protege como inquilino."),
    "migration": ("Migración en España: llegadas e integración | Spanified", "Migración y vida entre países: datos de llegadas, políticas de integración, servicios consulares e historias de quienes llegan a España o se van."),
    "culture": ("Cultura en España: cine, libros y patrimonio | Spanified", "La cultura en España: cine, música, libros, museos, arqueología, gastronomía y fiestas. Las historias de las que habla el país, en breve."),
    "science": ("Ciencia y naturaleza en España: noticias | Spanified", "Ciencia y naturaleza en España: hallazgos de investigadores españoles, espacio, fauna, espacios protegidos, mar y clima. Explicado con claridad."),
    "regions": ("Por España: historias de cada región | Spanified", "Historias de toda España, de Galicia a Canarias: proyectos locales, tradiciones y hallazgos que no siempre llegan a los titulares nacionales."),
}

CATEGORY_DESCRIPTIONS = {
    "economy": "La economía de España en lenguaje claro: crecimiento del PIB, inflación, datos de empleo, fondos europeos y lo que dice el Banco de España. Seguimos las cifras que afectan a precios, salarios y ahorros, sin jerga.",
    "politics": "La política española sin ruido: pactos de gobierno, elecciones autonómicas, nuevas leyes y relación con la UE. Resúmenes breves de lo que se decide en Madrid y de lo que significa para quien vive en España.",
    "work": "Empleo y trabajo en España: tendencias de contratación, derechos laborales, salario mínimo (SMI), huelgas y reformas. Lectura esencial si trabajas en España o piensas hacerlo.",
    "property": "El mercado inmobiliario español: precios de la vivienda por comunidad, topes al alquiler, nuevas leyes de vivienda e hipotecas. Para compradores, inquilinos y caseros que siguen el ladrillo en España.",
    "events": "Qué pasa en España: festivos nacionales, fiestas, huelgas que afectan a los viajes y grandes citas culturales y deportivas. La vida diaria del país, en breve.",
    "health": "La sanidad en España, explicada: novedades del sistema público (SNS), listas de espera, nuevos tratamientos y alertas de salud pública. Noticias prácticas para residentes y recién llegados.",
    "taxes": "Los impuestos en España, sin complicaciones: tramos del IRPF, plazos (Renta, modelo 720), deducciones y reformas de Hacienda. Qué debes pagar, cuándo y qué ha cambiado este año.",
    "visa": "Visados y residencia en España: permisos de nómada digital, Ley Beckham, trámites de NIE y TIE y cambios en las normas de extranjería. El lado burocrático de vivir en España, explicado.",
    "housing": "Alquiler y acceso a la vivienda en España: precios del alquiler, derechos del inquilino (LAU), datos de desahucios y planes autonómicos de vivienda. Hacia dónde va el mercado y qué te protege como inquilino.",
    "migration": "Migración y vida entre países: datos de llegadas, políticas de integración, servicios consulares e historias de quienes llegan a España o se marchan. El lado humano de las estadísticas.",
    "culture": "La cultura en España: cine, música, libros, museos, arqueología, gastronomía, fiestas y tradiciones. Las historias de las que habla el país, en breve.",
    "science": "Ciencia y naturaleza en España: lo que descubren los investigadores del país, el espacio, la fauna, los espacios protegidos, el mar y el clima. Explicado con claridad.",
    "regions": "Historias de toda España, de Galicia a Canarias: proyectos locales, tradiciones, hallazgos y lugares que cambian. Lo que no siempre llega a los titulares nacionales.",
}

# Spanish twin of SUBSCRIBE_FAQ_ITEMS for /es/subscribe.
SUBSCRIBE_FAQ_ITEMS = [
    ("¿Cada cuánto llega el email?", "Una vez al día, sobre las 08:00 hora de Madrid, también los fines de semana."),
    ("¿De verdad es gratis?", "Sí. No hay muro de pago y tu email solo se usa para enviarte España al Día. Nunca se vende."),
    ("¿Qué pasa después de suscribirme?", "Te enviamos enseguida un email de confirmación. Haz clic en el enlace que contiene para empezar a recibir España al Día. Si no llega en unos minutos, revisa las carpetas de spam y promociones."),
    ("¿Lo escribe una IA?", "La IA ayuda a resumir las noticias. Un editor revisa cada edición antes de enviarla, y cada noticia enlaza a su fuente original para que puedas comprobarla."),
]

# Spanish twin of FAQ_ITEMS for the /es/ home page. Adapted, not literal:
# the Spanish edition summarizes the Spanish press in Spanish.
FAQ_ITEMS = [
    ("¿Dónde puedo leer un resumen de las noticias de España?", "En España al Día: cada mañana publicamos una edición gratuita con las noticias más importantes de España, en la web y por email. Cada noticia enlaza a su fuente original, por si quieres leer el artículo completo."),
    ("¿España al Día es un periódico o una newsletter?", "Es una newsletter, no un periódico. No hacemos periodismo propio: leemos los medios españoles, resumimos sus noticias y enlazamos cada fuente. Los resúmenes se hacen con ayuda de IA y un editor los revisa antes de cada envío."),
    ("¿Qué periódicos españoles resume España al Día?", "Leemos medios nacionales y regionales: El País, Cinco Días, El Mundo, La Vanguardia, elDiario.es, El Confidencial, 20 Minutos, Heraldo, Diario Sur y Expansión, además de la agencia Europa Press. Lo internacional entra solo cuando afecta directamente a España. Cada noticia indica su fuente."),
    ("¿Puede España al Día sustituir a un periódico?", "No, está pensada para complementarlo. España al Día es un resumen diario de cinco minutos con enlaces a la información original: te enteras rápido de lo que pasa con los alquileres, los impuestos, los visados y el empleo, y puedes ampliar en la fuente."),
    ("¿Hay una buena newsletter gratuita sobre la actualidad de España?", "España al Día es una newsletter gratuita sobre España: un email al día, sobre las 08:00 hora de Madrid, los siete días de la semana, con cinco minutos de lectura sobre las noticias que afectan a la vida en España. Puedes leer la última edición en la web antes de suscribirte."),
    ("¿Qué es Spanified?", "Spanified es el proyecto que publica España al Día, una newsletter gratuita que resume las noticias más importantes de España en lenguaje claro: alquileres, impuestos, visados, empleo y vida diaria."),
    ("¿Cada cuánto llega el resumen?", "Cada mañana, los siete días de la semana. Cinco minutos con el café y ya estás al día."),
    ("¿De verdad es gratis?", "Sí, y lo seguirá siendo. Sin muro de pago ni periodo de prueba: solo las noticias."),
    ("¿En qué idioma está?", "En español claro, a partir de la prensa española que leemos de arriba abajo cada mañana. También hay una edición en inglés, Spain Daily."),
    ("¿Dónde puedo leer ediciones anteriores?", "Todas las ediciones siguen en la web, en el archivo: puedes consultarlas por fecha."),
]


# Spanish region names that take an article mid-sentence ("el País Vasco es
# donde...", "en la Comunidad Valenciana"). Used by the generated ES FAQs.
REGION_ARTICLE = {
    "País Vasco": "el País Vasco",
    "Comunidad Valenciana": "la Comunidad Valenciana",
    "Región de Murcia": "la Región de Murcia",
    "Illes Balears": "las Illes Balears",
}


def region_with_article(name):
    return REGION_ARTICLE.get(name, name)


# --- Amount pages -------------------------------------------------------------
# Sentences of the programmatic calculator pages. `c` is the page context of
# build.py (net_salary_page_context etc.); every amount in it is formatted.
def net_salary_copy(c):
    amount, year = c["amount_eur"], c["calc_year"]
    if c["kind"] == "monthly":
        h1 = f"{amount} brutos al mes: {c['net_month']} netos en España ({year})"
        description = (f"{amount} brutos al mes ({c['gross']} al año) dejan {c['net_month']} netos al mes tras la "
                       f"Seguridad Social y el IRPF. Madrid, sin hijos. Con 14 pagas y por comunidad.")
        answer = (f"{amount} brutos al mes, en 12 pagas, son {c['gross']} al año y dejan unos "
                  f"{c['net_month']} netos al mes en {year}.")
    else:
        h1 = f"{amount} brutos al año: {c['net_month']} netos al mes ({year})"
        description = (f"{amount} brutos al año dejan {c['net_month']} netos al mes en 12 pagas, o {c['payslip14']} más "
                       f"dos pagas extra de {c['extra14']} en 14. Madrid, sin hijos. Mira tu comunidad.")
        answer = (f"{amount} brutos al año dejan unos {c['net_month']} netos al mes en 12 pagas en {year}, "
                  f"o {c['net_year']} al año.")
    return {"h1": h1, "title": h1 + " | Spanified", "description": description, "answer": answer,
            "faqs": net_salary_faqs(c)}


def net_salary_faqs(c):
    a = c["amount_eur"] + (" al mes" if c["kind"] == "monthly" else "")
    g = c["gross"]
    if abs(c["refund_value"]) < 1:
        refund = f"Más o menos sales a cero. Con un sueldo de {g}, la retención de la nómina es casi exactamente el impuesto que debes en Madrid."
    elif c["refund_value"] > 0:
        refund = (f"Seguramente sí. Con un sueldo de {g}, la retención de la nómina es algo mayor que el impuesto que debes, así que la Renta "
                  f"te devuelve unos {c['refund']} al año en Madrid.")
    else:
        refund = (f"Seguramente no. Con un sueldo de {g}, la retención de la nómina es algo menor que el impuesto que debes, así que cuenta con "
                  f"pagar unos {c['refund']} en la Renta en Madrid.")
    return [
        (f"¿Cuánto son {a} brutos en neto en España?",
         f"{g} brutos al año dejan {c['net_year']} netos al año, unos {c['net_month']} al mes en 12 pagas, después de "
         f"{c['ss']} de Seguridad Social del trabajador y {c['irpf']} de IRPF (normas de {c['calc_year']}, Madrid, sin hijos, contrato indefinido)."),
        (f"¿Qué es mejor con {g}, 12 o 14 pagas?",
         f"El total del año es el mismo. En 12 pagas cobras {c['payslip12']} al mes en la nómina. En 14 pagas cobras "
         f"{c['payslip14']} durante 12 meses más dos pagas extra de {c['extra14']}, normalmente en junio y diciembre."),
        (f"¿En qué comunidad se paga menos IRPF con {g}?",
         f"Ceuta y Melilla son las que menos pagan, porque solo tributan el 40 % del IRPF ({c['ceuta_net']} netos al año). Entre las demás, "
         f"{region_with_article(c['best'])} es donde más te queda ({c['best_net']}) y {region_with_article(c['worst'])} donde menos ({c['worst_net']}), una diferencia de {c['spread']} al año."),
        (f"¿Me saldrá a devolver la Renta con {g}?",
         refund + " El resultado depende de tu comunidad y tu situación familiar, así que usa la calculadora para tu caso."),
    ]


def rental_yield_copy(c):
    price, year = c["amount_label"], c["calc_year"]
    return {
        "h1": f"Rentabilidad del alquiler de una vivienda de {price} en España ({year})",
        "title": f"Rentabilidad de un piso de {price} en España ({year}) | Spanified",
        "description": (f"Un piso de {price} alquilado por {c['rent']} al mes rinde un {c['gross']} bruto y un "
                        f"{c['net_res']} neto tras gastos e impuestos en Madrid. Alquiler para sacar del 4 al 8 %."),
        "answer": (f"Un piso de {price} alquilado por {c['rent']} al mes rinde un {c['gross']} bruto, unos "
                   f"{c['net_res']} netos tras gastos e impuestos para un residente en Madrid"
                   + (f". Para llegar al 6 % bruto necesitas {c['rent6']} al mes." if c["rent6"] else ".")),
        "faqs": rental_yield_faqs(c),
    }


def rental_yield_faqs(c):
    a = c["amount_label"]
    return [
        (f"¿Qué alquiler necesito para que una vivienda de {a} sea rentable?",
         "Alquiler anual = precio × rentabilidad bruta objetivo. Con " + a + ": " + "; ".join(
             f"un {t['label']} pide {t['rent']} al mes" for t in c["targets"]) + ". La rentabilidad neta es menor por los meses vacíos, el IBI, la comunidad, el seguro, el mantenimiento y los impuestos."),
        (f"¿Cuál es la rentabilidad neta de una vivienda de {a} en España?",
         f"Con {c['rent']} al mes ({c['gross']} bruto), la rentabilidad neta es del {c['net_res']} para un residente en España, del {c['net_eu']} para un no residente de la UE/EEE "
         f"y del {c['net_non_eu']} para un no residente de fuera de la UE/EEE, que tributa sobre el alquiler bruto. Las cifras suponen un piso de segunda mano en Madrid, "
         f"un IBI de {c['ibi']} al año, una comunidad de {c['community']} al mes, un 5 % de vacío y un 5 % de mantenimiento, sin hipoteca."),
        (f"¿Cuánto dinero necesito para comprar una vivienda de {a} en España?",
         f"En Madrid, {c['tax_madrid']} de ITP y unos {c['closing']} de gastos de compraventa llevan el total a {c['upfront']}. En las comunidades peninsulares el total va "
         f"de {c['cheapest_upfront']} en {region_with_article(c['cheapest_name'])} a {c['dearest_upfront']} en {region_with_article(c['dearest_name'])}, porque el impuesto de transmisiones cambia según la comunidad."),
        (f"¿Es buena una rentabilidad bruta del {c['gross']} en España?",
         f"Está cerca de la media nacional, en torno al 5,5 % bruto (Global Property Guide, tercer trimestre de 2026). Tras gastos e impuestos queda en un {c['net_res']} neto con {a}, "
         f"así que compara pisos por la rentabilidad neta, no por la cifra que sale en el anuncio."),
    ]


def autonomo_copy(c):
    r, year = c["revenue"], c["calc_year"]
    if c["kind"] == "monthly":
        h1 = f"Autónomo: cuánto facturar para ganar {c['target']} al mes ({year})"
        answer = (f"Para llevarte {c['target']} al mes como autónomo consolidado en Madrid en {year} necesitas unos "
                  f"{r} de rendimiento neto al año ({c['revenue_month']} al mes), antes de {c['quota']} al mes de Seguridad Social y {c['irpf']} al año de IRPF.")
        description = (f"Para quedarte {c['target']} al mes como autónomo necesitas unos {r} al año de rendimiento neto ({c['revenue_month']} al mes) "
                       f"tras cuota e IRPF ({year}). Tarifa plana: {c['tp_needed']}.")
    else:
        h1 = f"Autónomo con {r} al año: {c['net_month']} netos al mes ({year})"
        answer = (f"Un autónomo consolidado en Madrid con {r} de rendimiento neto al año se queda unos {c['net_month']} al mes "
                  f"({c['net_year']} al año) en {year}, después de {c['quota_year']} de Seguridad Social y {c['irpf']} de IRPF.")
        description = (f"{r} de rendimiento neto al año dejan a un autónomo {c['net_month']} al mes ({year}) tras "
                       f"{c['quota']}/mes de cuota y {c['irpf']} de IRPF. Tarifa plana: {c['tp_net_month']} al mes.")
    return {"h1": h1, "title": h1 + " | Spanified", "description": description, "answer": answer,
            "faqs": autonomo_faqs(c)}


def autonomo_faqs(c):
    r, y = c["revenue"], c["calc_year"]
    region_a = (f"Ceuta y Melilla son las que menos pagan, porque sus residentes solo tributan el 40 % del IRPF por lo que ganan allí ({c['ceuta_net']} netos al año con {r}). Entre las demás, "
                f"{region_with_article(c['best'])} es donde más te queda ({c['best_net']}) y {region_with_article(c['worst'])} donde menos ({c['worst_net']}), una diferencia de {c['spread']} al año. La Seguridad Social es igual en todas.")
    tp_a = (f"Los primeros 12 meses un autónomo nuevo paga la tarifa plana de 80 € más el MEI (unos 88,65 € al mes), así que la Seguridad Social es de {c['tp_ss_year']} al año en lugar de {c['quota_year']}. "
            f"Con {r} eso supone unos {c['tp_net_month']} netos al mes en lugar de {c['net_month']}, {c['tp_gain_month']} más cada mes. Pasado el primer año, la cuota va según tu tramo de rendimientos.")
    if c["kind"] == "monthly":
        return [
            (f"¿Cuánto tiene que ganar un autónomo para llevarse {c['target']} al mes en España?",
             f"Unos {r} al año ({c['revenue_month']} al mes) de rendimiento neto, es decir, ingresos menos gastos del negocio y antes de la Seguridad Social y el IRPF. "
             f"De ahí pagas {c['quota']} al mes de cuota (tramo {c['bracket']}) y {c['irpf']} al año de IRPF (normas de {y}, autónomo consolidado, Madrid, sin hijos)."),
            (f"¿Cuánto tengo que facturar para llevarme {c['target']} al mes?",
             f"Suma tus gastos del negocio a los {c['revenue_month']} al mes de rendimiento neto y añade el IVA si lo cobras. Por ejemplo, con {c['example_costs']} al mes de gastos "
             f"facturarías unos {c['example_invoice']} al mes sin IVA. La calculadora pide el rendimiento neto, así que resta los gastos antes de poner tu cifra."),
            (f"¿Es más fácil llegar a {c['target']} al mes con tarifa plana?",
             f"Sí. Durante los primeros 12 meses te bastan {c['tp_needed']} al año ({c['tp_needed_month']} al mes), {c['tp_saving']} menos que los {r} que necesita un autónomo consolidado, porque la cuota es de unos 88,65 € al mes (80 € más el MEI). "
             f"A partir del mes 13 se aplica la cuota normal."),
            (f"¿Cambia según la comunidad lo que me queda de {r} de rendimiento neto?",
             region_a),
        ]
    return [
        (f"¿Cuántos impuestos paga un autónomo con {r} en España?",
         f"Con {r} de rendimiento neto al año, un autónomo consolidado en Madrid paga {c['quota_year']} de Seguridad Social ({c['quota']} al mes, tramo {c['bracket']}) y {c['irpf']} de IRPF: "
         f"{c['burden']} en total, el {c['burden_rate']} del rendimiento (normas de {y}, sin hijos, 35 años)."),
        (f"¿Cuánto le queda a un autónomo de {r} al año?",
         f"Unos {c['net_year']} al año, o {c['net_month']} al mes, después de la Seguridad Social y el IRPF. Aquí el rendimiento neto son los ingresos menos los gastos del negocio, antes de la Seguridad Social y el IRPF. "
         f"El IRPF se calcula sobre {c['irpf_base']}, tras restar la Seguridad Social y una reducción de {c['irpf_deduction']}, menos el mínimo personal de {c['personal_minimum']}."),
        (f"¿Cambian las cifras con tarifa plana con {r}?", tp_a),
        (f"¿Qué comunidad sale más barata a un autónomo con {r}?", region_a),
    ]
