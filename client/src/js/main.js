document.addEventListener("DOMContentLoaded", () => {
    const button = document.getElementById("myButton");
    const output = document.getElementById("output");

    if (button && output) {
        button.addEventListener("click", () => {
            output.textContent = "Сообщение на русском языке!";
        });
    } else {
        console.error("Элементы не найдены!");
    }
});