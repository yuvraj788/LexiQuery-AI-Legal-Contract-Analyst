import { useState } from "react";

import Header from "./components/Header";
import WelcomeScreen from "./components/WelcomeScreen";
import ChatWindow from "./components/ChatWindow";
import ChatInput from "./components/ChatInput";

import {
  askLexiQuery,
} from "./services/api";

import "./App.css";

function App() {
  const [messages, setMessages] =
    useState([]);

  const [loading, setLoading] =
    useState(false);

  const handleSend = async (
    question
  ) => {
    if (loading) {
      return;
    }

    const userMessage = {
      id: `${Date.now()}-user`,
      role: "user",
      content: question,
      sources: [],
    };

    setMessages((previous) => [
      ...previous,
      userMessage,
    ]);

    setLoading(true);

    try {
      const data =
        await askLexiQuery(question);

      const assistantMessage = {
        id: `${Date.now()}-assistant`,
        role: "assistant",
        content:
          data.answer ||
          "No answer was returned.",
        sources:
          data.sources || [],
      };

      setMessages((previous) => [
        ...previous,
        assistantMessage,
      ]);
    } catch (error) {
      const assistantMessage = {
        id: `${Date.now()}-error`,
        role: "assistant",
        content:
          error.message ||
          "LexiQuery could not process your request. Please try again.",
        sources: [],
        error: true,
      };

      setMessages((previous) => [
        ...previous,
        assistantMessage,
      ]);
    } finally {
      setLoading(false);
    }
  };

  const handleNewChat = () => {
    if (loading) {
      return;
    }

    setMessages([]);
  };

  const hasMessages =
    messages.length > 0;

  return (
    <div className="app">
      <Header
        onNewChat={handleNewChat}
        hasMessages={hasMessages}
      />

      <div className="main-content">
        {!hasMessages &&
        !loading ? (
          <WelcomeScreen
            onSuggestionClick={
              handleSend
            }
          />
        ) : (
          <ChatWindow
            messages={messages}
            loading={loading}
          />
        )}
      </div>

      <ChatInput
        onSend={handleSend}
        loading={loading}
      />
    </div>
  );
}

export default App;