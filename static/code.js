document.addEventListener("DOMContentLoaded", () => {
    const initDropdownMenu = () => {
        const btn = document.getElementById("dropbtn");
        const menu = document.getElementById("dropdownMenu");

        if (!btn || !menu) {
            return;
        }

        const toggleMenu = () => {
            const isHidden = menu.classList.toggle("hidden");
            btn.setAttribute("aria-expanded", (!isHidden).toString());
        };

        btn.addEventListener("click", (event) => {
            event.stopPropagation();
            toggleMenu();
        });

        document.addEventListener("click", (event) => {
            if (!menu.contains(event.target) && event.target !== btn) {
                menu.classList.add("hidden");
                btn.setAttribute("aria-expanded", "false");
            }
        });
    };

    const initPlayerSearch = () => {
        const form = document.querySelector("[data-player-search-form]");
        const input = document.querySelector("[data-player-search-input]");
        const options = document.querySelectorAll("#player-search-options option");

        if (!form || !input || options.length === 0) {
            return;
        }

        const optionMap = Array.from(options).reduce((acc, option) => {
            const key = option.value.trim().toLowerCase();
            if (key && option.dataset.url) {
                acc[key] = option.dataset.url;
            }
            return acc;
        }, {});

        form.addEventListener("submit", (event) => {
            event.preventDefault();
            const query = input.value.trim().toLowerCase();
            const destination = optionMap[query];

            if (destination) {
                window.location.href = destination;
            } else {
                input.setCustomValidity("Select a player from the list.");
                input.reportValidity();
            }
        });

        input.addEventListener("input", () => {
            input.setCustomValidity("");
        });
    };

    initDropdownMenu();
    initPlayerSearch();

    console.log("interface helpers ready");
});
