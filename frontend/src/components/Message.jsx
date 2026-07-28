import { Bot, User, BookOpen } from "lucide-react";
import SourceCard from "./SourceCard";

function Message({ message }) {
  const isUser = message.role === "user";

  return (
    <div
      className={`message-row ${
        isUser ? "user-row" : "assistant-row"
      }`}
    >
      <div
        className={`avatar ${
          isUser ? "user-avatar" : "assistant-avatar"
        }`}
      >
        {isUser ? (
          <User size={18} />
        ) : (
          <Bot size={18} />
        )}
      </div>

      <div className="message-content">
        <div className="message-author">
          {isUser ? "You" : "LexiQuery"}
        </div>

        <div
          className={`message-bubble ${
            isUser ? "user-message" : "assistant-message"
          }`}
        >
          <div className="message-text">
            {message.content}
          </div>
        </div>

        {!isUser &&
          message.sources &&
          message.sources.length > 0 && (
            <div className="sources-section">
              <div className="sources-heading">
                <BookOpen size={16} />
                <span>
                  Sources ({message.sources.length})
                </span>
              </div>

              <div className="sources-list">
                {message.sources.map((source) => (
                  <SourceCard
                    key={`${source.excerpt}-${source.chunk_id}`}
                    source={source}
                  />
                ))}
              </div>
            </div>
          )}
      </div>
    </div>
  );
}

export default Message;