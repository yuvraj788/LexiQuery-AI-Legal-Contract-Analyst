import {
  FileText,
  Hash,
} from "lucide-react";

function SourceCard({ source }) {
  return (
    <div className="source-card">
      <div className="source-icon">
        <FileText size={17} />
      </div>

      <div className="source-content">
        <div className="source-header">
          <span className="excerpt-label">
            Excerpt {source.excerpt}
          </span>

          <span className="source-location">
            <Hash size={11} />
            Contract {source.contract_id}
            <span>•</span>
            Chunk {source.chunk_id}
          </span>
        </div>

        <p
          className="source-name"
          title={source.contract_name}
        >
          {source.contract_name}
        </p>
      </div>
    </div>
  );
}

export default SourceCard;