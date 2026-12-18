cask "radio-cmd" do
  version "8.5.24"
  sha256 "ffe98497dc49193fb8871a66b4f409797df10a52faf675e4de1756aa0ee874b9"

  url "https://github.com/viperssxt10/radio-cmd-releases/releases/download/v#{version}/Radio-CMD-#{version}-arm64.zip"
  name "Radio CMD"
  desc "APRS station, radio monitoring and weather dashboard"
  homepage "https://github.com/viperssxt10/radio-cmd-releases"

  depends_on arch: :arm64
  depends_on macos: :monterey

  app "Radio CMD.app"
end
