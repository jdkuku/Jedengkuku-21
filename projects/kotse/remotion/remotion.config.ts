// All options: https://remotion.dev/docs/config
import fs from "node:fs";
import { Config } from "@remotion/cli/config";

Config.setRspack(true);
Config.setVideoImageFormat("jpeg");
Config.setJpegQuality(96);
Config.setOverwriteOutput(true);
Config.setColorSpace("bt709"); // the standard colours of HD video
Config.setDefaultPremountInSeconds(2);
Config.setDelayRenderTimeoutInMilliseconds(300000); // the world builds its textures and plants once per tab

// In the cloud container Remotion's own browser cannot be downloaded and there is no graphics card:
// use the browser that is already there, with software WebGL. On a normal computer this block does nothing.
const shell = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
if (fs.existsSync(shell)) {
  Config.setBrowserExecutable(shell);
  Config.setChromiumOpenGlRenderer("swangle");
} else {
  Config.setChromiumOpenGlRenderer("angle");
}
