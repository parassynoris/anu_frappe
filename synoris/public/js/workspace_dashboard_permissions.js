frappe.provide("synoris.workspace");

// Hide dashboard chart and number card actions for non-administrators
synoris.workspace.hide_dashboard_actions = function () {
	// Check if user is Administrator
	const is_administrator = frappe.user.has_role("Administrator");

	// Add body class for CSS targeting
	if (is_administrator) {
		$("body").addClass("administrator-user");
	} else {
		$("body").removeClass("administrator-user");
	}

	if (!is_administrator) {
		// Hide 3-dot menu (dropdown) and filter options on dashboard charts
		frappe.router.on("change", () => {
			if (frappe.get_route()[0] === "Workspaces" || frappe.get_route()[0] === "workspace") {
				setTimeout(() => {
					// Hide chart dropdown menus (3 dots)
					$(".widget .widget-head .dropdown").hide();

					// Hide filter buttons on charts
					$(".widget .widget-head .btn-xs").hide();

					// Hide chart settings/options
					$(".widget .widget-head .widget-control").hide();

					// Hide number card dropdown menus
					$(".number-card-container .dropdown").hide();

					// Hide number card settings
					$(".number-card-container .card-actions").hide();
				}, 500);
			}
		});

		// Also apply on page load
		$(document).ready(function () {
			setTimeout(() => {
				// Hide chart dropdown menus (3 dots)
				$(".widget .widget-head .dropdown").hide();

				// Hide filter buttons on charts
				$(".widget .widget-head .btn-xs").hide();

				// Hide chart settings/options
				$(".widget .widget-head .widget-control").hide();

				// Hide number card dropdown menus
				$(".number-card-container .dropdown").hide();

				// Hide number card settings
				$(".number-card-container .card-actions").hide();
			}, 1000);
		});

		// Use MutationObserver to handle dynamically loaded content
		const observer = new MutationObserver(function (mutations) {
			mutations.forEach(function (mutation) {
				if (mutation.addedNodes.length) {
					// Hide chart dropdown menus (3 dots)
					$(".widget .widget-head .dropdown").hide();

					// Hide filter buttons on charts
					$(".widget .widget-head .btn-xs").hide();

					// Hide chart settings/options
					$(".widget .widget-head .widget-control").hide();

					// Hide number card dropdown menus
					$(".number-card-container .dropdown").hide();

					// Hide number card settings
					$(".number-card-container .card-actions").hide();
				}
			});
		});

		// Start observing the document body for changes
		observer.observe(document.body, {
			childList: true,
			subtree: true,
		});
	}
};

// Initialize on frappe ready
frappe.ready(function () {
	synoris.workspace.hide_dashboard_actions();
});

// Also initialize when frappe is fully loaded
$(document).on("frappe:ready", function () {
	synoris.workspace.hide_dashboard_actions();
});
