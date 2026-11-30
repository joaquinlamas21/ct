
import random
import unicodedata

nombre = "juancholon"

def normalizar(texto):
    texto = texto.lower().strip()
    texto = unicodedata.normalize('NFD', texto)
    return ''.join(c for c in texto if unicodedata.category(c) != 'Mn')


def estado_inicial():
    return {"conversacion": []}


def responder(mensaje, estado):

    pregunta = normalizar(mensaje)

    conversacion = estado.setdefault("conversacion", [])
    anterior = conversacion[-1] if conversacion else None

    conversacion.append(mensaje.strip())

    if pregunta == "salir":
        return "¡Hasta luego! Volve cuando quieras.", estado

    elif "hola" in pregunta or "buenas" in pregunta:
        return "¡Holaaa! ¿Como va todo?", estado

    elif "como estas" in pregunta:
        return "Todo tranquilo por aca. ¿Y vos?", estado

    elif "que haces" in pregunta:
        return "Informandome sobre lo que pasa. ¿Que necesitas saber?", estado

    elif "feriado" in pregunta or "vacaciones" in pregunta:
        return "¡Se viene el descanso! Podes consultar el calendario de feriados y vacaciones.", estado

    elif "joda" in pregunta or "fiesta" in pregunta:
        return "¡Hay que salir un poco! ¿Buscas fiestas, boliches o eventos?", estado

    elif "chisme" in pregunta or "chismes" in pregunta:
        return "¡Llegaste a la seccion de chismes! ¿Querés saber sobre famosos, influencers o redes sociales?", estado

    elif "amor" in pregunta or "novia" in pregunta or "novio" in pregunta:
        return "El amor siempre tiene algo para contar. ¿Tenes alguna novedad?", estado

    elif "musica" in pregunta or "cancion" in pregunta:
        return "¿Que escuchas ultimamente? Puedo hablarte sobre artistas, canciones y nuevos lanzamientos.", estado

    elif "pelicula" in pregunta or "serie" in pregunta or "anime" in pregunta:
        return "¡Momento de buscar algo para mirar! ¿Que genero te gusta?", estado

    elif "deporte" in pregunta or "futbol" in pregunta:
        return "¡El deporte nunca falta! ¿Queres hablar de futbol, basquet u otro deporte?", estado

    elif "escuela" in pregunta or "colegio" in pregunta:
        return "¿Como va la escuela? ¿Muchos examenes o todo tranquilo?", estado

    elif "examen" in pregunta or "prueba" in pregunta:
        return "¡A estudiar! Todavia estas a tiempo de prepararte.", estado

    elif "redes sociales" in pregunta or "instagram" in pregunta or "tiktok" in pregunta:
        return "Las redes siempre tienen algo nuevo. ¿Viste alguna tendencia interesante?", estado

    elif "moda" in pregunta or "ropa" in pregunta:
        return "¿Buscas nuevas tendencias o queres ideas para mejorar tu estilo?", estado

    elif "comida" in pregunta or "hambre" in pregunta:
        return "¡Nunca viene mal algo rico! ¿Sos mas de hamburguesas, pizza o empanadas?", estado

    elif "trabajo" in pregunta or "dinero" in pregunta:
        return "Hablemos de oportunidades, emprendimientos y formas de ganar experiencia.", estado

    elif "noticia" in pregunta or "paso hoy" in pregunta:
        return "¡Tenemos mucho para descubrir! ¿Buscas noticias nacionales, internacionales o locales?", estado

    elif "evento" in pregunta or "que hay" in pregunta:
        return "Podes consultar los proximos eventos, recitales y actividades de tu ciudad.", estado

    elif "que hablamos antes" in pregunta:
        if anterior:
            return "Antes me preguntaste: " + anterior, estado
        else:
            return "Todavia no hemos hablado mucho.", estado

    elif "gracias" in pregunta:
        return "¡De nada! Para eso estoy.", estado

    elif "aburrido" in pregunta:
        return "¿Que tal si buscamos una pelicula, musica o algun plan para hacer?", estado

    elif "juego" in pregunta or "videojuego" in pregunta:
        return "¿Sos de jugar en PC, consola o celular?", estado

    else:
        respuestas = [
            "Interesante, contame mas.",
            "No tengo esa informacion todavia.",
            "¿Podes explicarme un poco mejor?",
            "Buena pregunta, voy a intentar ayudarte.",
            "No se mucho sobre eso, pero podemos hablarlo.",
            "¡Esa no la tenia! ¿Que mas me podes contar?",
            "Puede ser, ¿y vos que pensas?",
            "No tengo una respuesta para eso, pero podemos seguir hablando."
        ]

        return random.choice(respuestas), estado


if __name__ == '__main__':
    est = estado_inicial()

    print(responder('hola', est)[0])
    print(responder('quien sos', est)[0])
    print(responder('xyz', est)[0])
