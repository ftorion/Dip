let tasks = [
];
function set_task( task_list ){
    tasks = task_list;
};
let selectedMemberId = null;
let selectedTaskId = null;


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