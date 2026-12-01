"""동영상에서 정지 사진 한 장 뽑기 (아이폰 HDR 영상은 SDR로 톤매핑해서 하얗게 안 날아가게).
사용법: python3 scripts/video_frame.py <영상> <출력.jpg> [초]"""
import subprocess, sys
src, out = sys.argv[1], sys.argv[2]; t = sys.argv[3] if len(sys.argv) > 3 else "1"
tr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=color_transfer", "-of", "csv=p=0", src],
                    capture_output=True, text=True).stdout.strip().split(",")[0]
vf = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,"
      "zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=brightness=-0.04:contrast=1.06:saturation=0.9") if tr in ("arib-std-b67", "smpte2084") else "null"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", t, "-i", src, "-frames:v", "1", "-vf", vf, "-q:v", "2", out], check=True)
print(out, "(HDR 톤매핑)" if vf != "null" else "")
