(function () {
    const input = document.getElementById("ingredient-input");
    const suggestionsList = document.getElementById("ingredient-suggestions");
    const form = document.getElementById("add-ingredient-form");

    if (!input || !suggestionsList || !form) {
        return;
    }

    let debounceTimer = null;

    function clearSuggestions() {
        suggestionsList.innerHTML = "";
    }

    function renderSuggestions(names) {
        clearSuggestions();

        names.forEach(function (name) {
            const item = document.createElement("li");
            item.textContent = name;
            item.addEventListener("click", function () {
                input.value = name;
                clearSuggestions();
                form.submit();
            });
            suggestionsList.appendChild(item);
        });
    }

    input.addEventListener("input", function () {
        const query = input.value.trim();

        if (debounceTimer) {
            clearTimeout(debounceTimer);
        }

        if (!query) {
            clearSuggestions();
            return;
        }

        debounceTimer = setTimeout(function () {
            fetch("/ingredients/suggestions?q=" + encodeURIComponent(query))
                .then(function (response) {
                    return response.json();
                })
                .then(function (data) {
                    renderSuggestions(data.suggestions || []);
                })
                .catch(function () {
                    clearSuggestions();
                });
        }, 250);
    });

    document.addEventListener("click", function (event) {
        if (!suggestionsList.contains(event.target) && event.target !== input) {
            clearSuggestions();
        }
    });
})();
