# Persian Audio Translator - Quality Guide

## Quick Presets

| Mode | Command | Speed | Quality | Best For |
|------|---------|-------|---------|----------|
| **Fast** | `./run_translator.sh fast` | ⚡ Near real-time | 🟡 Basic | Live news, quick translation |
| **Balanced** | `./run_translator.sh balanced` | 🚀 Fast | 🟢 Good | Default, most use cases |
| **Quality** | `./run_translator.sh quality` | 🐢 Moderate | 🟢 Better | Speeches, clear audio |
| **Premium** | `./run_translator.sh premium` | 🐌 Slow | 🟢🟢 Best | Important content, max accuracy |

## Detailed Options

### 1. Model Size (`--model`)

| Model | Size | RAM | Speed | Accuracy | Download |
|-------|------|-----|-------|----------|----------|
| `tiny` | 39 MB | ~1 GB | ⚡ Fastest | 🟡 Basic | ~30 sec |
| `base` | 74 MB | ~1 GB | 🚀 Fast | 🟢 Good | ~60 sec |
| `small` | 244 MB | ~2 GB | 🐢 Moderate | 🟢 Better | ~2 min |
| `medium` | 769 MB | ~5 GB | 🐌 Slow | 🟢 High | ~5 min |
| `large` | 1.5 GB | ~10 GB | 🐌 Slowest | 🟢🟢 Highest | ~10 min |
| `large-v3` | 1.5 GB | ~10 GB | 🐌 Slowest | 🟢🟢 Latest | ~10 min |

**Recommendation:** Start with `base`. Upgrade to `small` if you need better quality and have the RAM.

### 2. Chunk Duration (`--chunk`)

- **3 seconds** (`--chunk 3`): Most responsive, but less context
- **5 seconds** (default): Good balance
- **8-10 seconds** (`--chunk 10`): More context, better translations for long sentences

**Trade-off:** Shorter = faster updates, Longer = better context understanding

### 3. Audio Quality (`--sample-rate`, `--codec`)

```bash
# Standard (default)
--sample-rate 16000 --codec pcm_s16le

# Higher quality
--sample-rate 48000 --codec pcm_s24le
```

- **16000 Hz**: Whisper's native rate, sufficient for speech
- **48000 Hz**: Higher fidelity, captures more nuance (minimal improvement for speech)
- **16-bit vs 24-bit**: 24-bit has more dynamic range, rarely matters for translation

**Verdict:** 16kHz/16-bit is usually fine. 48kHz is overkill for speech translation.

### 4. Decoding Quality (`--beam-size`)

```bash
--beam-size 1   # Greedy (fastest, slightly less accurate)
--beam-size 5   # Default (good balance)
--beam-size 10  # Best (slower, more accurate)
```

Beam search considers multiple possible transcriptions and picks the best.

### 5. Advanced Examples

```bash
# Maximum speed (live news)
python3 persian_audio_translator.py \
    --model tiny \
    --chunk 3 \
    --beam-size 1

# Best quality (documentary)
python3 persian_audio_translator.py \
    --model small \
    --chunk 8 \
    --beam-size 10 \
    --sample-rate 48000

# Maximum accuracy (important speech)
python3 persian_audio_translator.py \
    --model large-v3 \
    --chunk 10 \
    --beam-size 10
```

## Tips for Better Translations

### Audio Quality Matters Most
1. **Volume:** Keep video at 70-80% volume (not too quiet, not distorted)
2. **No background noise:** Close other apps playing audio
3. **Clear speech:** News anchors translate better than crowd noise

### Model Selection Guide
- **Live news / casual watching** → `base` model (default)
- **Speeches / formal content** → `small` model
- **Difficult audio / dialects** → `medium` or `large`
- **Maximum comprehension** → `large-v3`

### If Translations Are Poor:
1. Try `small` or `medium` model
2. Increase chunk size to 8-10 seconds
3. Increase beam size to 10
4. Check audio volume isn't too low
5. Consider the API version (Whisper-1) for best quality

## Performance Expectations

### With GPU (RTX 4090 or similar)

| Model | Chunk Size | Processing Time | Real-time? |
|-------|------------|-----------------|------------|
| tiny | 3s | ~0.1s | ✅⚡ Instant |
| base | 5s | ~0.2s | ✅⚡ Instant |
| small | 5s | ~0.5s | ✅⚡ Real-time |
| medium | 5s | ~1s | ✅ Real-time |
| large | 10s | ~3s | ✅ Near real-time |
| large-v3 | 10s | ~4s | ✅ Near real-time |

**With your RTX 4090:** You can easily run `large-v3` model in near real-time!

### On CPU Only (4-core)

| Model | Chunk Size | Processing Time | Real-time? |
|-------|------------|-----------------|------------|
| tiny | 3s | ~2s | ✅ Yes |
| tiny | 5s | ~3s | ✅ Yes |
| base | 3s | ~3s | ✅ Yes |
| base | 5s | ~5s | ✅ Yes |
| small | 5s | ~10s | ⚠️ 2x delay |
| medium | 5s | ~20s | ❌ 4x delay |
| large | 10s | ~60s | ❌ 6x delay |

## GPU Acceleration

Your system has an **RTX 4090 with CUDA** — this is perfect for Whisper!

### Benefits:
- **10-50x faster** translation
- Can use **large models in real-time**
- Lower latency between chunks
- Better quality without speed penalty

### What Works Automatically:
The script detects your GPU and loads the model onto it automatically. You'll see:
```
🚀 GPU detected: NVIDIA GeForce RTX 4090 (24.0GB VRAM)
✅ Model loaded on GPU! Translation will be ~10-50x faster
```

### VRAM Requirements:

| Model | VRAM Needed | Fits on RTX 4090? |
|-------|-------------|-------------------|
| tiny | ~1 GB | ✅ Yes |
| base | ~1 GB | ✅ Yes |
| small | ~2 GB | ✅ Yes |
| medium | ~5 GB | ✅ Yes |
| large | ~10 GB | ✅ Yes |
| large-v3 | ~10 GB | ✅ Yes |

Your 24GB RTX 4090 can handle any Whisper model with room to spare!

### Recommendation with GPU:

Use quality/premium models with subtitle mode for best experience:
```bash
./run_translator.sh premium subtitle   # Best quality + big text
./run_translator.sh quality subtitle   # Good quality + big text
```

## OpenAI API Alternative

For best quality with minimal setup:
```bash
export OPENAI_API_KEY="sk-..."
./persian_translator.sh
```

- Uses latest `whisper-1` model
- ~$0.006/minute (pennies per hour)
- Real-time speed
- Best available accuracy
