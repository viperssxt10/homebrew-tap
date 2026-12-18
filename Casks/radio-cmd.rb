cask "radio-cmd" do
  version "8.5.26"
  sha256 "a99467e47d942e832ff9a46d92e0620209c6a0d98491580e9fcf4acd3a217906"

  url "https://github.com/viperssxt10/radio-cmd-releases/releases/download/v#{version}/Radio-CMD-#{version}-arm64.zip"
  name "Radio CMD"
  desc "APRS station, radio monitoring and weather dashboard"
  homepage "https://github.com/viperssxt10/radio-cmd-releases"

  depends_on arch: :arm64
  depends_on macos: :monterey

  app "Radio CMD.app"
end
