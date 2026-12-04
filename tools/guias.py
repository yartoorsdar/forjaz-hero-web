#!/usr/bin/env python3
"""Genera las guías de clase: /clases/ y /clases/<clase>/.

Uso (desde la raíz del repo):  python tools/guias.py
El contenido vive en este archivo (CLASES); las páginas de /clases/ no se editan a mano.
"""
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

NAV = """<div class="fh-nav"><div class="wrap">
  <a class="fh-brand" href="/"><img src="/assets/img/icon-192.png?v=2" alt="" width="38" height="38"><span>Forjaz</span></a>
  <button class="fh-burger" aria-expanded="false" aria-controls="menu">MENÚ</button>
  <nav class="fh-links" id="menu" aria-label="Principal">
    <a href="/#juego">El juego</a><a href="/clases/" aria-current="page">Clases</a><a href="/#mundo">Mundo</a><a href="/#arena">Arena</a><a href="/#oficios">Oficios y comercio</a><a href="/#descargar">Descargar</a><a href="/#galeria">Galería</a><a href="/avances/">Avances</a><a href="/changelog/">Changelog</a>
  </nav>
</div></div>"""

FOOT = """<footer class="fh-foot"><div class="wrap">
  <b>FORJAZ</b>
  <p>Juego en desarrollo. Las capturas, textos y música son del propio proyecto.<br>Habilidades, nombres y cifras pueden cambiar con el equilibrio del juego.</p>
</div></footer>

<script src="/assets/js/site.js?v=2" defer></script>
</body>
</html>
"""


def head(title, desc, url, image):
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<meta name="theme-color" content="#110e0b">
<meta property="og:type" content="article">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:url" content="https://forjaz.app{url}">
<meta property="og:image" content="https://forjaz.app{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/icon-192.png?v=2" type="image/png">
<link rel="preload" href="/assets/fonts/Cinzel.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/fonts.css">
<link rel="stylesheet" href="/assets/css/site.css?v=7">
</head>
<body>

{NAV}
"""


# Cada hechizo: (nombre, etiqueta, descripción). Cada camino: clave de imagen, nombre, lema,
# identidad, cómo se juega (lista), hechizos y consejo de arena.
CLASES = [
    {
        "slug": "guerrero", "nombre": "Guerrero", "pill": "war", "tipo": "Cuerpo a cuerpo",
        "foto": "/assets/img/juego/clase-guerrero.webp?v=1", "fondo": "/assets/img/juego/fondo-guerrero.webp",
        "accion": ("/assets/img/juego/accion-guerrero.webp?v=2", "Un guerrero aguanta el fuego de un mago en pleno duelo", 1600, 900),
        "lema": "Acero, placas y Furia. Se lanza sobre su objetivo, no lo deja escapar y lo castiga golpe a golpe.",
        "stats": [("Recurso", "Furia"), ("Armadura", "placas"), ("Alcance", "cuerpo a cuerpo"), ("Dificultad", "baja")],
        "papel": [
            "El Guerrero es la clase más directa: llega al rival, se queda pegado a él y gana a base de golpes. Lleva la armadura más pesada del juego, así que perdona los errores mejor que ninguna otra.",
            "Su recurso es la <b>Furia</b>: empieza vacía y se llena al golpear y al recibir golpes. No se guarda: se gasta en cuanto la tienes. Por eso el Guerrero es más peligroso cuanto más dura la pelea.",
            "Su punto débil es la distancia. Un rival que lo frena y se aleja le quita su daño; casi todo su juego consiste en no dejar que eso pase. Sus hechizos de serie son seis y los tres caminos suman más.",
        ],
        "base": [
            ("Tajo Feroz", "Golpe principal", "Tu golpe de siempre: descarga en él la Furia que te sobre."),
            ("Embestida", "Acercarse", "Cargas contra un enemigo a media distancia, lo aturdes un instante y ganas Furia."),
            ("Corte de Tendón", "Frenar", "Ralentiza al objetivo a la mitad durante un buen rato. Imprescindible contra quien huye."),
            ("Golpe de pomo", "Cortar hechizos", "Interrumpe el hechizo del rival y le bloquea esa magia unos segundos."),
            ("Grito aterrador", "Control", "Los enemigos cercanos huyen asustados unos segundos."),
            ("Provocar", "Solo monstruos", "Obliga a un monstruo a atacarte a ti: para proteger al grupo en las mazmorras."),
        ],
        "caminos": [
            {
                "img": "guerrero_carnicero", "nombre": "Carnicero", "lema": "Heridas que no se cierran",
                "identidad": "Daño constante que se acumula. Tus golpes críticos abren <b>Herida profunda</b>, un daño continuo que se apila hasta tres veces y que ninguna armadura detiene. Aunque el rival se aleje, sigue perdiendo vida.",
                "juego": [
                    "Entra con Embestida y abre con <b>Desgarro</b> para dejar el daño continuo puesto.",
                    "Usa <b>Sed de Sangre</b> cada vez que esté lista: pega y te cura un poco.",
                    "Gasta la Furia que sobre en Tajo Feroz.",
                    "Cuando el rival flojee, activa <b>Sed de Guerra</b>: durante diez segundos todos tus golpes abren heridas.",
                ],
                "hechizos": [
                    ("Sed de Sangre", "Sustituye a Tajo Feroz", "Golpe rápido que además te cura una parte de tu vida."),
                    ("Desgarro", "Hechizo del camino", "Deja un daño continuo largo que ignora la armadura."),
                    ("Furia indómita", "Apoyo", "Te libra de miedo, transformación y frenos, y te hace inmune al control un momento."),
                    ("Rabia sanadora", "Apoyo", "Convierte Furia en vida: una cura al instante y otra poco a poco."),
                    ("Sed de Guerra", "Talento final", "Más daño y más velocidad durante diez segundos; todo golpe abre Herida profunda."),
                ],
                "arena": "Ideal contra rivales escurridizos: no necesitas tenerlos siempre a tiro, basta con mantener las heridas abiertas. Guarda Furia indómita para el control que de verdad te deja vendido.",
            },
            {
                "img": "guerrero_verdugo", "nombre": "Verdugo", "lema": "Un golpe, una sentencia",
                "identidad": "Golpes lentos y enormes, y el mejor remate del juego. El Verdugo hace más daño cuanto menos vida le queda al rival, y su <b>Mazazo</b> reduce a la mitad las curaciones que recibe el objetivo.",
                "juego": [
                    "Embestida y, justo después, <b>Mazazo</b>: tras cargar pega más fuerte.",
                    "<b>Golpe conmocionador</b> para aturdir cuatro segundos y pegar sin respuesta.",
                    "Con el rival por debajo de un tercio de vida, <b>Golpe ejecutor</b>: hace el doble.",
                    "<b>Tormenta de acero</b> cuando te quieran controlar: giras, dañas alrededor y eres inmune al control.",
                ],
                "hechizos": [
                    ("Mazazo", "Sustituye a Tajo Feroz", "Golpe brutal que corta a la mitad las curaciones del objetivo."),
                    ("Golpe ejecutor", "Hechizo del camino", "Remate: daño doble contra rivales con poca vida."),
                    ("Golpe conmocionador", "Apoyo", "Aturde cuatro segundos."),
                    ("Tormenta de acero", "Talento final", "Torbellino de seis segundos inmune a todo control; además, cada cierto tiempo tu golpe fuerte es crítico seguro."),
                ],
                "arena": "Es el camino de ráfaga. No lo gastes todo al principio: aturde, baja al rival hasta un tercio y entonces suelta el remate. Contra magos, la Tormenta de acero anula su control justo cuando más lo necesitan.",
            },
            {
                "img": "guerrero_baluarte", "nombre": "Baluarte", "lema": "El que aguanta, gana",
                "identidad": "Espada, escudo y paciencia. Hace menos daño que sus hermanos, pero recibe muchísimo menos y es quien protege al grupo en las mazmorras. En la arena gana por desgaste. Sus mejores golpes piden llevar escudo.",
                "juego": [
                    "Pégate al rival y usa <b>Golpe de escudo</b> cada vez que prepare un hechizo: lo corta y lo aturde.",
                    "<b>Reflejo de acero</b> antes de un hechizo grande: se lo devuelves a quien lo lanzó.",
                    "<b>Bastión alzado</b> cuando te vayan a golpear fuerte: bloqueas casi todo durante diez segundos.",
                    "<b>Remolino de Hojas</b> para dañar y frenar a los que tengas alrededor.",
                    "<b>Muro de escudos</b> cuando el rival lo suelte todo: absorbe el golpe.",
                ],
                "hechizos": [
                    ("Golpe de escudo", "Sustituye a Tajo Feroz", "Daña, interrumpe el hechizo y aturde un instante. Pide escudo."),
                    ("Reflejo de acero", "Apoyo", "El próximo hechizo dirigido contra ti vuelve a su dueño. Pide escudo."),
                    ("Bastión alzado", "Apoyo", "Mucha más probabilidad de bloquear durante diez segundos. Pide escudo."),
                    ("Remolino de Hojas", "Hechizo del camino", "Daño en círculo que ralentiza."),
                    ("Muro de escudos", "Talento final", "Un escudo que absorbe daño durante diez segundos, y algo más de armadura siempre."),
                ],
                "arena": "No ganarás rápido, pero es muy difícil que te ganen. Brilla contra magos, a los que cortas y devuelves hechizos. En las mazmorras, usa Provocar para que los monstruos te miren a ti.",
            },
        ],
        "empezar": [
            "Empieza cada pelea con <b>Embestida</b>: te acerca, aturde y te da la primera Furia.",
            "No guardes Furia: con la barra llena estás perdiendo daño.",
            "Pon <b>Corte de Tendón</b> en cuanto llegues al rival; refréscalo antes de que se acabe.",
            "Deja que el ataque automático trabaje: no te alejes del objetivo sin motivo.",
            "Fuera de la arena, repara tu equipo en los herreros de la ciudad: una pieza rota no da nada.",
        ],
        "pvp": [
            "<b>Contra el Mago:</b> guarda Golpe de pomo para su hechizo largo, no para el primero que veas. Si te congela, espera: Embestida no funciona estando atrapado.",
            "<b>Contra el Cazador:</b> no persigas en línea recta. Carga, frena con Corte de Tendón y vigila el suelo: sus trampas te esperan donde vas a pisar. Si te sale un pícaro o un druida gato, no lo pierdas de vista: aparecen a tu espalda.",
            "<b>Contra otro Guerrero:</b> gana quien mejor reparte el control. Usa Grito aterrador cuando él active su momento fuerte.",
            "El control repetido dura cada vez menos: dos aturdimientos seguidos valen menos que uno ahora y otro dentro de un rato.",
        ],
        "paraquien": "Para quien quiere entrar al combate sin rodeos y aprender el juego con una clase que aguanta. Si es tu primer personaje, es la mejor elección. Si te gusta proteger a los demás, el camino del Baluarte es el tuyo.",
    },
    {
        "slug": "mago", "nombre": "Mago", "pill": "mag", "tipo": "A distancia",
        "foto": "/assets/img/juego/clase-mago.webp?v=1", "fondo": "/assets/img/juego/fondo-mago.webp",
        "accion": ("/assets/img/juego/accion-mago.webp", "Un mago lanza un hechizo sobre su rival", 1600, 900),
        "lema": "Fuego, hielo y energía arcana. Controla el combate desde lejos y lo decide con un par de hechizos bien colocados.",
        "stats": [("Recurso", "Maná"), ("Armadura", "tela"), ("Alcance", "a distancia"), ("Dificultad", "media")],
        "papel": [
            "El Mago hace mucho daño desde lejos y tiene las mejores herramientas de control: congela, transforma, corta hechizos y se teletransporta. A cambio, lleva tela: si lo alcanzan, cae rápido.",
            "Sus hechizos fuertes tienen <b>tiempo de preparación</b>: mientras los lanzas no puedes moverte, y si te mueves se cancelan. Jugar bien al Mago es saber cuándo puedes plantarte y cuándo toca correr.",
            "Su recurso es el <b>Maná</b>: empieza lleno y se gasta con cada hechizo. En combate se recupera muy despacio, así que no lo derroches y elige bien cuándo lanzar. Fuera de combate vuelve rápido, y beber lo acelera aún más.",
        ],
        "base": [
            ("Saeta de Escarcha", "Hechizo principal", "Proyectil de hielo que además ralentiza al objetivo."),
            ("Esfera Ígnea", "Instantáneo", "Fuego al momento, se puede lanzar corriendo."),
            ("Polimorfia", "Control", "Convierte al rival en un monito inofensivo durante unos segundos. Cualquier daño lo rompe."),
            ("Destello", "Escape", "Te teletransporta hacia delante y te libra de frenos y congelaciones."),
            ("Cortahechizos", "Cortar hechizos", "Interrumpe el hechizo del rival y le bloquea esa magia unos segundos."),
        ],
        "caminos": [
            {
                "img": "mago_piromante", "nombre": "Piromante", "lema": "Todo arde",
                "identidad": "Fuego que se queda. Tus críticos de fuego prenden <b>Ignición</b>, un daño continuo que se apila, y tu hechizo principal pasa a ser la <b>Lanza de Magma</b>, lenta pero demoledora. Mitad daño directo, mitad quemaduras.",
                "juego": [
                    "Planta la <b>Semilla ígnea</b> y deja que arda mientras haces lo demás.",
                    "Lanza <b>Lanza de Magma</b> cuando tengas tres segundos de calma.",
                    "Entre medias, <b>Esfera Ígnea</b> en movimiento.",
                    "Con dos críticos de fuego, tu siguiente Lanza sale al instante y en movimiento: no la desperdicies.",
                    "Si se te echan encima, <b>Onda de brasas</b> los aparta y los frena.",
                ],
                "hechizos": [
                    ("Lanza de Magma", "Sustituye a Saeta de Escarcha", "Gran proyectil de fuego con tres segundos de preparación."),
                    ("Semilla ígnea", "Hechizo del camino", "Instantánea: quema al objetivo durante doce segundos."),
                    ("Onda de brasas", "Apoyo", "Estallido que empuja y ralentiza a quien tengas cerca."),
                    ("Aliento del wyrm", "Talento final", "Cono de fuego que desorienta; además, cada crítico de fuego suma una carga y con dos la Lanza sale al instante."),
                ],
                "arena": "Tu daño no desaparece cuando el rival se esconde tras un pilar: las quemaduras siguen. Pierdes el freno de la Saeta de Escarcha, así que apóyate en Onda de brasas y Destello para mantener la distancia.",
            },
            {
                "img": "mago_arcanista", "nombre": "Arcanista", "lema": "Cada hechizo, más fuerte que el anterior",
                "identidad": "Un contador que no deja de subir. Cada hechizo arcano te da una <b>Carga Arcana</b> (hasta cuatro) y cada carga hace que la <b>Descarga Arcana</b> pegue más… y cueste más maná. Si te dejan lanzar en cadena, es el daño más alto del juego.",
                "juego": [
                    "Encadena <b>Descarga Arcana</b> para subir hasta cuatro cargas.",
                    "Con cuatro cargas, suelta <b>Misiles arcanos</b>: es tu golpe final.",
                    "Si tienes que moverte, gasta las cargas con <b>Nova prismática</b>, que es instantánea.",
                    "Cuando el maná baje, busca un respiro y canaliza <b>Trance reparador</b>.",
                ],
                "hechizos": [
                    ("Descarga Arcana", "Sustituye a Esfera Ígnea", "Dos segundos de preparación y sin tiempo de reutilización: encadénala. Cada vez más fuerte con tus cargas."),
                    ("Nova prismática", "Hechizo del camino", "Instantánea: gasta las cargas en un estallido."),
                    ("Trance reparador", "Apoyo", "Canalizas cuatro segundos y recuperas vida y maná. Moverte lo cancela."),
                    ("Escudo de maná", "Apoyo", "Absorbe daño a costa de tu maná; sin maná, se rompe."),
                    ("Misiles arcanos", "Talento final", "Cinco misiles seguidos; con cuatro cargas hacen mucho más daño."),
                ],
                "arena": "Necesitas tiempo quieto, y todos lo saben. Abre con Polimorfia para ganar esos segundos y ten el Cortahechizos listo. Vigila el maná: con muchas cargas, cada Descarga cuesta bastante más y en combate casi no se recupera.",
            },
            {
                "img": "mago_escarcha", "nombre": "Escarcha", "lema": "Nadie se mueve si tú no quieres",
                "identidad": "El camino del control. Ralentiza, congela y castiga: tus hechizos tienen muchas más opciones de crítico contra enemigos congelados y la <b>Pica glacial</b> les hace el triple de daño. Es el Mago más seguro y el favorito para la arena.",
                "juego": [
                    "Mantén al rival frenado con <b>Saeta de Escarcha</b>.",
                    "Cuando se acerque, <b>Nova de escarcha</b> lo congela en el sitio: aléjate.",
                    "Contra un congelado, <b>Pica glacial</b> una y otra vez.",
                    "<b>Égida de escarcha</b> antes de recibir: absorbe daño y frena a quien te pegue.",
                    "Cierra con <b>Congelación profunda</b>: aturde cuatro segundos.",
                ],
                "hechizos": [
                    ("Pica glacial", "Sustituye a Esfera Ígnea", "Instantánea; triple de daño contra enemigos congelados."),
                    ("Nova de escarcha", "Apoyo", "Congela a los enemigos cercanos."),
                    ("Égida de escarcha", "Apoyo", "Escudo de hielo que absorbe daño y ralentiza al atacante."),
                    ("Cono de escarcha", "Hechizo del camino", "Ráfaga en abanico que daña y frena mucho."),
                    ("Congelación profunda", "Talento final", "Aturde cuatro segundos; además, a veces tu Pica trata al rival como congelado."),
                ],
                "arena": "Juega con la distancia: congela, retrocede, castiga. No rompas tu propia Nova con hechizos flojos; el hielo se quiebra con el daño acumulado, así que que cada golpe cuente.",
            },
        ],
        "empezar": [
            "Colócate lejos antes de empezar: cada metro es un segundo de ventaja.",
            "Si te mueves, el hechizo se cancela. Para moverte usa los instantáneos.",
            "<b>Destello</b> es tu vida: no lo gastes para llegar antes a un sitio.",
            "<b>Polimorfia</b> sirve para respirar: transforma al rival y recupera, pero recuerda que cualquier daño lo despierta.",
            "Cada golpe que recibes retrasa un poco tu hechizo. Si te están pegando, no insistas con uno largo.",
        ],
        "pvp": [
            "<b>Contra el Guerrero:</b> todo consiste en que no llegue. Frénalo, congélalo cuando cargue y guarda Destello para cuando te ponga su Corte de Tendón.",
            "<b>Contra el Cazador:</b> usa los pilares. Él dispara mejor a campo abierto; tú puedes preparar el hechizo y asomarte a soltarlo.",
            "<b>Contra otro Mago:</b> gana quien mejor corta. Un Cortahechizos al hechizo principal del rival lo deja mudo de esa magia unos segundos.",
            "Cuidado con el Reflejo de acero del Guerrero Baluarte: te devuelve tu propio hechizo.",
        ],
        "paraquien": "Para quien disfruta pensando un paso por delante. Pide más atención que el Guerrero, pero recompensa cada buena decisión. Si te gusta controlar la pelea, elige Escarcha; si te gusta ver números grandes, Arcanista o Piromante. Y recuerda: el maná manda.",
    },
    {
        "slug": "cazador", "nombre": "Cazador", "pill": "cza", "tipo": "Arco y mascota",
        "foto": "/assets/img/juego/clase-cazador.webp?v=1", "fondo": "/assets/img/juego/fondo-cazador.webp",
        "accion": ("/assets/img/juego/accion-cazador.webp", "Un cazador dispara su arco junto a su mascota", 1600, 900),
        "lema": "Arco, trampas y una bestia fiel. Golpea desde lejos, nunca se queda quieto y nunca pelea solo.",
        "stats": [("Recurso", "Concentración"), ("Armadura", "mallas"), ("Alcance", "a distancia"), ("Dificultad", "media")],
        "papel": [
            "El Cazador ataca con su arco desde lejos y casi todo lo que hace puede hacerlo en movimiento (salvo el Tiro Preciso). Es la clase más móvil: dispara, se aparta, frena al rival y vuelve a disparar.",
            "Su recurso es la <b>Concentración</b>: empieza llena y se recupera sola con el tiempo. No hay que guardarla, pero tampoco se puede gastar toda de golpe.",
            "Y no va solo. Al empezar su aventura <b>doma a su primera mascota</b>, que pelea a su lado, tiene su propio árbol de talentos y hasta su propio nombre.",
            "Su punto débil son las distancias cortas: tiene un punto ciego justo delante, y un enemigo pegado a él le impide disparar bien. Por eso lleva el Tajo de garra, para frenar a quien se le echa encima.",
        ],
        "base": [
            ("Tiro Preciso", "Disparo fuerte", "Disparo apuntado con dos segundos de preparación."),
            ("Tiro Ligero", "Disparo rápido", "Instantáneo y en movimiento: tu disparo para no parar."),
            ("Saeta Lastre", "Frenar", "Ralentiza al objetivo a la mitad."),
            ("Tajo de garra", "Cuerpo a cuerpo", "Un zarpazo a quemarropa que ralentiza al objetivo diez segundos."),
            ("Salto evasivo", "Escape", "Un salto hacia atrás para recuperar la distancia."),
        ],
        "extra": {
            "titulo": "Mascotas",
            "texto": [
                "Hay cuatro familias: <b>Zorro</b>, <b>Lobo</b>, <b>Águila</b> y <b>Quimera</b>. Cada una tiene sus talentos y un ataque especial. Tu primera compañera la consigues en una misión, ganándote la confianza de una bestia salvaje.",
                "En el <b>establo</b> puedes guardar varias mascotas (hasta cuatro) y cambiar de compañera cuando quieras. Para domar una nueva, primero deja la tuya en el establo. Y con el <b>Silbato del establo</b> lo abres durante un minuto estés donde estés.",
            ],
        },
        "caminos": [
            {
                "img": "cazador_francotirador", "nombre": "Francotirador", "lema": "Quieto, lejos y certero",
                "identidad": "Puntería pura y remates de precisión. La <b>Saeta Lastre</b> marca a la presa y tu <b>Tiro Preciso</b> sobre un objetivo marcado es crítico seguro.",
                "juego": [
                    "Abre con <b>Saeta Lastre</b>: frena y marca al objetivo.",
                    "<b>Tiro Preciso</b> sobre el marcado: crítico garantizado.",
                    "<b>Tiro Certero</b> entre medias, cada vez que esté listo.",
                    "<b>Disparo silenciador</b> cuando el rival prepare un hechizo.",
                    "Con el rival a un tercio de vida, <b>Disparo letal</b>: hace el doble.",
                ],
                "hechizos": [
                    ("Tiro Certero", "Sustituye a Tiro Ligero", "Disparo instantáneo más fuerte."),
                    ("Disparo silenciador", "Hechizo del camino", "Interrumpe el hechizo y silencia tres segundos."),
                    ("Disparo dispersor", "Apoyo", "A corta distancia, desorienta al rival cuatro segundos; el daño lo despierta."),
                    ("Disparo letal", "Talento final", "Remate: daño doble contra rivales con poca vida."),
                ],
                "arena": "Eres el terror de los magos: el Disparo silenciador les corta el hechizo y los deja mudos. Busca sitios desde donde puedas quedarte quieto dos segundos: Tiro Preciso tiene preparación y moverte la cancela.",
            },
            {
                "img": "cazador_acechador", "nombre": "Envenenador", "lema": "Paciencia y ponzoña",
                "identidad": "Veneno y trampas. Tus disparos acumulan <b>Toxina</b> hasta cinco cargas y tu daño pasa a ser de Naturaleza, así que la armadura del rival no te frena. Tu daño es lento al empezar e imparable al final.",
                "juego": [
                    "<b>Dardo venenoso</b> para dejar el veneno puesto y dos cargas de Toxina.",
                    "Sube la Toxina a cinco con <b>Tiro Ligero</b> y tus disparos automáticos.",
                    "Con cinco cargas, <b>Andanada tóxica</b>: hace estallar todo el veneno de golpe.",
                    "Deja un <b>Cepo de escarcha</b> a tus pies cuando vengan a por ti.",
                    "<b>Dardo somnífero</b> para dormir al rival y recolocarte.",
                ],
                "hechizos": [
                    ("Dardo venenoso", "Sustituye a Tiro Preciso", "Instantáneo: veneno largo y dos cargas de Toxina."),
                    ("Cepo de escarcha", "Apoyo", "Trampa de hielo: quien la pisa queda atrapado ocho segundos."),
                    ("Trampa de sierpes", "Apoyo", "Suelta un enjambre de serpientes que envenena y frena."),
                    ("Dardo somnífero", "Hechizo del camino", "Duerme al objetivo seis segundos; el daño lo despierta."),
                    ("Andanada tóxica", "Talento final", "Detona la Toxina: todo su daño restante al instante."),
                ],
                "arena": "No necesitas quedarte quieto: todo tu juego funciona corriendo. Es el mejor camino contra Guerreros con mucha armadura. Recuerda que tu propio veneno despierta al rival dormido o atrapado: decide si quieres control o daño.",
            },
            {
                "img": "cazador_merodeador", "nombre": "Cazador", "lema": "Dos contra uno",
                "identidad": "El camino de las bestias: aquí <b>tu mascota es el arma</b>. Hace muchísimo más daño, aguanta más y recibe órdenes directas. Tú la diriges, frenas al rival y la mantienes sobre su presa.",
                "juego": [
                    "<b>Orden de caza</b> cada vez que esté lista: tu mascota salta sobre el objetivo.",
                    "<b>Intimidación</b> para que la mascota lo embista y lo aturda tres segundos.",
                    "<b>Furia de la manada</b> en el momento clave: diez segundos de mascota desatada.",
                    "Tú, mientras tanto: Saeta Lastre para frenar y Tiro Ligero para sumar.",
                ],
                "hechizos": [
                    ("Orden de caza", "Sustituye a Tiro Preciso", "Tu mascota se lanza contra el objetivo. Instantánea y en movimiento."),
                    ("Intimidación", "Apoyo", "La mascota embiste y aturde tres segundos."),
                    ("Furia de la manada", "Hechizo del camino", "La mascota hace mucho más daño y corre más durante diez segundos."),
                    ("Alfa de la Manada", "Talento final", "Tu mascota gana cuatro puntos de talento extra y más daño; su Orden de caza es crítica segura cada cierto tiempo."),
                ],
                "arena": "El rival tiene que elegir: o va a por ti o va a por tu mascota, y en los dos casos la otra mitad le sigue pegando. Es el camino más cómodo para jugar en móvil: casi todo es instantáneo. Cuida a tu compañera: sin ella pierdes medio personaje.",
            },
        ],
        "empezar": [
            "Tu primera misión de clase te lleva a domar una bestia: hazla cuanto antes.",
            "Mantén la distancia: ni tan lejos que no llegues, ni tan cerca que no puedas disparar.",
            "<b>Tiro Ligero</b> se lanza corriendo: no dejes de moverte por usarlo.",
            "<b>Salto evasivo</b> salta hacia atrás: mira hacia el enemigo antes de pulsarlo.",
            "Ponle nombre a tu mascota y gasta sus puntos de talento: también sube contigo.",
        ],
        "pvp": [
            "<b>Contra el Guerrero:</b> es tu rival favorito si no te alcanza. Saeta Lastre en cuanto cargue, Salto evasivo después, y sigue disparando mientras se acerca.",
            "<b>Contra el Mago:</b> es una carrera. Córtale el hechizo si puedes y no te quedes quieto frente a él: cuando te congele, tu mascota sigue pegando.",
            "<b>Contra otro Cazador:</b> su mascota es medio rival. Contrólala o aléjate de ella antes de centrarte en el dueño.",
            "Las trampas tardan un instante en armarse: ponlas donde el rival va a pasar, no donde ya está.",
        ],
        "paraquien": "Para quien no quiere estarse quieto y disfruta teniendo un compañero. Es muy agradecido en móvil y para jugar solo por el mundo, porque la mascota recibe los golpes por ti. Si te gustan los animales, el camino del Cazador es obligatorio.",
    },
    {
        "slug": "picaro", "nombre": "Pícaro", "pill": "pic", "tipo": "Sigilo y dagas",
        "foto": "/assets/img/juego/clase-picaro.webp?v=1", "fondo": "/assets/img/juego/fondo-picaro.webp",
        "accion": ("/assets/img/juego/accion-picaro.webp?v=2", "Un pícaro se enfrenta a un mago ante el palacio de Ellandor", 1600, 900),
        "lema": "Sombras, dagas y veneno. Aparece por la espalda, aturde, remata con sus puntos de combo y desaparece.",
        "stats": [("Recurso", "Vigor"), ("Armadura", "cuero"), ("Alcance", "cuerpo a cuerpo"), ("Dificultad", "alta")],
        "papel": [
            "El Pícaro pelea con dos dagas y gana por sorpresa. Se oculta en la <b>Penumbra</b>, se acerca sin que lo vean y abre la pelea con un golpe que el rival no esperaba. Es la clase del control y del remate.",
            "Su recurso es el <b>Vigor</b>: se llena solo, también en combate, y cada golpe gasta un poco. Casi todos sus golpes dan <b>puntos de combo</b> (hasta cinco); un remate los gasta todos y pega más cuantos más lleves. Fuera de combate se pierden a los 30 segundos.",
            "Lleva armadura de cuero y la daga de la mano izquierda ocupa su ranura de clase. Aguanta menos que un Guerrero, así que vive de no recibir golpes: esquiva, aturde y se esfuma.",
            "Solo pueden ser pícaros los humanos, los elfos, los no muertos y los umbríos. Es la clase más exigente de aprender, pero la que más premia el buen momento.",
        ],
        "base": [
            ("Corte traicionero", "Golpe principal", "Cuchillada rápida que te da un punto de combo."),
            ("Golpe de gracia", "Remate", "Gasta todos tus puntos de combo: cuantos más, más daño."),
            ("Penumbra", "Sigilo", "Te ocultas en las sombras. Te mueves más despacio, y recibir daño o atacar te descubre. Solo fuera de combate."),
            ("Acecho mortal", "Apertura", "Desde la Penumbra y por la espalda: un golpe enorme y dos puntos de combo."),
            ("Talonazo", "Cortar hechizos", "Una patada que interrumpe el hechizo y bloquea esa magia unos segundos."),
            ("Huida veloz", "Escape", "Corres mucho más rápido unos segundos sin romper la Penumbra."),
        ],
        "extra": {
            "titulo": "Venenos",
            "texto": [
                "Las dagas ya no envenenan solas: tú <b>aplicas el veneno</b> a cada daga antes de pelear. Hay cinco venenos: <b>fulminante</b> (daño al instante), <b>hiel negra</b> (daño que se acumula), <b>plomo</b> (frena), <b>llaga</b> (el rival se cura menos) y <b>sopor</b> (sus hechizos tardan más). Cada uno tiene tres niveles según el tuyo.",
                "Al usar una dosis, el juego te pregunta en qué daga la quieres. Dura media hora de juego y no se pierde al morir. Con el ataque automático y los golpes de las dos dagas, los dos venenos pueden saltar.",
                "Para conseguir más, habla con <b>Sabina Zarzanegra</b>, en la guarida de pícaros del Barrio del Camino Real: su primera misión te enseña a reconocer las plantas y a prepararlas.",
            ],
        },
        "caminos": [
            {
                "img": "picaro_bandido", "nombre": "Bandido", "lema": "Sombras, aturdimientos y emboscadas",
                "identidad": "El camino del sigilo y el control, pensado para el combate entre jugadores. Abres desde la Penumbra con un aturdimiento, encadenas la <b>Riñonada</b>, desapareces con el <b>Velo de humo</b> y vuelves a salir por la espalda del rival.",
                "juego": [
                    "Entra en Penumbra y abre con <b>Golpe sucio</b>: aturde tres segundos y da dos puntos de combo.",
                    "Con los puntos que tengas, <b>Riñonada</b>: otro aturdimiento, más largo cuantos más puntos gastes.",
                    "Si te descubren o te acorralan, <b>Velo de humo</b>: te libras de frenos y vuelves a la Penumbra aunque estés en combate.",
                    "<b>Paso fantasma</b> para aparecer a la espalda del rival y pegar más fuerte con el siguiente golpe.",
                ],
                "hechizos": [
                    ("Velo de humo", "Apoyo", "Te libras de ralentizaciones y enraizamientos y vuelves a la Penumbra, incluso en combate."),
                    ("Golpe sucio", "Apoyo", "Desde la Penumbra: aturdes tres segundos y ganas dos puntos de combo."),
                    ("Corte sangrante", "Sustituye a Corte traicionero", "Corte profundo que deja al rival más vulnerable durante quince segundos."),
                    ("Riñonada", "Hechizo del camino", "Remate que aturde más cuantos más puntos de combo gastes."),
                    ("Paso fantasma", "Talento final", "Apareces a la espalda de un enemigo lejano; tu siguiente golpe pega más fuerte."),
                ],
                "arena": "Es el camino más letal en duelo, pero el más delicado: cada aturdimiento sirve para una sola combinación. Mide bien tus puntos de combo y guarda el Velo de humo para cuando te encierren, no para empezar.",
            },
            {
                "img": "picaro_dagas", "nombre": "Dagas", "lema": "Acero rápido, heridas que sangran",
                "identidad": "Sangrados y ataque automático, el camino para el combate largo contra monstruos. Tus dagas golpean más rápido y tus remates dejan heridas abiertas que ninguna armadura detiene.",
                "juego": [
                    "Sube puntos de combo con <b>Corte traicionero</b> y tus golpes automáticos.",
                    "Con cinco puntos, <b>Sajadura</b>: un sangrado largo que además potencia tus golpes.",
                    "<b>Ritmo de cuchillas</b> cuando quieras que tus dagas vayan más rápido.",
                    "<b>Danza esquiva</b> cuando el rival cargue su golpe fuerte; <b>Vendaval de acero</b> para el último empujón.",
                ],
                "hechizos": [
                    ("Danza esquiva", "Apoyo", "Mucha más probabilidad de esquivar durante diez segundos."),
                    ("Lazo estrangulador", "Apoyo", "Desde la Penumbra y por la espalda: sangrado largo, silencio de tres segundos y un punto de combo."),
                    ("Sajadura", "Sustituye a Golpe de gracia", "Remate de sangrado: dura más cuantos más puntos de combo gastes."),
                    ("Ritmo de cuchillas", "Hechizo del camino", "Remate que acelera tu ataque automático."),
                    ("Vendaval de acero", "Talento final", "Quince segundos más rápido y con Vigor extra; tu ataque automático puede abrir un corte que se acumula."),
                ],
                "arena": "Aguanta bien el combate largo y recupera Vigor con cada golpe. Contra rivales que se curan o se esconden, deja el sangrado puesto y juega a esquivar.",
            },
            {
                "img": "picaro_venenoso", "nombre": "Venenoso", "lema": "Veneno, paciencia y desgaste",
                "identidad": "El camino de los venenos. Tus dagas los sueltan con más frecuencia, la <b>hiel negra</b> se acumula y duele más, y tu remate <b>Descarga de hiel</b> pega con más fuerza cuantas más cargas lleve el rival.",
                "juego": [
                    "Aplica un veneno a cada daga antes de empezar.",
                    "<b>Pinchazo</b> para frenar y ganar un punto de combo, y <b>Doble aguijón</b> para tirar el veneno de las dos dagas.",
                    "<b>Polvo cegador</b> para ganar tiempo cuando lo necesites.",
                    "Remata con <b>Descarga de hiel</b> cuando el veneno ya se haya acumulado; <b>Lluvia de cuchillos</b> si te rodean.",
                ],
                "hechizos": [
                    ("Polvo cegador", "Apoyo", "Desorienta al rival ocho segundos; el daño lo despierta."),
                    ("Pinchazo", "Apoyo", "Pincha, frena a la mitad y te da un punto de combo."),
                    ("Doble aguijón", "Sustituye a Corte traicionero", "Dos puñaladas a la vez; puede soltar el veneno de las dos dagas."),
                    ("Descarga de hiel", "Hechizo del camino", "Remate de Naturaleza; pega más por cada carga de hiel negra."),
                    ("Lluvia de cuchillos", "Talento final", "Cuchillos a tu alrededor; cada enemigo puede recibir el veneno de tus dos dagas."),
                ],
                "arena": "Tu daño es lento al empezar y constante al final. Funciona muy bien contra quien no puede huir del veneno. El veneno de llaga reduce la curación del rival: pruébalo contra los que se curan.",
            },
        ],
        "empezar": [
            "Entra en Penumbra antes de acercarte a un enemigo: solo te ve a muy poca distancia, y por la espalda aún menos.",
            "Ataca desde atrás cuando puedas: la mayoría de tus aperturas lo piden.",
            "Construye puntos de combo con tus golpes y gástalos en un remate; no los acumules sin rumbo.",
            "No olvides aplicar veneno a las dos dagas antes de pelear. Ve a ver a Sabina Zarzanegra.",
            "Fuera de combate los puntos de combo se pierden a los 30 segundos: no los guardes para luego.",
        ],
        "pvp": [
            "<b>Contra el Guerrero:</b> no te quedes pegado. Frénalo, aturde y aléjate con la Huida veloz; su armadura aguanta tus golpes, pero no tus sangrados.",
            "<b>Contra el Mago:</b> tu mejor amiga es la espalda. Acércate por sorpresa, corta su hechizo con el Talonazo y no lo sueltes.",
            "<b>Contra el Cazador:</b> sus trampas te esperan en el suelo. Entra rápido y no pises donde no veas.",
            "<b>Contra otro Pícaro:</b> gana quien aturda primero. Guarda tu Riñonada y el Velo de humo para ese momento.",
            "El control repetido dura cada vez menos: dos aturdimientos seguidos valen menos que uno ahora y otro más tarde.",
        ],
        "paraquien": "Para quien disfruta eligiendo el momento exacto. Es la clase más difícil de dominar, pero cada emboscada que sale bien se siente enorme. Si te gusta ir por la sombra, el Bandido; si prefieres la pelea larga, el camino de las Dagas; si te atraen los venenos, el Venenoso.",
    },
    {
        "slug": "brujo", "nombre": "Brujo", "pill": "bru", "tipo": "Males y demonios",
        "foto": "/assets/img/juego/clase-brujo.webp?v=1", "fondo": "/assets/img/juego/fondo-brujo.webp",
        "accion": ("/assets/img/juego/accion-brujo.webp?v=2", "Un brujo pelea junto a su demonio contra un druida en forma de gato", 1600, 900),
        "lema": "Males que consumen, fuego vil y un demonio a su lado. Se queda lejos y deja que el daño haga el trabajo.",
        "stats": [("Recurso", "Maná"), ("Armadura", "tela"), ("Alcance", "a distancia"), ("Dificultad", "media")],
        "papel": [
            "El Brujo castiga desde lejos con males que se quedan en el rival y lo van consumiendo, y pelea junto a un demonio que invoca. Lleva tela, así que es frágil: su defensa es la distancia, el miedo y la vida que roba.",
            "Su recurso es el <b>Maná</b>, que en combate se recupera muy despacio. Para no quedarse seco tiene la <b>Transfusión</b>, que convierte parte de su vida en maná, y la <b>Energía vil</b>.",
            "La <b>Energía vil</b> son hasta tres cargas. Fuera de combate se rellenan solas, y en combate vuelve una cuando muere un enemigo que llevaba un mal tuyo. Gastar una con <b>Desatar energía vil</b> te da un hechizo instantáneo, una Sangría vital más corta o un demonio invocado sin esperas.",
            "Solo pueden ser brujos los humanos, los elfos, los no muertos y los umbríos.",
        ],
        "base": [
            ("Saeta umbría", "Hechizo principal", "Saeta de sombra con dos segundos y medio de preparación."),
            ("Podredumbre", "Mal instantáneo", "El objetivo se pudre durante dieciocho segundos. Se lanza en movimiento."),
            ("Pavor", "Control", "El objetivo huye aterrado unos segundos; el daño acumulado lo rompe."),
            ("Transfusión", "Maná", "Conviertes parte de tu vida en maná, sin dejarte nunca a cero."),
            ("Sangría vital", "Drenaje", "Canalizas cinco segundos: dañas al rival y te curas."),
            ("Desatar energía vil", "Energía vil", "Gastas una carga y tu siguiente hechizo sale al instante."),
            ("Invocar demonio", "Invocación", "Llamas a tu demonio. Solo fuera de combate, salvo con Energía desatada."),
        ],
        "extra": {
            "titulo": "Demonios",
            "texto": [
                "Hay cuatro demonios. El <b>Duende vil</b> es pequeño, rápido y lanza bolas viles. El <b>Coloso oscuro</b> es el tanque: provoca a los monstruos y se sacrifica por ti. La <b>Seductriz</b> controla con su látigo y su embeleso. El <b>Campeón abisal</b> es el demonio guerrero y solo lo invoca quien sigue el camino del Invocador.",
                "Los tres primeros se consiguen con misiones de pacto a lo largo de tus primeros niveles. Cada demonio tiene sus propios golpes y un ataque especial final, y pelea a tu lado mientras tú lanzas.",
            ],
        },
        "caminos": [
            {
                "img": "brujo_devastacion", "nombre": "Devastación", "lema": "Fuego vil y golpes enormes",
                "identidad": "Fuego verde y daño directo. Prendes la <b>Brasa vil</b>, <b>Calcinar</b> castiga a quien arde, <b>Avivar</b> la consume de golpe y la <b>Lanza del abismo</b> atraviesa los escudos. Con Energía desatada, tu hechizo instantáneo es crítico seguro.",
                "juego": [
                    "Pon la <b>Brasa vil</b> y deja que arda.",
                    "<b>Calcinar</b> sobre quien arde: pega mucho más fuerte.",
                    "<b>Avivar</b> cuando quieras cobrar de golpe todo el fuego restante.",
                    "Con la <b>Energía desatada</b>, lanza un hechizo instantáneo que casi seguro es crítico.",
                    "<b>Lanza del abismo</b> contra quien se proteja con escudos.",
                ],
                "hechizos": [
                    ("Brasa vil", "Apoyo", "Prende fuego vil al objetivo: daño ahora y más con el tiempo."),
                    ("Sacudida umbría", "Apoyo", "Onda de sombra que daña y aturde a los enemigos cercanos."),
                    ("Calcinar", "Sustituye a Saeta umbría", "Saeta de fuego vil, más fuerte contra quien lleva tu Brasa."),
                    ("Avivar", "Hechizo del camino", "Instantáneo: consume la Brasa vil y cobra de golpe el daño que quedaba."),
                    ("Lanza del abismo", "Talento final", "Lanza de caos que atraviesa los escudos; matar con ella o con Avivar te devuelve una carga."),
                ],
                "arena": "El más directo de los tres: mucho daño en poco tiempo. Cuida el maná, que se gasta rápido, y ten la Sacudida umbría a mano para quitarte de encima a quien se acerque.",
            },
            {
                "img": "brujo_agonia", "nombre": "Agonía", "lema": "Males en cadena y drenajes",
                "identidad": "Muchos males a la vez. <b>Podredumbre</b>, <b>Tormento</b> y <b>Plaga inestable</b> consumen al rival mientras la <b>Sangría vital</b> te cura. Con Energía desatada, la Podredumbre aplica también el Tormento y la Plaga sale instantánea.",
                "juego": [
                    "Pon <b>Podredumbre</b> y <b>Tormento</b> de entrada: los dos en movimiento.",
                    "<b>Plaga inestable</b> sobre el objetivo: quien la quite sufre daño y se queda mudo.",
                    "<b>Aparición</b> para dejarlo Acosado: recibe más daño.",
                    "<b>Sangría vital</b> mientras los males trabajan: tú te curas.",
                    "Remata con <b>Cosechar alma</b>: pega el cuádruple a quien tiene poca vida.",
                ],
                "hechizos": [
                    ("Tormento", "Apoyo", "Mal instantáneo largo: veinticuatro segundos de daño de sombra."),
                    ("Alarido de espanto", "Apoyo", "Los enemigos cercanos huyen espantados unos segundos."),
                    ("Aparición", "Sustituye a Saeta umbría", "Un espíritu acosa al objetivo: daño y diez por ciento más de daño recibido."),
                    ("Plaga inestable", "Hechizo del camino", "Mal que castiga a quien intente disiparlo."),
                    ("Cosechar alma", "Talento final", "Canalizas tres segundos y te curas; el cuádruple contra objetivos con poca vida."),
                ],
                "arena": "Aguanta muy bien el combate largo y se cura mientras pega. Si el rival tiene disipaciones, la Plaga inestable las castiga. Aprovecha que tus males se aplican en movimiento.",
            },
            {
                "img": "brujo_invocador", "nombre": "Invocador", "lema": "Pactos y un demonio que pega fuerte",
                "identidad": "El demonio pega tanto como tú. El <b>Lazo de sangre</b> le pasa parte del daño que recibes, el <b>Campeón abisal</b> es su versión guerrera y <b>Exaltar demonio</b> os potencia a los dos. La <b>Forma abisal</b> te convierte en demonio un rato.",
                "juego": [
                    "Invoca a tu demonio antes de la pelea y activa el <b>Lazo de sangre</b>.",
                    "Cambia a tu <b>Campeón abisal</b> en cuanto tengas el talento: es el mejor del camino.",
                    "<b>Exaltar demonio</b> en los momentos clave: tú y él hacéis más daño y él recupera vida.",
                    "<b>Forma abisal</b> para el último empujón: más daño, más armadura y más velocidad.",
                ],
                "hechizos": [
                    ("Lazo de sangre", "Apoyo", "Parte del daño que recibes lo recibe tu demonio en tu lugar."),
                    ("Invocar Campeón abisal", "Sustituye a Invocar demonio", "Llamas al demonio guerrero de tu camino."),
                    ("Exaltar demonio", "Hechizo del camino", "Tú y tu demonio hacéis más daño quince segundos; él recupera vida."),
                    ("Forma abisal", "Talento final", "Te transformas en demonio veinte segundos: más daño, armadura y velocidad."),
                ],
                "arena": "Es el camino más estable: tu demonio hace de segunda mitad del personaje y aguanta golpes por ti. Cuídalo: sin él pierdes casi todo el daño extra. Si lo matan, una carga de Energía vil te permite invocarlo otra vez al instante.",
            },
        ],
        "empezar": [
            "Consigue tu primer demonio con la misión de pacto: es lo que más cambia tu forma de pelear.",
            "Invoca a tu demonio fuera de combate: tarda seis segundos en llegar.",
            "No gastes todo el maná: en combate casi no vuelve. Usa Transfusión si te quedas sin él.",
            "Guarda una carga de Energía vil por si tu demonio muere y tienes que invocarlo en plena pelea.",
            "Pon tus males con los hechizos instantáneos y lanza los largos cuando estés quieto.",
        ],
        "pvp": [
            "<b>Contra el Guerrero:</b> todo consiste en que no llegue. Pavor y Alarido de espanto lo mandan lejos; tus males siguen trabajando mientras corre.",
            "<b>Contra el Mago:</b> el maná decide. Tus males se aplican en movimiento, así que puedes esquivar sus hechizos mientras tu daño sigue.",
            "<b>Contra el Pícaro:</b> en cuanto te ataque, usa Sacudida umbría o Alarido de espanto. Tu demonio es un buen señuelo.",
            "<b>Contra otro Brujo:</b> gana quien tenga más males puestos. Recuerda que la Plaga inestable castiga a quien la disipa.",
            "El miedo repetido dura cada vez menos: úsalo para ganar tiempo, no como remate.",
        ],
        "paraquien": "Para quien disfruta combinando males y dejando que el daño trabaje solo. Pide cuidar el maná y a tu demonio, pero tiene un juego muy completo: control, curación y un compañero fiel. Si te gusta el fuego, Devastación; si prefieres el goteo y la curación, Agonía; si lo tuyo es el demonio, Invocador.",
    },
    {
        "slug": "druida", "nombre": "Druida", "pill": "dru", "tipo": "Cambia de forma",
        "foto": "/assets/img/juego/clase-druida.webp?v=1", "fondo": "/assets/img/juego/fondo-druida.webp",
        "accion": ("/assets/img/juego/accion-druida.webp", "Un druida se transforma en oso en mitad del bosque", 1600, 900),
        "lema": "Lechuza, gato montés u oso: la forma que necesite la pelea. El bosque lo cuida y él cuida del bosque.",
        "stats": [("Recurso", "Maná y formas"), ("Armadura", "cuero"), ("Alcance", "según la forma"), ("Dificultad", "alta")],
        "papel": [
            "El Druida es la única clase que <b>cambia de forma</b>. Según la pelea, es un lanzador a distancia con forma de lechuza, un felino de sigilo y sangrados, o un oso enorme que aguanta golpes. Cada camino de talentos corresponde a una de esas tres.",
            "Cada forma tiene <b>su propia barra de hechizos</b>, y cambiar de forma te libra de ralentizaciones e inmovilizaciones. En forma natural curas y lanzas hechizos de la naturaleza; en gato juegas con Vigor y puntos de combo, y en oso con Furia. Esos recursos empiezan de cero al cambiar.",
            "Solo pueden ser druidas los elfos y los umbríos. Lleva cuero y se vale de armas ligeras.",
            "Su curación es solo un apoyo: sirve para ti y para un aliado, pero ningún talento la potencia. El Druida no es un sanador.",
        ],
        "base": [
            ("Rayo silvestre", "Hechizo principal", "Rayo del bosque con dos segundos de preparación. En forma natural o de lechuza."),
            ("Marca de luna", "Instantáneo", "La luz de luna daña al objetivo ahora y con el tiempo. Se lanza en movimiento."),
            ("Zarzas apresadoras", "Control", "Las zarzas inmovilizan al objetivo unos segundos; el daño las rompe."),
            ("Savia curativa", "Curación", "Curas a un aliado o a ti. Solo en forma natural."),
            ("Renuevo", "Curación en el tiempo", "Tú o un aliado recuperáis vida poco a poco. Solo en forma natural."),
            ("Purgar ponzoña", "Limpieza", "Quita los venenos de ti o de un aliado. Solo en forma natural."),
            ("Corteza férrea", "Defensa", "Recibes menos daño unos segundos, en cualquier forma y aunque estés aturdido."),
        ],
        "extra": {
            "titulo": "Las cinco formas",
            "texto": [
                "<b>Lechuza:</b> más armadura y probabilidad de crítico para ti y los que te rodean, solo hechizos de ataque. <b>Gato montés:</b> Vigor, puntos de combo, zarpazos rápidos y sigilo. <b>Oso:</b> mucha armadura y aguante, Furia y muchísima amenaza. <b>Ciervo:</b> corres más rápido, también en combate, solo al aire libre. <b>Nutria:</b> nadas mucho más rápido.",
                "Las formas se aprenden con misiones en el <b>Círculo de la Arboleda</b>, junto al manantial del río del bosque: primero la del oso, luego la del gato, la de la lechuza, la del ciervo y por último la de la nutria. Cada forma te trae su propia barra y sus hechizos.",
            ],
        },
        "caminos": [
            {
                "img": "druida_lechuza", "nombre": "Lechuza", "lema": "Estrellas, plumas y tormentas",
                "identidad": "El lanzador. Con forma de lechuza lanzas hechizos de luna y de estrellas: la <b>Marca de luna</b> y la <b>Plaga de avispas</b> hacen daño en el tiempo, la <b>Lanza estelar</b> pega fuerte y la <b>Tormenta del soto</b> cae sobre varios enemigos.",
                "juego": [
                    "Mantén la <b>Marca de luna</b> y la <b>Plaga de avispas</b> sobre el objetivo.",
                    "<b>Lanza estelar</b> cuando tengas unos segundos para plantarte.",
                    "<b>Galerna</b> si te alcanzan: los empuja y los frena.",
                    "<b>Zarzas apresadoras</b> para ganar distancia.",
                    "<b>Cascada de astros</b> cuando quieras dañar a todos los que te rodean.",
                ],
                "hechizos": [
                    ("Plaga de avispas", "Apoyo", "Un enjambre acosa al objetivo: daño de la naturaleza con el tiempo, en movimiento."),
                    ("Galerna", "Apoyo", "Vendaval que daña, empuja y frena."),
                    ("Lanza estelar", "Sustituye a Rayo silvestre", "Lanza de luz de estrellas: gran daño arcano."),
                    ("Tormenta del soto", "Hechizo del camino", "Canalizas una tormenta sobre el objetivo y los enemigos cercanos."),
                    ("Cascada de astros", "Talento final", "Diez segundos de estrellas sobre los enemigos cercanos; además, tus críticos alimentan dos Conjunciones."),
                ],
                "arena": "Mucho daño a distancia con males que siguen aunque te muevas. Pierdes la curación y la defensa de las otras formas, así que no dejes que te alcancen: Galerna y Zarzas son tu seguro.",
            },
            {
                "img": "druida_gato", "nombre": "Gato", "lema": "Acecho, zarpa y sangre",
                "identidad": "El felino de sigilo. Se acerca con el <b>Acecho felino</b>, abre con el <b>Salto del acecho</b>, hace sangrar al rival y remata con sus puntos de combo. El <b>Embate salvaje</b> lo lleva a su espalda.",
                "juego": [
                    "Entra en gato y activa el <b>Acecho felino</b> fuera de combate.",
                    "Abre con <b>Salto del acecho</b>: derriba y aturde tres segundos.",
                    "<b>Surco sangrante</b> y <b>Zarpa</b> para sumar puntos de combo.",
                    "Con cinco puntos, <b>Dentellada final</b> o <b>Abrir en canal</b>.",
                    "<b>Desjarretar</b> para aturdir al rival cuando intente huir.",
                ],
                "hechizos": [
                    ("Salto del acecho", "Apoyo", "Desde el Acecho felino: derribas, aturdes tres segundos y haces sangrar."),
                    ("Embate salvaje", "Apoyo", "Saltas a la espalda de un enemigo y lo frenas."),
                    ("Mordisco feroz", "Sustituye a Zarpa", "Más daño, y los sangrados le hacen más daño al objetivo."),
                    ("Desjarretar", "Hechizo del camino", "Remate que aturde más cuantos más puntos de combo gastes."),
                    ("Frenesí primigenio", "Talento final", "Te quita el miedo y tus habilidades cuestan la mitad de Vigor durante quince segundos."),
                ],
                "arena": "Muy parecido al Pícaro, con la ventaja de poder cambiar de forma para escapar. Entra en sigilo, abre con el Salto del acecho y no te quedes pegado cuando se te acaben los puntos de combo.",
            },
            {
                "img": "druida_oso", "nombre": "Oso", "lema": "Pelaje, aguante y colmillo",
                "identidad": "El que aguanta. Más armadura, más vida y mucha amenaza. El <b>Bramido sordo</b> reduce el daño de los enemigos cercanos, la <b>Acometida ursina</b> y el <b>Topetazo</b> fijan al rival, y el <b>Aguante de la bestia</b> te salva cuando la cosa se pone fea.",
                "juego": [
                    "Entra en oso y usa el <b>Bufido desafiante</b> para que un monstruo te mire a ti.",
                    "<b>Mordisco desgarrador</b> cada vez que esté listo: mucha amenaza.",
                    "<b>Barrido de garras</b> para dañar a los que tengas delante.",
                    "<b>Acometida ursina</b> para inmovilizar al rival que huye.",
                    "<b>Aguante de la bestia</b> o <b>Despertar del gran oso</b> cuando venga lo peor.",
                ],
                "hechizos": [
                    ("Topetazo", "Apoyo", "Aturde tres segundos e interrumpe el hechizo."),
                    ("Acometida ursina", "Apoyo", "Cargas contra un enemigo lejano, lo inmovilizas e interrumpes su hechizo."),
                    ("Mordisco desgarrador", "Sustituye a Zarpazo brutal", "Más daño; los sangrados le hacen más daño al objetivo."),
                    ("Aguante de la bestia", "Hechizo del camino", "Más vida máxima durante veinte segundos, en oso y en gato."),
                    ("Despertar del gran oso", "Talento final", "Te quita el miedo; durante quince segundos el Mordisco desgarrador no tiene espera."),
                ],
                "arena": "No ganarás rápido, pero cuesta mucho tumbarte. Aprovecha las Zarzas de forma natural para fijar al rival y cambia de forma si te frenan: te libra de ralentizaciones.",
            },
        ],
        "empezar": [
            "Haz las misiones del Círculo de la Arboleda lo antes posible: cada forma que aprendes cambia tu forma de jugar.",
            "Empieza en forma natural y cambia a la que necesites; vuelve a pulsar la forma para recuperar tu forma natural.",
            "Mira siempre qué barra tienes: cada forma trae la suya.",
            "Las curas funcionan solo en forma natural: cámbiate de forma cuando no te hagan falta.",
            "Cambiar de forma te libra de ralentizaciones: úsalo si te frenan.",
        ],
        "pvp": [
            "<b>Contra el Guerrero:</b> en oso aguantas, en gato lo esquivas y en lechuza lo mantienes a raya con Zarzas y Galerna.",
            "<b>Contra el Mago:</b> el gato montés es tu mejor opción: sigilo, aturdimiento y encima suyo antes de que lance.",
            "<b>Contra el Pícaro o el Cazador:</b> cambia a oso y aguanta; su control no dura para siempre.",
            "<b>Contra otro Druida:</b> gana quien cambie de forma en el momento justo. Corteza férrea te salva incluso aturdido.",
            "Cambiar de forma consume maná: no lo hagas con el rival encima si puedes evitarlo.",
        ],
        "paraquien": "Para quien disfruta eligiendo entre varias formas de pelear y no quiere atarse a una sola. Es una clase muy completa, pero pide conocer tres estilos a la vez. Si prefieres lanzar desde lejos, Lechuza; si te gusta aparecer por la espalda, Gato; si quieres aguantar, Oso.",
    },
]


def spells(items):
    out = ['<div class="fh-spells">']
    for nombre, etiqueta, desc in items:
        out.append(f'  <div class="fh-spell"><small>{etiqueta}</small><b>{nombre}</b><span>{desc}</span></div>')
    out.append("</div>")
    return "\n".join(out)


def lista(items):
    return '<ul class="rune">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def pagina_clase(c):
    otros = [o for o in CLASES if o["slug"] != c["slug"]]
    desc = f"Guía del {c['nombre']} de Forjaz: cómo se juega, sus tres caminos de talentos, hechizos clave y consejos para empezar y para la arena."
    p = [head(f"Guía del {c['nombre']} · Forjaz", desc, f"/clases/{c['slug']}/", c["foto"].split("?")[0])]
    stats = "".join(f'<span class="stat">{k}: <b>{v}</b></span>' for k, v in c["stats"])
    p.append(f"""<header class="fh-ghero" style="background-image:url({c['fondo']})">
  <div class="fh-ghero-in">
    <div class="crumbs"><a href="/">Inicio</a> · <a href="/clases/">Clases</a> · {c['nombre']}</div>
    <h1>{c['nombre']}</h1>
    <p>{c['lema']}</p>
    <div class="stats">{stats}</div>
    <div class="fh-gnav"><a class="btn small iron" href="#papel">Cómo se juega</a><a class="btn small iron" href="#caminos">Caminos</a><a class="btn small iron" href="#consejos">Consejos</a></div>
  </div>
</header>

<main>

<section class="sec" id="papel"><div class="wrap">
  <div class="sec-head reveal"><div class="eyebrow">Su papel</div><h2>Cómo se juega</h2><div class="orn"><b></b></div></div>
  <div class="class-top">
    <div class="portrait reveal"><img src="{c['foto']}" alt="{c['nombre']} de Forjaz" width="1024" height="1024"></div>
    <div class="frame parch reveal">
      {''.join(f'<p>{t}</p>' for t in c['papel'])}
    </div>
  </div>
  <div class="frame reveal" style="margin-top:26px">
    <h3>Lo que todo {c['nombre']} tiene</h3>
    <p>Estas habilidades son de la clase, elijas el camino que elijas. Se van aprendiendo al subir de nivel.</p>
    {spells(c['base'])}
  </div>""")
    if c.get("extra"):
        e = c["extra"]
        p.append(f"""  <div class="split rev reveal" style="margin-top:26px">
    <figure class="shot" data-gallery><img src="{c['accion'][0]}" alt="{c['accion'][1]}" loading="lazy" width="{c['accion'][2]}" height="{c['accion'][3]}"></figure>
    <div class="frame parch"><h3>{e['titulo']}</h3>{''.join(f'<p>{t}</p>' for t in e['texto'])}</div>
  </div>""")
    p.append("""</div></section>

<section class="sec" id="caminos"><div class="wrap">
  <div class="sec-head reveal"><div class="eyebrow">Talentos</div><h2>Sus tres caminos</h2><div class="orn"><b></b></div>
    <p>Los talentos empiezan en el nivel 5. En el nivel máximo, el 25, tienes 21 puntos: trece llegan al talento final de un camino y ocho quedan para probar los otros dos. Cada camino cambia hechizos de tu barra y añade otros nuevos.</p></div>""")
    for w in c["caminos"]:
        p.append(f"""  <article class="frame stone fh-way reveal">
    <div class="fh-way-top" style="background-image:url(/assets/img/rutas/tb_{w['img']}.webp?v=2)">
      <img src="/assets/img/rutas/te_{w['img']}.webp?v=2" alt="Emblema del camino {w['nombre']}" loading="lazy" width="92" height="92">
      <div><small>{w['lema']}</small><h3>{w['nombre']}</h3></div>
    </div>
    <div class="fh-way-body">
      <p class="lead">{w['identidad']}</p>
      <div class="fh-cols">
        <div><h4>Cómo se juega</h4>{lista(w['juego'])}</div>
        <div><h4>En la arena</h4><p>{w['arena']}</p></div>
      </div>
      <h4>Hechizos clave</h4>
      {spells(w['hechizos'])}
    </div>
  </article>""")
    quien = f'<div class="frame stone"><h3>¿Es para ti?</h3><p class="lead">{c["paraquien"]}</p></div>'
    if c.get("extra"):
        paraquien = f'<div class="reveal" style="margin-top:26px">{quien}</div>'
    else:
        a = c["accion"]
        paraquien = (f'<div class="split reveal" style="margin-top:26px">{quien}'
                     f'<figure class="shot" data-gallery><img src="{a[0]}" alt="{a[1]}" loading="lazy" width="{a[2]}" height="{a[3]}"></figure></div>')
    p.append(f"""</div></section>

<section class="sec" id="consejos"><div class="wrap">
  <div class="sec-head reveal"><div class="eyebrow">Consejos</div><h2>Para empezar y para ganar</h2><div class="orn"><b></b></div></div>
  <div class="grid g2">
    <div class="frame parch reveal"><h3>Tus primeros pasos</h3>{lista(c['empezar'])}</div>
    <div class="frame reveal"><h3>En la arena</h3>{lista(c['pvp'])}</div>
  </div>
  {paraquien}
  <p class="fh-note">El juego está en desarrollo: los nombres, efectos y cifras de las habilidades pueden cambiar con el equilibrio.</p>
  <div class="fh-gnav" style="margin-top:22px">
    {''.join(f'<a class="btn small" href="/clases/{o["slug"]}/">Guía del {o["nombre"]}</a>' for o in otros)}
    <a class="btn small iron" href="/clases/">Todas las clases</a>
  </div>
</div></section>

</main>

""")
    p.append(FOOT)
    return "\n".join(p)


def pagina_indice():
    desc = "Guías de las seis clases de Forjaz: Guerrero, Mago, Cazador, Pícaro, Brujo y Druida. Qué papel cumple cada una, sus caminos de talentos y consejos para empezar."
    p = [head("Clases y guías · Forjaz", desc, "/clases/", "/assets/img/juego/ui-razas.webp")]
    p.append("""<header class="pagehead"><div class="wrap">
  <div class="crumbs"><a href="/">Inicio</a> · Clases</div>
  <h1>Clases y guías</h1>
  <p>Seis clases, dieciocho caminos. Elige la que más se parezca a tu forma de jugar y lee su guía antes de entrar a Ellandor.</p>
</div></header>

<main>

<section class="sec"><div class="wrap">
  <div class="fh-classcards">""")
    for c in CLASES:
        ways = "".join(
            f'<figure><img src="/assets/img/rutas/te_{w["img"]}.webp?v=2" alt="" loading="lazy" width="58" height="58">{w["nombre"]}</figure>'
            for w in c["caminos"])
        p.append(f"""    <article class="frame stone fh-classcard reveal">
      <div class="portrait"><img src="{c['foto']}" alt="{c['nombre']} de Forjaz" width="1024" height="1024"></div>
      <div class="tx">
        <h3>{c['nombre']}</h3><span><span class="pill {c['pill']}">{c['tipo']}</span><span class="pill dev">Dificultad {c['stats'][3][1]}</span></span>
        <p>{c['lema']}</p>
        <div class="ways">{ways}</div>
        <a class="btn small" href="/clases/{c['slug']}/">Guía del {c['nombre']}</a>
      </div>
    </article>""")
    p.append("""  </div>

  <div class="grid g2" style="margin-top:34px">
    <div class="frame parch reveal">
      <h3>¿Cuál elijo?</h3>
      <ul class="rune">
        <li><b>Es mi primer juego de este tipo:</b> Guerrero. Aguanta mucho y es fácil de entender.</li>
        <li><b>Me gusta controlar la pelea:</b> Mago, sobre todo por el camino de Escarcha.</li>
        <li><b>Quiero un compañero y moverme mucho:</b> Cazador.</li>
        <li><b>Me gusta aparecer por la espalda:</b> Pícaro, con su sigilo, sus puntos de combo y sus venenos.</li>
        <li><b>Quiero males, fuego verde y demonios:</b> Brujo.</li>
        <li><b>Quiero cambiar de forma según la pelea:</b> Druida (solo elfos y umbríos).</li>
        <li><b>Voy a jugar en móvil:</b> las seis funcionan; el Cazador y el Guerrero son las más cómodas.</li>
        <li><b>Quiero proteger al grupo en las mazmorras:</b> Guerrero por el camino del Baluarte.</li>
      </ul>
    </div>
    <div class="frame reveal">
      <h3>Cómo funcionan los caminos</h3>
      <p>Cada clase tiene tres caminos de trece talentos. El nivel máximo es el 25 y tu personaje reparte <b>21 puntos</b>: trece para llegar al talento final de un camino y ocho para asomarte a los otros dos.</p>
      <ul class="rune">
        <li>Un camino cambia alguno de tus hechizos de serie por otro propio y añade varios nuevos.</li>
        <li>El talento final cambia las reglas de tu clase: es lo que define cómo juegas.</li>
        <li>Si no quieres pensarlo, cada camino trae un reparto recomendado.</li>
        <li>Más adelante puedes tener dos especializaciones y cambiar entre ellas.</li>
      </ul>
    </div>
  </div>
  <figure class="shot reveal" data-gallery style="margin-top:30px"><img src="/assets/img/juego/ui-razas.webp?v=1" alt="Seis razas en dos bandos y seis clases" loading="lazy" width="1600" height="900"><figcaption>Cada raza tiene sus clases: no todas pueden con todo</figcaption></figure>
</div></section>

</main>

""")
    p.append(FOOT)
    return "\n".join(p)


def main():
    out = ROOT / "clases"
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(pagina_indice(), encoding="utf-8", newline="\n")
    for c in CLASES:
        d = out / c["slug"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(pagina_clase(c), encoding="utf-8", newline="\n")
        print("ok", d)


if __name__ == "__main__":
    main()
