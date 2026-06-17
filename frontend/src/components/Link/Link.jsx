import React, { useState } from "react";
import axios from "axios";
import { ClockLoader } from "react-spinners";
import "./index.css";

const Summarization = () => {
  const [link, setLink] = useState("");
  const [summarization, setSummarization] = useState("");
  const [loading, setLoading] = useState(false);
  const [copied, setCopied] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async () => {
    try {
      setLoading(true);
      setError("");
      setSummarization("");
      const response = await axios.post("/api/link-summary", { link });
      if (response.data.error) {
        setError(response.data.error);
      } else {
        setSummarization(response.data.summary);
      }
      setCopied(false);
    } catch (err) {
      setError("Request failed. Make sure backend is running.");
    } finally {
      setLoading(false);
    }
  };

  const handleCopy = () => {
    navigator.clipboard.writeText(summarization).then(() => setCopied(true));
  };

  return (
    <div className="container">
      <h1 className="header-link">YouTube <span className="blue-text">AI</span> Summary</h1>
      <div className="input-container">
        <input className="input-field" type="text" placeholder="Enter YouTube Link"
          value={link} onChange={(e) => setLink(e.target.value)} />
      </div>
      <button className="transcribe-button" onClick={handleSubmit} disabled={!link || loading}>
        {loading ? <ClockLoader loading={true} size={15} color={"#ffffff"} /> : "Summarize"}
      </button>
      {error && <p style={{ color: "red", marginTop: "10px" }}>{error}</p>}
      {summarization && (
        <div className="transcription-container">
          <div className="transcription-box">
            <h2>Summary:</h2>
            <p className="transcription-text">{summarization}</p>
          </div>
          {!copied && <button className="copy-button" onClick={handleCopy}>??</button>}
          {copied && <span className="copied-text">?</span>}
        </div>
      )}
    </div>
  );
};

export default Summarization;
