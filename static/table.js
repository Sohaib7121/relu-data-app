document.addEventListener("DOMContentLoaded", function () {
    var table = document.getElementById("dataset-table");
    if (!table || typeof DataTable === "undefined") {
        return;
    }
    new DataTable(table, {
        pageLength: 25,
        lengthMenu: [10, 25, 50, 100],
        scrollX: true,
        order: [],
        autoWidth: false,
        language: {
            search: "Search",
            searchPlaceholder: "Filter this table",
            lengthMenu: "Show _MENU_ rows",
            info: "Showing _START_ to _END_ of _TOTAL_ rows",
            infoEmpty: "No rows to show",
            zeroRecords: "No matching rows"
        }
    });
});
