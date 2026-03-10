function getWeather() {
    const city = document.getElementById("city").value
    document.getElementById("result").innerHTML = ""
    document.getElementById("error").innerText = ""
    document.getElementById("loading").classList.remove("hidden")
    request(city, 3)
}

function request(city, retries) {
    fetch(`/api?city=${city}`)
    .then(response => {
        if (!response.ok) throw new Error("Server error")
        return response.json()
    })
    .then(data => {
        document.getElementById("loading").classList.add("hidden")
        document.getElementById("result").innerHTML = `
            <div class="bg-blue-50 p-4 rounded-lg shadow">
                <p class="text-xl font-bold">${data.city}</p>
                <p class="text-3xl font-semibold">${data.temperature}°C</p>
                <p class="text-gray-600">${data.description}</p>
            </div>`
    })
    .catch(() => {
        if (retries > 0) setTimeout(() => request(city, retries - 1), 1000)
        else {
            document.getElementById("loading").classList.add("hidden")
            document.getElementById("error").innerText = "❌ Не вдалося отримати дані. Перевірте підключення до мережі."
        }
    })
}