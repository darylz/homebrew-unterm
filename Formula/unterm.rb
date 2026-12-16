class Unterm < Formula
  desc "GPU-accelerated terminal for AI coding agents"
  homepage "https://github.com/zhitongblog/unterm"
  version "0.75.5"
  license "MIT"

  livecheck do
    url :stable
    strategy :github_latest
  end

  on_arm do
    url "https://github.com/zhitongblog/unterm/releases/download/v#{version}/Unterm-v#{version}-aarch64.AppImage", using: :nounzip
    sha256 "da1607e37ff4af8d55fc0ebee8540e2ff36c2299cb339734f6872953f90365db"
  end

  on_intel do
    url "https://github.com/zhitongblog/unterm/releases/download/v#{version}/Unterm-v#{version}-x86_64.AppImage", using: :nounzip
    sha256 "846c8f70a32898de09e27a98b65ef5cc6d4eb91d3c215ccdba35d6895f249144"
  end

  depends_on :linux

  def install
    image = Dir["*.AppImage"].fetch(0)
    chmod 0755, image
    system "./#{image}", "--appimage-extract"
    libexec.install Dir["squashfs-root/*"]
    (bin/"unterm").write_exec_script libexec/"AppRun"
    (bin/"unterm-cli").write_env_script libexec/"usr/bin/unterm-cli",
                                       LD_LIBRARY_PATH: "#{libexec}/usr/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
  end

  test do
    assert_path_exists libexec/"usr/bin/unterm-core"
    system bin/"unterm-cli", "--help"
  end
end
