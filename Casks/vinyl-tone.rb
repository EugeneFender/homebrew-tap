cask "vinyl-tone" do
  version "2.12.0"
  sha256 "b78379163642acf80d2ecdd4641ec6215799b863b89ee02129e9ba32c1d5a325"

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
