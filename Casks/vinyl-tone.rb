cask "vinyl-tone" do
  version "2.7.0"
  sha256 "502e7213a4b7a16ab0d7675270de26d8241a90804a6cb55f5e3cfeb996dd3ad1"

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
