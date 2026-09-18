function showPopup(message) {
    const toastEl = document.getElementById("cart-toast");
    const toastBody = document.getElementById("cart-toast-body");
    if (!toastEl || !toastBody || !window.bootstrap) return;

    toastBody.textContent = message;
    const toast = bootstrap.Toast.getOrCreateInstance(toastEl, {
        delay: 1500,
    });
    toast.show();
}

document.addEventListener("DOMContentLoaded", () => {
    const cartCount = document.getElementById("cart-count");
    const forms = document.querySelectorAll(".add-to-cart-form");

    forms.forEach((form) => {
        form.addEventListener("submit", async (event) => {
            event.preventDefault();

            try {
                const csrfToken = form.querySelector("[name=csrfmiddlewaretoken]")?.value;
                const response = await fetch(form.action, {
                    method: "POST",
                    headers: {
                        "X-CSRFToken": csrfToken,
                        "X-Requested-With": "XMLHttpRequest",
                    },
                });

                const data = await response.json();

                if (response.ok && data.success) {
                    if (cartCount) {
                        cartCount.textContent = data.count;
                    }
                    showPopup(`${data.product_name} added to cart successfully`);
                } else {
                    showPopup("Could not add item");
                }
            } catch (error) {
                showPopup("Could not add item");
            }
        });
    });
});
