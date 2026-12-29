
import os
import requests

from openai import OpenAI


# Initialize Hack Club AI
hackclub = OpenAI(
    api_key=os.environ["HACK_CLUB_AI_API_KEY"],
    base_url="https://ai.hackclub.com/proxy/v1",
)


def search_web(query):
    response = requests.get(
        "https://search.hackclub.com/res/v1/web/search",
        params={
            "q": query,
            "count": 5,
        },
        headers={
            "Authorization": (
                f"Bearer {os.environ['HACK_CLUB_SEARCH_API_KEY']}"
            ),
        },
        timeout=30,
    )

    response.raise_for_status()
    return response.json()


def ask_with_search(question):
    # 1. Search the web
    search_results = search_web(question)

    # 2. Format search results
    results = search_results.get("web", {}).get("results", [])

    context = "\n\n".join(
        f"[{result.get('title', 'Untitled')}]"
        f"({result.get('url', '')})\n"
        f"{result.get('description', '')}"
        for result in results
    )

    # 3. Ask AI with search context
    response = hackclub.chat.completions.create(
        model="qwen/qwen3-32b",
        messages=[
            {
                "role": "system",
                "content": f"""You are a helpful assistant.
Use the following web search results to answer questions accurately.
Cite sources using Markdown links.

Web search results:
{context or 'No search results found.'}
""",
            },
            {
                "role": "user",
                "content": question,
            },
        ],
    )

    return response.choices[0].message.content


# Example usage
if __name__ == "__main__":
    answer = ask_with_search(
        "What's happening at Hack Club right now?"
    )

    print(answer)
