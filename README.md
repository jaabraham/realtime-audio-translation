# Realtime Audio Translation

<p align="center">
  <b>Auto-detect any language → Translate to English in real-time</b><br>
  <sub>Works with Persian, French, Spanish, Arabic, and 95+ more languages</sub>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/GPU-CUDA-green.svg" alt="CUDA Support">
  <img src="https://img.shields.io/badge/Languages-99+-orange.svg" alt="99 Languages">
</p>

---

## 🎯 Features

- **🌍 Universal Language Support** - Auto-detects 99 languages automatically
- **🇺🇸 English Output** - Always translates to English regardless of input language
- **⚡ Real-time Translation** - Near real-time with GPU acceleration
- **📖 Document View** - Scrollable window like reading a book
- **⏰ Timestamps** - Each translation includes timestamp
- **📜 History** - Scroll back to review all previous translations
- **🔤 Adjustable Font** - Resize text on the fly with +/- keys
- **🖥️ GPU Accelerated** - 10-50x faster with NVIDIA CUDA

---

## 📋 Requirements

### System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| **OS** | Linux (any distro) | Linux with PulseAudio/PipeWire |
| **Python** | 3.8+ | 3.10+ |
| **RAM** | 4 GB | 16 GB+ |
| **GPU** | Optional | NVIDIA GPU with 10GB+ VRAM |
| **Storage** | 2 GB | 5 GB |

### Software Dependencies

```bash
# Core dependencies
python3
ffmpeg
pulseaudio or pipewire

# Python packages
openai-whisper
torch (with CUDA support for GPU)
tkinter (for GUI)
```

### Installation Steps

#### 1. System Dependencies

**Arch Linux:**
```bash
sudo pacman -S python ffmpeg pipewire python-pip
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install python3 ffmpeg pulseaudio python3-pip python3-tk
```

**Fedora:**
```bash
sudo dnf install python3 ffmpeg pipewire python3-pip python3-tkinter
```

#### 2. Install Python Packages

```bash
# Install pip for user (if not already installed)
curl -sSL https://bootstrap.pypa.io/get-pip.py -o /tmp/get-pip.py
python3 /tmp/get-pip.py --user --break-system-packages

# Add user bin to PATH
export PATH="$HOME/.local/bin:$PATH"

# Install Whisper and PyTorch
pip install --user --break-system-packages openai-whisper torch
```

#### 3. Verify GPU Support (Optional but Recommended)

```bash
python3 -c "import torch; print('CUDA available:', torch.cuda.is_available())"
```

If you have an NVIDIA GPU, this should print `True`.

---

## 🚀 Quick Start

### Basic Usage

```bash
# Clone or download the repository
cd ~/program/translation

# Run with default settings (balanced quality)
python3 subtitle_mode.py
```

### 🎮 Best Performance Command (RTX 4090)

For maximum quality with an RTX 4090 or similar high-end GPU:

```bash
python3 ~/program/translation/subtitle_mode.py \
    --beam-size 10 \
    --font-size 20 \
    --model large-v3 \
    --chunk 10 \
    --sample-rate 48000
```

**What this does:**
- `--beam-size 10` - Maximum translation quality
- `--font-size 20` - Compact text, more visible on screen
- `--model large-v3` - Best accuracy (1.5GB model, 99 languages)
- `--chunk 10` - 10 second chunks for better context
- `--sample-rate 48000` - High audio fidelity

---

## 📚 Command Line Options

### All Available Options

| Option | Default | Description |
|--------|---------|-------------|
| `--font-size` | 48 | Font size in points (12-120) |
| `--model` | base | Whisper model: tiny, base, small, medium, large, large-v3 |
| `--chunk` | 5 | Audio chunk duration in seconds (3-30) |
| `--beam-size` | 5 | Beam search size: 1 (fast) to 10 (best quality) |
| `--sample-rate` | 16000 | Audio sample rate: 16000 or 48000 Hz |
| `--language` | auto | Force language (fa, fr, es, ar, etc.) - omit for auto-detect |
| `--source` | auto | PulseAudio source name - omit for auto-detect |

### Model Selection Guide

| Model | Size | VRAM | Speed | Accuracy | Best For |
|-------|------|------|-------|----------|----------|
| `tiny` | 39 MB | 1 GB | ⚡ Instant | 🟡 Basic | Testing, fast demo |
| `base` | 74 MB | 1 GB | 🚀 Fast | 🟢 Good | Default, balanced |
| `small` | 244 MB | 2 GB | 🐢 Moderate | 🟢 Better | Better quality |
| `medium` | 769 MB | 5 GB | 🐌 Slow | 🟢 High | High accuracy |
| `large` | 1.5 GB | 10 GB | 🐌 Slower | 🟢🟢 Best | Maximum accuracy |
| `large-v3` | 1.5 GB | 10 GB | 🐌 Slower | 🟢🟢 Latest | **Recommended** |

### Language Codes (Optional)

Omit `--language` for **auto-detection** (recommended), or specify:

| Code | Language | Code | Language |
|------|----------|------|----------|
| `fa` | Persian | `fr` | French |
| `es` | Spanish | `ar` | Arabic |
| `de` | German | `it` | Italian |
| `pt` | Portuguese | `ru` | Russian |
| `zh` | Chinese | `ja` | Japanese |
| `ko` | Korean | `hi` | Hindi |

**Full list:** 99 languages supported. See [Whisper docs](https://github.com/openai/whisper/blob/main/whisper/tokenizer.py) for complete list.

---

## 🎮 Usage Examples

### Basic Examples

```bash
# Default settings - good for most users
python3 subtitle_mode.py

# Smaller text, more content visible
python3 subtitle_mode.py --font-size 32

# Larger text, easier to read
python3 subtitle_mode.py --font-size 64

# Force French language (faster, skips detection)
python3 subtitle_mode.py --language fr

# Force Persian language
python3 subtitle_mode.py --language fa
```

### Quality Presets

**Fast (for testing):**
```bash
python3 subtitle_mode.py \
    --model tiny \
    --chunk 3 \
    --beam-size 1 \
    --font-size 36
```

**Balanced (default):**
```bash
python3 subtitle_mode.py \
    --model base \
    --chunk 5 \
    --beam-size 5 \
    --font-size 48
```

**Quality (better accuracy):**
```bash
python3 subtitle_mode.py \
    --model small \
    --chunk 8 \
    --beam-size 10 \
    --font-size 40 \
    --sample-rate 48000
```

**Premium (maximum accuracy):**
```bash
python3 subtitle_mode.py \
    --model large-v3 \
    --chunk 10 \
    --beam-size 10 \
    --font-size 36 \
    --sample-rate 48000
```

### 🏆 Ultimate RTX 4090 Setup

```bash
python3 ~/program/translation/subtitle_mode.py \
    --beam-size 10 \
    --font-size 20 \
    --model large-v3 \
    --chunk 10 \
    --sample-rate 48000
```

This gives you:
- ✅ Maximum translation quality
- ✅ Smallest font (fits most text)
- ✅ Best model (large-v3)
- ✅ Longest chunks (more context)
- ✅ Highest audio quality
- ✅ Still fast on RTX 4090!

---

## 🖱️ Controls

| Key | Action |
|-----|--------|
| `+` or `=` | Increase font size |
| `-` | Decrease font size |
| `Escape` | Close window |
| Mouse Wheel | Scroll through history |
| Scrollbar | Navigate all translations |

### Window Features

- **Resize** - Drag edges/corners to resize window
- **Move** - Drag title bar to reposition
- **Close** - Click X button or press Escape
- **Auto-scroll** - Automatically scrolls to newest translation
- **Manual scroll** - Scroll up to review history (pauses auto-scroll)
- **Resume auto-scroll** - Scroll to bottom to resume

---

## 📊 Output Format

```
[21:15:32] [FR] Hello and welcome to tonight's news program

[21:15:42] [FA] The situation has improved significantly in recent days

[21:15:52] [ES] Thank you for watching our broadcast
```

- **Timestamp** - `[HH:MM:SS]` when translation occurred
- **Language** - `[FR]`, `[FA]`, `[ES]` = detected source language
- **Translation** - Always in **English**

---

## 🔧 How It Works

1. **Audio Capture** - Records system audio via PulseAudio monitor
2. **Language Detection** - Whisper auto-detects the source language
3. **Translation** - Translates to English using Whisper's translate task
4. **Display** - Shows in scrollable document window with timestamp
5. **History** - Keeps all translations, scrollable via scrollbar

### Supported Languages (99 Total)

Afrikaans, Arabic, Armenian, Azerbaijani, Belarusian, Bosnian, Bulgarian, Catalan, Chinese, Croatian, Czech, Danish, Dutch, English, Estonian, Finnish, French, Galician, German, Greek, Hebrew, Hindi, Hungarian, Icelandic, Indonesian, Italian, Japanese, Kannada, Kazakh, Korean, Latvian, Lithuanian, Macedonian, Malay, Marathi, Maori, Nepali, Norwegian, Persian, Polish, Portuguese, Romanian, Russian, Serbian, Slovak, Slovenian, Spanish, Swahili, Swedish, Tagalog, Tamil, Thai, Turkish, Ukrainian, Urdu, Vietnamese, Welsh, and more!

---

## 🐛 Troubleshooting

### "No audio detected"
- Make sure audio is playing in your video player
- Check that PulseAudio/PipeWire is running: `pactl info`
- Try specifying source manually: `--source alsa_output...`

### "Model loading slow"
- First run downloads the model (~1.5GB for large-v3)
- Subsequent runs are instant
- GPU makes loading and processing much faster

### "Translations not appearing"
- Check terminal for error messages
- Ensure ffmpeg is installed: `which ffmpeg`
- Verify audio source exists: `pactl list sources short`

### "Tkinter not available"
```bash
# Arch
sudo pacman -S python-tk

# Ubuntu/Debian
sudo apt install python3-tk

# Fedora
sudo dnf install python3-tkinter
```

---

## 💻 System Information

### Tested On
- **OS:** Arch Linux (Kernel 6.18)
- **GPU:** NVIDIA RTX 4090 (24GB VRAM)
- **Python:** 3.14
- **CUDA:** 12.8
- **Whisper:** large-v3

### Performance Benchmarks (RTX 4090)

| Model | Chunk Size | Processing Time | Real-time? |
|-------|------------|-----------------|------------|
| tiny | 3s | ~0.1s | ✅⚡ Instant |
| base | 5s | ~0.2s | ✅⚡ Instant |
| small | 8s | ~0.5s | ✅⚡ Real-time |
| large-v3 | 10s | ~2-3s | ✅ Near real-time |

---

## 📁 Files

| File | Description |
|------|-------------|
| `subtitle_mode.py` | Main GUI application with document view |
| `persian_audio_translator.py` | Terminal-based translator |
| `persian_translator.sh` | API-based version (requires OpenAI key) |
| `run_translator.sh` | Launcher script with quality presets |
| `test_whisper.py` | Test script to verify installation |
| `QUALITY_GUIDE.md` | Detailed optimization guide |

---

## 📄 License

MIT License - Feel free to use, modify, and distribute!

---

## 🙏 Credits

- [OpenAI Whisper](https://github.com/openai/whisper) - Speech recognition model
- [PyTorch](https://pytorch.org/) - Deep learning framework
- [FFmpeg](https://ffmpeg.org/) - Audio processing

---

<p align="center">
  <sub>Built with ❤️ for breaking language barriers</sub>
</p>
