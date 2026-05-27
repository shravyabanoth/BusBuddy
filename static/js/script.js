// ================= SEARCH BUS BY AREA =================
function searchRoute() {
    const area = document.getElementById("searchInput").value.trim();
    const resultsDiv = document.getElementById("results");

    if (!area) {
        resultsDiv.innerHTML = "<p>Please enter an area.</p>";
        return;
    }

    fetch(`/api/buses/area/${area}`)
        .then(response => response.json())
        .then(data => {

            if (data.error) {
                resultsDiv.innerHTML = `<p>${data.error}</p>`;
                return;
            }

            let output = "<h2>Available Buses:</h2>";

            data.forEach(bus => {
                output += `
                    <div style="background: rgba(255,255,255,0.2); padding:15px; margin:10px; border-radius:8px;">
                        <p><strong>Bus Number:</strong> ${bus.busNumber}</p>
                        <p><strong>Route:</strong> ${bus.route}</p>
                        <p><strong>Driver:</strong> ${bus.driverName}</p>
                        <p><strong>Time:</strong> ${bus.time}</p>
                    </div>
                `;
            });

            resultsDiv.innerHTML = output;
        })
        .catch(error => {
            resultsDiv.innerHTML = "<p>Error fetching data.</p>";
            console.error("Error:", error);
        });
}


// ================= DISPLAY BUS STOPS BY NUMBER =================
function displayRoute() {
    const busNumber = document.getElementById("busNumber").value.trim();
    const stopsDiv = document.getElementById("stops");

    if (!busNumber) {
        stopsDiv.innerHTML = "<p>Please enter a bus number.</p>";
        return;
    }

    fetch(`/api/buses/${busNumber}`)
        .then(response => response.json())
        .then(data => {

            if (data.error) {
                stopsDiv.innerHTML = `<p>${data.error}</p>`;
                return;
            }

            let output = `
                <h2>Bus ${data.busNumber} Route Details</h2>
                <p><strong>Driver:</strong> ${data.driverName}</p>
                <p><strong>Contact:</strong> ${data.driverContact}</p>
                <p><strong>Route:</strong> ${data.route}</p>
                <p><strong>Time:</strong> ${data.time}</p>
                <h3>Stops:</h3>
                <ul>
            `;

            data.stops.forEach(stop => {
                output += `<li>${stop}</li>`;
            });

            output += "</ul>";

            stopsDiv.innerHTML = output;
        })
        .catch(error => {
            stopsDiv.innerHTML = "<p>Error fetching bus details.</p>";
            console.error("Error:", error);
        });
}