from google import genai


def main() -> None:
    """Run the example decision classification request."""
    client = genai.Client(http_options={"api_version": "v1beta"})

    result = client.decisions.create(
        model="gemini-decision-2",
        # input="La taza azul que pedí el lunes llegó agrietada y una semana después de lo esperado.",
        input="La taza azul que pedí el lunes llegó.",
        questions={
            "is_damaged": {
                "type": "noul",  # pregunta de sí/no
                "instructions": "¿Llegó dañado el artículo?",
            },
            "is_late": {
                "type": "noul",  # pregunta de sí/no
                "instructions": "¿Llegó el pedido tarde?",
            },
            "queue": {
                "type": "choice",  # selección única (2 a 255 opciones)
                "instructions": "¿A qué cola debe ir este mensaje?",
                "criteria": {
                    "billing": "Preguntas sobre pagos, facturas o reembolsos.",
                    "replacements": "Artículos dañados, faltantes o incorrectos.",
                    "general": "Consultas de producto o cambios en la cuenta.",
                },
            },
        },
    )

    if result.answers is None:
        raise RuntimeError("La API no devolvió respuestas.")

    damaged = result.answers["is_damaged"]
    late = result.answers["is_late"]
    queue = result.answers["queue"]

    if damaged.type != "noul":
        raise TypeError(f"Expected noul answer for 'is_damaged', got {damaged.type!r}")
    if queue.type != "choice":
        raise TypeError(f"Expected choice answer for 'queue', got {queue.type!r}")

    print(f"P(damaged)={damaged.noul:.2f} confidence={damaged.confidence:.2f}")
    print(f"P(late)={late.noul:.2f} confidence={late.confidence:.2f}")
    print(f"queue={queue.choice}")


if __name__ == "__main__":
    main()
