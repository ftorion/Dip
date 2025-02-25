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
        const loginFormDate =[
            document.getElementById('UserNameLogin'),
            document.getElementById('UserPasswordLogin')
        ]
        if (signInB){
            signInB.addEventListener('click', () => {
                const loginForm = document.getElementById('loginForm');
                if (window.pyBridge && typeof window.pyBridge.Request === "function"){
                    if (loginForm) {
                        // Собираем данные из формы регистрации
                        let hasEmptyFields = false;
                        loginFormDate.forEach(loginFormDate => {
                            if (loginFormDate.value.trim() === ''){
                                loginFormDate.style.border = '1px solid red';
                                hasEmptyFields = true;
                            }
                            else {
                                const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
                                if (!emailPattern.test( document.getElementById('UserNameLogin'))) {
                                    errorMessage.textContent = 'Некорректный email!';
                                    errorMessage.style.display = 'block';
                                }else{
                                    field.style.border = '';
                                    const formData = {
                                        type: "singin",
                                        username: loginForm.querySelector('#UserNameLogin').value,
                                        password: loginForm.querySelector('#UserPasswordLogin').value,
                                };
                                    const jsonData = JSON.stringify(formData);
                                    console.error(jsonData);
                                    window.pyBridge.Request(jsonData);
                                }
                            }

                        })
                    } else {
                    console.error("pyBridge.Request is not available!");
                    }
                }
            });
        }
        const UserNameReg =  document.getElementById('UserName');
        const emailReg = document.getElementById('UserEmail')
        const passwordInput = document.getElementById('UserPassword');
        const confirmPasswordInput = document.getElementById('UserPasswordConfirmation');
        if (SingUpB){
            SingUpB.addEventListener('click', () =>{
                const RegisterForm = document.getElementById('RegisterForm');
                if (UserNameReg.value.trim() === ''){UserNameReg.style.border = '2px solid red';}else{UserNameReg.style.border = '';}
                if (emailReg.value.trim() === ''){emailReg.style.border = '2px solid red';}else{emailReg.style.border = '';}
                if (window.pyBridge && typeof window.pyBridge.Request === "function"){
                    if(RegisterForm && UserNameReg.value.trim() !== ''){
                        if((passwordInput.value === confirmPasswordInput.value && passwordInput.value.trim() !== '')){
                            passwordInput.classList.remove('error-border');
                            confirmPasswordInput.classList.remove('error-border');
                            const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
                            if (!emailPattern.test( document.getElementById('UserEmail'))) {
                                passwordInput.style.border='';
                                confirmPasswordInput.style.border='';
                                const formData = {
                                    type: "registret",
                                    username: RegisterForm.querySelector('#UserName').value,
                                    email: RegisterForm.querySelector('#UserEmail').value,
                                    password: RegisterForm.querySelector('#UserPassword').value,
                                };
                                const jsonData = JSON.stringify(formData);
                                console.error(jsonData);
                                window.pyBridge.Request(jsonData);
                            }else {
                                emailReg.style.border = '2px solid red';
                            }
                        }else{
                            console.log('123')
                            passwordInput.classList.add('error-border');
                            confirmPasswordInput.classList.add('error-border');
                            errorMessage.style.display = 'block';
                        }
                }      
                    }else {
                        passwordInput.classList.add('error-border');
                        confirmPasswordInput.classList.add('error-border');
                        errorMessage.style.display = 'block';
                        }
            })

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
