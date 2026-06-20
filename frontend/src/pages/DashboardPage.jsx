import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { apiClient } from "../api/client";

function DashboardPage() {
  const navigate = useNavigate();
  const [user, setUser] = useState(null);

  const logout = () => {
    localStorage.removeItem("accessToken");
    navigate("/login");
  };

  useEffect(() => {
    const fetchUser = async () => {
      try {
        const response = await apiClient.get("/users/me");
        setUser(response.data);
      } catch (error) {
        localStorage.removeItem("accessToken");
        navigate("/login");
      }
    };

    fetchUser();
  }, [navigate]);

  return (
    <main className="dashboard-container">
      <section className="dashboard-header">
        <div>
          <p className="badge">Protected Dashboard</p>
          <h1>Health Insights Dashboard</h1>
          <p>Dashboard loaded successfully</p>
        </div>

        <button onClick={logout}>Logout</button>
      </section>

      {user && (
        <section className="profile-card">
          <h2>Logged-in User</h2>
          <p><strong>Name:</strong> {user.name}</p>
          <p><strong>Email:</strong> {user.email}</p>
        </section>
      )}

      <section className="dashboard-grid">
        <div>
          <h3>Health Logs</h3>
          <p>Upcoming: symptom, sleep, food, lifestyle, medication, and activity forms.</p>
        </div>

        <div>
          <h3>Analytics</h3>
          <p>Upcoming: symptom frequency and lifestyle pattern charts.</p>
        </div>

        <div>
          <h3>ML Prediction</h3>
          <p>Upcoming: symptom risk prediction form.</p>
        </div>
      </section>
    </main>
  );
}

export default DashboardPage;
