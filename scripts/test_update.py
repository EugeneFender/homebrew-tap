from unittest import TestCase, main
from update import CASK, refresh


def item(version, prefix="v", **flags):
    name = f"VinylTone-{version}.dmg"
    url = f"https://github.com/EugeneFender/vinyl-tone/releases/download/v{version}/{name}"
    return dict(tag_name=prefix + version, draft=False, prerelease=False, assets=[
        dict(name=name, browser_download_url=url, state="uploaded", digest="sha256:"+"a"*64)
    ]) | flags


class TestUpdate(TestCase):
    source = CASK.read_text().replace(next(x for x in CASK.read_text().splitlines()
                                         if x.startswith("  version ")), '  version "2.6.0"')

    def test_stable(self):
        items = [item("3.0", prerelease=True), item("4.0", draft=True), item("5.0", "ios-v"),
                 item("6.0", "android-v"), item("7.0", assets=[]), item("2.10.1"), item("2.9")]
        updated = refresh(self.source, items, lambda url: "a"*64)
        self.assertIn('version "2.10.1"', updated)
        self.assertIn('sha256 "' + "a"*64 + '"', updated)
        self.assertEqual(updated, refresh(updated, items, self.fail))

    def test_rejections(self):
        invalid = item("2.7")
        invalid["assets"][0]["browser_download_url"] = "https://example.com/file"
        for candidate in [invalid, item("2.5"), item("2.6.0"), item("2.7"), item("3.0", assets=[])]:
            with self.assertRaises(ValueError):
                refresh(self.source, [candidate], lambda url: "b"*64)


if __name__ == "__main__":
    main()
