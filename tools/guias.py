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
<link rel="stylesheet" href="/assets/css/site.css?v=5">
</head>
<body>

{NAV}
"""


# Cada hechizo: (nombre, etiqueta, descripción). Cada camino: clave de imagen, nombre, lema,
# identidad, cómo se juega (lista), hechizos y consejo de arena.
CLASES = [
    {
        "slug": "guerrero", "nombre": "Guerrero", "pill": "war", "tipo": "Cuerpo a cuerpo",
        "foto": "/assets/img/gal/clase-guerrero.webp?v=2", "fondo": "/assets/img/gal/guerrero-claro.webp",
        "accion": ("/assets/img/gal/duelo-acero.webp", "Un guerrero carga contra un mago", 1600, 900),
        "lema": "Acero, placas y Furia. Se lanza sobre su objetivo, no lo deja escapar y lo castiga golpe a golpe.",
        "stats": [("Recurso", "Furia"), ("Armadura", "placas"), ("Alcance", "cuerpo a cuerpo"), ("Dificultad", "baja")],
        "papel": [
            "El Guerrero es la clase más directa: llega al rival, se queda pegado a él y gana a base de golpes. Lleva la armadura más pesada del juego, así que perdona los errores mejor que ninguna otra.",
            "Su recurso es la <b>Furia</b>: empieza vacía y se llena al golpear y al recibir golpes. No se guarda: se gasta en cuanto la tienes. Por eso el Guerrero es más peligroso cuanto más dura la pelea.",
            "Su punto débil es la distancia. Un rival que lo frena y se aleja le quita su daño; casi todo su juego consiste en no dejar que eso pase.",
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
                    "Cuando el rival flojee, activa <b>Sed de Guerra</b>: durante unos segundos todos tus golpes abren heridas.",
                ],
                "hechizos": [
                    ("Sed de Sangre", "Sustituye a Tajo Feroz", "Golpe rápido que además te cura una parte de tu vida."),
                    ("Desgarro", "Hechizo del camino", "Deja un daño continuo largo que ignora la armadura."),
                    ("Furia indómita", "Apoyo", "Te libra de miedo, transformación y frenos, y te hace inmune al control un momento."),
                    ("Rabia sanadora", "Apoyo", "Convierte Furia en vida: una cura al instante y otra poco a poco."),
                    ("Sed de Guerra", "Talento final", "Más daño y más velocidad durante doce segundos; todo golpe abre Herida profunda."),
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
                "identidad": "Escudo, armadura y paciencia. Hace menos daño que sus hermanos, pero recibe muchísimo menos y es quien protege al grupo en las mazmorras. En la arena gana por desgaste.",
                "juego": [
                    "Pégate al rival y usa <b>Golpe de escudo</b> cada vez que prepare un hechizo: lo corta y lo aturde.",
                    "<b>Reflejo de acero</b> antes de un hechizo grande: se lo devuelves a quien lo lanzó.",
                    "<b>Remolino de Hojas</b> para dañar y frenar a los que tengas alrededor.",
                    "<b>Muro de escudos</b> cuando el rival lo suelte todo: absorbe el golpe.",
                ],
                "hechizos": [
                    ("Golpe de escudo", "Sustituye a Tajo Feroz", "Daña, interrumpe el hechizo y aturde un instante."),
                    ("Reflejo de acero", "Apoyo", "El próximo hechizo dirigido contra ti vuelve a su dueño."),
                    ("Remolino de Hojas", "Hechizo del camino", "Daño en círculo que ralentiza."),
                    ("Muro de escudos", "Talento final", "Un escudo que absorbe daño durante diez segundos."),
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
            "<b>Contra el Cazador:</b> no persigas en línea recta. Carga, frena con Corte de Tendón y vigila el suelo: sus trampas te esperan donde vas a pisar.",
            "<b>Contra otro Guerrero:</b> gana quien mejor reparte el control. Usa Grito aterrador cuando él active su momento fuerte.",
            "El control repetido dura cada vez menos: dos aturdimientos seguidos valen menos que uno ahora y otro dentro de un rato.",
        ],
        "paraquien": "Para quien quiere entrar al combate sin rodeos y aprender el juego con una clase que aguanta. Si es tu primer personaje, es la mejor elección. Si te gusta proteger a los demás, el camino del Baluarte es el tuyo.",
    },
    {
        "slug": "mago", "nombre": "Mago", "pill": "mag", "tipo": "A distancia",
        "foto": "/assets/img/gal/clase-mago.webp?v=2", "fondo": "/assets/img/gal/mago-hechizo.webp",
        "accion": ("/assets/img/gal/duelo-fuego.webp", "Un mago lanza fuego sobre un guerrero", 1600, 900),
        "lema": "Fuego, hielo y energía arcana. Controla el combate desde lejos y lo decide con un par de hechizos bien colocados.",
        "stats": [("Recurso", "Maná"), ("Armadura", "tela"), ("Alcance", "a distancia"), ("Dificultad", "media")],
        "papel": [
            "El Mago hace mucho daño desde lejos y tiene las mejores herramientas de control: congela, transforma, corta hechizos y se teletransporta. A cambio, lleva tela: si lo alcanzan, cae rápido.",
            "Sus hechizos fuertes tienen <b>tiempo de preparación</b>: mientras los lanzas no puedes moverte, y si te mueves se cancelan. Jugar bien al Mago es saber cuándo puedes plantarte y cuándo toca correr.",
            "Su recurso es el <b>Maná</b>: empieza lleno y se gasta con cada hechizo. Un Mago sin maná no es nadie, así que no lo derroches.",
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
                    "Con dos críticos de fuego seguidos, tu siguiente Lanza es instantánea: no la desperdicies.",
                    "Si se te echan encima, <b>Onda de brasas</b> los aparta y los frena.",
                ],
                "hechizos": [
                    ("Lanza de Magma", "Sustituye a Saeta de Escarcha", "Gran proyectil de fuego con tres segundos de preparación."),
                    ("Semilla ígnea", "Hechizo del camino", "Instantánea: quema al objetivo durante doce segundos."),
                    ("Onda de brasas", "Apoyo", "Estallido que empuja y ralentiza a quien tengas cerca."),
                    ("Aliento del wyrm", "Talento final", "Cono de fuego que desorienta; además desbloquea la Lanza instantánea tras dos críticos."),
                ],
                "arena": "Tu daño no desaparece cuando el rival se esconde tras un pilar: las quemaduras siguen. Pierdes el freno de la Saeta de Escarcha, así que apóyate en Onda de brasas y Destello para mantener la distancia.",
            },
            {
                "img": "mago_arcanista", "nombre": "Arcanista", "lema": "Cada hechizo, más fuerte que el anterior",
                "identidad": "Tres teclas y un contador. Cada hechizo arcano te da una <b>Carga Arcana</b> (hasta cuatro) y cada carga hace que la <b>Descarga Arcana</b> pegue más… y cueste más maná. Si te dejan lanzar en cadena, es el daño más alto del juego.",
                "juego": [
                    "Encadena <b>Descarga Arcana</b> para subir hasta cuatro cargas.",
                    "Con cuatro cargas, suelta <b>Misiles arcanos</b>: es tu golpe final.",
                    "Si tienes que moverte, gasta las cargas con <b>Nova prismática</b>, que es instantánea.",
                    "Cuando el maná baje, busca un respiro y canaliza <b>Trance reparador</b>.",
                ],
                "hechizos": [
                    ("Descarga Arcana", "Sustituye a Esfera Ígnea", "Hechizo de dos segundos sin espera, cada vez más fuerte con tus cargas."),
                    ("Nova prismática", "Hechizo del camino", "Instantánea: gasta las cargas en un estallido."),
                    ("Trance reparador", "Apoyo", "Canalizas cuatro segundos y recuperas vida y maná. Moverte lo cancela."),
                    ("Escudo de maná", "Apoyo", "Absorbe daño a costa de tu maná."),
                    ("Misiles arcanos", "Talento final", "Cinco misiles seguidos; con cuatro cargas hacen mucho más daño."),
                ],
                "arena": "Necesitas tiempo quieto, y todos lo saben. Abre con Polimorfia para ganar esos segundos y ten el Cortahechizos listo. Vigila el maná: con cuatro cargas, cada Descarga cuesta el doble.",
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
        "paraquien": "Para quien disfruta pensando un paso por delante. Pide más atención que el Guerrero, pero recompensa cada buena decisión. Si te gusta controlar la pelea, elige Escarcha; si te gusta ver números grandes, Arcanista o Piromante.",
    },
    {
        "slug": "cazador", "nombre": "Cazador", "pill": "cza", "tipo": "Arco y mascota",
        "foto": "/assets/img/gal/clase-cazador.webp?v=2", "fondo": "/assets/img/gal/aguila-domada.webp?v=2",
        "accion": ("/assets/img/gal/establo-mascotas.webp?v=2", "El establo donde el Cazador guarda sus mascotas", 1280, 711),
        "lema": "Arco, trampas y una bestia fiel. Golpea desde lejos, nunca se queda quieto y nunca pelea solo.",
        "stats": [("Recurso", "Concentración"), ("Armadura", "mallas"), ("Alcance", "a distancia"), ("Dificultad", "media")],
        "papel": [
            "El Cazador ataca con su arco desde lejos y casi todo lo que hace puede hacerlo en movimiento. Es la clase más móvil: dispara, se aparta, frena al rival y vuelve a disparar.",
            "Su recurso es la <b>Concentración</b>: empieza llena y se recupera sola con el tiempo. No hay que guardarla, pero tampoco se puede gastar toda de golpe.",
            "Y no va solo. Al empezar su aventura <b>doma a su primera mascota</b>, que pelea a su lado, tiene su propio árbol de talentos y hasta su propio nombre.",
            "Su punto débil son las distancias cortas: tiene un punto ciego justo delante, y un enemigo pegado a él le impide disparar bien.",
        ],
        "base": [
            ("Tiro Preciso", "Disparo fuerte", "Disparo apuntado con dos segundos de preparación."),
            ("Tiro Ligero", "Disparo rápido", "Instantáneo y en movimiento: tu disparo para no parar."),
            ("Saeta Lastre", "Frenar", "Ralentiza al objetivo a la mitad."),
            ("Salto evasivo", "Escape", "Un salto hacia atrás para recuperar la distancia."),
        ],
        "extra": {
            "titulo": "Mascotas",
            "texto": [
                "Hay cuatro familias: <b>Zorro</b>, <b>Lobo</b>, <b>Águila</b> y <b>Quimera</b>. Cada una tiene sus talentos y un ataque especial. Tu primera compañera la consigues en una misión, ganándote la confianza de una bestia salvaje.",
                "En el <b>establo</b> puedes guardar hasta dos mascotas más y cambiar de compañera cuando quieras. Para domar una nueva, primero deja la tuya en el establo.",
            ],
        },
        "caminos": [
            {
                "img": "cazador_francotirador", "nombre": "Francotirador", "lema": "Quieto, lejos y certero",
                "identidad": "Puntería pura. Cuanto más lejos y más quieto estás, más daño haces. La <b>Saeta Lastre</b> marca a la presa y tu <b>Tiro Preciso</b> sobre un objetivo marcado es crítico seguro.",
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
                    ("Disparo dispersor", "Apoyo", "De cerca: desorienta al rival cuatro segundos."),
                    ("Disparo letal", "Talento final", "Remate: daño doble contra rivales con poca vida."),
                ],
                "arena": "Eres el terror de los magos: el Disparo silenciador les corta el hechizo y los deja mudos. Busca sitios desde donde puedas quedarte quieto dos segundos; cada vez que te obligan a moverte pierdes daño.",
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
                    ("Maestría del camino", "Talento final", "Tu mascota gana cuatro puntos de talento extra y más daño; su Orden de caza es crítica segura cada cierto tiempo."),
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
    <p>Tienes 21 puntos: trece llegan al talento final de un camino y ocho quedan para probar los otros dos. Cada camino cambia hechizos de tu barra y añade otros nuevos.</p></div>""")
    for w in c["caminos"]:
        p.append(f"""  <article class="frame stone fh-way reveal">
    <div class="fh-way-top" style="background-image:url(/assets/img/rutas/tb_{w['img']}.webp)">
      <img src="/assets/img/rutas/te_{w['img']}.webp" alt="Emblema del camino {w['nombre']}" loading="lazy" width="92" height="92">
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
    desc = "Guías de las clases de Forjaz: Guerrero, Mago y Cazador. Qué papel cumple cada una, sus caminos de talentos y consejos para empezar."
    p = [head("Clases y guías · Forjaz", desc, "/clases/", "/assets/img/gal/razas.webp")]
    p.append("""<header class="pagehead"><div class="wrap">
  <div class="crumbs"><a href="/">Inicio</a> · Clases</div>
  <h1>Clases y guías</h1>
  <p>Tres clases, nueve caminos. Elige la que más se parezca a tu forma de jugar y lee su guía antes de entrar a Ellandor.</p>
</div></header>

<main>

<section class="sec"><div class="wrap">
  <div class="fh-classcards">""")
    for c in CLASES:
        ways = "".join(
            f'<figure><img src="/assets/img/rutas/te_{w["img"]}.webp" alt="" loading="lazy" width="58" height="58">{w["nombre"]}</figure>'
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
        <li><b>Voy a jugar en móvil:</b> las tres funcionan; el Cazador y el Guerrero son las más cómodas.</li>
        <li><b>Quiero proteger al grupo en las mazmorras:</b> Guerrero por el camino del Baluarte.</li>
      </ul>
    </div>
    <div class="frame reveal">
      <h3>Cómo funcionan los caminos</h3>
      <p>Cada clase tiene tres caminos de trece talentos. Tu personaje reparte <b>21 puntos</b>: trece para llegar al talento final de un camino y ocho para asomarte a los otros dos.</p>
      <ul class="rune">
        <li>Un camino cambia alguno de tus hechizos de serie por otro propio y añade varios nuevos.</li>
        <li>El talento final cambia las reglas de tu clase: es lo que define cómo juegas.</li>
        <li>Si no quieres pensarlo, cada camino trae un reparto recomendado.</li>
        <li>Más adelante puedes tener dos especializaciones y cambiar entre ellas.</li>
      </ul>
    </div>
  </div>
  <figure class="shot reveal" data-gallery style="margin-top:30px"><img src="/assets/img/gal/razas.webp" alt="Las seis razas jugables, en hombre y mujer" loading="lazy" width="1600" height="863"><figcaption>Cualquier raza puede ser de cualquier clase</figcaption></figure>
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
