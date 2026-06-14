import os
import sys
import winreg
import argparse
import tqdm
from faster_whisper import WhisperModel

# Refresh PATH from registry so FFmpeg is detected on Windows
def refresh_path():
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\Session Manager\Environment") as key:
            sys_path, _ = winreg.QueryValueEx(key, "Path")
    except Exception:
        sys_path = ""
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Environment") as key:
            user_path, _ = winreg.QueryValueEx(key, "Path")
    except Exception:
        user_path = ""
    
    paths = [p for p in (sys_path + ";" + user_path).split(";") if p]
    seen = set()
    unique_paths = []
    for p in paths:
        expanded = os.path.expandvars(p)
        if expanded not in seen:
            seen.add(expanded)
            unique_paths.append(expanded)
    os.environ["PATH"] = ";".join(unique_paths)

def format_timestamp(seconds):
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds - int(seconds)) * 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}.{millis:03d}"

def main():
    # Force UTF-8 stdout
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    
    refresh_path()
    
    parser = argparse.ArgumentParser(description="Transcribe Hebrew audio using ivrit-ai model")
    parser.add_argument("--file", default="savta_malka_audio.mp3", help="Input audio file")
    parser.add_argument("--test", action="store_true", help="Run test mode on the first 60 seconds")
    parser.add_argument("--out", default=None, help="Output text file path")
    args = parser.parse_args()
    
    audio_path = args.file
    if not os.path.exists(audio_path):
        print(f"Error: Audio file '{audio_path}' not found.")
        sys.exit(1)
        
    test_mode = args.test
    out_path = args.out
    if not out_path:
        out_path = "savta_malka_test_transcript.txt" if test_mode else "savta_malka_transcript.txt"
        
    print(f"Loading ivrit-ai/whisper-large-v3-turbo-ct2 model on CPU...")
    # Loading on CPU, with int8 compute type for speed and lower memory usage
    model = WhisperModel(
        "ivrit-ai/whisper-large-v3-turbo-ct2", 
        device="cpu", 
        compute_type="int8"
    )
    
    print(f"Starting transcription of '{audio_path}' (Language: Hebrew)...")
    if test_mode:
        print("Running in TEST mode: Transcribing the first 60 seconds.")
        # clip_timestamps limits the transcription to [0, 60] seconds
        segments, info = model.transcribe(
            audio_path, 
            language="he", 
            clip_timestamps="0,60"
        )
        total_duration = 60.0
    else:
        segments, info = model.transcribe(
            audio_path, 
            language="he"
        )
        total_duration = info.duration
        print(f"Audio duration: {format_timestamp(total_duration)} ({total_duration:.2f} seconds)")

    print(f"Saving transcript to '{out_path}'...")
    
    with open(out_path, "w", encoding="utf-8") as f:
        # Write header
        f.write(f"תמלול ראיון - סבתא מלכה\n")
        f.write(f"קובץ מקור: {audio_path}\n")
        f.write(f"מצב בדיקה: {'כן (60 שניות ראשונות)' if test_mode else 'לא (תמלול מלא)'}\n")
        f.write("-" * 50 + "\n\n")
        
        with tqdm.tqdm(total=total_duration, unit="sec", desc="Transcription Progress") as pbar:
            last_pos = 0.0
            for segment in segments:
                # In test mode, make sure we don't output beyond 60s (just in case)
                if test_mode and segment.start > 60.0:
                    break
                    
                time_str = f"[{format_timestamp(segment.start)} --> {format_timestamp(segment.end)}]"
                text_line = f"{time_str} {segment.text}"
                
                # Write to file
                f.write(text_line + "\n")
                # Also print to stdout (flushed immediately)
                print(text_line)
                sys.stdout.flush()
                
                # Update progress bar
                delta = segment.end - last_pos
                if delta > 0:
                    pbar.update(delta)
                    last_pos = segment.end
            
            # Ensure pbar finishes at 100%
            if last_pos < total_duration:
                pbar.update(total_duration - last_pos)
                
    print(f"\nTranscription completed! Transcript saved to '{out_path}'.")

if __name__ == "__main__":
    main()
