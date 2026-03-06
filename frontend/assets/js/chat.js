import { apiRequest, getUser } from "./api.js"
import { createChatSocket } from "./socket.js"

const roomsElement = document.getElementById("rooms")
const messagesElement = document.getElementById("messages")
const roomNameInput = document.getElementById("room-name")
const createRoomButton = document.getElementById("create-room")
const currentRoomName = document.getElementById("current-room-name")
const currentUser = document.getElementById("current-user")
const chatForm = document.getElementById("chat-form")
const messageInput = document.getElementById("message-input")
const askAiCheckbox = document.getElementById("ask-ai")

let selectedRoom = null
let socket = null
const user = getUser()

if (!user) {
  window.location.href = "login.html"
}

currentUser.textContent = user ? `@${user.username}` : ""

function renderMessage(payload) {
  const div = document.createElement("div")

  if (payload.type === "system") {
    div.className = "message system"
    div.textContent = payload.message
  } else {
    div.className = `message ${payload.is_ai ? "ai" : "user"}`
    div.innerHTML = `<strong>${payload.is_ai ? "Gemini" : `User ${payload.user_id}`}</strong><br>${payload.content}`
  }

  messagesElement.appendChild(div)
  messagesElement.scrollTop = messagesElement.scrollHeight
}

async function loadRooms() {
  roomsElement.innerHTML = ""
  const rooms = await apiRequest("/chat/rooms")

  rooms.forEach((room) => {
    const li = document.createElement("li")
    li.textContent = room.name
    li.addEventListener("click", () => selectRoom(room))
    roomsElement.appendChild(li)
  })
}

async function loadMessages(roomId) {
  messagesElement.innerHTML = ""
  const messages = await apiRequest(`/chat/rooms/${roomId}/messages`)
  messages.forEach((message) => renderMessage({ ...message, type: "message" }))
}

function connectSocket(roomId) {
  if (socket) {
    socket.close()
  }

  socket = createChatSocket(roomId, user.id, renderMessage)
}

async function selectRoom(room) {
  selectedRoom = room
  currentRoomName.textContent = room.name
  await loadMessages(room.id)
  connectSocket(room.id)
}

createRoomButton?.addEventListener("click", async () => {
  const name = roomNameInput.value.trim()
  if (!name) return

  await apiRequest("/chat/rooms", {
    method: "POST",
    body: JSON.stringify({ name })
  })

  roomNameInput.value = ""
  await loadRooms()
})

chatForm?.addEventListener("submit", async (event) => {
  event.preventDefault()
  if (!selectedRoom || !socket) return

  const content = messageInput.value.trim()
  if (!content) return

  socket.send(JSON.stringify({
    content,
    ask_ai: askAiCheckbox.checked
  }))

  messageInput.value = ""
  askAiCheckbox.checked = false
})

loadRooms()