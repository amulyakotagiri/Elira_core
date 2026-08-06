from intent.intent_detector import IntentDetector

detector = IntentDetector()

print(detector.detect("Brainstorm a fantasy story"))
print(detector.detect("Write chapter one"))
print(detector.detect("Edit this paragraph"))
print(detector.detect("Research medieval castles"))
print(detector.detect("Create documentation"))
print(detector.detect("Hello ELIRA"))