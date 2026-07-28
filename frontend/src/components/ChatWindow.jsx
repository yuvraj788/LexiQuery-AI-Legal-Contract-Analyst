import {
  useEffect,
  useRef,
} from "react";

import {
  Bot,
  Search,
} from "lucide-react";

import Message from "./Message";

function ChatWindow({
  messages,
  loading,
}) {
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages, loading]);

  return (
    <main className="chat-window">
      <div className="chat-container">
        {messages.map((message) => (
          <Message
            key={message.id}
            message={message}
          />
        ))}

        {loading && (
          <div className="message-row assistant-row">
            <div className="avatar assistant-avatar">
              <Bot size={17} />
            </div>

            <div className="message-content">
              <div className="message-header">
                <span className="message-author">
                  LexiQuery
                </span>
              </div>

              <div className="thinking">
                <div className="thinking-icon">
                  <Search size={16} />
                </div>

                <div className="thinking-content">
                  <span>
                    Searching contract knowledge base
                  </span>

                  <small>
                    Retrieving relevant legal excerpts...
                  </small>
                </div>

                <div className="typing-dots">
                  <span />
                  <span />
                  <span />
                </div>
              </div>
            </div>
          </div>
        )}

        <div ref={bottomRef} />
      </div>
    </main>
  );
}

export default ChatWindow;