cask "radio-cmd" do
  version "8.5.27"
  sha256 "8c511d2bd8d671f0e6c08bd840a0e166306e90279fcf8f8415e78738398f2f52"

  url "https://github.com/viperssxt10/radio-cmd-releases/releases/download/v#{version}/Radio-CMD-#{version}-arm64.zip"
  name "Radio CMD"
  desc "APRS station, radio monitoring and weather dashboard"
  homepage "https://github.com/viperssxt10/radio-cmd-releases"

  depends_on arch: :arm64
  depends_on macos: :monterey

  app "Radio CMD.app"
end
