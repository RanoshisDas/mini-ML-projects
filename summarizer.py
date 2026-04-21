from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer

while True:
    text = input("\nEnter text (type 'exit' to stop): ")

    if text.lower() == "exit":
        break

    # minimum words reduced
    if len(text.split()) < 15:
        print("Please enter at least 15 words.")
        continue

    parser = PlaintextParser.from_string(text, Tokenizer("english"))
    summarizer = LsaSummarizer()

    print("\nSummary:\n")

    for sentence in summarizer(parser.document, 3):
        print(sentence)