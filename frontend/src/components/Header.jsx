import {
  Scale,
  Plus,
  Database,
} from "lucide-react";

function Header({ onNewChat, hasMessages }) {
  return (
    <header className="header">
      <div className="brand">
        <div className="brand-icon">
          <Scale size={23} strokeWidth={1.9} />
        </div>

        <div className="brand-text">
          <h1>LexiQuery</h1>
          <span>Contract Intelligence</span>
        </div>
      </div>

      <div className="header-actions">
        {hasMessages && (
          <button
            className="new-chat-button"
            onClick={onNewChat}
          >
            <Plus size={16} />
            <span>New Chat</span>
          </button>
        )}

        <div className="status">
          <Database size={14} />

          <span className="status-dot" />

          Knowledge Base Ready
        </div>
      </div>
    </header>
  );
}

export default Header;