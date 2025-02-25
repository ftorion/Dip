let activePanel = null;
let sidebarTimeout;
let isPanelActive = false;
let sidebarVisible = false;

// Управление боковой панелью
document.addEventListener('mousemove', (e) => {
    if (e.clientX < 60 || document.querySelector('.sidebar:hover')) {
        showSidebar();
    }
});

function showSidebar() {
    const sidebar = document.getElementById('sidebar');
    if (!sidebarVisible) {
        sidebar.classList.add('active');
        sidebarVisible = true;
    }
    clearTimeout(sidebarTimeout);
    if (!isPanelActive) {
        sidebarTimeout = setTimeout(() => {
            hideSidebar();
        }, 2000);
    }
}

function hideSidebar() {
    const sidebar = document.getElementById('sidebar');
    sidebar.classList.remove('active');
    sidebarVisible = false;
}

// Управление панелями
function togglePanel(type) {
    isPanelActive = !isPanelActive;
    const panels = {
        projects: document.getElementById('projectsPanel'),
        chats: document.getElementById('chatsPanel')
    };

    if (activePanel === panels[type]) {
        hideAllPanels();
        isPanelActive = false;
    } else {
        hideAllPanels();
        panels[type].classList.add('active');
        activePanel = panels[type];
    }
    showSidebar();
    clearTimeout(sidebarTimeout);
}

function hideAllPanels() {
    document.querySelectorAll('.popup-panel').forEach(panel => {
        panel.classList.remove('active');
    });
    activePanel = null;
    isPanelActive = false;
}

// Управление профилем
function toggleProfile() {
    const profileCard = document.getElementById('profileCard');
    profileCard.classList.toggle('active');
    showSidebar();
    clearTimeout(sidebarTimeout);
}

// Управление уведомлениями
function showNotifications() {
    const panel = document.getElementById('notificationsPanel');
    panel.classList.add('active');
    setTimeout(() => {
        panel.classList.remove('active');
    }, 3000);
}

// Закрытие элементов при клике вне области
document.addEventListener('click', (e) => {
    if (!e.target.closest('.sidebar') && 
        !e.target.closest('.popup-panel') && 
        !e.target.closest('.profile-card')) {
        hideAllPanels();
        document.getElementById('profileCard').classList.remove('active');
    }
});