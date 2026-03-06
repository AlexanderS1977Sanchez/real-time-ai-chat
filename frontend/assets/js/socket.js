export function createChatSocket(roomId, userId, onMessage) {
  const socket = new WebSocket(`ws://localhost:8000/ws/chat/${roomId}/${userId}`)

  socket.onmessage = (event) => {
    const data = JSON.parse(event.data)
    onMessage(data)
  }

  return socket
}