let members = [
    { id: 1, name: "Иван Петров", role: "Team Lead" },
    { id: 2, name: "Анна Сидорова", role: "Designer" },
    { id: 3, name: "Сергей Иванов", role: "Developer" }
];

let tasks = [
    { 
        id: 1,
        title: "Разработка главного интерфейса",
        description: "Создать адаптивный интерфейс с использованием React",
        status: "В работе",
        assignee: "Сергей Иванов",
        deadline: "2023-12-31"
    },
    {
        id: 2,
        title: "Дизайн логотипа",
        description: "Подготовить 3 варианта логотипа в корпоративных цветах",
        status: "На проверке",
        assignee: "Анна Сидорова",
        deadline: "2023-11-30"
    }
];

let selectedMemberId = null;
let selectedTaskId = null;

// Рендеринг участников
function renderMembers() {
    const membersList = document.getElementById('membersList');
    membersList.innerHTML = members.map(member => `
        <div class="member" onclick="showDeleteMemberModal(${member.id})">
            <div class="member-avatar">${member.name.split(' ').map(n => n[0]).join('')}</div>
            <div>
                <div>${member.name}</div>
                <small>${member.role}</small>
            </div>
        </div>
    `).join('');
}

// Рендеринг задач
function renderTasks() {
    const tasksList = document.getElementById('tasksList');
    tasksList.innerHTML = tasks.map(task => `
        <div class="task" data-task-id="${task.id}" onclick="showTaskDetails(${task.id})">
            <div class="task-title">${task.title}</div>
            <div class="task-status">${task.status}</div>
        </div>
    `).join('');
}

// Показать детали задачи
function showTaskDetails(taskId) {
    selectedTaskId = taskId;
    document.querySelectorAll('.task').forEach(task => task.classList.remove('selected'));
    document.querySelector(`.task[data-task-id="${taskId}"]`).classList.add('selected');
    
    const task = tasks.find(t => t.id === taskId);
    const taskDetails = document.getElementById('taskDetails');
    
    taskDetails.innerHTML = `
        <div class="task-detail">
            <div class="detail-title">${task.title}</div>
            <div class="detail-content">${task.description}</div>
        </div>
        <div class="task-detail">
            <div class="detail-title">Статус</div>
            <div class="detail-content">${task.status}</div>
        </div>
        <div class="task-detail">
            <div class="detail-title">Ответственный</div>
            <div class="detail-content">${task.assignee}</div>
        </div>
        <div class="task-detail">
            <div class="detail-title">Срок</div>
            <div class="detail-content">${task.deadline}</div>
        </div>
    `;
}

// Модальные окна
function showDeleteMemberModal(memberId) {
    selectedMemberId = memberId;
    document.getElementById('deleteMemberModal').style.display = 'flex';
}

function showAddMemberForm() {
    document.getElementById('addMemberModal').style.display = 'flex';
    document.getElementById('memberName').value = '';
    document.getElementById('memberRole').value = '';
}

function showCreateTaskForm() {
    document.getElementById('createTaskModal').style.display = 'flex';
    document.getElementById('taskTitle').value = '';
    document.getElementById('taskDescription').value = '';
    document.getElementById('taskStatus').value = 'Новая';
    document.getElementById('taskAssignee').value = 'Не назначен';
    document.getElementById('taskDeadline').value = new Date().toISOString().split('T')[0];
    
    // Обновляем список ответственных
    const assigneeSelect = document.getElementById('taskAssignee');
    assigneeSelect.innerHTML = '<option value="Не назначен">Не назначен</option>' + 
        members.map(m => `<option value="${m.name}">${m.name}</option>`).join('');
}

function showEditTaskForm() {
    if (!selectedTaskId) {
        alert('Выберите задачу для редактирования');
        return;
    }
    
    const task = tasks.find(t => t.id === selectedTaskId);
    document.getElementById('editTaskModal').style.display = 'flex';
    document.getElementById('editTaskTitle').value = task.title;
    document.getElementById('editTaskDescription').value = task.description;
    document.getElementById('editTaskStatus').value = task.status;
    document.getElementById('editTaskAssignee').value = task.assignee;
    document.getElementById('editTaskDeadline').value = task.deadline;
    
    // Обновляем список ответственных
    const assigneeSelect = document.getElementById('editTaskAssignee');
    assigneeSelect.innerHTML = '<option value="Не назначен">Не назначен</option>' + 
        members.map(m => `<option value="${m.name}">${m.name}</option>`).join('');
}

function closeModal() {
    document.querySelectorAll('.modal').forEach(modal => {
        modal.style.display = 'none';
    });
}

function confirmDeleteMember() {
    members = members.filter(m => m.id !== selectedMemberId);
    renderMembers();
    closeModal();
}

function addNewMember() {
    const name = document.getElementById('memberName').value.trim();
    const role = document.getElementById('memberRole').value.trim();
    
    if (!name || !role) {
        alert('Пожалуйста, заполните все поля');
        return;
    }
    
    const newMember = {
        id: Date.now(),
        name: name,
        role: role
    };
    
    members.push(newMember);
    renderMembers();
    closeModal();
}

function createNewTask() {
    const title = document.getElementById('taskTitle').value.trim();
    const description = document.getElementById('taskDescription').value.trim();
    const status = document.getElementById('taskStatus').value;
    const assignee = document.getElementById('taskAssignee').value;
    const deadline = document.getElementById('taskDeadline').value;
    
    if (!title) {
        alert('Пожалуйста, введите название задачи');
        return;
    }
    
    const newTask = {
        id: Date.now(),
        title: title,
        description: description,
        status: status,
        assignee: assignee,
        deadline: deadline
    };
    
    tasks.push(newTask);
    renderTasks();
    showTaskDetails(newTask.id);
    closeModal();
}

function saveTaskChanges() {
    if (!selectedTaskId) return;
    
    const title = document.getElementById('editTaskTitle').value.trim();
    const description = document.getElementById('editTaskDescription').value.trim();
    const status = document.getElementById('editTaskStatus').value;
    const assignee = document.getElementById('editTaskAssignee').value;
    const deadline = document.getElementById('editTaskDeadline').value;
    
    if (!title) {
        alert('Пожалуйста, введите название задачи');
        return;
    }
    
    const task = tasks.find(t => t.id === selectedTaskId);
    task.title = title;
    task.description = description;
    task.status = status;
    task.assignee = assignee;
    task.deadline = deadline;
    
    renderTasks();
    showTaskDetails(selectedTaskId);
    closeModal();
}

function deleteSelectedTask() {
    if (!selectedTaskId) {
        alert('Выберите задачу для удаления');
        return;
    }
    
    if (confirm('Вы уверены, что хотите удалить эту задачу?')) {
        tasks = tasks.filter(t => t.id !== selectedTaskId);
        selectedTaskId = null;
        document.getElementById('taskDetails').innerHTML = `
            <div class="task-detail">
                <div class="detail-title">Выберите задачу</div>
                <div class="detail-content">
                    Нажмите на задачу в списке слева, чтобы увидеть детали
                </div>
            </div>
        `;
        renderTasks();
    }
}

// Инициализация
document.addEventListener('DOMContentLoaded', () => {
    renderMembers();
    renderTasks();
});