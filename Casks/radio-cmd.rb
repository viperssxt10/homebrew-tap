cask "radio-cmd" do
  version "8.5.8"
  sha256 "95f9d295bfe0b06eea2fd7caf3be3d0eeafb508e8e2c62a5f3cf4da4194b107f"

  url "https://github.com/viperssxt10/radio-cmd/releases/download/v#{version}/Radio-CMD-#{version}-arm64.zip"
  name "Radio CMD"
  desc "APRS station, radio monitoring and weather dashboard"
  homepage "https://github.com/viperssxt10/radio-cmd"

  depends_on arch: :arm64
  depends_on macos: :monterey

  app "Radio CMD.app"
end
