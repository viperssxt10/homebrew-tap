cask "radio-cmd" do
  version "8.5.28"
  sha256 "a2f56f1bc66c90f58680963b797f9d4c3985ace5d938bdcd7e075b9013ff2ccd"

  url "https://github.com/viperssxt10/radio-cmd-releases/releases/download/v#{version}/Radio-CMD-#{version}-arm64.zip"
  name "Radio CMD"
  desc "APRS station, radio monitoring and weather dashboard"
  homepage "https://github.com/viperssxt10/radio-cmd-releases"

  depends_on arch: :arm64
  depends_on macos: :monterey

  app "Radio CMD.app"
end
