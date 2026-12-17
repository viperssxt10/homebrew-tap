cask "radio-cmd" do
  version "8.5.17"
  sha256 "dd5cdf8909dec6f5bf078bd9719255e005dea321be6eb4c17fc17151033500e4"

  url "https://github.com/viperssxt10/radio-cmd-releases/releases/download/v#{version}/Radio-CMD-#{version}-arm64.zip"
  name "Radio CMD"
  desc "APRS station, radio monitoring and weather dashboard"
  homepage "https://github.com/viperssxt10/radio-cmd-releases"

  depends_on arch: :arm64
  depends_on macos: :monterey

  app "Radio CMD.app"
end
