cask "radio-cmd" do
  version "8.5.14"
  sha256 "7f4aa0387973fcc61a06995af7e267a197cbca5706af4d8b7d952dc8a93b9d53"

  url "https://github.com/viperssxt10/radio-cmd-releases/releases/download/v#{version}/Radio-CMD-#{version}-arm64.zip"
  name "Radio CMD"
  desc "APRS station, radio monitoring and weather dashboard"
  homepage "https://github.com/viperssxt10/radio-cmd-releases"

  depends_on arch: :arm64
  depends_on macos: :monterey

  app "Radio CMD.app"
end
