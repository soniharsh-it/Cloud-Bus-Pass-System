document.addEventListener("DOMContentLoaded", function () {
    const form = document.querySelector("form");

    if (form) {
        form.addEventListener("submit", function () {
            alert("Your Bus Pass booking request has been submitted successfully!");
        });
    }
});