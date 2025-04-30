let activePanel = null;
let sidebarTimeout;
let isPanelActive = false;
let sidebarVisible = false;

document.addEventListener("DOMContentLoaded", function () {
    // Инициализация QWebChannel
    new QWebChannel(qt.webChannelTransport, function (channel) {
        window.pyBridge = channel.objects.pyBridge;
    });
});
function logOut(){
    if (window.pyBridge && typeof window.pyBridge.closeWindow === 'function') {
        window.pyBridge.quit_acaunt();
    }
}
function Frame(name){
    if (window.pyBridge && typeof window.pyBridge.Frame === 'function'){
        if ( name === "Chat"){
            const context = document.querySelector('.chat-title');
            const id = context.getAttribute('content');
            window.pyBridge.setChat(id);
            window.pyBridge.Frame(name)
            
        }
        else if ( name === "Project"){
            const context = document.querySelector('.project-title');
            const id = context.getAttribute('content');
            window.pyBridge.setPtoject(id)
            window.pyBridge.Frame(name)
        }
        else{
            window.pyBridge.Frame(name)
        }
    }
}

function Create(typers){
    if (window.pyBridge && typeof window.pyBridge.Creare === 'function'){
        if (typers === "Chat"){
            const text = document.getElementById('input_chat').value;
            window.pyBridge.Creare(typers, text)
        }
        else if (typers === "Project"){
            const text = document.getElementById('input_Project').value;
            window.pyBridge.Creare(typers, text)
        }
    }
}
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
function hideSidebar() {
    const sidebar = document.getElementById('sidebar');
    sidebar.classList.remove('active');
    sidebarVisible = false;
    document.getElementById('profileCard').classList.remove('active');
}
// Управление профилем
function toggleProfile() {
    const profileCard = document.getElementById('profileCard');
    const sidebar = document.getElementById('sidebar');
    
    if (!sidebar.classList.contains('active')) {
        showSidebar();
    }
    
    profileCard.classList.toggle('active');
    clearTimeout(sidebarTimeout);
}


// Управление уведомлениями
function showNotifications() {
    const panel = document.getElementById('notificationsPanel');
    panel.classList.add('active');
}

function showNotifications_Project() {
    const panel = document.getElementById('notificationsPanel_Project');
    panel.classList.add('active');
}

function showNotifications_Chat() {
    const panel = document.getElementById('notificationsPanel_Chat');
    panel.classList.add('active');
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

const target = {
    clicked: 0,
    currentFollowers: 90,
    btn: document.querySelector("a.btn"),
    fw: document.querySelector("span.followers")
  };
  
  const follow = () => {
    target.clicked += 1;
    target.btn.innerHTML = 'Following <i class="fas fa-user-times"></i>';
  
    if (target.clicked % 2 === 0) {
      target.currentFollowers -= 1;
      target.btn.innerHTML = 'Follow <i class="fas fa-user-plus"></i>';
    }
    else {
      target.currentFollowers += 1;
    }
  
    target.fw.textContent = target.currentFollowers;
    target.btn.classList.toggle("following");
  }

  const trigger = document.querySelector('.notification-trigger');
        const panel = document.querySelector('.notification-panel');
        const closeBtn = document.querySelector('.close-btn');

        // Переключение панели
        trigger.addEventListener('click', (e) => {
            e.stopPropagation();
            panel.classList.toggle('active');
        });

        // Закрытие панели
        closeBtn.addEventListener('click', () => {
            panel.classList.remove('active');
        });

        // Закрытие при клике вне панели
        document.addEventListener('click', (e) => {
            if (!panel.contains(e.target) && !trigger.contains(e.target)) {
                panel.classList.remove('active');
            }
        });
// Toggle notifications panel
function toggleNotifications() {
    const panel = document.getElementById('notificationsPanel');
    panel.classList.toggle('active');
}
function toggleNotifications_Ptogect() {
    const panel = document.getElementById('notificationsPanel_Project');
    panel.classList.toggle('active');
}
function toggleNotifications_Chat() {
    const panel = document.getElementById('notificationsPanel_Chat');
    panel.classList.toggle('active');
}

// Закрытие при клике вне панели
document.addEventListener('click', (e) => {
    const panel = document.getElementById('notificationsPanel');
    const trigger = document.querySelector('.notification-trigger');
    
    if (!panel.contains(e.target) && !trigger.contains(e.target)) {
        panel.classList.remove('active');
    }
});

// Обработчик клика на иконку уведомлений
document.querySelector('.notification-trigger').addEventListener('click', (e) => {
    e.stopPropagation();
    toggleNotifications();
});
