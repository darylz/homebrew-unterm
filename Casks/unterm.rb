cask "unterm" do
  version "0.75.5"
  sha256 "758532081db5a30982e512efab924b59061b96760a7c1610ea79bf4e3eea64b3"

  url "https://github.com/zhitongblog/unterm/releases/download/v#{version}/Unterm-macos-v#{version}.dmg"
  name "Unterm"
  desc "GPU-accelerated terminal for AI coding agents"
  homepage "https://github.com/zhitongblog/unterm"

  livecheck do
    url :url
    strategy :github_latest
  end

  app "Unterm.app"
  binary "#{appdir}/Unterm.app/Contents/MacOS/unterm"
  binary "#{appdir}/Unterm.app/Contents/MacOS/unterm-cli"

  uninstall quit: "ai.unzoo.unterm"

  # Stop the Core before removing its state. Leave other installations running.
  zap early_script: {
        executable: "#{appdir}/Unterm.app/Contents/MacOS/unterm-cli",
        args:       ["quit", "--this-install"],
      },
      script:       {
        executable: "#{appdir}/Unterm.app/Contents/MacOS/unterm-cli",
        args:       ["setup-ai", "--remove"],
      },
      trash:        [
        "~/.config/unterm",
        "~/.unterm",
        "~/.unterm.lua",
        "~/Library/Application Scripts/ai.unzoo.unterm.finder-sync",
        "~/Library/Application Support/Unterm",
        "~/Library/Caches/ai.unzoo.unterm",
        "~/Library/Caches/Unterm",
        "~/Library/Containers/ai.unzoo.unterm.finder-sync",
        "~/Library/HTTPStorages/ai.unzoo.unterm",
        "~/Library/HTTPStorages/ai.unzoo.unterm.binarycookies",
        "~/Library/Logs/Unterm",
        "~/Library/Preferences/ai.unzoo.unterm.finder-sync.plist",
        "~/Library/Preferences/ai.unzoo.unterm.plist",
        "~/Library/Saved Application State/ai.unzoo.unterm.savedState",
        "~/Library/WebKit/ai.unzoo.unterm",
      ]

  caveats <<~EOS
    Open Unterm once to register with detected AI clients, then restart them.
    To preview registration changes, run unterm-cli setup-ai --dry-run.
  EOS
end
