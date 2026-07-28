import {
  Scale,
  ShieldCheck,
  FileSignature,
  Gavel,
  BriefcaseBusiness,
  ArrowUpRight,
} from "lucide-react";

const suggestions = [
  {
    icon: ShieldCheck,
    title: "Confidentiality",
    question: "How long do confidentiality obligations last?",
  },
  {
    icon: FileSignature,
    title: "Termination",
    question:
      "What are the conditions that allow a party to terminate the agreement early?",
  },
  {
    icon: Gavel,
    title: "Governing Law",
    question:
      "Which jurisdictions are explicitly stated as the governing law?",
  },
  {
    icon: BriefcaseBusiness,
    title: "Non-Compete",
    question:
      "What specific non-compete durations are stated in the contracts?",
  },
];

function WelcomeScreen({ onSuggestionClick }) {
  return (
    <div className="welcome-screen">
      <div className="welcome-logo">
        <Scale size={31} strokeWidth={1.8} />
      </div>

      <div className="welcome-badge">
        CONTRACT INTELLIGENCE
      </div>

      <h2>
        Ask your contracts.
        <br />
        <span>Get grounded answers.</span>
      </h2>

      <p className="welcome-description">
        LexiQuery searches across the indexed legal contract
        collection and generates answers grounded in retrieved
        contract excerpts.
      </p>

      <div className="suggestion-grid">
        {suggestions.map((item) => {
          const Icon = item.icon;

          return (
            <button
              key={item.title}
              className="suggestion-card"
              onClick={() =>
                onSuggestionClick(item.question)
              }
            >
              <div className="suggestion-top">
                <div className="suggestion-icon">
                  <Icon size={19} />
                </div>

                <ArrowUpRight
                  size={17}
                  className="suggestion-arrow"
                />
              </div>

              <div className="suggestion-title">
                {item.title}
              </div>

              <div className="suggestion-question">
                {item.question}
              </div>
            </button>
          );
        })}
      </div>

      <div className="knowledge-info">
        <span className="knowledge-number">
          509
        </span>

        <span>Contracts</span>

        <div className="knowledge-divider" />

        <span className="knowledge-number">
          38,471
        </span>

        <span>Indexed Chunks</span>
      </div>
    </div>
  );
}

export default WelcomeScreen;