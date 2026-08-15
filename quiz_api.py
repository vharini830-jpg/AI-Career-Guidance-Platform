import requests


def get_aptitude_questions():

    url = "https://opentdb.com/api.php"

    params = {
        "amount": 10,
        "type": "multiple"
    }

    try:

        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        if response.status_code != 200:
            return []

        data = response.json()

        if data.get("response_code") != 0:
            return []

        questions = []

        for item in data["results"]:

            options = item["incorrect_answers"] + [
                item["correct_answer"]
            ]

            questions.append({
                "question": item["question"],
                "answers": options,
                "correct_answer": item["correct_answer"]
            })

        return questions

    except Exception:
        return []