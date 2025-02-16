document.addEventListener("DOMContentLoaded", function () {
  // Проверяем, что QWebChannel доступен
  if (typeof QWebChannel === 'undefined') {
      console.error("QWebChannel is not loaded!");
      return;
  }

  // Инициализация QWebChannel
  new QWebChannel(qt.webChannelTransport, function (channel) {
      // Регистрируем объект pyBridge
      window.pyBridge = channel.objects.pyBridge;

      // Теперь можно использовать pyBridge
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
document.addEventListener("DOMContentLoaded", function () {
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
});