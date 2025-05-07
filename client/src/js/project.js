// Отображение деталей задачи
function showTaskDetails(taskId) {
    selectedTaskId = taskId;
    document.querySelectorAll('.task').forEach(task => task.classList.remove('selected'));
    document.querySelector(`.task[data-task-id="${taskId}"]`).classList.add('selected');
    
    const task = tasks.find(t => t.task_id === taskId);
    const status = statuses.find(s => s.status_id === task.status_id);
    
    const taskDetails = document.getElementById('taskDetails');
    taskDetails.innerHTML = `
        <div class="task-detail">
            <div class="detail-title">${task.task_name}</div>
            <div class="detail-content">${task.description}</div>
        </div>
        <div class="task-detail">
            <div class="detail-title">Статус</div>
            <div class="detail-content">${status?.status_name || 'Без статуса'}</div>
        </div>
        <div class="task-detail">
            <div class="detail-title">Дата создания</div>
            <div class="detail-content">${task.created_at}</div>
        </div>
    `;
}

// Управление модальными окнами
function showRolesModal() {
    document.getElementById('rolesModal').style.display = 'flex';
}

function showStatusesModal() {
    document.getElementById('statusesModal').style.display = 'flex';
}

function showAddMemberForm() {
    document.getElementById('addMemberModal').style.display = 'flex';
}

function showCreateTaskForm() {
    document.getElementById('createTaskModal').style.display = 'flex';
}

function closeModal() {
    document.querySelectorAll('.modal').forEach(modal => modal.style.display = 'none');
}

// Управление участниками
function confirmDeleteMember() {
    participants = participants.filter(p => p.user_id !== selectedMemberId);
    renderMembers();
    closeModal();
}

function addNewMember() {
    const userId = parseInt(document.getElementById('memberId').value.trim());
    const roleId = parseInt(document.getElementById('memberRoleSelect').value);
    
    if (!userId || isNaN(userId)) {
        alert('Введите корректный ID пользователя');
        return;
    }
    
    const newParticipant = {
        user_id: userId,
        project_id: currentProjectId,
        role_id: roleId,
        joined_at: new Date().toISOString()
    };
    
    participants.push(newParticipant);
    renderMembers();
    closeModal();
}

function showEditTaskForm() {
    if (!selectedTaskId) return;
    
    const task = tasks.find(t => t.task_id === selectedTaskId);
    document.getElementById('editTaskModal').style.display = 'flex';
    document.getElementById('editTaskTitle').value = task.task_name;
    document.getElementById('editTaskDescription').value = task.description;
    document.getElementById('editTaskStatus').value = task.status_id;
}

function saveTaskChanges() {
    if (!selectedTaskId) return;
    
    const title = document.getElementById('editTaskTitle').value.trim();
    const description = document.getElementById('editTaskDescription').value.trim();
    const statusId = parseInt(document.getElementById('editTaskStatus').value);
    
    if (!title) {
        alert('Введите название задачи');
        return;
    }
    
    const task = tasks.find(t => t.task_id === selectedTaskId);
    task.task_name = title;
    task.description = description;
    task.status_id = statusId;
    
    renderTasks();
    showTaskDetails(selectedTaskId);
    closeModal();
}

function deleteSelectedTask() {
    if (!selectedTaskId) {
        alert('Выберите задачу для удаления');
        return;
    }
    
    if (confirm('Удалить выбранную задачу?')) {
        tasks = tasks.filter(t => t.task_id !== selectedTaskId);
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

// Управление ролями
function createNewRole() {
    const roleName = document.getElementById('newRoleName').value.trim();
    const permissions = [];
    
    if (document.getElementById('createTasks').checked) permissions.push('create_tasks');
    if (document.getElementById('editTasks').checked) permissions.push('edit_tasks');
    if (document.getElementById('deleteTasks').checked) permissions.push('delete_tasks');
    if (document.getElementById('manageUsers').checked) permissions.push('manage_users');
    
    if (!roleName) {
        alert('Введите название роли');
        return;
    }
    
    const newRole = {
        role_id: Date.now(),
        role_name: roleName,
        permissions: permissions,
        project_id: currentProjectId
    };
    
    roles.push(newRole);
    renderRoles();
    closeModal();
}

function deleteRole(roleId) {
    roles = roles.filter(r => r.role_id !== roleId);
    renderRoles();
}

// Управление статусами
function createNewStatus() {
    const statusName = document.getElementById('newStatusName').value.trim();
    const description = document.getElementById('newStatusDescription').value.trim();
    
    if (!statusName) {
        alert('Введите название статуса');
        return;
    }
    
    const newStatus = {
        status_id: Date.now(),
        status_name: statusName,
        status_description: description,
        project_id: currentProjectId
    };
    
    statuses.push(newStatus);
    renderStatuses();
    closeModal();
}

function deleteStatus(statusId) {
    statuses = statuses.filter(s => s.status_id !== statusId);
    renderStatuses();
}

// Вспомогательные функции рендеринга
function renderMembers() {
    const membersList = document.getElementById('membersList');
    membersList.innerHTML = participants.map(p => `
        <div class="member" onclick="showDeleteMemberModal(${p.user_id})">
            <img src="https://www.clipartmax.com/png/full/258-2582267_circled-user-male-skin-type-1-2-icon-male-user-icon.png" class="member-avatar">
            <div>
                <div>${p.login}</div>
                <small>${p.role || 'Создатель'}</small>
            </div>
        </div>
    `).join('');
}

function renderTasks() {
    const tasksList = document.getElementById('tasksList');
    tasksList.innerHTML = tasks.map(task => {
        const status = statuses.find(s => s.status_id === task.status_id);
        return `
            <div class="task" data-task-id="${task.task_id}" onclick="showTaskDetails(${task.task_id})">
                <div class="task-title">${task.task_name}</div>
                <div class="task-status">${status?.status_name || 'Без статуса'}</div>
            </div>
        `;
    }).join('');
}

function renderRoles() {
    const rolesList = document.getElementById('rolesList');
    rolesList.innerHTML = roles.map(role => `
        <div class="role-item">
            <div class="role-header">
                <span>${role.role_name}</span>
                <button class="btn-delete-role" onclick="deleteRole(${role.role_id})">×</button>
            </div>
            <div class="role-permissions">
                ${role.permissions.map(p => `<span class="permission-tag">${p}</span>`).join('')}
            </div>
        </div>
    `).join('');
}

function renderStatuses() {
    const statusesList = document.getElementById('statusesList');
    statusesList.innerHTML = statuses.map(status => `
        <div class="status-item">
            <div class="status-header">
                <span>${status.status_name}</span>
                <button class="btn-delete-status" onclick="deleteStatus(${status.status_id})">×</button>
            </div>
            <div class="status-description">${status.status_description}</div>
        </div>
    `).join('');
}

// Инициализация
document.addEventListener('DOMContentLoaded', () => {
    renderMembers();
    renderTasks();
    renderRoles();
    renderStatuses();
});