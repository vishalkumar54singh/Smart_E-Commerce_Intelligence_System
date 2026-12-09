
document.addEventListener("DOMContentLoaded", function () {

    // =====================================================
    // 1. MOBILE SIDEBAR
    // =====================================================

    const sidebar = document.getElementById("sidebar");

    const menuButton = document.getElementById(
        "mobileMenuButton"
    );

    const overlay = document.getElementById(
        "sidebarOverlay"
    );

    const sidebarToggleButtons = document.querySelectorAll(
        ".sidebar-toggle-btn"
    );

    const sidebarPreferenceKey = "smart-ecommerce-sidebar-collapsed";


    function updateSidebarToggleButtons(isCollapsed) {

        const label = isCollapsed
            ? "Show navigation sidebar"
            : "Hide navigation sidebar";

        sidebarToggleButtons.forEach(function (button) {

            button.setAttribute(
                "aria-expanded",
                String(!isCollapsed)
            );

            button.setAttribute("aria-label", label);

            button.setAttribute("title", label);

            if (!button.classList.contains("topbar-sidebar-btn")) {
                button.querySelector("i").className = isCollapsed
                    ? "bi bi-chevron-bar-right"
                    : "bi bi-chevron-bar-left";
            }

        });

    }

    updateSidebarToggleButtons(
        window.matchMedia("(max-width: 768px)").matches ||
        document.body.classList.contains("sidebar-collapsed")
    );


    sidebarToggleButtons.forEach(function (button) {

        button.addEventListener("click", function () {

            if (window.matchMedia("(max-width: 768px)").matches) {
                closeSidebar();
                return;
            }

            const isCollapsed = document.body.classList.toggle(
                "sidebar-collapsed"
            );

            window.localStorage.setItem(
                sidebarPreferenceKey,
                String(isCollapsed)
            );

            updateSidebarToggleButtons(isCollapsed);

        });

    });


    function openSidebar() {

        if (!sidebar || !overlay) return;

        sidebar.classList.add("open");

        overlay.classList.add("show");

        document.body.style.overflow = "hidden";

        if (window.matchMedia("(max-width: 768px)").matches) {
            updateSidebarToggleButtons(false);
        }
    }


    function closeSidebar() {

        if (!sidebar || !overlay) return;

        sidebar.classList.remove("open");

        overlay.classList.remove("show");

        document.body.style.overflow = "";

        if (window.matchMedia("(max-width: 768px)").matches) {
            updateSidebarToggleButtons(true);
        }
    }


    if (menuButton) {

        menuButton.addEventListener(
            "click",
            openSidebar
        );

    }


    if (overlay) {

        overlay.addEventListener(
            "click",
            closeSidebar
        );

    }


    // Close menu after clicking a navigation link

    if (sidebar) {

        const sidebarLinks = sidebar.querySelectorAll(
            ".sidebar-link"
        );

        sidebarLinks.forEach(function (link) {

            link.addEventListener("click", function () {

                closeSidebar();

            });

        });

    }


    // Close mobile menu using Escape key

    document.addEventListener("keydown", function (event) {

        if (event.key === "Escape") {

            closeSidebar();

        }

    });


    // =====================================================
    // 2. DASHBOARD IMAGE LOADING
    // =====================================================

    const dashboardImage = document.getElementById(
        "dashboardImage"
    );

    const imageLoading = document.getElementById(
        "imageLoading"
    );


    if (dashboardImage && imageLoading) {

        function hideLoader() {

            imageLoading.classList.add("hidden");

        }


        function showImageError() {

            imageLoading.classList.remove("hidden");

            imageLoading.innerHTML = `
                <div style="text-align:center; padding:20px;">
                    <i class="bi bi-image"
                       style="font-size:35px;">
                    </i>

                    <p style="margin-top:10px;">
                        Dashboard screenshot unavailable.
                    </p>

                    <p>
                        Please check the 05_Power_BI folder.
                    </p>
                </div>
            `;

            dashboardImage.style.display = "none";

        }


        dashboardImage.addEventListener(
            "load",
            hideLoader
        );


        dashboardImage.addEventListener(
            "error",
            showImageError
        );


        // Handle images already loaded by the browser

        if (dashboardImage.complete) {

            if (dashboardImage.naturalWidth > 0) {

                hideLoader();

            } else {

                showImageError();

            }

        }

    }


    // =====================================================
    // 3. KEYBOARD DASHBOARD NAVIGATION
    // =====================================================

    const pageCounter = document.getElementById(
        "pageCounter"
    );


    if (pageCounter) {

        const currentPage = parseInt(
            pageCounter.textContent.trim().split("/")[0],
            10
        );


        document.addEventListener(
            "keydown",
            function (event) {

                // Do not navigate when user is typing

                const tag = event.target.tagName;

                if (
                    tag === "INPUT" ||
                    tag === "TEXTAREA" ||
                    tag === "SELECT"
                ) {
                    return;
                }


                if (
                    event.key === "ArrowRight" &&
                    currentPage < 6
                ) {

                    window.location.href =
                        `/dashboard/${currentPage + 1}`;

                }


                if (
                    event.key === "ArrowLeft" &&
                    currentPage > 1
                ) {

                    window.location.href =
                        `/dashboard/${currentPage - 1}`;

                }

            }
        );

    }


    // =====================================================
    // 4. ACTIVE SIDEBAR VISUAL STATE
    // =====================================================

    const currentPath = window.location.pathname;

    const sidebarLinks = document.querySelectorAll(
        ".sidebar-link"
    );


    sidebarLinks.forEach(function (link) {

        const linkPath = new URL(
            link.href,
            window.location.origin
        ).pathname;

        if (linkPath === currentPath) {

            link.classList.add("active");

        }

    });


});
