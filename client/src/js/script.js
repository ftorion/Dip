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

        if (typeof QWebChannel === 'undefined') {
            console.error("QWebChannel is not loaded!");
            return;
        }

        window.pyBridge = channel.objects.pyBridge;

        const SingUpB = document.getElementById('SingUpB');
        const signInB = document.getElementById('SingInB');
        const Login = document.getElementById('loginForm'); // Исправлено: добавлена буква 'd'

        if (signInB) {
            signInB.addEventListener('click', () => {
                const formData = {
                    type: "singin",
                    username : Login.querySelector('#UserNameLogin').value,
                    password : Login.querySelector('#UserPasswordLogin').value,
                };
                const jsonData = JSON.stringify(formData);
                console.log(jsonData)
                window.pyBridge.Request(jsonData);
            });
        }

        const UserNameReg = document.getElementById('UserName');
        const emailReg = document.getElementById('UserEmail');
        const passwordInput = document.getElementById('UserPassword');
        const confirmPasswordInput = document.getElementById('UserPasswordConfirmation');

        if (SingUpB) {
            SingUpB.addEventListener('click', () => {
                const RegisterForm = document.getElementById('RegisterForm');
                if (UserNameReg.value.trim() === '') {
                    UserNameReg.style.border = '2px solid red';
                } else {
                    UserNameReg.style.border = '';
                }
                
                if (window.pyBridge && typeof window.pyBridge.Request === "function") {
                    if (RegisterForm && UserNameReg.value.trim() !== '') {
                        if (passwordInput.value === confirmPasswordInput.value && passwordInput.value.trim() !== '') {
                            passwordInput.classList.remove('error-border');
                            confirmPasswordInput.classList.remove('error-border');
                            const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
                            if (emailPattern.test(emailReg.value)) { // Исправлено: добавлен .value
                                const formData = {
                                    type: "registret",
                                    username: RegisterForm.querySelector('#UserName').value,
                                    email: RegisterForm.querySelector('#UserEmail').value,
                                    password: RegisterForm.querySelector('#UserPassword').value,
                                };
                                const jsonData = JSON.stringify(formData);
                                window.pyBridge.Request(jsonData);
                            } else {
                                emailReg.style.border = '2px solid red';
                            }
                        } else {
                            passwordInput.classList.add('error-border');
                            confirmPasswordInput.classList.add('error-border');
                        }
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
    }); // ← Добавлена недостающая закрывающая скобка для QWebChannel
}); // ← Закрытие для DOMContentLoaded