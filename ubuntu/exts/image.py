import subprocess
from gi.repository import GObject, Nautilus

KIWI = "kiwi"  # use the full path from `which kiwi` if it isn't found

CONVERT = r"""
kiwi="$1"; shift
ok=0
for f in "$@"; do
    dir="${f%/*}"; base="${f##*/}"; name="${base%.*}"
    out="$dir/$name.png"; n=1
    while [ -e "$out" ]; do out="$dir/$name-$n.png"; n=$((n + 1)); done

    if err=$("$kiwi" img convert -i "$f" -o "$out" 2>&1); then
        ok=$((ok + 1))
    else
        notify-send -- "Failed: $base" "$err"
    fi
done
[ "$ok" -gt 0 ] && notify-send "Convert to PNG" "$ok file(s) converted"
"""


class KiwiImageMenu(GObject.GObject, Nautilus.MenuProvider):
    def get_file_items(self, *args):
        files = args[-1]
        if not files:
            return []

        paths = []
        for f in files:
            mime = f.get_mime_type() or ""
            path = f.get_location().get_path()
            if not path or not mime.startswith("image/") or mime == "image/png":
                return []
            paths.append(path)

        top = Nautilus.MenuItem(name="KiwiImage::top", label="Image")
        submenu = Nautilus.Menu()
        top.set_submenu(submenu)

        to_png = Nautilus.MenuItem(name="KiwiImage::to_png", label="Convert to PNG")
        to_png.connect("activate", self.convert, paths)
        submenu.append_item(to_png)

        return [top]

    def convert(self, _item, paths):
        subprocess.Popen(["bash", "-c", CONVERT, "kiwi-convert", KIWI, *paths])
