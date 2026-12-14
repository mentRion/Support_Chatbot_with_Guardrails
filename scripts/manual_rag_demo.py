from app.services.rag_service import ask_question


def main():

    question = "How can I reset my password?"

    result = ask_question(question)

    print("\nQUESTION:")
    print(result["question"])

    print("\nANSWER:")
    print(result["answer"])

    print("\nSOURCES:")

    for source in result["sources"]:
        print(source)


if __name__ == "__main__":
    main()