import language_tool_python

tool = language_tool_python.LanguageTool('en-US')

while True:
    text = input("\nEnter text (type 'exit' to stop): ")

    if text.lower() == "exit":
        break

    print("\nOriginal Text:")
    print(text)

    matches = tool.check(text)

    print("\nGrammar Errors Found:")

    for match in matches:
        print("Issue:", match.message)
        print("Suggestion:", match.replacements)
        print()

    corrected_text = language_tool_python.utils.correct(text, matches)

    print("Corrected Text:")
    print(corrected_text)