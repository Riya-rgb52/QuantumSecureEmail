import { useState } from "react";
import API from "../services/api";

function Compose() {
  const [receiver, setReceiver] = useState("");
  const [subject, setSubject] = useState("");
  const [message, setMessage] = useState("");
  const [file, setFile] = useState(null);

  const sendEmail = async () => {
    try {
      const sender = localStorage.getItem("email");

      if (!sender) {
        alert("Please login again.");
        return;
      }

      const formData = new FormData();

      formData.append("sender", sender);
      formData.append("receiver", receiver);
      formData.append("subject", subject);
      formData.append("message", message);

      if (file) {
        formData.append("attachment", file);
      }

      const res = await API.post("/compose", formData, {
        headers: {
          "Content-Type": "multipart/form-data",
        },
      });

      alert(res.data.status);

      setReceiver("");
      setSubject("");
      setMessage("");
      setFile(null);

    } catch (err) {
      console.log(err);

      if (err.response) {
        alert(JSON.stringify(err.response.data));
      } else {
        alert("Failed to send email");
      }
    }
  };
    return (
    <div
      style={{
        maxWidth: "700px",
        margin: "30px auto",
        background: "#fff",
        padding: "25px",
        borderRadius: "10px",
        boxShadow: "0 0 10px rgba(0,0,0,0.2)",
      }}
    >
      <h2>📧 Compose Email</h2>

      <input
        type="email"
        placeholder="Receiver Email"
        value={receiver}
        onChange={(e) => setReceiver(e.target.value)}
        style={{
          width: "100%",
          padding: "10px",
          marginBottom: "15px",
        }}
      />

      <input
        type="text"
        placeholder="Subject"
        value={subject}
        onChange={(e) => setSubject(e.target.value)}
        style={{
          width: "100%",
          padding: "10px",
          marginBottom: "15px",
        }}
      />

      <textarea
        rows={8}
        placeholder="Write your message..."
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        style={{
          width: "100%",
          padding: "10px",
          marginBottom: "15px",
        }}
      />

      <input
        type="file"
        onChange={(e) => setFile(e.target.files[0])}
        style={{ marginBottom: "15px" }}
      />

      {file && (
        <p>
          📎 <b>Selected File:</b> {file.name}
        </p>
      )}

      <button
        onClick={sendEmail}
        style={{
          width: "100%",
          padding: "12px",
          background: "#2563eb",
          color: "white",
          border: "none",
          borderRadius: "5px",
          cursor: "pointer",
          fontSize: "16px",
        }}
      >
        📤 Send Email
      </button>
    </div>
  );
}

export default Compose;