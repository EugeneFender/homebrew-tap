cask "vinyl-tone" do
  version "2.12.1"
  sha256 "f05aa490d260108a97b68fa7b0abcb9478adec57f2e041ed93260a2516c3d69e"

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
