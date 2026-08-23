import os
import chromadb


RUNBOOK_DIRECTORY = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "data",
    "runbooks"
)

CHROMA_DIRECTORY = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "data",
    "chroma_db"
)


def get_collection():
    """
    Create or load the CloudOps runbook collection.
    """

    client = chromadb.PersistentClient(
        path=CHROMA_DIRECTORY
    )

    collection = client.get_or_create_collection(
        name="cloudops_runbooks"
    )

    return collection


def load_runbooks():
    """
    Read all Markdown runbooks from the runbook directory.
    """

    documents = []
    ids = []
    metadatas = []

    for filename in os.listdir(RUNBOOK_DIRECTORY):

        if not filename.endswith(".md"):
            continue

        filepath = os.path.join(
            RUNBOOK_DIRECTORY,
            filename
        )

        with open(
            filepath,
            "r",
            encoding="utf-8"
        ) as file:

            content = file.read()

        documents.append(content)

        ids.append(
            filename.replace(".md", "")
        )

        metadatas.append({
            "filename": filename
        })

    return documents, ids, metadatas


def build_knowledge_base():
    """
    Load runbooks into ChromaDB.
    """

    collection = get_collection()

    documents, ids, metadatas = load_runbooks()

    if not documents:
        print("No runbooks found.")
        return

    collection.upsert(
        documents=documents,
        ids=ids,
        metadatas=metadatas
    )

    print(
        f"Loaded {len(documents)} runbooks into ChromaDB."
    )


def search_runbooks(query: str, number_of_results: int = 1):
    """
    Search the runbook knowledge base.
    """

    collection = get_collection()

    results = collection.query(
        query_texts=[query],
        n_results=number_of_results
    )

    return results


if __name__ == "__main__":

    build_knowledge_base()

    print("\nTesting knowledge search...\n")

    results = search_runbooks(
        "Production VM has CPU utilization above 90%"
    )

    for i, document in enumerate(
        results["documents"][0]
    ):

        print("=" * 60)

        print(
            "Matched Runbook:",
            results["metadatas"][0][i]["filename"]
        )

        print()

        print(document[:500])