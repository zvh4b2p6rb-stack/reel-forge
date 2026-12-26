import argparse
import json
from pathlib import Path
import cv2
import numpy as np


def fit_frame(frame: np.ndarray, width: int, height: int) -> np.ndarray:
    h, w = frame.shape[:2]
    scale = max(width / w, height / h)
    resized = cv2.resize(frame, (int(w * scale), int(h * scale)), interpolation=cv2.INTER_AREA)
    y0 = (resized.shape[0] - height) // 2
    x0 = (resized.shape[1] - width) // 2
    return resized[y0 : y0 + height, x0 : x0 + width]


def draw_caption(frame: np.ndarray, text: str) -> np.ndarray:
    if not text:
        return frame
    out = frame.copy()
    h, w = out.shape[:2]
    box_h = int(h * 0.12)
    y_top = int(h * 0.76)

    overlay = out.copy()
    cv2.rectangle(overlay, (0, y_top), (w, y_top + box_h), (15, 15, 15), -1)
    out = cv2.addWeighted(overlay, 0.65, out, 0.35, 0)

    font = cv2.FONT_HERSHEY_SIMPLEX
    scale = max(0.8, w / 900.0)
    thickness = max(2, int(scale * 2.2))
    (tw, th), _ = cv2.getTextSize(text, font, scale, thickness)
    tx = max(24, (w - tw) // 2)
    ty = y_top + (box_h + th) // 2
    cv2.putText(out, text, (tx, ty), font, scale, (255, 255, 255), thickness, cv2.LINE_AA)
    return out


def build_reel(manifest_path: Path, output_path: Path) -> None:
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    width = int(data.get("width", 1080))
    height = int(data.get("height", 1920))
    fps = float(data.get("fps", 30))
    caption = data.get("caption", "")
    base_dir = manifest_path.parent

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    writer = cv2.VideoWriter(str(output_path), fourcc, fps, (width, height))

    try:
        for item in data.get("items", []):
            kind = item["type"]
            src = (base_dir / item["path"]).resolve()

            if kind == "image":
                img = cv2.imread(str(src))
                if img is None:
                    raise FileNotFoundError(f"Cannot read image: {src}")
                frame = draw_caption(fit_frame(img, width, height), caption)
                count = max(1, int(round(float(item.get("duration", 2.0)) * fps)))
                for _ in range(count):
                    writer.write(frame)

            elif kind == "video":
                cap = cv2.VideoCapture(str(src))
                if not cap.isOpened():
                    raise FileNotFoundError(f"Cannot read video: {src}")
                while True:
                    ok, frame = cap.read()
                    if not ok:
                        break
                    writer.write(draw_caption(fit_frame(frame, width, height), caption))
                cap.release()
            else:
                raise ValueError(f"Unsupported item type: {kind}")
    finally:
        writer.release()


def main() -> None:
    parser = argparse.ArgumentParser(description="Build vertical short-form videos from a JSON manifest.")
    parser.add_argument("--manifest", required=True, type=Path, help="Path to manifest JSON")
    parser.add_argument("--out", required=True, type=Path, help="Output MP4 path")
    args = parser.parse_args()
    build_reel(args.manifest, args.out)


if __name__ == "__main__":
    main()
