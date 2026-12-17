cask "radio-cmd" do
  version "8.5.5"
  sha256 "0efdc6546fb83f8175dc0478127a49f69d4157cbcfcb364468d96cd33f99b826"

  url "https://github.com/viperssxt10/radio-cmd/releases/download/v#{version}/Radio-CMD-#{version}-arm64.zip"
  name "Radio CMD"
  desc "APRS station, radio monitoring and weather dashboard"
  homepage "https://github.com/viperssxt10/radio-cmd"

  depends_on arch: :arm64
  depends_on macos: ">= :monterey"

  app "Radio CMD.app"
end
