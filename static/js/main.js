// HealthConnect Nepal - Main JavaScript

document.addEventListener("DOMContentLoaded", function () {

    // Homepage: Explore button
    const exploreBtn = document.getElementById("exploreBtn");

    if (exploreBtn) {
        exploreBtn.addEventListener("click", function () {
            document.getElementById("healthcareServices").scrollIntoView({
                behavior: "smooth"
            });
        });
    }

    // Doctors page: search and filter
    const doctorSearch = document.getElementById("doctorSearch");
    const specialtyFilter = document.getElementById("specialtyFilter");

    if (doctorSearch && specialtyFilter) {

        function filterDoctors() {
            const searchText = doctorSearch.value.toLowerCase();
            const specialty = specialtyFilter.value;
            const cards = document.querySelectorAll(".doctors-section .card");

            cards.forEach(function (card) {
                const name = card.querySelector("h3").textContent.toLowerCase();
                const type = card.querySelector("p").textContent.toLowerCase();

                const nameMatches = name.includes(searchText);
                const typeMatches = type.includes(specialty);

                card.parentElement.hidden = !(nameMatches && typeMatches);
            });
        }

        doctorSearch.addEventListener("input", filterDoctors);
        specialtyFilter.addEventListener("change", filterDoctors);
    }

});