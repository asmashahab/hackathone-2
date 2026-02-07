# Phase I Demo Video Script

**Target Duration:** 90 seconds maximum
**Hackathon:** Evolution of Todo - Spec-Driven Development
**Phase:** Phase I - In-Memory Python Console App

---

## Script Timeline

### Introduction (0:00 - 0:10) - 10 seconds

**Visual:** Show welcome screen
**Narration:**
"This is Phase I of the Evolution of Todo - a command-line todo application built entirely using Spec-Driven Development with Claude Code."

**Commands:**
```bash
cd phase-1
python main.py
```

---

### Feature 1: Add Task (0:10 - 0:25) - 15 seconds

**Visual:** Add 2 tasks
**Narration:**
"Let's add some tasks. First, 'Buy groceries' with a description."

**Commands:**
```
add
Buy groceries
Milk, eggs, bread
```

**Narration (continue):**
"And another task, 'Complete project'."

**Commands:**
```
add
Complete project
Finish Phase I implementation
```

---

### Feature 2: View Tasks (0:25 - 0:35) - 10 seconds

**Visual:** Display task list
**Narration:**
"The list command shows all tasks with their status and descriptions."

**Commands:**
```
list
```

**Expected Output:**
```
[1] [ ] Buy groceries
    Description: Milk, eggs, bread

[2] [ ] Complete project
    Description: Finish Phase I implementation

Total: 2 tasks (0 completed, 2 pending)
```

---

### Feature 3: Mark Complete (0:35 - 0:45) - 10 seconds

**Visual:** Mark task as complete
**Narration:**
"Let's mark task 1 as complete. Notice the status changes from pending to completed."

**Commands:**
```
complete
1
list
```

**Expected Output:**
```
[1] [X] Buy groceries
[2] [ ] Complete project
Total: 2 tasks (1 completed, 1 pending)
```

---

### Feature 4: Update Task (0:45 - 0:60) - 15 seconds

**Visual:** Update task details
**Narration:**
"We can update task details. Let's change task 2's title and description."

**Commands:**
```
update
2
Complete hackathon project
Finish Phase I and prepare submission
list
```

**Expected Output:**
```
[1] [X] Buy groceries
[2] [ ] Complete hackathon project
    Description: Finish Phase I and prepare submission
```

---

### Feature 5: Delete Task (0:60 - 0:75) - 15 seconds

**Visual:** Delete a task
**Narration:**
"Finally, we can delete tasks. Let's remove task 1. Notice the ID is never reused."

**Commands:**
```
delete
1
list
```

**Expected Output:**
```
[2] [ ] Complete hackathon project
Total: 1 task (0 completed, 1 pending)
```

---

### Conclusion (0:75 - 0:90) - 15 seconds

**Visual:** Show project structure or README
**Narration:**
"All code was generated using Spec-Driven Development - no manual coding. The application follows a 4-layer clean architecture with comprehensive type hints and validation. Phase I complete!"

**Commands:**
```
exit
```

---

## Recording Tips

### Preparation
1. Clear terminal history: `cls` (Windows) or `clear` (Linux/Mac)
2. Increase terminal font size for visibility
3. Use a clean terminal theme (high contrast)
4. Close unnecessary applications
5. Test the full script once before recording

### During Recording
1. Speak clearly and at moderate pace
2. Pause briefly after each command to show output
3. Keep mouse movements minimal
4. If you make a mistake, restart - don't edit
5. Stay within 90 seconds

### Screen Recording Tools
- **Windows:** OBS Studio, Xbox Game Bar (Win+G)
- **Mac:** QuickTime Player, OBS Studio
- **Linux:** SimpleScreenRecorder, OBS Studio

### Video Settings
- **Resolution:** 1920x1080 (1080p) or 1280x720 (720p)
- **Frame Rate:** 30 fps minimum
- **Format:** MP4 (H.264 codec)
- **Audio:** Clear narration, no background music

---

## Alternative: Silent Demo with Text Overlays

If narration is difficult, use text overlays:

1. **Title Slide (3 sec):** "Phase I: Todo Console App - Spec-Driven Development"
2. **Feature 1 (12 sec):** "Add Task" → Show adding 2 tasks
3. **Feature 2 (8 sec):** "View Tasks" → Show list command
4. **Feature 3 (10 sec):** "Mark Complete" → Show status change
5. **Feature 4 (12 sec):** "Update Task" → Show update command
6. **Feature 5 (12 sec):** "Delete Task" → Show delete command
7. **Conclusion (3 sec):** "Built with Spec-Driven Development + Claude Code"

---

## Post-Production Checklist

- [ ] Video length ≤ 90 seconds
- [ ] All 5 features demonstrated
- [ ] Audio clear and audible
- [ ] Terminal text readable
- [ ] No sensitive information visible
- [ ] File size reasonable (< 50 MB recommended)
- [ ] Format: MP4
- [ ] Uploaded to YouTube/Google Drive/Vimeo

---

## Video Upload Options

1. **YouTube** (Unlisted)
   - Upload to YouTube
   - Set visibility to "Unlisted"
   - Copy shareable link

2. **Google Drive**
   - Upload to Google Drive
   - Set sharing to "Anyone with the link"
   - Copy shareable link

3. **Vimeo**
   - Upload to Vimeo
   - Set privacy to "Anyone"
   - Copy shareable link

---

## Submission Form Fields

When submitting to: https://forms.gle/KMKEKaFUD6ZX4UtY8

**Required Information:**
- Name
- Email
- WhatsApp Number (for presentation invitation)
- GitHub Repository URL
- Demo Video URL
- Phase Completed: Phase I
- Features Implemented: All 5 (Add, View, Update, Delete, Mark Complete)
- Technology Stack: Python 3.13, UV, In-Memory Storage
- Development Method: Spec-Driven Development with Claude Code

---

**Status:** Ready for recording
**Next Step:** Record demo video following this script
