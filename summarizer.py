def summarize(results):

    if isinstance(results, str):
        return results

    if isinstance(results, list):

        if len(results) > 0:

            if isinstance(results[0], dict):

                return results[0]["content"]

            return str(results[0])

    if isinstance(results, dict):

        important = []

        keys = [

            "current_user_url",

            "repository_url",

            "rate_limit_url"

        ]

        for key in keys:

            if key in results:

                important.append(

                    f"{key}: {results[key]}"

                )

        return "\n".join(important)

    return str(results)