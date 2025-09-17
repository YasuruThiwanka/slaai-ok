// Handle CV upload on Student Dashboard
if (document.getElementById("cvUploadForm")) {
    document.getElementById("cvUploadForm").onsubmit = async (e) => {
        e.preventDefault();
        let formData = new FormData(e.target);

        // The backend is on the same origin, so we can use a relative path
        let response = await fetch("/upload-cv/", {
            method: "POST",
            body: formData
        });

        let result = await response.json();

        document.getElementById("careerPaths").innerHTML = `<pre>${JSON.stringify(result.career_paths, null, 2)}</pre>`;
        document.getElementById("internshipMatches").innerHTML = `<pre>${JSON.stringify(result.matches, null, 2)}</pre>`;
    };
}

// TODO: Handle login form submission on index.html
// TODO: Handle internship posting on recruiter.html
// TODO: Fetch and display ranked candidates on recruiter.html
// TODO: Fetch and display analytics on coordinator.html
