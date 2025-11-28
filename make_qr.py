import qrcode
import os

# 你以后 GitHub Pages 的仓库名字（这里假设用 St 这个仓库）
GITHUB_PAGES_BASE = "https://zj-1008.github.io/St/trace.html?trace_id="

def make_qr(trace_id: str):
    url = GITHUB_PAGES_BASE + trace_id
    os.makedirs("qrcodes", exist_ok=True)
    path = os.path.join("qrcodes", f"{trace_id}.png")
    img = qrcode.make(url)
    img.save(path)
    print("生成二维码：", path, " → ", url)

if __name__ == "__main__":
    # 按你的实际 trace_id 来生成
    ids = ["P202511270001", "P202511270002"]
    for tid in ids:
        make_qr(tid)
