document.addEventListener("DOMContentLoaded", () => {

    // подтверждение удаления
    document.querySelectorAll(".btn-danger").forEach(btn => {
        btn.addEventListener("click", (e) => {
            if (!confirm("Удалить задачу?")) {
                e.preventDefault();
            }
        });
    });

});