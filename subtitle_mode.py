#!/usr/bin/env python3
"""
Realtime Audio Translation - Document Mode
Auto-detects any language and translates to English.
Scrolling text like reading a book - newest at bottom, scrollbar to go back.
"""

import subprocess
import tempfile
import os
import sys
import time
import threading
from datetime import datetime

# Add user site-packages to path
sys.path.insert(0, '/home/jaabraham/.local/lib/python3.14/site-packages')

try:
    import whisper
    HAS_LOCAL_WHISPER = True
except ImportError:
    HAS_LOCAL_WHISPER = False

# Try to import tkinter for GUI mode
try:
    import tkinter as tk
    from tkinter import font as tkfont
    from tkinter import scrolledtext
    HAS_TKINTER = True
except ImportError:
    HAS_TKINTER = False

class DocumentWindow:
    """Scrolling document window - like reading a book."""
    
    def __init__(self, font_size=48):
        if not HAS_TKINTER:
            raise RuntimeError("Tkinter not available. Install python-tk for GUI mode.")
        
        self.root = tk.Tk()
        self.root.title("Realtime Audio Translation")
        
        # Store values
        self.current_font_size = font_size
        
        # Configure window
        self.root.configure(bg='black')
        
        # Position and size
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        window_width = min(1200, screen_width - 200)
        window_height = min(800, screen_height - 200)
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")
        
        self.root.minsize(400, 200)
        
        # Create scrolled text widget
        self.font = tkfont.Font(family="Arial", size=font_size, weight="bold")
        
        self.text_widget = scrolledtext.ScrolledText(
            self.root,
            wrap=tk.WORD,
            font=self.font,
            bg='black',
            fg='yellow',
            padx=20,
            pady=20,
            state='disabled',  # Read-only
            spacing1=10,  # Space above each line
            spacing2=5,   # Space between lines
            spacing3=10   # Space below each line
        )
        self.text_widget.pack(fill='both', expand=True)
        
        # Configure scrollbar
        self.scrollbar = self.text_widget.vbar
        self.scrollbar.config(
            bg='black',
            troughcolor='black',
            activebackground='yellow',
            highlightbackground='black'
        )
        
        # Add initial message
        self.append_text("Waiting for audio...\n\n")
        
        # Key bindings
        self.root.bind('<Key-Escape>', lambda e: self.root.destroy())
        self.root.bind('<plus>', lambda e: self.change_font_size(4))
        self.root.bind('<equal>', lambda e: self.change_font_size(4))
        self.root.bind('<minus>', lambda e: self.change_font_size(-4))
        self.root.bind('<KP_Add>', lambda e: self.change_font_size(4))
        self.root.bind('<KP_Subtract>', lambda e: self.change_font_size(-4))
        
        # Auto-scroll flag
        self.auto_scroll = True
        self.scrollbar.bind('<ButtonPress-1>', lambda e: self.on_manual_scroll())
        self.text_widget.bind('<MouseWheel>', lambda e: self.on_manual_scroll())
        self.text_widget.bind('<Button-4>', lambda e: self.on_manual_scroll())  # Linux scroll up
        self.text_widget.bind('<Button-5>', lambda e: self.on_manual_scroll())  # Linux scroll down
        
        self.running = True
        
        # Ensure window is visible
        self.root.lift()
        self.root.attributes('-topmost', True)
        self.root.update()
        self.root.after(100, self.remove_topmost)
    
    def remove_topmost(self):
        """Remove always-on-top after initial display."""
        self.root.attributes('-topmost', False)
    
    def on_manual_scroll(self):
        """Detect when user manually scrolls."""
        # Check if user scrolled away from bottom
        self.root.after(100, self.check_scroll_position)
    
    def check_scroll_position(self):
        """Check if we're at the bottom."""
        try:
            # Get current scroll position
            view = self.text_widget.yview()
            # If not at bottom (within 1%), disable auto-scroll
            if view[1] < 0.99:
                self.auto_scroll = False
            else:
                self.auto_scroll = True
        except:
            pass
    
    def change_font_size(self, delta):
        """Change font size by delta points."""
        new_size = self.current_font_size + delta
        if 12 <= new_size <= 120:
            self.current_font_size = new_size
            self.font.configure(size=new_size)
            print(f"Font size: {new_size}pt")
    
    def append_text(self, text):
        """Add new text at the bottom."""
        self.root.after(0, self._do_append, text)
    
    def _do_append(self, text):
        """Thread-safe text append."""
        try:
            self.text_widget.config(state='normal')
            self.text_widget.insert('end', text)
            self.text_widget.config(state='disabled')
            
            # Auto-scroll to bottom if enabled
            if self.auto_scroll:
                self.text_widget.see('end')
        except:
            pass
    
    def update_text(self, text):
        """Add new translation."""
        if text and not text.startswith('[Error'):
            # Clean text
            clean_text = text.replace('\n', ' ').replace('\r', ' ')
            clean_text = ' '.join(clean_text.split())
            
            # Add with timestamp
            timestamp = datetime.now().strftime("%H:%M:%S")
            formatted = f"[{timestamp}] {clean_text}\n\n"
            
            self.append_text(formatted)
        elif text.startswith('[Error'):
            # Show errors too
            self.append_text(f"{text}\n")
    
    def run(self):
        """Start the GUI main loop."""
        self.root.mainloop()
    
    def close(self):
        """Close the window."""
        self.running = False
        try:
            self.root.destroy()
        except:
            pass

def get_pulse_source():
    """Get the monitor source for the default sink."""
    try:
        result = subprocess.run(
            ["pactl", "info"],
            capture_output=True, text=True, check=True
        )
        default_sink = None
        for line in result.stdout.split('\n'):
            if "Default Sink:" in line:
                default_sink = line.split(":")[1].strip()
                break
        
        if default_sink:
            return f"{default_sink}.monitor"
        
        result = subprocess.run(
            ["pactl", "list", "sources", "short"],
            capture_output=True, text=True, check=True
        )
        for line in result.stdout.split('\n'):
            if '.monitor' in line:
                return line.split()[1]
    except Exception as e:
        print(f"Error finding audio source: {e}")
    
    return None

def get_device():
    """Detect if GPU is available."""
    try:
        import torch
        if torch.cuda.is_available():
            device = "cuda"
            gpu_name = torch.cuda.get_device_name(0)
            vram_gb = torch.cuda.get_device_properties(0).total_memory / 1e9
            return device, gpu_name, vram_gb
    except Exception:
        pass
    return "cpu", None, None

def record_audio_chunk(source, duration=5, output_file=None, sample_rate=16000):
    """Record audio chunk from PulseAudio source."""
    if output_file is None:
        output_file = tempfile.mktemp(suffix='.wav')
    
    cmd = [
        'ffmpeg', '-y',
        '-f', 'pulse',
        '-i', source,
        '-t', str(duration),
        '-ar', str(sample_rate),
        '-ac', '1',
        '-acodec', 'pcm_s16le',
        output_file
    ]
    
    try:
        subprocess.run(cmd, capture_output=True, check=True)
        return output_file
    except subprocess.CalledProcessError as e:
        print(f"Recording error: {e}")
        return None

def transcribe_local(audio_file, model="base", beam_size=5, language=None):
    """Transcribe and translate using local Whisper."""
    try:
        if not hasattr(transcribe_local, 'whisper_model'):
            device, gpu_name, vram = get_device()
            
            if device == "cuda":
                print(f"🚀 GPU: {gpu_name} ({vram:.1f}GB VRAM)")
                print(f"Loading Whisper '{model}' model to GPU...")
            else:
                print(f"Loading Whisper '{model}' model (CPU)...")
            
            transcribe_local.whisper_model = whisper.load_model(model).to(device)
            
            if device == "cuda":
                print(f"✅ Ready! Auto-detecting language and translating to English\n")
            else:
                print(f"✅ Ready!\n")
        
        device, _, _ = get_device()
        decode_options = {
            "task": "translate",  # Always translate to English
            "beam_size": beam_size,
            "fp16": device == "cuda",
        }
        
        # Only specify language if provided, otherwise auto-detect
        if language:
            decode_options["language"] = language
        
        result = transcribe_local.whisper_model.transcribe(audio_file, **decode_options)
        
        # Get detected language
        detected_lang = result.get('language', 'unknown')
        
        # Build output with language tag
        text = result['text'].strip()
        if detected_lang:
            text = f"[{detected_lang.upper()}] {text}"
        
        return text
    except Exception as e:
        return f"[Error: {e}]"

def translation_worker(source, doc_window, model, chunk_duration, sample_rate, beam_size, language=None):
    """Background thread for audio processing."""
    try:
        while doc_window.running:
            audio_file = record_audio_chunk(source, chunk_duration,
                                            sample_rate=sample_rate)
            if not audio_file:
                time.sleep(0.5)
                continue

            text = transcribe_local(audio_file, model, beam_size, language)

            if text and not text.startswith('[Error'):
                doc_window.update_text(text)

            try:
                os.remove(audio_file)
            except:
                pass

    except Exception as e:
        print(f"Worker error: {e}")

def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Persian Audio Translator - Document Mode',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Document Mode - Like reading a book!

✨ FEATURES:
  • Auto-detects ANY language (Persian, French, Spanish, Arabic, etc.)
  • Always translates TO English
  • 99 languages supported in one model!

New translations added at bottom with timestamps.
Use scrollbar to go back and review.
Auto-scrolls to bottom unless you manually scroll.

Examples:
  %(prog)s                           # Auto-detect, translate to English
  %(prog)s --font-size 36            # Smaller text, more fits on screen
  %(prog)s --font-size 64 --model large-v3  # Best quality
  %(prog)s --language fr             # Force French (faster, skips detection)

Output format: [HH:MM:SS] [LANG] Translated English text

Supported languages: fa, fr, es, ar, de, it, pt, ru, zh, ja, ko, hi, tr, etc.
(See Whisper docs for full list of 99 languages)

Controls:
  +/-       - Increase/decrease font size
  Scrollbar - Go back to review previous translations
  Escape    - Close window
  X button  - Close window (title bar)
        """
    )
    
    parser.add_argument('--font-size', type=int, default=48,
                       help='Font size in points (default: 48)')
    parser.add_argument('--model', default='base',
                       help='Whisper model: tiny, base, small, medium, large, large-v3')
    parser.add_argument('--chunk', type=int, default=5,
                       help='Audio chunk duration in seconds (default: 5)')
    parser.add_argument('--source', help='PulseAudio source to record from')
    parser.add_argument('--beam-size', type=int, default=5,
                       help='Beam size for decoding (default: 5)')
    parser.add_argument('--sample-rate', type=int, default=16000,
                       help='Audio sample rate in Hz (default: 16000)')
    parser.add_argument('--language', default=None,
                       help='Source language code (e.g., fa, fr, es). Omit for auto-detect.')
    
    args = parser.parse_args()
    
    if not HAS_TKINTER:
        print("❌ Tkinter not available. Install python-tk to use subtitle mode.")
        sys.exit(1)
    
    if not HAS_LOCAL_WHISPER:
        print("❌ Whisper not installed.")
        sys.exit(1)
    
    source = args.source or get_pulse_source()
    if not source:
        print("❌ Could not find audio monitor source.")
        sys.exit(1)
    
    print("=" * 50)
    print("📖 Persian Document Mode")
    print("=" * 50)
    print(f"Font size: {args.font_size}pt")
    print(f"Model: {args.model}")
    print(f"Audio source: {source}")
    if args.language:
        print(f"Language: {args.language} (fixed)")
    else:
        print(f"Language: auto-detect")
    print("-" * 50)
    print("Controls: +/- to adjust font size | Scrollbar to review")
    print("New translations added at bottom with timestamps")
    print("=" * 50)

    doc_window = DocumentWindow(font_size=args.font_size)

    worker_thread = threading.Thread(
        target=translation_worker,
        args=(source, doc_window, args.model, args.chunk, args.sample_rate, args.beam_size, args.language),
        daemon=True
    )
    worker_thread.start()
    
    try:
        doc_window.run()
    except KeyboardInterrupt:
        pass
    finally:
        doc_window.close()

if __name__ == '__main__':
    main()
