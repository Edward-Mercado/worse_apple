
import cv2
import argparse

WIDTH = 64
HEIGHT = 36
THRESHOLD = 128


def encode_video(input_file, output_file):
    TARGET_FPS = 12

    video = cv2.VideoCapture(input_file)

    if not video.isOpened():
        raise ValueError(f"Could not open video: {input_file}")

    fps = video.get(cv2.CAP_PROP_FPS)
    total_frames = int(video.get(cv2.CAP_PROP_FRAME_COUNT))

    frame_interval = max(1, round(fps / TARGET_FPS))

    print(f"Input FPS: {fps}")
    print(f"Total frames: {total_frames}")
    print(f"Output resolution: {WIDTH}x{HEIGHT}")
    print(f"Approximate output FPS: {fps / frame_interval}")

    encoded_frames = 0
    frame_number = 0

    with open(output_file, "w") as output:
        while True:
            success, frame = video.read()

            if not success:
                break

            if frame_number % frame_interval == 0:
                resized = cv2.resize(
                    frame,
                    (WIDTH, HEIGHT),
                    interpolation=cv2.INTER_AREA
                )

                grayscale = cv2.cvtColor(
                    resized,
                    cv2.COLOR_BGR2GRAY
                )

                binary = (grayscale >= THRESHOLD).astype(int)

                frame_strings = [
                    "".join(map(str, row))
                    for row in binary
                ]

                output.write("\n".join(frame_strings))
                output.write("\n")

                encoded_frames += 1

            frame_number += 1

            if frame_number % 100 == 0:
                print(f"Processed {frame_number}/{total_frames} frames")

    video.release()

    print(f"Finished! Encoded {encoded_frames} frames.")
    print(f"Output saved to {output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Convert video into binary frames"
    )

    parser.add_argument("input", help="Input video file")
    parser.add_argument(
        "-o",
        "--output",
        default="frames.txt",
        help="Output text file (default: frames.txt)"
    )

    args = parser.parse_args()

    encode_video(args.input, args.output)
    
# run: python3 encoder.py bad_apple.mp4 -o frames.txt
# 1ww7sREyQpjGCuWaMuSBn702KYSk0y2xb