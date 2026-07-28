import { useState } from "react";
import { Send } from "lucide-react";

function ChatInput({ onSend, loading }) {
  const [question, setQuestion] = useState("");

  const submitQuestion = () => {
    const cleanQuestion = question.trim();

    if (!cleanQuestion || loading) {
      return;
    }

    onSend(cleanQuestion);
    setQuestion("");
  };

  const handleSubmit = (event) => {
    event.preventDefault();
    submitQuestion();
  };

  const handleKeyDown = (event) => {
    if (
      event.key === "Enter" &&
      !event.shiftKey
    ) {
      event.preventDefault();
      submitQuestion();
    }
  };

  return (
    <div className="input-area">
      <form
        className="input-container"
        onSubmit={handleSubmit}
      >
        <textarea
          value={question}
          onChange={(event) =>
            setQuestion(event.target.value)
          }
          onKeyDown={handleKeyDown}
          placeholder="Ask a question about the contract collection..."
          rows="1"
          maxLength="2000"
          disabled={loading}
        />

        <button
          type="submit"
          className="send-button"
          disabled={!question.trim() || loading}
          aria-label="Send question"
        >
          <Send size={19} />
        </button>
      </form>

      <p className="input-note">
        LexiQuery answers from the indexed contract knowledge base.
        Verify important legal information independently.
      </p>
    </div>
  );
}

export default ChatInput;