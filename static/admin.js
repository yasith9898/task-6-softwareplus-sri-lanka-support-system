document.getElementById("login-form").onsubmit = async (e) => {
    e.preventDefault();
    const form = new FormData(e.target);
    const res = await fetch('/admin/login', { method: 'POST', body: form });
    if (res.redirected) {
        window.location = res.url;
    } else {
        loadDashboard();
    }
};

async function loadDashboard() {
    const dashEl = document.getElementById("dashboard");
    try {
        const r = await fetch('/api/admin/insights');
        if (r.status === 401) {
            document.getElementById("login-box").style.display = "block";
            dashEl.style.display = "none";
            return;
        }
        const data = await r.json();
        document.getElementById("login-box").style.display = "none";
        dashEl.style.display = "block";

        // Age Distribution Chart
        new Chart(document.getElementById("ageChart"), {
            type: 'bar',
            data: {
                labels: Object.keys(data.age_groups),
                datasets: [{
                    label: "Users by Age",
                    data: Object.values(data.age_groups),
                    backgroundColor: 'rgba(59, 130, 246, 0.7)',
                    borderColor: 'rgba(59, 130, 246, 1)',
                    borderWidth: 2
                }]
            },
            options: { responsive: true, plugins: { legend: { display: false } } }
        });

        // Jobs Chart
        new Chart(document.getElementById("jobChart"), {
            type: 'pie',
            data: {
                labels: Object.keys(data.jobs),
                datasets: [{
                    label: "Jobs",
                    data: Object.values(data.jobs),
                    backgroundColor: ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6', '#ec4899']
                }]
            },
            options: { responsive: true }
        });

        // Services Chart
        new Chart(document.getElementById("serviceChart"), {
            type: 'doughnut',
            data: {
                labels: Object.keys(data.services).slice(0, 10),
                datasets: [{
                    label: "Services",
                    data: Object.values(data.services).slice(0, 10),
                    backgroundColor: ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6', '#ec4899', '#06b6d4', '#84cc16']
                }]
            },
            options: { responsive: true }
        });

        // Questions Chart
        new Chart(document.getElementById("questionChart"), {
            type: 'bar',
            data: {
                labels: Object.keys(data.questions).slice(0, 10),
                datasets: [{
                    label: "Top Questions",
                    data: Object.values(data.questions).slice(0, 10),
                    backgroundColor: 'rgba(16, 185, 129, 0.7)',
                    borderColor: 'rgba(16, 185, 129, 1)',
                    borderWidth: 2
                }]
            },
            options: { responsive: true, plugins: { legend: { display: false } } }
        });

        // Premium suggestions
        const pl = document.getElementById("premiumList");
        if (data.premium_suggestions.length) {
            pl.innerHTML = data.premium_suggestions.map(p =>
                `<div class="premium-item"><strong>User:</strong> ${p.user || 'Anonymous'} | <strong>Question:</strong> ${p.question} | <strong>Count:</strong> ${p.count}</div>`
            ).join("");
        } else {
            pl.innerHTML = "<div style='padding:12px; color:#64748b;'>No premium suggestions yet</div>";
        }

        // Engagements table
        const res = await fetch('/api/admin/engagements');
        const items = await res.json();
        const tbody = document.querySelector("#engTable tbody");
        tbody.innerHTML = "";
        items.forEach(it => {
            const row = `<tr>
                <td>${it.age || "-"}</td>
                <td>${it.job || "-"}</td>
                <td>${(it.desires || []).join(", ") || "-"}</td>
                <td>${it.question_clicked || "-"}</td>
                <td>${it.service || "-"}</td>
                <td>${it.timestamp || "-"}</td>
            </tr>`;
            tbody.insertAdjacentHTML('beforeend', row);
        });
    } catch (err) {
        console.error(err);
        alert("Error loading dashboard. Please try again.");
    }
}

document.getElementById("logoutBtn")?.addEventListener('click', async () => {
    await fetch('/api/admin/logout', { method: 'POST' });
    window.location = "/admin";
});

document.getElementById("exportCsv")?.addEventListener('click', () => {
    window.location = '/api/admin/export_csv';
});

window.onload = loadDashboard;
