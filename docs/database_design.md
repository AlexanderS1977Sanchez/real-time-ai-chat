# Database Design

## users
- id
- username
- email
- password_hash
- created_at

## rooms
- id
- name
- created_at

## messages
- id
- room_id
- user_id
- content
- is_ai
- created_at