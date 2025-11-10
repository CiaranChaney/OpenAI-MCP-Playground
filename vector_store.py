from openai import OpenAI
from search import search_vector_store
from typing import Optional
import argparse
import os
import sys


client = OpenAI()
VS_NAME = "my_vector_store"


def get_or_create_vector_store(client: OpenAI, name: str):
    try:
        resp = client.vector_stores.list()
        for vs in getattr(resp, "data", []) or []:
            if getattr(vs, "name", None) == name:
                return vs
    except Exception:
        pass

    return client.vector_stores.create(name=name)


def choose_file_interactively(prompt: str = "Path to file to upload (leave blank to skip): ") -> Optional[str]:
    """Prompt the user to enter a file path and validate it."""
    try:
        path = input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        return None

    if not path:
        return None

    if not os.path.exists(path):
        print(f"File not found: {path}")
        return None

    if not os.path.isfile(path):
        print(f"Not a file: {path}")
        return None

    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Upload a file to the vector store and run a search")
    parser.add_argument("--file", "-f", help="Path to the file to upload (optional)")
    parser.add_argument("--query", "-q", help="Query to run against the vector store", default="What is the company's policy on remote work?")
    args = parser.parse_args(argv)

    vector_store = get_or_create_vector_store(client, VS_NAME)

    file_to_upload = args.file
    if not file_to_upload:
        file_to_upload = choose_file_interactively()

    if file_to_upload:
        try:
            with open(file_to_upload, "rb") as f:
                client.vector_stores.files.upload_and_poll(
                    vector_store_id=vector_store.id,
                    file=f,
                )
            print(f"Uploaded: {file_to_upload}")
        except FileNotFoundError:
            print(f"File not found: {file_to_upload} — skipping upload")
        except Exception as e:
            print(f"Failed to upload {file_to_upload}: {e}")
    else:
        print("No file provided — skipping upload")

    user_query = args.query

    answer: Optional[str] = search_vector_store(client, vector_store.id, user_query, top_k=1)

    if answer:
        print("\nTop result:\n")
        print(answer)
    else:
        print("No results found for query")


if __name__ == "__main__":
    main()
