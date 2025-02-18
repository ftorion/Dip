document.addEventListener("DOMContentLoaded", function () {
    // Инициализация QWebChannel
    new QWebChannel(qt.webChannelTransport, function (channel) {
    const signUpButton = document.getElementById('signUp');
    const signInButton = document.getElementById('signIn');
    const container = document.getElementById('container');
    if (signUpButton && signInButton && container) {
        signUpButton.addEventListener('click', () => {
        container.classList.add("right-panel-active");
    });
    signInButton.addEventListener('click', () => {
        container.classList.remove("right-panel-active");
    });
    } else {
        console.error("One or more elements not found!");
    }
    // Проверяем, что QWebChannel доступен
    if (typeof QWebChannel === 'undefined') {
        console.error("QWebChannel is not loaded!");
        return;
    }
    // Регистрируем объект pyBridge
    window.pyBridge = channel.objects.pyBridge;

    const SingUpB = document.getElementById('SingUpB');
    const signInB = document.getElementById('SingInB');
    if (signInB){
        signInB.addEventListener('click', () => {
            const loginForm = document.getElementById('loginForm');
            if (window.pyBridge && typeof window.pyBridge.Request === "function"){
                if (loginForm) {
                    // Собираем данные из формы регистрации
                    const formData = {
                        type: "singin",
                        username: loginForm.querySelector('#UserNameLogin').value,
                        password: loginForm.querySelector('#UserPasswordLogin').value,
                    };
                    const jsonData = JSON.stringify(formData);
                    console.error(jsonData);
                    window.pyBridge.Request(jsonData);
                } else {
                console.error("pyBridge.Request is not available!");
                }
            }
        });
    }
    if (SingUpB){
        SingUpB.addEventListener('click', () =>{
            const RegisterForm = document.getElementById('RegisterForm');
            if (window.pyBridge && typeof window.pyBridge.Request === "function"){
                if(RegisterForm){
                    const formData = {
                        type: "registret",
                        username: RegisterForm.querySelector('#UserName').value,
                        email: RegisterForm.querySelector('#UserEmail').value,
                        password: RegisterForm.querySelector('#UserPassword').value,
                    };
                    const jsonData = JSON.stringify(formData);
                    console.error(jsonData);
                    window.pyBridge.Request(jsonData);
                } else{
                    console.error("qweqwe");
                }
            }
        });
    }
    const closeButton = document.getElementById('closeButton');
    if (closeButton) {
        closeButton.addEventListener('click', () => {
            if (window.pyBridge && typeof window.pyBridge.closeWindow === 'function') {
                window.pyBridge.closeWindow();
            } else {
                console.error("pyBridge.closeWindow is not available!");
            }
        });
    }
});
});
