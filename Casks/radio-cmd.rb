cask "radio-cmd" do
  version "8.5.20"
  sha256 "8819b0bb2e0eea8779a90e6a89069cb6c0b7c7bb43eb090bbd1dc71e49bdc02c"

  url "https://github.com/viperssxt10/radio-cmd-releases/releases/download/v#{version}/Radio-CMD-#{version}-arm64.zip"
  name "Radio CMD"
  desc "APRS station, radio monitoring and weather dashboard"
  homepage "https://github.com/viperssxt10/radio-cmd-releases"

  depends_on arch: :arm64
  depends_on macos: :monterey

  app "Radio CMD.app"
end
