const state = {
  tasks: [],
  editingId: null,
};

const taskForm = document.getElementById("taskForm");
const tasksList = document.getElementById("tasksList");
const filterStatus = document.getElementById("filterStatus");
const filterPriority = document.getElementById("filterPriority");
const cancelEditBtn = document.getElementById("cancelEditBtn");
const newTaskBtn = document.getElementById("newTaskBtn");
const taskIdInput = document.getElementById("taskId");

function resetForm() {
  taskForm.reset();
  taskIdInput.value = "";
  state.editingId = null;
  cancelEditBtn.classList.add("hidden");
}

async function fetchTasks() {
  const params = new URLSearchParams();
  if (filterStatus.value) params.set("status", filterStatus.value);
  if (filterPriority.value) params.set("priority", filterPriority.value);

  const response = await fetch(`/api/tasks?${params.toString()}`);
  const data = await response.json();
  state.tasks = data.tasks || [];
  renderTasks();
}

function renderTasks() {
  if (!state.tasks.length) {
    tasksList.innerHTML = '<div class="empty-state">No hay tareas para mostrar.</div>';
    return;
  }

  tasksList.innerHTML = state.tasks
    .map((task) => {
      const completed = task.status === "completed";
      return `
        <article class="task-card ${completed ? "completed" : ""}">
          <div>
            <div class="task-title-row">
              <h3 class="task-title">${task.title}</h3>
              <span class="badge ${task.priority}">${task.priority}</span>
              <span class="badge ${task.status}">${task.status === "completed" ? "Completada" : "Pendiente"}</span>
            </div>
            <p>${task.description || "Sin descripción"}</p>
            <div class="task-meta">
              <div>Fecha límite: ${task.due_date || "Sin fecha"}</div>
              <div>Creada: ${new Date(task.created_at).toLocaleString()}</div>
            </div>
          </div>
          <div class="task-actions">
            <button class="secondary-btn small-btn" data-action="toggle" data-id="${task.id}">${completed ? "Marcar pendiente" : "Marcar completa"}</button>
            <button class="secondary-btn small-btn" data-action="edit" data-id="${task.id}">Editar</button>
            <button class="secondary-btn small-btn" data-action="delete" data-id="${task.id}">Eliminar</button>
          </div>
        </article>
      `;
    })
    .join("");
}

async function createOrUpdateTask(event) {
  event.preventDefault();
  const payload = {
    title: document.getElementById("title").value,
    description: document.getElementById("description").value,
    priority: document.getElementById("priority").value,
    due_date: document.getElementById("dueDate").value,
  };

  const status = document.getElementById("status").value;
  if (status) payload.status = status;

  const method = state.editingId ? "PATCH" : "POST";
  const url = state.editingId ? `/api/tasks/${state.editingId}` : "/api/tasks";

  const response = await fetch(url, {
    method,
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  if (response.ok) {
    resetForm();
    fetchTasks();
  }
}

async function handleTaskAction(event) {
  const button = event.target.closest("button[data-action]");
  if (!button) return;

  const { action, id } = button.dataset;
  if (action === "toggle") {
    const task = state.tasks.find((item) => String(item.id) === id);
    if (!task) return;
    await fetch(`/api/tasks/${id}/status`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ status: task.status === "completed" ? "pending" : "completed" }),
    });
    fetchTasks();
  } else if (action === "edit") {
    const task = state.tasks.find((item) => String(item.id) === id);
    if (!task) return;
    state.editingId = task.id;
    document.getElementById("taskId").value = task.id;
    document.getElementById("title").value = task.title;
    document.getElementById("description").value = task.description || "";
    document.getElementById("priority").value = task.priority;
    document.getElementById("dueDate").value = task.due_date || "";
    document.getElementById("status").value = task.status;
    cancelEditBtn.classList.remove("hidden");
    document.getElementById("title").focus();
  } else if (action === "delete") {
    await fetch(`/api/tasks/${id}`, { method: "DELETE" });
    fetchTasks();
  }
}

filterStatus.addEventListener("change", fetchTasks);
filterPriority.addEventListener("change", fetchTasks);
newTaskBtn.addEventListener("click", () => {
  resetForm();
  document.getElementById("title").focus();
});
taskForm.addEventListener("submit", createOrUpdateTask);
cancelEditBtn.addEventListener("click", resetForm);
tasksList.addEventListener("click", handleTaskAction);

resetForm();
fetchTasks();
