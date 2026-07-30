import { useEffect, useState } from "react";
import API from "../services/api";

function Inbox() {
  const [emails, setEmails] = useState([]);

  useEffect(() => {
    fetchInbox();
  }, []);

  const fetchInbox = async () => {
    try {
      const email = localStorage.getItem("email");

      const res = await API.get(`/inbox/${email}`);

      setEmails(res.data);
    } catch (err) {
      console.log(err);
    }
  };

  const deleteEmail = async (id) => {
    try {
      const res = await API.delete(`/delete/${id}`);

      alert(res.data.status);

      fetchInbox();
    } catch (err) {
      console.log(err);
      alert("Failed to delete email");
    }
  };

  return (
    <div>
      <h2>📥 Inbox</h2>

      {emails.length === 0 ? (
        <p>No Emails Found</p>
      ) : (
        emails.map((mail) => (
          <div
            key={mail._id}
            style={{
              border: "1px solid #ddd",
              borderRadius: "10px",
              padding: "15px",
              marginBottom: "15px",
              background: "white",
              boxShadow: "0 2px 5px rgba(0,0,0,0.1)"
            }}
          >
            <h3>{mail.subject}</h3>

            <p>
              <b>From:</b> {mail.sender}
            </p>

            <p>{mail.message}</p>

            {/* Attachment */}
            {mail.attachment && (
              <div
                style={{
                  marginTop: "15px",
                  padding: "10px",
                  background: "#f3f4f6",
                  borderRadius: "6px"
                }}
              >
                📎 <b>Attachment:</b> {mail.attachment}

                <br />

                <a
                  href={`http://127.0.0.1:8000/uploads/${encodeURIComponent(
                    mail.attachment
                  )}`}
                  target="_blank"
                  rel="noopener noreferrer"
                  style={{
                    display: "inline-block",
                    marginTop: "8px",
                    color: "#2563eb",
                    textDecoration: "none"
                  }}
                >
                  📥 Open / Download Attachment
                </a>
              </div>
            )}

            <button
              onClick={() => deleteEmail(mail._id)}
              style={{
                background: "red",
                color: "white",
                border: "none",
                padding: "10px 15px",
                borderRadius: "5px",
                cursor: "pointer",
                marginTop: "10px"
              }}
            >
              🗑 Delete
            </button>
          </div>
        ))
      )}
    </div>
  );
}

export default Inbox;