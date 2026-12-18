cask "vinyl-tone" do
  version "2.13.0"
  sha256 "56856407bf0acbe3df4e6893b32700d2882a3a55f69ffd7f7d2a5c22398c4b30"

  url "https://github.com/EugeneFender/vinyl-tone/releases/download/v#{version}/VinylTone-#{version}.dmg"
  name "Vinyl Tone"
  desc "Real-time vinyl effects, parametric equalizer and tube amplifier models"
  homepage "https://eugenefender.github.io/vinyl-tone/"

  depends_on macos: :sonoma

  app "Vinyl Tone.app"

  caveats <<~EOS
    Vinyl Tone requires macOS 14.2 or later.
  EOS
end
