#!/bin/bash
# Persian Audio Translator - Flexible launcher
# Usage: ./run_translator.sh [QUALITY] [DISPLAY_MODE]
#
# QUALITY: fast, balanced (default), quality, premium
# DISPLAY_MODE: terminal (default), subtitle
#
# Examples:
#   ./run_translator.sh                    # balanced + terminal
#   ./run_translator.sh premium            # premium + terminal
#   ./run_translator.sh quality subtitle   # quality + subtitle window
#   ./run_translator.sh fast subtitle      # fast + subtitle window
#   ./run_translator.sh subtitle           # balanced + subtitle

export PATH="$HOME/.local/bin:$PATH"
export PYTHONPATH="$HOME/.local/lib/python3.14/site-packages:$PYTHONPATH"

# Find audio source
AUDIO_SOURCE=$(pactl info 2>/dev/null | grep "Default Sink:" | cut -d: -f2 | tr -d ' ')
if [ -n "$AUDIO_SOURCE" ]; then
    AUDIO_SOURCE="${AUDIO_SOURCE}.monitor"
else
    AUDIO_SOURCE=$(pactl list sources short 2>/dev/null | grep '\.monitor' | head -1 | awk '{print $2}')
fi

# Parse arguments
QUALITY="balanced"
DISPLAY_MODE="terminal"

for arg in "$@"; do
    case "$arg" in
        fast|f|quick)
            QUALITY="fast"
            ;;
        balanced|b|default)
            QUALITY="balanced"
            ;;
        quality|q|best)
            QUALITY="quality"
            ;;
        premium|p|max)
            QUALITY="premium"
            ;;
        terminal|t|term)
            DISPLAY_MODE="terminal"
            ;;
        subtitle|s|sub|subtitles)
            DISPLAY_MODE="subtitle"
            ;;
        help|--help|-h)
            echo "Persian Audio Translator"
            echo ""
            echo "Usage: ./run_translator.sh [QUALITY] [DISPLAY_MODE]"
            echo ""
            echo "QUALITY options:"
            echo "  fast      - Tiny model, 3s chunks (fastest)"
            echo "  balanced  - Base model, 5s chunks (default)"
            echo "  quality   - Small model, 8s chunks (better)"
            echo "  premium   - Large-v3 model, 10s chunks (best)"
            echo ""
            echo "DISPLAY_MODE options:"
            echo "  terminal  - Text output in terminal (default)"
            echo "  subtitle  - Scrolling document window with timestamps"
            echo ""
            echo "Examples:"
            echo "  ./run_translator.sh                      # balanced + terminal"
            echo "  ./run_translator.sh premium              # premium + terminal"
            echo "  ./run_translator.sh quality subtitle     # quality + subtitle window"
            echo "  ./run_translator.sh fast subtitle        # fast + subtitle window"
            echo "  ./run_translator.sh subtitle             # balanced + subtitle window"
            echo "  ./run_translator.sh premium subtitle     # premium + subtitle window"
            echo ""
            echo "Subtitle window features:"
            echo "  - Scrollbar to review all translations"
            echo "  - Timestamps on each translation"
            echo "  - Auto-scrolls to bottom (unless you scroll up)"
            echo "  - +/- keys to change font size"
            echo ""
            echo "Subtitle options:"
            echo "  python3 subtitle_mode.py --font-size 36"
            exit 0
            ;;
    esac
done

# Build command arguments based on quality
case "$QUALITY" in
    fast)
        MODEL="tiny"
        CHUNK=3
        BEAM_SIZE=1
        SAMPLE_RATE=16000
        ;;
    balanced)
        MODEL="base"
        CHUNK=5
        BEAM_SIZE=5
        SAMPLE_RATE=16000
        ;;
    quality)
        MODEL="small"
        CHUNK=8
        BEAM_SIZE=10
        SAMPLE_RATE=48000
        ;;
    premium)
        MODEL="large-v3"
        CHUNK=10
        BEAM_SIZE=10
        SAMPLE_RATE=48000
        ;;
esac

# Run the appropriate mode
echo "=================================="
echo "🎙️ Persian Audio Translator"
echo "=================================="
echo "Quality: $QUALITY (model: $MODEL)"
echo "Display: $DISPLAY_MODE"
echo "Audio source: $AUDIO_SOURCE"
echo "=================================="

if [ "$DISPLAY_MODE" = "subtitle" ]; then
    echo "Launching subtitle window..."
    python3 ~/program/translation/subtitle_mode.py \
        --source "$AUDIO_SOURCE" \
        --model "$MODEL" \
        --chunk "$CHUNK" \
        --beam-size "$BEAM_SIZE" \
        --sample-rate "$SAMPLE_RATE"
else
    python3 ~/program/translation/persian_audio_translator.py \
        --source "$AUDIO_SOURCE" \
        --model "$MODEL" \
        --chunk "$CHUNK" \
        --beam-size "$BEAM_SIZE" \
        --sample-rate "$SAMPLE_RATE"
fi
