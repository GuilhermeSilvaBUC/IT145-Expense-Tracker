
// Automatically fill in today's date
const dateInput = document.getElementById("date");

if (dateInput) {
    const today = new Date();

    dateInput.value =
        today.getFullYear() + "-" +
        String(today.getMonth() + 1).padStart(2, "0") + "-" +
        String(today.getDate()).padStart(2, "0");
}

// Ask for confirmation before deleting an expense
const deleteButtons = document.querySelectorAll(".delete-btn");

deleteButtons.forEach(function(button) {
    button.addEventListener("click", function(event) {
        if (!confirm("Are you sure you want to delete this expense?")) {
            event.preventDefault();
        }
    });
});
