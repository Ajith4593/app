"""
Julie Web Server
FastAPI backend for the personal AI assistant
"""

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pathlib import Path
import sys
import asyncio
import json
from datetime import datetime

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from core.assistant import Julie
from memory.memory_manager import MemoryManager

# Initialize FastAPI app
app = FastAPI(title="Julie AI Assistant", description="Your personal AI assistant")

# Initialize Julia
julie = Julie(use_llm=False)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Models
class CommandRequest(BaseModel):
    """Request model for commands"""
    command: str

class TaskRequest(BaseModel):
    """Request model for tasks"""
    title: str
    description: str = ""
    due_date: str = None

class MemoryRequest(BaseModel):
    """Request model for memories"""
    content: str
    category: str = None

class ReminderRequest(BaseModel):
    """Request model for reminders"""
    content: str
    remind_at: str

# Routes

@app.get("/")
async def root():
    """Serve main page"""
    with open("templates/index.html", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.post("/api/command")
async def execute_command(request: CommandRequest):
    """Execute a command (non-blocking web API)"""
    try:
        message = request.command
        print(f"👤 You: {message}\n")
        
        # Parse intent
        intent = julie.parse_intent(message)
        print(f"🧠 Intent: {intent['action']}")
        
        # Execute task (don't block on voice)
        result = julie.execute_task(intent)
        print(f"📢 Julie: {result}\n")
        
        # Return result immediately without waiting for TTS
        return {
            "success": True,
            "result": result,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return {
            "success": False,
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }

@app.get("/api/status")
async def get_status():
    """Get Julie status"""
    try:
        stats = julie.memory.get_statistics()
        return {
            "status": "online",
            "version": "1.0.0",
            "memory_stats": stats,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e)
        }

@app.get("/api/memory")
async def get_memories(limit: int = 10):
    """Get memories"""
    try:
        memories = julie.memory.recall(limit=limit)
        return {
            "success": True,
            "memories": memories,
            "count": len(memories)
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

@app.post("/api/memory")
async def save_memory(request: MemoryRequest):
    """Save a memory"""
    try:
        memory_id = julie.memory.remember(request.content, request.category)
        return {
            "success": True,
            "memory_id": memory_id,
            "message": "Memory saved"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

@app.get("/api/tasks")
async def get_tasks(completed: bool = False):
    """Get tasks"""
    try:
        tasks = julie.memory.list_tasks(completed=completed)
        return {
            "success": True,
            "tasks": tasks,
            "count": len(tasks)
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

@app.post("/api/tasks")
async def create_task(request: TaskRequest):
    """Create a task"""
    try:
        task_id = julie.memory.add_task(request.title, request.description, request.due_date)
        return {
            "success": True,
            "task_id": task_id,
            "message": "Task created"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

@app.put("/api/tasks/{task_id}/complete")
async def complete_task(task_id: int):
    """Mark task as complete"""
    try:
        julie.memory.complete_task(task_id)
        return {
            "success": True,
            "message": "Task completed"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

@app.delete("/api/tasks/{task_id}")
async def delete_task(task_id: int):
    """Delete a task"""
    try:
        julie.memory.delete_task(task_id)
        return {
            "success": True,
            "message": "Task deleted"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

@app.get("/api/contacts")
async def get_contacts():
    """Get all contacts"""
    try:
        contacts = julie.memory.list_contacts()
        return {
            "success": True,
            "contacts": contacts,
            "count": len(contacts)
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

@app.get("/api/stats")
async def get_statistics():
    """Get memory statistics"""
    try:
        stats = julie.memory.get_statistics()
        return {
            "success": True,
            "stats": stats
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

@app.post("/api/reminder")
async def create_reminder(request: ReminderRequest):
    """Create a reminder"""
    try:
        reminder_id = julie.memory.add_reminder(request.content, request.remind_at)
        return {
            "success": True,
            "reminder_id": reminder_id,
            "message": "Reminder set"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

@app.post("/api/shutdown")
async def shutdown_app():
    """Shutdown Julie"""
    try:
        julie.cleanup()
        return {
            "success": True,
            "message": "Shutting down"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

if __name__ == "__main__":
    import uvicorn
    print("\n🚀 Starting Julie Web Server...")
    print("🌐 Open http://localhost:8000 in your browser\n")
    uvicorn.run(app, host="0.0.0.0", port=8000)
