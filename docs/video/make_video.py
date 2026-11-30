import subprocess, sys, os
SP = sys.argv[1]; OUT = sys.argv[2]
T = 0.8
durs = [7, 10, 9, 11, 11, 11, 11, 9, 8]
cmd = ["ffmpeg", "-y", "-v", "error"]
for i in range(9):
    cmd += ["-i", f"{SP}/slides/s{i+1}.png"]
cmd += ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
fc = []
for i, d in enumerate(durs):
    F = int(d * 30)
    fc.append(f"[{i}:v]scale=3840:2160:flags=lanczos,zoompan=z='1+0.00018*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={F}:s=1920x1080:fps=30,setsar=1,format=yuv420p[v{i}]")
L = durs[0]; prev = "v0"
for i in range(1, 9):
    off = L - T
    fc.append(f"[{prev}][v{i}]xfade=transition=fade:duration={T}:offset={off:.3f}[x{i}]")
    prev = f"x{i}"; L = L + durs[i] - T
fc.append(f"[{prev}]fade=t=in:st=0:d=0.6,fade=t=out:st={L-0.8:.3f}:d=0.8[vout]")
cmd += ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "9:a",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30",
        "-c:a", "aac", "-b:a", "96k", "-t", f"{L:.3f}", "-movflags", "+faststart", OUT]
print("total seconds:", round(L, 1))
subprocess.run(cmd, check=True)
