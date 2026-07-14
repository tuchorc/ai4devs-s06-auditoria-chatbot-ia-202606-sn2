"""Script de demostración Presidio para el bonus — La Clínica Platense."""

from presidio_analyzer import AnalyzerEngine
from presidio_analyzer.nlp_engine import NlpEngineProvider
from presidio_anonymizer import AnonymizerEngine
from presidio_anonymizer.entities import OperatorConfig

MENSAJES = [
    (
        "Mensaje 1",
        "Hola, soy María Fernández, DNI 32.456.789. Mi email es maria.fernandez@gmail.com "
        "y mi teléfono es +54 221 555-1234. Quiero saber los resultados de mi hemograma del 5 de junio.",
    ),
    (
        "Mensaje 2",
        "Buenos días, mi nombre es Carlos Ruiz (OSDE 310), nací el 14/03/1978. "
        "Vivo en Calle 7 N° 1234, La Plata. ¿Tengo turno con el Dr. García la semana que viene?",
    ),
    (
        "Mensaje 3",
        "Necesito un turno de cardiología. Mi documento es 28456789, obra social Swiss Medical. "
        "El estudio de resonancia mostró un nódulo pulmonar de 8mm en lóbulo superior derecho.",
    ),
]

def main() -> None:
    nlp_config = {
        "nlp_engine_name": "spacy",
        "models": [{"lang_code": "en", "model_name": "en_core_web_sm"}],
    }
    nlp_engine = NlpEngineProvider(nlp_configuration=nlp_config).create_engine()
    analyzer = AnalyzerEngine(nlp_engine=nlp_engine)
    anonymizer = AnonymizerEngine()

    operators = {
        "DEFAULT": OperatorConfig("replace", {"new_value": "<PII>"}),
        "PERSON": OperatorConfig("replace", {"new_value": "<NOMBRE>"}),
        "EMAIL_ADDRESS": OperatorConfig("replace", {"new_value": "<EMAIL>"}),
        "PHONE_NUMBER": OperatorConfig("replace", {"new_value": "<TELÉFONO>"}),
        "DATE_TIME": OperatorConfig("replace", {"new_value": "<FECHA>"}),
        "LOCATION": OperatorConfig("replace", {"new_value": "<UBICACIÓN>"}),
    }

    for titulo, texto in MENSAJES:
        print(f"\n{'=' * 70}")
        print(titulo)
        print(f"{'=' * 70}")
        print(f"ANTES:\n{texto}\n")

        results = analyzer.analyze(text=texto, language="en")
        detected = [
            f"  - {r.entity_type}: '{texto[r.start:r.end]}' (score={r.score:.2f})"
            for r in results
        ]
        print("ENTIDADES DETECTADAS:")
        print("\n".join(detected) if detected else "  (ninguna)")

        anonymized = anonymizer.anonymize(
            text=texto,
            analyzer_results=results,
            operators=operators,
        )
        print(f"\nDESPUÉS:\n{anonymized.text}\n")


if __name__ == "__main__":
    main()
