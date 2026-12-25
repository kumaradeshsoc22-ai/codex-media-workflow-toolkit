"""Reusable production templates and platform export references."""

PRODUCTION_TEMPLATES = {
    "Narrative / short film": ["Confirm script lock and scene breakdown", "Secure locations and permits", "Cast availability and call sheets", "Rehearsal and blocking plan", "Shot list and storyboard", "Crew, transport and catering", "Risk assessment and weather backup", "Media offload and backup plan"],
    "Commercial / branded": ["Confirm brief, deliverables and approvals", "Lock treatment, script and references", "Confirm talent, wardrobe and releases", "Location access and brand permissions", "Product/artwork continuity check", "Shot list mapped to deliverables", "Client review plan and decision maker", "Backup and data handoff plan"],
    "Documentary / interview": ["Research and interview topics", "Contributor consent and releases", "Location access and sound assessment", "Interview questions and follow-ups", "B-roll coverage plan", "Audio, room tone and wild tracks", "Media labeling and backup plan", "Fact-check and archive notes"],
    "Music video": ["Lock concept, treatment and playback track", "Location permissions and power plan", "Playback setup and sync test", "Wardrobe, props and choreography", "Coverage plan for performance takes", "Safety plan for stunts/effects", "Artist and label approvals", "Media backup and sync notes"],
}

GEAR = {
    "Camera": ["A-camera body", "B-camera / backup body", "Camera cage and top handle", "Media cards (formatted and labeled)", "Card reader and card wallet", "Camera batteries and chargers", "Tripod / head / quick-release plates", "Monitor / EVF and cables", "Matte box and filters", "Lens set and caps", "Follow focus / motors", "Timecode sync boxes"],
    "Lighting & grip": ["Key, fill and backlight fixtures", "Light stands and clamps", "Softboxes / diffusion", "Reflectors and flags", "Extension leads and power strips", "Batteries / power distribution", "Sandbags and safety cables", "Gaffer tape and tools"],
    "Sound": ["Recorder / mixer", "Boom pole and windshield", "Shotgun microphone", "Wireless lavaliers and spare batteries", "Headphones", "XLR cables and adapters", "Timecode / scratch audio check"],
    "Production": ["Call sheets and contact list", "Release forms and pens", "First aid kit", "Water and snacks", "Weather protection", "Walkies and charged batteries", "Slate and markers", "Data backup drives"],
}

DELIVERY_CHECKLIST = ["Picture lock approved", "All media relinked and project archived", "Final color pass checked", "Dialogue, music and effects mixed", "Titles, captions and credits proofread", "Legal, talent, music and brand clearances confirmed", "Export checked from start to finish", "Audio peaks and sync checked", "Aspect ratio, frame rate and color space confirmed", "Platform versions and thumbnails prepared", "Project files and source media backed up", "Delivery filenames and folder structure verified", "Client approval recorded", "Final files delivered and receipt confirmed"]

EXPORT_PRESETS = [
    {"platform":"YouTube (standard video)","frame":"16:9; match source (1080p or 2160p)","codec":"H.264, MP4, progressive; AAC audio","rate":"Match source frame rate. Use a high-quality bitrate appropriate to resolution and frame rate.","notes":"Keep the original frame rate. Upload the highest-quality master available."},
    {"platform":"YouTube Shorts", "frame":"9:16 vertical; 1080 × 1920 is a common master", "codec":"H.264, MP4; AAC audio", "rate":"Match source frame rate; use a high-quality bitrate", "notes":"Check captions and graphics against the app interface safe areas."},
    {"platform":"Instagram Reels / Stories", "frame":"9:16 vertical; 1080 × 1920 is a common master", "codec":"H.264, MP4; AAC audio", "rate":"Match source frame rate; use a high-quality bitrate", "notes":"Review current in-app limits and safe zones before delivery."},
    {"platform":"Instagram feed (4:5)", "frame":"4:5 vertical; 1080 × 1350", "codec":"H.264, MP4; AAC audio", "rate":"Match source frame rate; use a high-quality bitrate", "notes":"Preview crop and text placement in the feed."},
    {"platform":"TikTok", "frame":"9:16 vertical; 1080 × 1920 is a common master", "codec":"H.264, MP4; AAC audio", "rate":"Match source frame rate; use a high-quality bitrate", "notes":"Check current upload specs and interface safe zones."},
    {"platform":"Client / archive master", "frame":"Match project and source delivery spec", "codec":"ProRes 422 HQ or DNxHR HQX; PCM audio", "rate":"High-bitrate mezzanine; preserve color and audio requirements", "notes":"Confirm codec, color space, audio layout and naming with recipient."},
]
