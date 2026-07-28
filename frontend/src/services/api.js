const API_BASE_URL =
  "http://127.0.0.1:8000";

export async function askLexiQuery(
  question
) {
  try {
    const response = await fetch(
      `${API_BASE_URL}/ask`,
      {
        method: "POST",

        headers: {
          "Content-Type":
            "application/json",
        },

        body: JSON.stringify({
          question,
        }),
      }
    );

    if (!response.ok) {
      let message =
        "LexiQuery was unable to process your question.";

      try {
        const errorData =
          await response.json();

        if (
          typeof errorData.detail ===
          "string"
        ) {
          message =
            errorData.detail;
        }
      } catch {
        // Keep fallback message.
      }

      throw new Error(message);
    }

    return await response.json();
  } catch (error) {
    if (
      error instanceof TypeError
    ) {
      throw new Error(
        "Unable to connect to the LexiQuery server. Please make sure the backend is running."
      );
    }

    throw error;
  }
}