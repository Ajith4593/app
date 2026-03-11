# Julie Web Interface

Beautiful, modern web UI for Julie personal AI assistant.

## Features

- 💬 **Chat Interface** - Talk to Julie in real-time
- ✅ **Task Management** - Create, complete, and track tasks
- 🧠 **Memory System** - Save and recall important information
- 🔔 **Reminders** - Set reminders for important events
- 📊 **Statistics** - View your memory and productivity stats
- 🎨 **Beautiful UI** - Modern, responsive design with dark mode
- ⚡ **Real-time Updates** - Instant responses from Julie

## Installation

1. Make sure you have dependencies installed:
```bash
pip install -r requirements.txt
```

## Running the Web Server

### Option 1: Using the startup script (Recommended)
```bash
python run_server.py
```

### Option 2: Direct with uvicorn
```bash
uvicorn server:app --reload --host 0.0.0.0 --port 8000
```

### Option 3: Using Python
```bash
python server.py
```

## Access the Interface

Once the server is running, open your browser and go to:

```
http://localhost:8000
```

## API Endpoints

The web server provides a full REST API:

### Chat
- `POST /api/command` - Execute a command

Query parameters:
```json
{
  "command": "search Python tutorials"
}
```

### Tasks
- `GET /api/tasks` - Get all tasks
- `POST /api/tasks` - Create a task
- `PUT /api/tasks/{id}/complete` - Mark task complete
- `DELETE /api/tasks/{id}` - Delete a task

### Memory
- `GET /api/memory` - Get all memories
- `POST /api/memory` - Save a memory

### Statistics
- `GET /api/stats` - Get statistics
- `GET /api/status` - Get server status

### Reminders
- `POST /api/reminder` - Create a reminder

## File Structure

```
julie-assistant/
├── server.py              # FastAPI backend
├── run_server.py          # Server startup script
├── templates/
│   └── index.html         # Main UI page
└── static/
    ├── style.css          # Beautiful styling
    └── script.js          # Frontend logic
```

## UI Components

### Sidebar Navigation
- Chat
- Tasks
- Memory
- Reminders
- Settings

### Main Features

#### Chat Tab
- Real-time chat with Julie
- Message history
- Command hints

#### Tasks Tab
- View all tasks
- Create new tasks
- Mark tasks complete
- Delete tasks

#### Memory Tab
- Save memories
- Organize by category
- View memory history

#### Reminders Tab
- Set reminders
- View pending reminders
- Track completed reminders

#### Settings Tab
- App preferences
- Voice control options
- About information

## Keyboard Shortcuts

- `Ctrl+Enter` - Send command in chat
- `Escape` - Close modals

## Browser Compatibility

- Chrome/Chromium (Recommended)
- Firefox
- Safari
- Edge

## Customization

### Change Server Port
Edit `run_server.py`:
```python
uvicorn.run(app, host="0.0.0.0", port=8080)  # Change port here
```

### Change Server Host
To access from other devices, change host:
```python
uvicorn.run(app, host="0.0.0.0", port=8000)  # 0.0.0.0 = all interfaces
```

## Troubleshooting

### Port already in use
```bash
# Use a different port
python run_server.py --port 8001
```

### Cannot connect to backend
- Check if server is running
- Check firewall settings
- Verify port 8000 is not blocked

### Styling looks broken
- Clear browser cache (Ctrl+Shift+Delete)
- Try a different browser
- Check console for CSS errors

## Development

### Local Development Mode
```bash
uvicorn server:app --reload --host 0.0.0.0 --port 8000
```

The `--reload` flag auto-reloads when files change.

### Debugging
Check browser console:
- Press F12 to open Developer Tools
- Go to Console tab
- Look for any errors

## Performance

The UI is optimized for:
- Fast response times
- Minimal CPU usage
- Efficient database queries
- Local processing (no cloud)

## Security

- No API keys exposed in frontend code
- Local processing only
- No data sent to external servers
- CORS headers configured

## Future Enhancements

- [ ] Voice input/output in web UI
- [ ] WebSocket for real-time updates
- [ ] Dark/Light theme toggle
- [ ] Mobile app
- [ ] Multi-user support
- [ ] Advanced analytics

## Support

For issues or feature requests, check:
- [README.md](../README.md) - Main documentation
- [server.py](./server.py) - Backend code
- [templates/index.html](./templates/index.html) - Frontend HTML

---

**Julie Web Interface** - Making your AI assistant beautiful 🌟
