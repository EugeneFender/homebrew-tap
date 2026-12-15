cask "vinyl-tone" do
  version "2.6.0"
  sha256 "b299ccbb6b24a21ca8f0d280ecb1fef44073b016d498d590b020a2e96878f544"

  url "https://github.com/EugeneFender/vinyl-tone/releases/download/v#{version}/VinylTone-#{version}.dmg",
      verified: "github.com/EugeneFender/vinyl-tone/"
  name "Vinyl Tone"
  desc "Real-time vinyl effects, parametric equalizer and tube amplifier models"
  homepage "https://eugenefender.github.io/vinyl-tone/"

  depends_on macos: ">= :sonoma"

  app "Vinyl Tone.app"

  caveats <<~EOS
    Vinyl Tone requires macOS 14.2 or later.
  EOS
end
