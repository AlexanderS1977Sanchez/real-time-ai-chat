import { apiRequest } from "./api.js"

const loginForm = document.getElementById("login-form")
const registerForm = document.getElementById("register-form")
const authMessage = document.getElementById("auth-message")

loginForm?.addEventListener("submit", async (event) => {
  event.preventDefault()

  const username = document.getElementById("username").value
  const password = document.getElementById("password").value

  try {
    const tokenData = await apiRequest("/auth/login", {
      method: "POST",
      body: JSON.stringify({ username, password })
    })

    localStorage.setItem("token", tokenData.access_token)

    const me = await apiRequest("/users/me")
    localStorage.setItem("user", JSON.stringify(me))

    authMessage.textContent = "Login successful"
    window.location.href = "chat.html"
  } catch (error) {
    authMessage.textContent = error.message
  }
})

registerForm?.addEventListener("submit", async (event) => {
  event.preventDefault()

  const username = document.getElementById("register-username").value
  const email = document.getElementById("register-email").value
  const password = document.getElementById("register-password").value

  try {
    await apiRequest("/auth/register", {
      method: "POST",
      body: JSON.stringify({ username, email, password })
    })

    authMessage.textContent = "Registration successful. Now log in."
    registerForm.reset()
  } catch (error) {
    authMessage.textContent = error.message
  }
})