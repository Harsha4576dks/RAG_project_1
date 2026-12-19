
import { useState } from "react";
import { askQuestion } from "../services/api";

function Chat() {

    const [question, setQuestion] = useState("");
    const [answer, setAnswer] = useState("");
    const [sources, setSources] = useState([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");


    const handleSubmit = async (e) => {
        e.preventDefault();

        if (!question.trim()) {
            setError("Please enter a question.");
            return;
        }

        setLoading(true);
        setError("");
        setAnswer("");
        setSources([]);

        try {

            const result = await askQuestion(question);

            setAnswer(result.answer);

            setSources(result.sources || []);

        } catch (err) {

            setError(
                err.response?.data?.detail ||
                "Unable to get an answer. Please try again."
            );

        } finally {

            setLoading(false);

        }
    };

    return (

        <div className="chat-container">

            <h1>PDF RAG Assistant</h1>

            <p>
                Ask questions about your uploaded PDF documents.
            </p>

            <form onSubmit={handleSubmit}>

                <input
                    type="text"
                    value={question}
                    onChange={(e) => setQuestion(e.target.value)}
                    placeholder="Ask a question..."
                />

                <button type="submit" disabled={loading}>
                    {loading ? "Thinking..." : "Ask"}
                </button>

            </form>

            {error && (
                <p className="error">{error}</p>
            )}

            {loading && (
                <p>Searching documents and generating an answer...</p>
            )}

            {answer && (

                <div className="answer-section">

                    <h2>Answer</h2>

                    <p>{answer}</p>

                    <h3>Sources</h3>

                    {sources.map((source) => (

                        <div
                            key={source.chunk_id}
                            className="source-card"
                        >

                            <p>
                                <strong>{source.citation}</strong>
                            </p>

                            <p>
                                File: {source.source}
                            </p>

                            <p>
                                Page: {source.page_number}
                            </p>

                            <p>
                                {source.text}
                            </p>

                        </div>

                    ))}

                </div>

            )}

        </div>

    );

}

export default Chat;